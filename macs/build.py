import re, sys, subprocess, json, html
import markdown
from bs4 import BeautifulSoup

import os
D = os.path.dirname(os.path.abspath(__file__)) + '/'
SRC = open(D + 'book.md', encoding='utf-8').read()

# ---------- text fixes ----------
SRC = SRC.replace('bivariádos', 'bivariados')
SRC = re.sub(r'\(aulas (\d+) e (\d+)\)', r'(sessões \1 e \2)', SRC)
SRC = re.sub(r'\(aula (\d+)\)', r'(sessão \1)', SRC)
SRC = SRC.replace('Com a tabela da página 13', 'Com a tabela de escalões do resumo deste tema')
SRC = SRC.replace('da página indicada', 'do tema da sessão')
SRC = re.sub(r'^\*\*▸ Pág\. \d+\*\*.*\n', '', SRC, flags=re.M)

def md(t):
    return markdown.markdown(t, extensions=['tables', 'fenced_code', 'sane_lists'])

def mk(key):
    return '<span class="mk">§%s§</span>' % key

# ---------- block parsing ----------
def blocks_of(lines):
    out, cur, fence = [], [], False
    for l in lines:
        if l.startswith('```'):
            fence = not fence
            cur.append(l)
            continue
        if not fence and l.strip() == '':
            if cur: out.append('\n'.join(cur)); cur = []
            continue
        cur.append(l)
    if cur: out.append('\n'.join(cur))
    return out

lines = SRC.split('\n')
# split top-level sections by '## '
secs, cur = [], None
for l in lines:
    if l.startswith('## '):
        cur = {'title': l[3:].strip(), 'lines': []}; secs.append(cur)
    elif cur is None:
        pass
    else:
        cur['lines'].append(l)
TITLE = lines[0][2:].strip()

def theme_split(sec_lines):
    themes, cur, pre = [], None, []
    for l in sec_lines:
        if l.startswith('### '):
            cur = {'title': l[4:].strip(), 'lines': []}; themes.append(cur)
        elif cur is None: pre.append(l)
        else: cur['lines'].append(l)
    return pre, themes

def clean_lab(soup):
    for p in soup.find_all('p'):
        ch = [c for c in p.children if getattr(c, 'name', None) or str(c).strip()]
        if len(ch) == 1 and ch[0].name in ('strong', 'em'):
            p['class'] = p.get('class', []) + ['lab']
    return soup

def render(t):
    s = BeautifulSoup(md(t), 'html.parser')
    clean_lab(s)
    return str(s)

EXRE = re.compile(r'^\*\*(\d+\.\d+|E\d+|\d+)\.\*\*')

def group_exercises(blks, prefix_fn):
    """blks: list of md blocks. returns html of exercise groups"""
    groups = []
    for b in blks:
        m = EXRE.match(b)
        if m:
            groups.append([m.group(1), b])
        elif groups:
            groups[-1][1] += '\n\n' + b
        else:
            groups.append([None, b])
    out = []
    for key, text in groups:
        h = render(text)
        out.append('<div class="ex">%s%s</div>' % (mk(prefix_fn(key)) if key else '', h))
    return '\n'.join(out)

def build(pages):
    P = lambda k: pages.get(k, 0)
    body = []
    toc = []   # (level, label, key)
    plan_pages = {}

    # ----- cover -----
    cover = f'''<section class="cover"><div class="cv-top">PROVA 835 · EXAME NACIONAL</div>
<h1>Matemática Aplicada às Ciências Sociais</h1>
<div class="cv-sub">Sebenta de preparação para o exame final</div>
<div class="cv-rule"></div>
<div class="cv-meta">10.º e 11.º anos · 20 sessões de 50 minutos<br>Resumos, exercícios resolvidos, exercícios propostos,<br>exercícios de tipo exame, 2 provas modelo e soluções</div>
<div class="cv-foot">Nome: ________________________________ &nbsp; Turma: ________</div></section>'''

    # parts are '## Parte ...' sections
    body = []
    toc = []
    for sec in secs:
        t = sec['title']
        if t.startswith('Apresentação'):
            key = 'A'
            toc.append((1, 'Apresentação e plano de estudo', key))
            out = ['<section class="pres"><h2 class="part">%s%s</h2>' % (mk('h:' + key), html.escape(t))]
            for b in blocks_of(sec['lines']):
                if b.startswith('**Convenção de páginas'):
                    b = ('**Convenção de páginas.** Esta sebenta está paginada: o número de cada página está no rodapé. '
                         'O plano acima indica as páginas de cada tema e, na secção de soluções, a página de cada exercício '
                         'só aparece quando muda. Os exercícios propostos seguem-se uns aos outros, por ordem, para aproveitares '
                         'todo o espaço da folha; escreve as tuas resoluções num caderno ou em folhas à parte.')
                if b.startswith('| Sessão |'):
                    rows = b.split('\n'); new = rows[:2]
                    for r in rows[2:]:
                        c = [x.strip() for x in r.strip().strip('|').split('|')]
                        lab = c[1]; mm = re.match(r'(T\d+)\.', lab)
                        if mm: k = mm.group(1)
                        elif lab.startswith('Exercícios de tipo'): k = 'E'
                        elif lab.startswith('Prova modelo 1'): k = 'P1'
                        elif lab.startswith('Prova modelo 2'): k = 'P2'
                        else: k = None
                        if k:
                            a, z = P('h:' + k), P('e:' + k)
                            c[2] = f'{a}' if a == z else f'{a} a {z}'
                        new.append('| ' + ' | '.join(c) + ' |')
                    b = '\n'.join(new)
                out.append(render(b))
            out.append('</section>')
            body.append('\n'.join(out))

        elif t.startswith('Parte'):
            pre, themes = theme_split(sec['lines'])
            pk = 'PI' if t.startswith('Parte I:') else 'PII'
            toc.append((1, t, 'h:' + pk))
            out = ['<section class="partsec"><h2 class="part%s">%s%s</h2>' % ('' if pk=='PI' else ' newpage', mk('h:' + pk), html.escape(t))]
            out.append(render('\n'.join(pre)))
            for th in themes:
                m = re.match(r'(T\d+)\. (.*?)(?: \((sessões? [\d e]+)\))?$', th['title'])
                key, name, ses = m.group(1), m.group(2), m.group(3)
                toc.append((2, f'{key}. {name}', 'h:' + key))
                out.append('%s<h3 class="theme"><span class="tk">%s</span><span class="tn">%s</span>%s</h3>' %
                           (mk('h:' + key), key, html.escape(name),
                            f'<span class="ts">{ses.capitalize()}</span>' if ses else ''))
                bl = blocks_of(th['lines'])
                idx = next(i for i, b in enumerate(bl) if EXRE.match(b))
                out.append('<div class="theory">%s</div>' % render('\n\n'.join(bl[:idx])))
                out.append('<div class="exhead">Exercícios propostos</div><div class="cols">')
                out.append(group_exercises(bl[idx:], lambda k: 'x:' + k))
                out.append('</div>' + mk('e:' + key))
            out.append('</section>')
            body.append('\n'.join(out))

        elif t.startswith('Capítulo'):
            toc.append((1, 'Exercícios de tipo exame', 'h:E'))
            bl = blocks_of(sec['lines'])
            idx = next(i for i, b in enumerate(bl) if EXRE.match(b))
            out = ['<section class="chap"><h2 class="part newpage">%sExercícios de tipo exame nacional <small>prova 835</small></h2>' % mk('h:E')]
            out.append(render('\n\n'.join(bl[:idx])))
            out.append('<div class="cols">' + group_exercises(bl[idx:], lambda k: 'x:' + k) + '</div>' + mk('e:E') + '</section>')
            body.append('\n'.join(out))

        elif t.startswith('Prova modelo'):
            n = t.split()[-1]
            toc.append((1, t, f'h:P{n}'))
            bl = blocks_of(sec['lines'])
            out = [f'<section class="prova"><h2 class="part newpage">{mk("h:P"+n)}{html.escape(t)}</h2>']
            idx = next(i for i, b in enumerate(bl) if EXRE.match(b))
            out.append(render('\n\n'.join(bl[:idx])))
            out.append('<div class="items">')
            out.append(group_exercises(bl[idx:], lambda k: f'p{n}:{k}'))
            out.append('</div>' + mk('e:P' + n) + '</section>')
            body.append('\n'.join(out))

        elif t.startswith('Soluções'):
            toc.append((1, 'Soluções dos exercícios propostos', 'h:S'))
            out = [f'<section class="sol"><h2 class="part newpage">{mk("h:S")}{html.escape(t)}</h2>']
            ctx = None
            cur_title = ''
            buf = []
            for l in sec['lines']:
                buf.append(l)
            # walk blocks
            for b in blocks_of(sec['lines']):
                if b.startswith('### '):
                    h = b[4:].strip()
                    ctx = 'p1' if h.endswith('1') and h.startswith('Prova') else 'p2' if h.startswith('Prova') else 'x'
                    out.append('<h3 class="solh">%s</h3>' % html.escape(h)); continue
                if b.startswith('| Pág.'):
                    rows = b.split('\n'); new = rows[:2]; last = None
                    for r in rows[2:]:
                        c = [x.strip() for x in r.strip().strip('|').split('|', 2)]
                        ex = c[1]
                        key = (ctx + ':' + re.match(r'\d+', ex).group(0)) if ctx in ('p1', 'p2') else 'x:' + ex
                        pg = P(key)
                        shown = str(pg) if pg != last else ''
                        last = pg
                        new.append(f'| {shown} | {ex} | {c[2]} |')
                    out.append(render('\n'.join(new)).replace('<table>', '<table class="st">'))
                    continue
                if b.startswith('**') and b.endswith('**'):
                    out.append('<h4 class="solt">%s</h4>' % html.escape(b.strip('*')) ); continue
                if b.startswith('Cada linha indica'):
                    b = ('Cada linha indica a página onde está o exercício, o seu número e a solução. '
                         'Quando vários exercícios estão na mesma página, a página só aparece na primeira linha do grupo '
                         'e fica em branco nas seguintes. Confere o resultado só depois de tentares resolver.')
                out.append(render(b))
            out.append('</section>')
            body.append('\n'.join(out))

    # ----- TOC -----
    tl = ['<section class="toc"><h2 class="part">Índice</h2><ul>']
    for lvl, label, key in toc:
        pg = P(key if ':' in key else 'h:' + key)
        tl.append(f'<li class="l{lvl}"><span class="tl">{html.escape(label)}</span><span class="dots"></span><span class="tp">{pg}</span></li>')
    tl.append('</ul></section>')
    CSS = open(D + 'print.css', encoding='utf-8').read()
    doc = f'<!doctype html><html lang="pt"><head><meta charset="utf-8"><title>{html.escape(TITLE)}</title><style>{CSS}</style></head><body>{cover}{"".join(tl)}{"".join(body)}</body></html>'
    return doc

def to_pdf(doc, out):
    from playwright.sync_api import sync_playwright
    open(D + 'out.html', 'w', encoding='utf-8').write(doc)
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        pg = br.new_page()
        pg.goto('file://' + D + 'out.html')
        pg.pdf(path=out, prefer_css_page_size=True, print_background=True)
        br.close()

def scan(pdf):
    txt = subprocess.run(['pdftotext', pdf, '-'], capture_output=True, text=True).stdout
    pages = {}
    for i, pg in enumerate(txt.split('\f')):
        for m in re.finditer(r'§([^§\s]+)§', pg):
            pages.setdefault(m.group(1), i + 1)
    return pages, txt.count('\f')

pages = {}
for it in range(5):
    doc = build(pages)
    to_pdf(doc, D + 'sebenta.pdf')
    new, n = scan(D + 'sebenta.pdf')
    print('iter', it, 'pages', n, 'markers', len(new))
    if new == pages: break
    pages = new
json.dump(pages, open(D + 'pages.json', 'w'), indent=0)
