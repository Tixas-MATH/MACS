# Sebenta de Preparação para o Exame Nacional de MACS (para alunos)

Nov 21, 2026 · @Patrícia

## Apresentação e plano de estudo em 20 sessões

Esta sebenta prepara-te para o exame nacional de Matemática Aplicada às Ciências Sociais (prova 835), com os temas do 10.º e do 11.º anos separados por ano, tema e subtema. Cada tema começa com um resumo, segue-se um exercício resolvido e depois tens 10 exercícios para resolver sozinho; no fim há exercícios de tipo exame, duas provas modelo e as soluções, com a página de cada exercício.

**A prova 835 em números**

| Aspeto | Descrição |
| --- | --- |
| Cotação total | 200 pontos |
| Itens obrigatórios | 10 itens, que contam sempre: 7 itens de 15 pontos e 3 de 19 pontos, num total de 162 pontos |
| Itens opcionais | 4 itens de 19 pontos, dos quais contam os 2 melhores: 38 pontos |
| Tipos de itens | Seleção (escolha múltipla) e construção (resposta aberta) |
| Material | Calculadora gráfica em modo exame, régua e compasso; a prova inclui formulário |
| Duração | 150 minutos mais 30 de tolerância (confirma na informação-prova do ano) |

A estrutura e as cotações acima vêm dos critérios de classificação de 2026 ([IAVE, prova 835](https://iave.pt/wp-content/uploads/2026/04/IR-TC-CC-EX-Macs835-2026.pdf)). Como a prova inclui formulário, confirma no formulário oficial quais das fórmulas dos resumos são fornecidas e aprende as restantes.

**Como estudar cada sessão (50 minutos)**

1. Relê o resumo do tema (10 min), com a calculadora ao lado.
2. Refaz o exercício resolvido sem olhar para a resolução (10 min).
3. Resolve os exercícios propostos da página indicada (25 min) e confere com as soluções no fim (5 min).

**Plano das 20 sessões**

| Sessão | Conteúdo | Páginas |
| --- | --- | --- |
| 1 a 2 | T1. Modelos matemáticos nas eleições | 1 a 3 |
| 3 a 4 | T2. Modelos matemáticos na partilha | 4 a 6 |
| 5 a 6 | T3. Estatística: dados univariados | 7 a 9 |
| 7 a 8 | T4. Estatística: dados bivariados | 10 a 12 |
| 9 | T5. Salários e impostos | 13 a 15 |
| 10 | T6. Poupança e crédito | 16 a 18 |
| 11 | T7. Modelos de grafos | 19 a 21 |
| 12 | T8. Modelos populacionais | 22 a 24 |
| 13 a 14 | T9. Probabilidades | 25 a 27 |
| 15 | T10. Modelo Normal | 28 a 30 |
| 16 | T11. Estatística inferencial | 31 a 33 |
| 17 | Exercícios de tipo exame | 34 a 36 |
| 18 | Prova modelo 1 (cronometrada) | 37 a 40 |
| 19 | Prova modelo 2 (cronometrada) | 41 a 44 |
| 20 | Correção das provas e revisão dos erros | todas |

**Convenção de páginas.** Esta sebenta é um documento contínuo e por isso marca as páginas com o símbolo ▸ (por exemplo, **▸ Pág. 7**). Cada tema ocupa três páginas: a primeira tem o resumo e o exercício resolvido; a segunda tem os exercícios propostos 1 a 5 e a terceira os exercícios 6 a 10. Na secção de soluções, a página só aparece quando muda.

**Pensamento computacional.** O programa do 10.º ano inclui pequenos programas em Python (maioria absoluta, distribuição de mandatos, medidas estatísticas, salário líquido, capitalização). Alguns temas têm um exercício assinalado com *(Python)*: serve para compreender o algoritmo e não é pedido no exame com esse formato, mas treina a tradução do problema em passos.

**Fontes.** Programa: Aprendizagens Essenciais de MACS, [10.º ano](https://www.dge.mec.pt/sites/default/files/Curriculo/Aprendizagens_Essenciais/macs_10_-_vf.pdf) e [11.º ano](https://www.dge.mec.pt/sites/default/files/Curriculo/Aprendizagens_Essenciais/11_macs.pdf) (DGE); estrutura da prova: [IAVE](https://iave.pt/wp-content/uploads/2026/04/IR-TC-CC-EX-Macs835-2026.pdf). Os exercícios foram escritos de raiz, a partir dos temas e métodos dos materiais de apoio fornecidos (fichas, testes, planos de aula e livro de pensamento computacional), com dados inventados.

## Parte I: 10.º ano

O 10.º ano de MACS tem três blocos: métodos de apoio à decisão (eleições e partilha), estatística e modelos matemáticos em finanças. Cada tema abaixo corresponde a um subtema do programa.

### T1. Modelos matemáticos nas eleições (sessões 1 e 2)

**▸ Pág. 1**

**Resumo**

- **Percentagens e proporções:** parte = taxa × total; a taxa de uma parte é parte ÷ total × 100 %; a variação percentual é (valor final − valor inicial) ÷ valor inicial × 100 %. Duas razões iguais formam uma proporção (a ÷ b = c ÷ d dá a × d = b × c).
- **Contagem de votos:** abstensão = inscritos − votantes. Os votos brancos e nulos não contam como votos validamente expressos; estes são os votos nos candidatos.
- **Sistema maioritário:** vence quem tem mais votos (**maioria simples**). Tem **maioria absoluta** quem obtém mais de metade dos votos validamente expressos, isto é, pelo menos (n ÷ 2) arredondado para cima quando n é ímpar, ou n ÷ 2 + 1 quando n é par. Se ninguém a obtém, pode haver **segunda volta** entre os dois mais votados.
- **Sistema preferencial** (cada eleitor ordena os candidatos): no **método de Borda**, com n candidatos, o 1.º lugar vale n pontos, o 2.º vale n − 1, e assim por diante até 1 ponto; vence quem somar mais pontos. Na **eliminação sucessiva**, elimina-se o menos votado em 1.º lugar e repete-se a contagem. No método de **Condorcet**, compara-se cada par de candidatos e vence quem ganha todos os confrontos diretos.
- **Sistema de aprovação:** cada eleitor aprova quantos candidatos quiser; vence o mais aprovado.
- **Limitações:** métodos diferentes podem dar vencedores diferentes com os mesmos boletins. O **paradoxo de Condorcet** ocorre quando as preferências coletivas formam um ciclo (A vence B, B vence C e C vence A). O **teorema de Arrow** diz que nenhum método preferencial cumpre simultaneamente todas as propriedades desejáveis.
- **Pensamento computacional:** para saber se alguém tem maioria absoluta, calcula-se o total de votos, o mínimo necessário (total // 2 + 1) e compara-se cada candidato com esse mínimo.

**Exercício resolvido**

Quarenta eleitores ordenaram três candidatos: 14 ordenaram A > B > C, 10 ordenaram B > C > A, 9 ordenaram C > B > A e 7 ordenaram B > A > C. (a) Determine o vencedor por maioria simples e diga se tem maioria absoluta. (b) Aplique o método de Borda. (c) Aplique a eliminação sucessiva do menos votado. (d) Existe vencedor de Condorcet? (e) Noutra eleição havia 1200 eleitores inscritos, votaram 840 e 24 votos foram brancos ou nulos. Calcule a taxa de abstensão, os votos validamente expressos e o n.º mínimo de votos para a maioria absoluta.

*Resolução.*

- (a) Primeiros lugares: A tem 14, B tem 10 + 7 = 17 e C tem 9. Vence B com 17 votos; a maioria absoluta exige 21 votos, logo B não a tem.
- (b) Com 3, 2 e 1 pontos: A = 14×3 + 10×1 + 9×1 + 7×2 = 75; B = 14×2 + 10×3 + 9×2 + 7×3 = 97; C = 14×1 + 10×2 + 9×3 + 7×1 = 68. Total 240 = 40 × 6, como esperado. Vence B.
- (c) Elimina-se C (9 votos). Os 9 eleitores de C passam para B, que fica com 26, contra 14 de A. Vence B.
- (d) B > A por 26 contra 14; B > C por 31 contra 9. B vence os dois confrontos, logo é o vencedor de Condorcet.
- (e) Abstensão: 1200 − 840 = 360, ou seja 360 ÷ 1200 = 30 %. Votos validamente expressos: 840 − 24 = 816. Maioria absoluta: 816 ÷ 2 + 1 = 409 votos.

**▸ Pág. 2** (exercícios propostos 1 a 5)

**1.1.** Numa eleição havia 2500 eleitores inscritos e votaram 1750. Os votos distribuíram-se assim: A 720, B 640, C 340, brancos 35 e nulos 15. (a) Calcule o n.º de abstenções e a taxa de abstensão. (b) Quantos votos foram validamente expressos e quantos são precisos para a maioria absoluta? (c) Quem vence por maioria simples? Tem maioria absoluta? (d) Que percentagem dos inscritos votou em A (às décimas)?

**1.2.** Numa votação há 61 votos validamente expressos. O n.º mínimo de votos para obter maioria absoluta é: (A) 30 (B) 31 (C) 32 (D) 61

**1.3.** Trinta eleitores ordenaram três candidatos: 12 ordenaram A > B > C, 10 ordenaram B > C > A e 8 ordenaram C > A > B. Determine o vencedor por maioria simples e pelo método de Borda, compare os candidatos dois a dois e mostre que não existe vencedor de Condorcet.

**1.4.** Trinta e três eleitores ordenaram quatro candidatos: 10 ordenaram A > B > C > D, 8 ordenaram B > C > D > A, 7 ordenaram C > D > B > A e 8 ordenaram D > C > B > A. Determine o vencedor por: (a) maioria simples; (b) Borda (4, 3, 2 e 1 pontos); (c) eliminação sucessiva do menos votado; (d) Condorcet.

**1.5.** Doze eleitores aprovaram candidatos: A recebeu 7 aprovações, B 9, C 5 e D 6. Pelo sistema de aprovação, vence: (A) A (B) B (C) C (D) D

**▸ Pág. 3** (exercícios propostos 6 a 10)

**1.6.** *(Python)* Considere o programa:

```python
votos = {"A": 340, "B": 275, "C": 185}
total = sum(votos.values())
minimo = total // 2 + 1
for c in votos:
    if votos[c] >= minimo:
        print(c, "tem maioria absoluta")
print(total, minimo)
```

(a) Indique o que é escrito. (b) E se A tiver 500 votos? (c) Explique porque se usa total // 2 + 1.

**1.7.** Numa eleição presidencial, a 1.ª volta deu A 3200, B 2900, C 1900 e D 1000 votos. (a) Alguém tem maioria absoluta? (b) Na 2.ª volta, entre A e B, dos eleitores de C 60 % votam B, 25 % votam A e 15 % abstêm-se; dos de D, 50 % votam A, 30 % votam B e 20 % abstêm-se. Quem vence e com que percentagem dos votos validamente expressos (às centésimas)?

**1.8.** Numa eleição com 5 candidatos e 120 boletins preferenciais, aplica-se o método de Borda (5, 4, 3, 2 e 1 pontos). (a) Quantos pontos distribui cada boletim? (b) Quantos pontos são distribuídos no total e qual é a média por candidato? (c) O candidato X ficou em 1.º lugar em 30 boletins, em 2.º em 40, em 3.º em 20, em 4.º em 20 e em 5.º em 10. Quantos pontos tem?

**1.9.** Uma sondagem a 1200 inquiridos deu 38 % a A, 31 % a B e 22 % a C. (a) Quantas pessoas escolheram cada candidato? (b) Que percentagem não escolheu nenhum? (c) Numa sondagem seguinte, A passou a 41 %. Calcule a variação em pontos percentuais e a variação percentual (às centésimas).

**1.10.** Indique se cada afirmação é verdadeira ou falsa: (a) Pode haver vencedor por maioria simples sem maioria absoluta. (b) No método de Borda, o vencedor é sempre o candidato com mais votos em 1.º lugar. (c) Se existe vencedor de Condorcet, ele é único. (d) O teorema de Arrow garante a existência de um sistema eleitoral perfeito.

### T2. Modelos matemáticos na partilha (sessões 3 e 4)

**▸ Pág. 4**

**Resumo**

- **Distribuição de mandatos pelos métodos de divisor:** dividem-se os votos de cada lista por uma sequência de divisores e atribuem-se os mandatos aos maiores quocientes. **Hondt (Jefferson):** divisores 1, 2, 3, 4, … e favorece as listas maiores. **Sainte-Laguë (Webster):** divisores 1, 3, 5, 7, … e é mais favorável às listas pequenas. Existem outros métodos de divisor (Adams, Huntington-Hill, Dean) que mudam apenas a sequência de divisores.
- **Método de Hamilton (quota):** divisor padrão D = total de votos ÷ n.º de lugares; quota padrão de cada lista = votos ÷ D. Cada lista recebe a parte inteira da quota; os lugares que sobram vão para as listas com maior parte decimal.
- **Paradoxos:** com o método de Hamilton, aumentar o n.º total de lugares pode fazer um estado perder um lugar (paradoxo do Alabama). Os métodos de divisor não têm este paradoxo.
- **Partilha de bens (caso discreto), licitações secretas:** cada participante faz uma licitação por cada objeto; a sua parte justa é a soma das suas licitações ÷ n.º de participantes. Cada objeto vai para quem mais licitou; cada um recebe ou paga a diferença entre o valor dos objetos que obteve e a sua parte justa; o excedente que fica no “fundo” é dividido em partes iguais.
- **Partilha de um bem contínuo (bolo, terreno):** no **divisor-selecionador** (2 pessoas), um divide em duas partes e o outro escolhe. No **selecionador único** (3 pessoas, A, B e C), A e B dividem o bem em duas partes pelo método anterior; depois cada um divide a sua parte em três pedaços e C escolhe um pedaço de cada parte. Os métodos livres de inveja garantem que ninguém prefere a parte de outro.
- **Pensamento computacional:** o algoritmo de Hondt repete “atribuir o mandato à lista com maior votos ÷ (mandatos + 1)” até esgotar os lugares; para Sainte-Laguë troca-se (mandatos + 1) por (2 × mandatos + 1).

**Exercício resolvido**

Numa eleição para 8 lugares, as listas A, B, C e D obtiveram 38 400, 27 900, 15 600 e 7 100 votos. (a) Distribua os lugares pelo método de Hondt. (b) Distribua-os pelo método de Sainte-Laguë. (c) Distribua-os pelo método de Hamilton. (d) Três herdeiros (A, B e C) dividem um carro, uma mota e um terreno por licitações secretas. A licitou 9000, 3000 e 12 000 €; B licitou 8000, 4000 e 9000 €; C licitou 7500, 3500 e 10 500 €. Indique quem fica com cada bem e quanto cada um paga ou recebe (às centésimas). (e) No selecionador único com três pessoas, quantos pedaços recebe o selecionador?

*Resolução.*

- (a) Os 8 maiores quocientes (votos ÷ 1, 2, 3, …) são 38 400, 27 900, 19 200, 15 600, 13 950, 12 800, 9600 e 9300. A recebe 4 (38 400; 19 200; 12 800; 9600), B recebe 3 (27 900; 13 950; 9300) e C recebe 1. D não recebe. Resultado: 4, 3, 1, 0.
- (b) Com divisores 1, 3, 5, …, os 8 maiores quocientes são 38 400, 27 900, 15 600, 12 800, 9300, 7680, 7100 e 5580. Resultado: A 3, B 3, C 1, D 1.
- (c) D = 89 000 ÷ 8 = 11 125. Quotas: 3,452; 2,508; 1,402; 0,638. Partes inteiras: 3, 2, 1, 0 (soma 6). Faltam 2 lugares, para as maiores partes decimais: D (0,638) e B (0,508). Resultado: A 3, B 3, C 1, D 1.
- (d) Partes justas: A 24 000 ÷ 3 = 8000; B 21 000 ÷ 3 = 7000; C 21 500 ÷ 3 = 7166,67. O carro (A: 9000) e o terreno (A: 12 000) vão para A, a mota (B: 4000) para B. A obtém 21 000, mais 13 000 do que a sua parte; B obtém 4000, menos 3000; C não obtém nada, menos 7166,67. Excedente: 13 000 − 3000 − 7166,67 = 2833,33, e cada um fica com mais 2833,33 ÷ 3 = 944,44. Assim A paga 13 000 − 944,44 = 12 055,56 €, B recebe 3944,44 € e C recebe 8111,11 €.
- (e) Dois pedaços, um de cada parte.

**▸ Pág. 5** (exercícios propostos 1 a 5)

**2.1.** Para 7 lugares, as listas A, B, C, D e E obtiveram 52 000, 36 500, 24 800, 12 400 e 8300 votos. Distribua os lugares pelo método de Hondt.

**2.2.** Com os dados de 2.1, aplique o método de Sainte-Laguë e indique que listas ganham ou perdem lugares em relação a Hondt.

**2.3.** Uma assembleia tem 14 lugares para quatro regiões, com 4120, 2780, 1830 e 1270 habitantes (em milhares). Aplique o método de Hamilton, indicando o divisor padrão e as quotas.

**2.4.** No método de Hondt, os divisores utilizados são: (A) 1, 2, 3, 4, … (B) 1, 3, 5, 7, … (C) 0, 1, 2, 3, … (D) 1, 4, 9, 16, …

**2.5.** Três ilhas, A, B e C, têm 1000, 1700 e 1700 habitantes (em centenas). Com o método de Hamilton, distribua 6 lugares e depois 7 lugares. O que acontece à ilha A? Como se chama este fenómeno?

**▸ Pág. 6** (exercícios propostos 6 a 10)

**2.6.** A Paula e o Rui dividem um barco, um piano e um quadro por licitações secretas. A Paula licitou 6000, 3000 e 2000 € e o Rui licitou 4000, 4500 e 1500 € (pela mesma ordem). Indique quem fica com cada bem e quanto cada um paga ou recebe.

**2.7.** No método do selecionador único com três pessoas (C é o selecionador), qual afirmação é verdadeira? (A) A e B dividem o bem em duas partes; depois cada um divide a sua parte em três pedaços e C escolhe um pedaço de cada parte. (B) C divide o bem em três partes e A e B escolhem. (C) As três pessoas dividem o bem em três partes por sorteio. (D) C escolhe duas partes do bem inteiro.

**2.8.** Em 9 lugares, as listas A, B, C e D obtiveram 6400, 4100, 2300 e 900 votos. Aplique o método de Hondt e indique o último quociente que deu mandato e o primeiro que não deu.

**2.9.** *(Python)* O programa seguinte aplica o método de Hondt:

```python
votos = [5200, 3100, 1500, 700]
lugares = 8
mandatos = [0] * len(votos)
for _ in range(lugares):
    quocientes = [votos[i] / (mandatos[i] + 1) for i in range(len(votos))]
    mandatos[quocientes.index(max(quocientes))] += 1
print(mandatos)
```

(a) Indique o resultado. (b) Que alteração dá o método de Sainte-Laguë e qual o novo resultado?

**2.10.** Indique se cada afirmação é verdadeira ou falsa: (a) O método de Hondt favorece as listas mais votadas. (b) O método de Hamilton nunca sofre o paradoxo do Alabama. (c) No método de Sainte-Laguë os divisores são 1, 3, 5, 7, … (d) A soma dos mandatos distribuídos é sempre igual ao n.º de lugares.

### T3. Estatística: dados univariados (sessões 5 e 6)

**▸ Pág. 7**

**Resumo**

- **Problema estatístico:** a variabilidade é o centro da estatística. Identificam-se a **população**, a **amostra** e a **variável**. Um **recenseamento** observa toda a população; uma **sondagem** observa uma amostra. Uma amostra é **enviesada** se for recolhida por conveniência ou por resposta voluntária; a aleatoriedade (amostra aleatória simples ou estratificada) protege contra o enviesamento.
- **Tipos de variáveis:** qualitativas (nominais ou ordinais) e quantitativas (discretas, quando se contam, ou contínuas, quando se medem).
- **Organização:** tabela de frequências absolutas (f), relativas (fr = f ÷ n) e acumuladas; gráficos de barras, caule-e-folhas, diagramas de extremos-e-quartis e histogramas com classes de igual amplitude.
- **Localização:** média x̅ = Σ(x) ÷ n (em tabelas, Σ(f × x) ÷ n; em classes, usa-se o ponto médio); **mediana** (valor central dos dados ordenados); **moda** (valor mais frequente); quartis Q1, Q2 = mediana e Q3.
- **Dispersão:** amplitude = máximo − mínimo; amplitude interquartil AIQ = Q3 − Q1; **desvio-padrão amostral** s = √(Σ(x − x̅)² ÷ (n − 1)) (na calculadora, o sₓ ou Sₓ), sendo a variância s².
- **Valores atípicos (outliers):** valores abaixo de Q1 − 1,5 × AIQ ou acima de Q3 + 1,5 × AIQ. A média e o desvio-padrão são sensíveis a eles; a mediana e a AIQ não.
- **Transformações:** somar a a todos os dados soma a à média e mantém s; multiplicar por k multiplica a média por k e s por |k|.
- **Pensamento computacional:** em Python, o módulo statistics dá mean, median e stdev (desvio-padrão amostral).

**Exercício resolvido**

(a) Para estudar o sono dos 1200 alunos de uma escola, perguntou-se a 60 alunos que estavam à porta da biblioteca quantas horas dormem. Identifique população, amostra e variável e comente a amostra. (b) O n.º de livros lidos num trimestre por 20 alunos foi: 0 (3 alunos), 1 (5), 2 (6), 3 (4), 4 (2). Calcule as frequências relativas, a média, a mediana e a moda. (c) Os tempos diários de estudo, em minutos, de 12 alunos foram 25, 30, 30, 35, 40, 40, 40, 45, 50, 55, 60, 120. Calcule Q1, Q3, AIQ, identifique valores atípicos e calcule a média e s com e sem o valor atípico. (d) Uma amostra tem média 18 e desvio-padrão 3. Que valores terão se cada dado for multiplicado por 2 e depois aumentado de 5? (e) Numa tabela com classes, \[0, 20\[ tem 4, \[20, 40\[ tem 9, \[40, 60\[ tem 12 e \[60, 80\[ tem 5 observações. Calcule a média aproximada e indique a classe modal e a classe mediana.

*Resolução.*

- (a) População: os 1200 alunos; amostra: os 60 alunos; variável: horas de sono (quantitativa contínua). A amostra é enviesada (de conveniência): os alunos na biblioteca podem dormir menos ou mais do que os restantes.
- (b) Frequências relativas: 15 %, 25 %, 30 %, 20 %, 10 %. Média = (0×3 + 1×5 + 2×6 + 3×4 + 4×2) ÷ 20 = 37 ÷ 20 = 1,85. Mediana = 2 (a 10.ª e a 11.ª observações são 2). Moda = 2.
- (c) Q1 = 32,5; Q2 = 40; Q3 = 52,5; AIQ = 20. Limites: 32,5 − 30 = 2,5 e 52,5 + 30 = 82,5, logo 120 é atípico. Com 120: x̅ = 47,5 e s ≈ 25,09. Sem 120: x̅ ≈ 40,91 e s ≈ 10,91.
- (d) Multiplicar por 2 dá média 36 e s = 6; somar 5 dá média 41 e mantém s = 6.
- (e) Pontos médios 10, 30, 50 e 70: x̅ ≈ (10×4 + 30×9 + 50×12 + 70×5) ÷ 30 = 1260 ÷ 30 = 42. Classe modal \[40, 60\[. Para n = 30 a mediana está entre a 15.ª e a 16.ª observações, na classe \[40, 60\[ (frequências acumuladas 4, 13, 25, 30).

**▸ Pág. 8** (exercícios propostos 1 a 5)

**3.1.** Classifique cada variável como quantitativa discreta, quantitativa contínua, qualitativa nominal ou qualitativa ordinal: (a) n.º de irmãos; (b) tempo de viagem casa-escola, em minutos; (c) clube desportivo preferido; (d) satisfação (nada, pouco, muito); (e) peso, em kg.

**3.2.** Para estudar os hábitos de leitura dos 900 alunos de uma escola, perguntou-se aos 40 alunos que estavam na biblioteca. Identifique população, amostra e variável, diga se a amostra é enviesada e proponha um método melhor.

**3.3.** O n.º de idas ao cinema, num mês, de 24 jovens foi: 0 (3 jovens), 1 (7), 2 (8), 3 (4), 4 (2). Construa a tabela de frequências (absolutas, relativas e acumuladas) e calcule a média (às centésimas), a mediana e a moda. Que percentagem foi ao cinema pelo menos 3 vezes?

**3.4.** A média e a mediana dos dados 3, 5, 5, 7, 10 são, respetivamente: (A) 6 e 5 (B) 5 e 6 (C) 6 e 7 (D) 5 e 5

**3.5.** Considere os dados 12, 15, 15, 16, 18, 18, 19, 20, 21, 22, 24, 45. Determine Q1, a mediana, Q3 e AIQ; identifique valores atípicos; calcule média e desvio-padrão (às centésimas) com e sem o valor atípico.

**▸ Pág. 9** (exercícios propostos 6 a 10)

**3.6.** As alturas (em cm) de 50 pessoas estão agrupadas: \[150, 160\[ tem 6, \[160, 170\[ tem 14, \[170, 180\[ tem 20, \[180, 190\[ tem 8 e \[190, 200\[ tem 2. Calcule a média aproximada e indique a classe modal e a classe mediana.

**3.7.** Uma amostra tem média 18 e desvio-padrão 3. Indique a média e o desvio-padrão após: (a) somar 3 a todos os valores; (b) multiplicar todos os valores por 4; (c) multiplicar por 2 e subtrair 1.

**3.8.** *(Python)* Considere:

```python
import statistics as st
notas = [12, 15, 9, 18, 14, 11, 16, 14]
print(sum(notas) / len(notas))
print(st.median(notas))
print(round(st.stdev(notas), 2))
```

Indique o que é escrito e diga o que cada linha calcula.

**3.9.** Um diagrama de extremos-e-quartis tem mínimo 10, Q1 = 14, mediana 17, Q3 = 20 e máximo 28. Determine a amplitude e a AIQ, a percentagem de dados superiores ou iguais a 14, a percentagem entre 14 e 20, e indique se há valores atípicos.

**3.10.** As turmas A e B têm ambas média 13,2 valores, com desvios-padrão 1,1 e 3,4, respetivamente. Qual é mais homogénea? Justifique.

### T4. Estatística: dados bivariádos (sessões 7 e 8)

**▸ Pág. 10**

**Resumo**

- **Diagrama de dispersão:** representa pares (x, y). Indica a forma, a direção (positiva se y cresce com x, negativa se decresce) e a força da associação.
- **Coeficiente de correlação linear r**, com −1 ≤ r ≤ 1: r > 0 associação positiva; r < 0 negativa; |r| próximo de 1 associação linear forte; |r| próximo de 0 associação linear fraca; |r| = 1 associação linear perfeita.
- **Reta de regressão (mínimos quadrados):** ŷ = ax + b, com x a variável independente (explicativa) e y a dependente (resposta). O declive a indica a variação média de y por cada unidade de x; a ordenada na origem b é o valor previsto para x = 0. Calcula-se com a calculadora (a, b e r).
- **Previsões:** dentro do intervalo dos dados (interpolação) são mais fiáveis; fora (extrapolação) podem ser absurdas. O **resíduo** é y observado − y previsto.
- **Cuidados:** correlação não implica causalidade (há variáveis perturbadoras); um valor atípico pode alterar muito a reta e r; os conjuntos de Anscombe têm estatísticas iguais com gráficos muito diferentes, por isso visualiza-se sempre o diagrama.
- **Gráfico de linhas:** diagrama de dispersão com pontos unidos, usado para a evolução de uma variável no tempo.

**Exercício resolvido**

A tabela mostra as horas de estudo semanais (x) e a nota (y, em valores): (2, 8), (4, 10), (5, 11), (6, 12), (8, 14), (9, 15), (10, 15), (12, 18). (a) Descreva a associação e calcule r. (b) Determine a reta de regressão (declive e ordenada na origem às centésimas). (c) Interprete o declive. (d) Preveja a nota para 7 horas e para 20 horas e comente. (e) Calcule o resíduo para x = 6.

*Resolução.*

- (a) Associação linear positiva e forte: r ≈ 0,995.
- (b) ŷ = 0,96x + 6,14 (a ≈ 0,9615 e b ≈ 6,1442).
- (c) Por cada hora de estudo semanal a mais, a nota aumenta, em média, cerca de 0,96 valores.
- (d) Para x = 7: ŷ ≈ 12,88 (interpolação, fiável). Para x = 20: ŷ ≈ 25,38 (extrapolação), valor impossível numa escala até 20, o que mostra que o modelo não se aplica fora dos dados.
- (e) Para x = 6: ŷ ≈ 11,91 e resíduo = 12 − 11,91 ≈ 0,09.

**▸ Pág. 11** (exercícios propostos 1 a 5)

**4.1.** Classifique a associação linear (direção e força) para r = 0,97, r = −0,92, r = 0,05 e r = 1.

**4.2.** Dados (1, 9), (2, 7), (3, 6), (4, 4), (5, 3) e (6, 1), determine r e a reta de regressão (às milésimas).

**4.3.** Com a reta de 4.2, preveja y para x = 3,5 e para x = 10, comente a fiabilidade e calcule o resíduo em x = 4.

**4.4.** Se r = −0,95, então a associação linear é: (A) negativa e forte (B) positiva e forte (C) negativa e fraca (D) positiva e fraca

**4.5.** Considere os pontos (1, 3), (2, 5), (3, 6), (4, 8), (5, 9), (6, 11), (7, 12) e (8, 30). Determine a reta de regressão e r com e sem o último ponto (às centésimas) e comente.

**▸ Pág. 12** (exercícios propostos 6 a 10)

**4.6.** Observou-se uma correlação positiva forte entre as vendas de gelados e o n.º de afogamentos numa região. Podemos concluir que os gelados causam afogamentos? Explique.

**4.7.** A população (em milhares) de uma cidade foi 5200, 5350, 5300, 5480, 5610 e 5740 de 2018 a 2023. Represente num gráfico de linhas (descreva), calcule a variação média anual e a variação percentual total (às centésimas).

**4.8.** Os pares (10, 34), (12, 38), (15, 45), (18, 52), (20, 55), (25, 66) relacionam a temperatura x (°C) com o n.º y de bebidas vendidas. Determine r e a reta de regressão (às centésimas), interprete o declive e preveja y para x = 22.

**4.9.** *(Python)* Considere:

```python
import statistics as st
x = [1, 2, 3, 4, 5, 6]
y = [9, 7, 6, 4, 3, 1]
r = st.correlation(x, y)
a, b = st.linear_regression(x, y)
print(round(r, 3), round(a, 3), round(b, 3))
```

Indique o que é escrito e interprete.

**4.10.** Indique se cada afirmação é verdadeira ou falsa: (a) O coeficiente de correlação está sempre entre −1 e 1. (b) Uma correlação forte prova uma relação causa-efeito. (c) As extrapolações são tão fiáveis como as interpolações. (d) Um valor atípico pode alterar muito o valor de r.

### T5. Modelos financeiros: salários e impostos (sessão 9)

**▸ Pág. 13**

**Resumo**

- **Salário bruto e líquido:** salário líquido = bruto − contribuição para a Segurança Social − retenção de IRS. A contribuição do trabalhador é 11 % do bruto; a retenção na fonte aplica uma taxa (indicada no enunciado) ao bruto. A retenção é provisória e acerta-se na declaração anual.
- **Valor por hora:** (salário mensal × 12) ÷ (52 × horas semanais). Um salário anual com subsídios corresponde, em geral, a 14 meses.
- **IRS anual:** aplica-se ao rendimento coletável uma tabela progressiva: imposto = taxa do escalão × rendimento coletável − parcela a abater. A **taxa média** é imposto ÷ rendimento coletável. Em declaração conjunta divide-se o rendimento por 2, calcula-se o imposto e multiplica-se por 2.
- **IVA:** preço com IVA = preço sem IVA × (1 + taxa), com taxas de 6 %, 13 % e 23 % (no continente). Para voltar ao preço sem IVA, divide-se por (1 + taxa).
- **IMI:** imposto = valor patrimonial tributável × taxa do município.
- **Tabela usada nesta sebenta** (valores didáticos, no exame a tabela vem no enunciado):

| Escalão | Rendimento coletável (€) | Taxa | Parcela a abater (€) |
| --- | --- | --- | --- |
| 1 | até 8000 | 13 % | 0 |
| 2 | de 8000 a 12 000 | 17 % | 320 |
| 3 | de 12 000 a 18 000 | 22 % | 920 |
| 4 | de 18 000 a 25 000 | 26 % | 1640 |
| 5 | de 25 000 a 40 000 | 33 % | 3390 |
| 6 | mais de 40 000 | 41 % | 6590 |

- **Pensamento computacional:** o salário líquido calcula-se em Python com o bruto, as taxas e uma subtração.

**Exercício resolvido**

A Marta tem salário bruto mensal de 1450 €, com desconto de 11 % para a Segurança Social e retenção de IRS de 14 %. (a) Calcule o salário líquido mensal. (b) Calcule o valor por hora, com 40 horas semanais. (c) Num ano, o rendimento coletável é 17 000 €. Calcule o IRS e a taxa média. (d) Uma peça custa 85 € sem IVA e a taxa é 23 %; outra custa 61,50 € com 23 % de IVA. Calcule o preço da primeira com IVA e o da segunda sem IVA. (e) Um imóvel tem valor patrimonial de 135 000 € e a taxa de IMI é 0,3 %. Calcule o IMI.

*Resolução.*

- (a) SS: 0,11 × 1450 = 159,50 €. IRS: 0,14 × 1450 = 203 €. Líquido: 1450 − 159,50 − 203 = 1087,50 €.
- (b) 1450 × 12 ÷ (52 × 40) ≈ 8,37 € por hora.
- (c) 17 000 está no 3.º escalão: IRS = 0,22 × 17 000 − 920 = 2820 €. Taxa média = 2820 ÷ 17 000 ≈ 16,59 %.
- (d) 85 × 1,23 = 104,55 €. 61,50 ÷ 1,23 = 50 €.
- (e) 135 000 × 0,003 = 405 €.

**▸ Pág. 14** (exercícios propostos 1 a 5)

**5.1.** Um salário bruto de 1800 € tem desconto de 11 % para a Segurança Social e retenção de IRS de 17 %. Calcule os descontos e o salário líquido.

**5.2.** Com descontos totais de 11 % (SS) e 15 % (IRS), um trabalhador recebe 1230 € líquidos. Determine o salário bruto (às centésimas).

**5.3.** Um salário mensal de 1250 € corresponde a 35 horas semanais. Calcule o valor por hora (às centésimas).

**5.4.** Com a tabela da página 13, calcule o IRS e a taxa média (às centésimas) para um rendimento coletável de 9500 €.

**5.5.** Com a tabela da página 13, o IRS de um rendimento coletável de 26 000 € é: (A) 5190 € (B) 8580 € (C) 4860 € (D) 6760 €

**▸ Pág. 15** (exercícios propostos 6 a 10)

**5.6.** Uma pessoa pagou 3500 € de IRS e o rendimento coletável está no 4.º escalão. Determine o rendimento coletável (às centésimas), confirme que pertence a esse escalão e calcule a taxa média.

**5.7.** Um casal tem rendimentos coletáveis de 9000 € (Ana) e 31 000 € (Rui). Calcule o IRS total com duas declarações separadas e com declaração conjunta (rendimento total dividido por 2, imposto multiplicado por 2). Qual é mais vantajosa e em quanto?

**5.8.** Uma compra de 300 € sem IVA tem 40 % do valor sujeito à taxa de 6 % e 60 % sujeito à de 23 %. Calcule o IVA de cada parte, o IVA total e o valor a pagar.

**5.9.** Uma casa tem valor patrimonial tributável de 172 500 € e a taxa de IMI do município é 0,35 %. Calcule o IMI anual.

**5.10.** *(Python)* Considere:

```python
bruto = 1450
ss = 0.11 * bruto
irs = 0.16 * bruto
liquido = bruto - ss - irs
print(round(liquido, 2))
```

(a) Indique o que é escrito. (b) Que alteração dá o salário líquido anual com 14 meses?

### T6. Modelos financeiros: poupança e crédito (sessão 10)

**▸ Pág. 16**

**Resumo**

- **Juro simples:** J = C × i × t e capital final Cᶠ = C × (1 + i × t), com C o capital inicial, i a taxa por período e t o n.º de períodos. O juro é sempre calculado sobre o capital inicial.
- **Juro composto:** Cᶠ = C × (1 + i)ᵗ; os juros são somados ao capital em cada período e rendem também juros. Com **capitalização** m vezes por ano e taxa anual nominal i: Cᶠ = C × (1 + i ÷ m)ᵐˣᵗ.
- **Capital inicial e tempo:** C = Cᶠ ÷ (1 + i)ᵗ. Para o tempo mínimo, resolve-se (1 + i)ᵗ ≥ Cᶠ ÷ C graficamente (cruzando y = C × (1 + i)ˣ com y = Cᶠ) e arredonda-se por excesso. A taxa para atingir um objetivo obtém-se de (1 + i)ᵗ = Cᶠ ÷ C.
- **Comparar propostas:** comparam-se capitais finais para o mesmo prazo ou taxas efetivas anuais, (1 + i ÷ m)ᵐ − 1.
- **Retenção na fonte:** sobre os juros de depósitos incide uma retenção (28 %), pelo que os juros líquidos são 72 % dos juros brutos.
- **Inflação e câmbio:** com inflação anual p, um preço P passa a P × (1 + p)ᵗ ao fim de t anos. Numa compra em moeda estrangeira, converte-se pelo câmbio e somam-se as comissões (fixas e percentuais).
- **Pensamento computacional:** a capitalização escreve-se em Python como capital \* (1 + taxa / m) \*\* (m \* anos).

**Exercício resolvido**

(a) Calcule o juro e o capital final de 3000 € a juro simples, com taxa anual de 2,5 %, durante 4 anos. (b) Calcule o capital final a juro composto com capitalização anual. (c) Quanto rendem 5000 € a 2,4 % anual nominal, durante 5 anos, com capitalização trimestral? (d) Quanto se deve depositar hoje, a 3 % anual composto, para ter 8000 € daqui a 6 anos? (e) Ao fim de quantos anos, no mínimo, um capital duplica a 4 % anual composto?

*Resolução.*

- (a) J = 3000 × 0,025 × 4 = 300 €; capital final 3300 €.
- (b) 3000 × 1,025⁴ ≈ 3311,44 €.
- (c) 5000 × (1 + 0,024 ÷ 4)²⁰ = 5000 × 1,006²⁰ ≈ 5635,46 €.
- (d) C = 8000 ÷ 1,03⁶ ≈ 6699,87 €.
- (e) 1,04ᵗ ≥ 2 dá t ≥ 17,67; são precisos 18 anos.

**▸ Pág. 17** (exercícios propostos 1 a 5)

**6.1.** Calcule o juro e o capital final de 2000 € a juro simples, à taxa anual de 3 %, durante 5 anos.

**6.2.** Calcule o capital final dos mesmos 2000 € a juro composto anual, à mesma taxa e prazo.

**6.3.** Aplicou-se 1000 € e ao fim de 10 anos o capital duplicou. Qual foi a taxa anual, se o regime for simples? E se for composto (às centésimas da percentagem)?

**6.4.** Depositando 6000 € a 2 % anual composto durante 3 anos, o capital final é: (A) 6360,00 € (B) 6367,25 € (C) 6120,00 € (D) 6700,00 €

**6.5.** Quanto se deve depositar para ter 1500 € daqui a 4 anos, com taxa anual de 2 %, em regime simples e em regime composto (às centésimas)?

**▸ Pág. 18** (exercícios propostos 6 a 10)

**6.6.** O banco A oferece 2,8 % anual com capitalização anual e o banco B oferece 2,7 % anual nominal com capitalização mensal. Para 10 000 € durante 3 anos, calcule o capital final em cada banco e indique a melhor proposta.

**6.7.** Ao fim de quantos anos, no mínimo, 4000 € a 3,5 % anual composto ultrapassam 5000 €?

**6.8.** Depositam-se 10 000 € a 2 % anual composto durante 3 anos, com retenção de 28 % sobre os juros. Calcule os juros brutos e os juros líquidos.

**6.9.** Um cabaz custa hoje 80 € e a inflação é de 3,2 % ao ano. Qual o preço daqui a 5 anos? Que valor tem hoje, em poder de compra, um salário de 1000 € recebido daqui a 5 anos?

**6.10.** *(Python)* Considere:

```python
capital = 5000
taxa = 0.024
anos = 5
m = 4
final = capital * (1 + taxa / m) ** (m * anos)
print(round(final, 2))
```

(a) Indique o que é escrito. (b) Que valor de m corresponde à capitalização mensal e qual o novo resultado?

## Parte II: 11.º ano

O 11.º ano de MACS tem dois blocos: modelação matemática (grafos e modelos populacionais) e estatística e probabilidades (probabilidades, modelo Normal e estatística inferencial). É neste ano que se faz o exame, que avalia os dois anos.

### T7. Modelos de grafos (sessão 11)

**▸ Pág. 19**

**Resumo**

- **Grafo:** conjunto de vértices ligados por arestas; num grafo com pesos, cada aresta tem um valor (distância, custo, tempo). O **grau** de um vértice é o n.º de arestas que nele incidem, e a soma dos graus é o dobro do n.º de arestas. Um grafo é **completo** (Kₙ) se todos os pares de vértices estão ligados.
- **Euler** (percorrer todas as arestas uma só vez, como na recolha de lixo ou correio): existe um **circuito de Euler** se o grafo é conexo e todos os vértices têm grau par; existe um **caminho de Euler** (que começa e acaba em vértices diferentes) se há exatamente dois vértices de grau ímpar, que são o início e o fim. Caso contrário, repetem-se arestas.
- **Hamilton e caixeiro-viajante** (visitar todos os vértices uma só vez e voltar ao início): em Kₙ há (n − 1)! ÷ 2 circuitos de Hamilton distintos. O problema é encontrar o de menor peso. Por **força bruta** testam-se todos; com **algoritmos aproximados** obtêm-se boas soluções: o **vizinho mais próximo** (a partir de um vértice, ir sempre para o mais próximo ainda não visitado e regressar no fim) e a **aresta mais barata** (escolher as arestas por ordem de peso, sem criar vértices de grau 3 nem circuitos incompletos).
- **Árvore geradora de custo mínimo** (ligar todos os vértices com o menor custo, sem circuitos): **algoritmo de Kruskal**, escolhendo as arestas por ordem crescente de peso e rejeitando as que fecham um circuito. A árvore tem n − 1 arestas.
- Estes algoritmos podem não dar o resultado ótimo; a procura do ótimo tem de ser pesada contra o custo e a utilidade da solução.

**Exercício resolvido**

O grafo completo K₅ tem vértices A, B, C, D e E e os pesos: AB 4, AC 3, AD 7, AE 6, BC 5, BD 4, BE 8, CD 6, CE 2 e DE 3. (a) Existe circuito de Euler? (b) Aplique o vizinho mais próximo a partir de A. (c) Quantos circuitos de Hamilton distintos existem e qual é o de menor peso? (d) Determine a árvore geradora de custo mínimo. (e) Aplique o algoritmo da aresta mais barata.

*Resolução.*

- (a) Todos os vértices têm grau 4 (par) e o grafo é conexo, logo existe circuito de Euler.
- (b) De A, o mais próximo é C (3); de C, E (2); de E, D (3); de D, B (4); regressa-se a A (4). Circuito A, C, E, D, B, A com peso 3 + 2 + 3 + 4 + 4 = 16.
- (c) (5 − 1)! ÷ 2 = 12 circuitos. Testando todos, o mínimo é 16 (por exemplo A, B, D, E, C, A), igual ao do vizinho mais próximo.
- (d) Por ordem: CE 2, AC 3, DE 3, AB 4 (as quatro ligam todos os vértices); BD 4 fecharia um circuito e rejeita-se. Custo 2 + 3 + 3 + 4 = 12.
- (e) Escolhem-se CE 2, AC 3, DE 3, AB 4 e BD 4, que fecha o circuito A, C, E, D, B, A: peso 16.

**▸ Pág. 20** (exercícios propostos 1 a 5)

**7.1.** Um grafo tem vértices A, B, C, D, E e F e arestas AB, AC, BC, BD, CD, DE, DF e EF. Indique o grau de cada vértice e verifique que a soma dos graus é o dobro do n.º de arestas.

**7.2.** Com o grafo de 7.1, existe circuito de Euler? E caminho de Euler? Em caso afirmativo, indique onde começa e onde acaba.

**7.3.** O n.º de circuitos de Hamilton distintos em K₆ é: (A) 24 (B) 60 (C) 120 (D) 720

**7.4.** Cinco aldeias P, Q, R, S e T têm as distâncias (km): PQ 4, PR 15, PS 24, PT 23, QR 5, QS 11, QT 12, RS 25, RT 13 e ST 14. Aplique o vizinho mais próximo a partir de P.

**7.5.** Seis casas A a F têm de ser ligadas por cabo com o menor custo. Custos: AB 7, AC 9, AF 14, BC 10, BD 15, CD 11, CF 2, DE 6 e EF 9. Aplique o algoritmo de Kruskal e indique as arestas e o custo.

**▸ Pág. 21** (exercícios propostos 6 a 10)

**7.6.** Com os dados de 7.4, determine o circuito de Hamilton de menor peso por força bruta e compare com o do vizinho mais próximo (diferença em km e em percentagem do ótimo, às décimas).

**7.7.** Com os dados de 7.4, aplique o algoritmo da aresta mais barata.

**7.8.** Num grafo com vértices P, Q, R e S, as arestas e pesos são PQ 3, PR 4, QR 2, QS 5 e RS 6. O carteiro quer percorrer todas as arestas. Verifique os graus, indique o tipo de percurso possível e o seu peso e, para voltar ao início, o peso mínimo se repetir arestas.

**7.9.** Indique se cada afirmação é verdadeira ou falsa: (a) A soma dos graus de um grafo é o dobro do n.º de arestas. (b) Um grafo conexo com quatro vértices de grau ímpar tem circuito de Euler. (c) O vizinho mais próximo dá sempre o circuito ótimo. (d) K₅ tem 12 circuitos de Hamilton distintos.

**7.10.** Cinco bairros A a E têm de ser ligados por tubagem. Custos (milhares de euros): AB 8, AC 5, AD 9, BC 6, BD 7, BE 10, CD 4, CE 12 e DE 3. Determine a rede de custo mínimo.

### T8. Modelos populacionais (sessão 12)

**▸ Pág. 22**

**Resumo**

- **Crescimento linear (progressão aritmética):** aumenta uma quantidade constante r por período: Pₙ = P₀ + n × r. O gráfico é uma reta.
- **Crescimento exponencial (progressão geométrica):** a população é multiplicada pela mesma razão por período: Pₙ = P₀ × (1 + i)ⁿ, em que i é a taxa (negativa se decresce). Tem tempo de duplicação constante. A razão entre termos consecutivos é constante.
- **Modelos contínuos:** P(t) com t real; usam-se funções e a calculadora para resolver equações.
- **Logarítmico e logístico:** o modelo logarítmico cresce cada vez mais devagar; o **logístico**, P(t) = K ÷ (1 + A × e⁻ᵏᵗ), tem forma de S e tende para a capacidade de suporte K.
- **Escolha do modelo:** a diferença constante entre valores consecutivos indica modelo linear; o quociente constante indica exponencial. Com dados, usa-se a regressão da calculadora (LinReg, ExpReg, LogReg ou Logistic) e comparam-se os ajustes.
- **Tempo:** para saber quando se atinge um valor, resolve-se a equação graficamente (interseção) e interpreta-se em contexto.

**Exercício resolvido**

(a) Uma cidade tem 12 000 habitantes e cresce 350 por ano. Calcule a população ao fim de 10 anos. (b) Outra tem 12 000 e cresce 3 % ao ano. Calcule a população ao fim de 10 anos. (c) Em quantos anos duplica a segunda? (d) Uma população segue P(t) = 10 000 ÷ (1 + 9e⁻⁰ʻ⁵ᵗ). Indique P(0), o limite e calcule P(10) e o instante em que atinge 5000. (e) Dos dados (0; 100), (1; 150), (2; 225) e (3; 337,5), indique o modelo e a expressão e preveja t = 5.

*Resolução.*

- (a) P₁₀ = 12 000 + 10 × 350 = 15 500.
- (b) P₁₀ = 12 000 × 1,03¹⁰ ≈ 16 127.
- (c) 1,03ᵗ = 2 dá t ≈ 23,45; ao fim de 24 anos.
- (d) P(0) = 10 000 ÷ 10 = 1000. O limite é 10 000. P(10) = 10 000 ÷ (1 + 9e⁻⁵) ≈ 9428. P = 5000 quando 9e⁻⁰ʻ⁵ᵗ = 1, isto é, t = 2 ln 9 ≈ 4,39.
- (e) O quociente 150 ÷ 100 = 225 ÷ 150 = 337,5 ÷ 225 = 1,5 é constante: modelo exponencial, P(t) = 100 × 1,5ᵗ. Para t = 5: P ≈ 759,38.

**▸ Pág. 23** (exercícios propostos 1 a 5)

**8.1.** Uma aldeia tem 3200 habitantes e ganha 45 por ano. Escreva Pₙ, calcule a população ao fim de 12 anos e em quantos anos atinge 4000.

**8.2.** Uma cultura de 2500 bactérias duplica todas as horas. Escreva P(t) e calcule o n.º de bactérias ao fim de 6 horas.

**8.3.** Uma cidade com 20 000 habitantes cresce 2,5 % ao ano. Calcule a população ao fim de 8 anos (às unidades) e em quantos anos, no mínimo, atinge 30 000.

**8.4.** O crescimento exponencial caracteriza-se por: (A) aumento absoluto constante em cada período (B) razão constante entre valores consecutivos (C) crescimento limitado por uma capacidade de suporte (D) gráfico em forma de reta

**8.5.** Para cada tabela, indique se o modelo é linear ou exponencial e escreva a expressão: (i) n = 0, 1, 2, 3: 100, 150, 200, 250; (ii) n = 0, 1, 2, 3: 100, 150, 225, 337,5.

**▸ Pág. 24** (exercícios propostos 6 a 10)

**8.6.** Uma população de 50 000 diminui 4 % ao ano. Calcule-a ao fim de 10 anos (às unidades) e em quantos anos, no mínimo, fica reduzida a metade.

**8.7.** Uma população segue P(t) = 800 ÷ (1 + 7e⁻⁰ʻ⁴ᵗ). Indique P(0) e o limite, calcule P(10) (às unidades) e o instante em que P = 400 (às centésimas).

**8.8.** Os dados (0; 80), (1; 96), (2; 115), (3; 138) e (4; 166) descrevem uma população. Com a regressão exponencial da calculadora, determine a expressão (às centésimas) e preveja t = 6.

**8.9.** *(Python)* Considere:

```python
p = 12000
for ano in range(1, 6):
    p = p * 1.03
    print(ano, round(p))
```

Indique o que é escrito e o tipo de crescimento.

**8.10.** Indique se cada afirmação é verdadeira ou falsa: (a) Um crescimento linear corresponde a uma progressão aritmética. (b) Um crescimento exponencial corresponde a uma progressão geométrica. (c) O modelo logístico cresce sem limite. (d) No crescimento exponencial, o tempo de duplicação é constante.

### T9. Probabilidades (aulas 13 e 14)

**▸ Pág. 25**

**Resumo**

- **Fenómeno aleatório** é aquele cujo resultado não se prevê com certeza, embora se conheçam os resultados possíveis (o espaço de resultados). Um acontecimento é um conjunto de resultados. **Regra de Laplace** (resultados igualmente prováveis): P(A) = casos favoráveis ÷ casos possíveis. Quanto mais se repete a experiência, mais a frequência relativa se aproxima da probabilidade, o que se vê em simulações.
- **Contagem:** princípio multiplicativo (multiplicam-se as opções de cada escolha); n! maneiras de ordenar n elementos; nᵏ arranjos com repetição de k elementos de n; n!÷(n − k)! arranjos sem repetição (importa a ordem); ⁿCₖ = n! ÷ (k! × (n − k)!) combinações (não importa a ordem). A calculadora tem as teclas nCr e nPr.
- **Regras:** P(não A) = 1 − P(A); P(A ∪ B) = P(A) + P(B) − P(A ∩ B); acontecimentos incompatíveis têm P(A ∩ B) = 0.
- **Probabilidade condicionada:** P(A | B) = P(A ∩ B) ÷ P(B). A e B são independentes se P(A ∩ B) = P(A) × P(B), ou seja, se P(A | B) = P(A). Organiza-se em **tabelas de dupla entrada** e **árvores** (multiplica-se ao longo do ramo e somam-se os ramos que levam ao acontecimento).
- **Distribuição de probabilidades** de uma variável aleatória discreta X: tabela com os valores xᵢ e as probabilidades pᵢ, com Σpᵢ = 1. **Valor médio:** μ = Σ xᵢ × pᵢ.

**Exercício resolvido**

(a) De quantas maneiras se podem ordenar 6 amigos numa fila? E escolher uma comissão de 3 entre 8 pessoas? Quantos códigos de 4 dígitos diferentes existem? (b) Numa turma de 200 alunos há 120 raparigas, das quais 78 praticam desporto, e 80 rapazes, dos quais 44 praticam desporto. Escolhido um aluno ao acaso, determine a probabilidade de praticar desporto e a de ser rapariga sabendo que pratica desporto. (c) Estes acontecimentos (ser rapariga, praticar desporto) são independentes? (d) Lançam-se três moedas e X é o n.º de caras. Construa a distribuição de X e calcule o valor médio. (e) Um saco tem 3 bolas azuis e 2 vermelhas; extraem-se duas, sem reposição. Determine a probabilidade de ambas serem azuis.

*Resolução.*

- (a) 6! = 720 filas; ⁸C₃ = 56 comissões; 10 × 9 × 8 × 7 = 5040 códigos sem dígitos repetidos.
- (b) Praticam desporto 78 + 44 = 122, logo P(D) = 122/200 = 0,61. P(R | D) = 78/122 ≈ 0,64.
- (c) P(R) × P(D) = 0,6 × 0,61 = 0,366 e P(R ∩ D) = 78/200 = 0,39. Como são diferentes, não são independentes.
- (d) P(X = 0, 1, 2, 3) = 1/8, 3/8, 3/8, 1/8. μ = 0 × 1/8 + 1 × 3/8 + 2 × 3/8 + 3 × 1/8 = 1,5.
- (e) P(AA) = 3/5 × 2/4 = 0,3.

**▸ Pág. 26** (exercícios propostos 1 a 5)

**9.1.** Uma password tem 3 letras (das 26 do alfabeto, com repetição) seguidas de 2 algarismos. Quantas passwords existem?

**9.2.** Cinco pessoas sentam-se numa fila. (a) De quantas maneiras? (b) Em quantas delas a Ana e o Rui ficam lado a lado?

**9.3.** Escolhe-se, ao acaso, uma comissão de 4 pessoas num grupo de 10 (6 mulheres e 4 homens). Quantas comissões existem? Qual a probabilidade de terem duas mulheres e dois homens?

**9.4.** Se A e B são incompatíveis, com P(A) = 0,5 e P(B) = 0,4, então P(A ∪ B) é: (A) 0,9 (B) 0,2 (C) 0,1 (D) 0,7

**9.5.** Foram inquiridas 300 pessoas: 150 homens, dos quais 90 leem jornal, e 150 mulheres, das quais 60 leem. Calcule P(lê jornal), P(mulher | lê) e P(lê | homem) e diga se "ler jornal" e "ser homem" são independentes.

**▸ Pág. 27** (exercícios propostos 6 a 10)

**9.6.** Escolhe-se uma de duas urnas, com probabilidade 0,5 cada. A urna A tem 3 bolas azuis e 2 vermelhas; a urna B, 1 azul e 4 vermelhas. Tira-se uma bola da urna escolhida. Construa a árvore, calcule P(azul) e, sabendo que saiu azul, a probabilidade de ser da urna A.

**9.7.** A variável X toma os valores 0, 1, 2 e 3 com probabilidades 0,1; 0,3; 0,4 e 0,2. Verifique que é uma distribuição de probabilidades e calcule o valor médio.

**9.8.** Uma doença afeta 2 % da população. O teste dá positivo em 95 % dos doentes e em 4 % dos não doentes. Calcule a probabilidade de o teste dar positivo e a de uma pessoa com teste positivo estar doente (percentagem às centésimas).

**9.9.** *(Python)* Considere:

```python
from itertools import product
casos = list(product(range(1, 7), repeat=2))
fav = [c for c in casos if sum(c) == 7]
print(len(fav) / len(casos))
```

(a) Indique o que o programa calcula e o valor que imprime. (b) Que alteração dá a probabilidade de a soma ser igual ou superior a 10?

**9.10.** Indique se cada afirmação é verdadeira ou falsa: (a) P(não A) = 1 − P(A); (b) dois acontecimentos independentes são sempre incompatíveis; (c) 5! = 120; (d) ⁶C₂ = ⁶C₄.

### T10. Modelo Normal (aula 15)

**▸ Pág. 28**

**Resumo**

- Uma variável contínua X segue o **modelo Normal**, X \~ N(μ, σ), quando o seu histograma tem a forma de um sino simétrico em μ, com desvio-padrão σ. A área total sob a curva é 1 e a probabilidade é a área: P(X < μ) = P(X > μ) = 0,5.
- **Regra empírica:** P(μ − σ < X < μ + σ) ≈ 0,68; P(μ − 2σ < X < μ + 2σ) ≈ 0,95; P(μ − 3σ < X < μ + 3σ) ≈ 0,997.
- **Padronização:** Z = (X − μ) ÷ σ segue N(0, 1) e mede quantos desvios-padrão X está acima (ou abaixo) da média; serve para comparar valores de distribuições diferentes.
- **Calculadora:** a probabilidade P(a < X < b) é normalcdf(a, b, μ, σ) (use ± um valor muito grande, como 10⁹, para "sem limite"); o valor x com área dada à esquerda é invNorm(área, μ, σ). Também P(X > a) = 1 − P(X < a).
- Para estimar quantos elementos de um grupo de N verificam uma condição, multiplica-se N pela probabilidade.

**Exercício resolvido**

A altura, em cm, de um grupo de jovens segue N(170, 8). (a) Determine, pela regra empírica, P(154 < X < 186). (b) Calcule P(X > 178). (c) Calcule P(160 < X < 175). (d) Determine a altura abaixo da qual estão 90 % dos jovens. (e) Se o grupo tiver 500 jovens, quantos se espera que tenham mais de 182 cm?

*Resolução.*

- (a) 154 = 170 − 2 × 8 e 186 = 170 + 2 × 8, logo P ≈ 0,95.
- (b) 1 − normalcdf(−10⁹; 178; 170; 8) ≈ 0,1587.
- (c) normalcdf(160; 175; 170; 8) ≈ 0,6284.
- (d) invNorm(0,9; 170; 8) ≈ 180,25 cm.
- (e) P(X > 182) ≈ 0,0668, logo 500 × 0,0668 ≈ 33,4, ou seja, cerca de 33 jovens.

**▸ Pág. 29** (exercícios propostos 1 a 5)

**10.1.** Se X \~ N(50, 5), determine pela regra empírica P(45 < X < 55), P(40 < X < 60) e P(X > 60).

**10.2.** Se X \~ N(100, 15), calcule P(X < 85), P(X > 130) e P(85 < X < 130).

**10.3.** As notas de um exame seguem N(12, 3). Calcule a percentagem de alunos com nota igual ou superior a 10 e a percentagem com nota inferior a 10 (às centésimas).

**10.4.** Se X \~ N(μ, σ), o valor de P(X < μ + σ) é, aproximadamente: (A) 0,84 (B) 0,68 (C) 0,16 (D) 0,50

**10.5.** A massa de pacotes de arroz segue N(500, 10), em gramas. Calcule a probabilidade de um pacote ter menos de 485 g e o n.º esperado de pacotes nessa situação em 1000.

**▸ Pág. 30** (exercícios propostos 6 a 10)

**10.6.** As pontuações de um teste seguem N(60, 12). Qual a pontuação mínima para estar entre os 10 % melhores (às centésimas)?

**10.7.** A Rita teve 72 num teste com média 60 e desvio-padrão 8, e o Tiago teve 80 noutro teste com média 70 e desvio-padrão 5. Padronize as duas notas e diga quem foi melhor, relativamente ao seu grupo.

**10.8.** O tempo de espera numa loja segue N(8, 2), em minutos. Calcule P(6 < X < 10) e P(X > 12).

**10.9.** *(Python)* Considere:

```python
from statistics import NormalDist
d = NormalDist(170, 8)
print(round(d.cdf(186) - d.cdf(154), 4))
```

(a) Indique o que o programa calcula e o valor que imprime. (b) Como o alteraria para calcular P(X > 178)?

**10.10.** Indique se cada afirmação é verdadeira ou falsa: (a) a curva Normal é simétrica em relação à média; (b) P(X < μ) = 0,5; (c) aumentar σ torna a curva mais alta e mais estreita; (d) P(μ − 2σ < X < μ + 2σ) ≈ 0,95.

### T11. Estatística inferencial (aula 16)

**▸ Pág. 31**

**Resumo**

- **População** é o conjunto estudado e **amostra** o subconjunto observado. Um **parâmetro** (μ, p) descreve a população; uma **estatística** (x̅, p̂) calcula-se na amostra e serve para o estimar. A inferência usa a amostra para tirar conclusões sobre a população, com um grau de incerteza.
- **Amostragem:** aleatória simples (todos têm a mesma hipótese), estratificada (por estratos, na proporção de cada um) e sistemática (de k em k). Uma amostra enviesada (por exemplo, voluntária ou de conveniência) não se corrige aumentando o seu tamanho.
- **Distribuição amostral:** a média de amostras de dimensão n tem média μ e desvio-padrão σ ÷ √n; a proporção amostral tem média p e desvio-padrão √(p(1 − p) ÷ n). Quanto maior n, menor a variabilidade.
- **Intervalo de confiança (IC)** para uma proporção: p̂ ± z × √(p̂(1 − p̂) ÷ n). Para uma média (σ conhecido): x̅ ± z × σ ÷ √n. Valores de z: 1,645 (90 %), 1,96 (95 %) e 2,576 (99 %). A margem de erro é E = z × (erro-padrão) e a amplitude do intervalo é 2E.
- **Interpretação:** com 95 % de confiança, se se repetisse o processo muitas vezes, cerca de 95 % dos intervalos construídos conteriam o parâmetro. Maior confiança dá intervalo mais largo; maior n dá intervalo mais estreito. Para uma margem de erro E (com p = 0,5 se p for desconhecido), n ≥ (z ÷ E)² × p(1 − p). Confirma no formulário da prova as fórmulas dadas.

**Exercício resolvido**

(a) Numa sondagem a 400 eleitores, 232 declaram apoiar uma medida. Determine o IC a 95 % para a proporção na população. (b) O tempo diário de estudo tem σ = 12 min. Numa amostra de 36 alunos, x̅ = 45 min. Determine o IC a 95 % para a média. (c) Qual a amplitude do intervalo de (b)? (d) Interprete o intervalo de (a). (e) Determine o IC a 99 % para (b) e compare.

*Resolução.*

- (a) p̂ = 232 ÷ 400 = 0,58; E = 1,96 × √(0,58 × 0,42 ÷ 400) ≈ 0,0484, logo IC ≈ \]0,5316; 0,6284\[.
- (b) Erro-padrão 12 ÷ √36 = 2 e E = 1,96 × 2 = 3,92, logo IC = \]41,08; 48,92\[ minutos.
- (c) Amplitude 2 × 3,92 = 7,84 minutos.
- (d) Com 95 % de confiança, a proporção de apoiantes na população está entre 53,16 % e 62,84 %. Como o intervalo fica acima de 50 %, a medida parece ter apoio maioritário.
- (e) E = 2,576 × 2 = 5,152, logo IC ≈ \]39,85; 50,15\[. É mais largo, pois a confiança é maior.

**▸ Pág. 32** (exercícios propostos 1 a 5)

**11.1.** Indique se cada valor é parâmetro ou estatística: (a) a média das alturas de 50 alunos escolhidos de uma escola; (b) a proporção de eleitores portugueses que apoiam uma medida; (c) a proporção de apoiantes numa sondagem a 800 eleitores.

**11.2.** Uma escola tem 600 alunos: 240 no 10.º ano, 210 no 11.º e 150 no 12.º. Quantos alunos de cada ano devem entrar numa amostra estratificada proporcional de 60 alunos?

**11.3.** Uma população tem μ = 70 e σ = 15. Indique a média e o desvio-padrão da média amostral para n = 25 e para n = 100. O que conclui?

**11.4.** Um IC a 95 % para uma proporção é \]0,42; 0,58\[. A proporção amostral e a margem de erro são: (A) 0,42 e 0,16 (B) 0,50 e 0,08 (C) 0,50 e 0,16 (D) 0,58 e 0,08

**11.5.** Numa amostra de 500 pessoas, 150 responderam "sim". Determine o IC a 95 % para a proporção de "sim" na população (às milésimas).

**▸ Pág. 33** (exercícios propostos 6 a 10)

**11.6.** O tempo diário ao telemóvel tem σ = 1,5 h. Numa amostra de 100 jovens, x̅ = 8,2 h. Determine o IC a 95 % para a média.

**11.7.** Com os dados de 11.6, determine os IC a 90 % e a 99 % e ordene os três intervalos por amplitude.

**11.8.** Quantas pessoas devem ser inquiridas para estimar uma proporção, com 95 % de confiança e margem de erro de 3 pontos percentuais, sem informação sobre p (use p = 0,5)?

**11.9.** *(Python)* Considere:

```python
from math import sqrt
n = 400
p = 0.58
z = 1.96
E = z * sqrt(p * (1 - p) / n)
print(round(p - E, 4), round(p + E, 4))
```

(a) Indique o que o programa calcula e o que imprime. (b) Altere-o para o IC a 99 % e indique o resultado.

**11.10.** Indique se cada afirmação é verdadeira ou falsa: (a) aumentar n diminui a amplitude do IC; (b) maior nível de confiança dá um intervalo mais estreito; (c) um IC a 95 % contém sempre o parâmetro; (d) uma amostra enviesada não fica boa por ser maior.

## Capítulo: exercícios de tipo exame nacional (prova 835)

Estes 12 itens seguem o estilo e a dificuldade dos itens que costumam sair nas provas nacionais de MACS (resposta de construção), com dados inventados e adaptados dos tipos de itens das provas anteriores. Para treinar com os enunciados originais, os critérios de classificação e as cotações, consulta as provas da disciplina na página do IAVE (ligação na Apresentação). Resolve com a calculadora gráfica e o formulário, e conserva pelo menos três casas decimais nos cálculos intermediários, arredondando só o resultado final.

**▸ Pág. 34**

**E1.** (Eleições) Numa eleição havia 14 000 eleitores inscritos. Os candidatos A, B, C e D obtiveram 3200, 2900, 2100 e 1800 votos; houve 200 votos em branco e 100 nulos. (a) Calcule a percentagem de abstenção, às centésimas. (b) Considerando só os votos nos candidatos como válidos, indique o vencedor, a sua percentagem e o tipo de maioria com que venceu.

**E2.** (Eleições) Cem eleitores ordenaram os candidatos X, Y e Z assim: 30 votaram X > Y > Z; 25 votaram Y > Z > X; 10 votaram Z > X > Y; 35 votaram Z > Y > X. Determine o vencedor pelo método da pluralidade, pelo run-off sequencial e pelo de Condorcet, e calcule a pontuação de Borda (3, 2 e 1 pontos). Que conclui?

**E3.** (Partilha) Atribuem-se 8 mandatos entre as listas A, B, C e D, com 12 000, 8000, 5000 e 3000 votos. Aplique o método de Hondt e compare a percentagem de mandatos de A com a sua percentagem de votos.

**E4.** (Partilha) Quatro concelhos têm 4100, 2700, 1500 e 1300 habitantes e vão repartir 9 lugares. Aplique o método de Hamilton, indicando o divisor-padrão e as quotas.

**▸ Pág. 35**

**E5.** (Estatística) As idades de dez participantes são 8, 11, 12, 13, 15, 16, 18, 22, 24 e 40. (a) Determine, com a calculadora, a média, a mediana e o desvio-padrão amostral. (b) Determine os quartis e a amplitude interquartil e averigue se há valores atípicos. (c) Calcule a média sem o valor atípico.

**E6.** (Dados bivariados) Registaram-se os pares (x, y): (1; 2,1), (2; 3,9), (3; 6,2), (4; 7,8), (5; 10,1) e (6; 12,2). Determine a reta de regressão, o coeficiente de correlação e estime y para x = 8.

**E7.** (Salários e impostos) Um trabalhador tem salário bruto de 1800 €, com desconto de 11 % para a segurança social e retenção de 18 % de IRS sobre o bruto. Calcule o salário líquido e a percentagem do bruto que recebe.

**E8.** (Juros) Depositaram-se 6000 € durante 5 anos, à taxa anual de 2,4 %. Calcule o valor acumulado a juro composto e a juro simples, e a diferença entre eles.

**▸ Pág. 36**

**E9.** (Grafos) Cinco localidades A, B, C, D e E estão ligadas duas a duas, com as distâncias (km): AB 5, AC 16, AD 18, AE 10, BC 9, BD 13, BE 7, CD 15, CE 14, DE 24. (a) Quantos circuitos de Hamilton distintos existem? (b) Aplique o algoritmo do vizinho mais próximo a partir de A. (c) Verifique que o circuito A–B–D–C–E–A é melhor e calcule a diferença. (d) Determine a árvore geradora de custo mínimo (Kruskal) e o seu custo.

**E10.** (Modelos populacionais) Uma população tem 2000 indivíduos e cresce 60 por ano (modelo A) ou 4 % ao ano (modelo B). Calcule a população ao fim de 10 anos em cada modelo. Outra população de 1500 cresce 3 % ao ano: ao fim de quantos anos ultrapassa 3000?

**E11.** (Probabilidades) Um aluno vai de autocarro com probabilidade 0,6 e de bicicleta com probabilidade 0,4. Chega atrasado em 5 % das viagens de autocarro e em 2 % das de bicicleta. Construa a árvore, calcule a probabilidade de chegar atrasado e, sabendo que chegou atrasado, a probabilidade de ter vindo de autocarro.

**E12.** (Modelo Normal) As classificações de um teste seguem N(60, 10). Calcule P(X > 75), P(50 < X < 70) e a classificação mínima para pertencer aos 5 % melhores.

## Prova modelo 1

**Prova de Matemática Aplicada às Ciências Sociais (835) — prova modelo 1.** Duração: 150 minutos, mais 30 minutos de tolerância. Material: caneta ou esferográfica de tinta azul ou preta, régua, compasso e calculadora gráfica em modo de exame. A prova inclui formulário. Responde obrigatoriamente aos itens 1 a 10 e, aos itens 11 a 14, apenas a dois; se responderes a mais, contam os dois melhores. Nos itens de escolha múltipla, indica apenas a letra da opção correta. Nos restantes, apresenta o raciocínio, os cálculos e, nos valores aproximados, a aproximação pedida (sem arredondamentos intermediários).

| Itens | Tipo | Cotação por item | Subtotal |
| --- | --- | --- | --- |
| 1 a 4 | Escolha múltipla | 15 pontos | 60 |
| 5 a 7 | Resposta de construção | 15 pontos | 45 |
| 8 a 10 | Resposta de construção | 19 pontos | 57 |
| 11 a 14 | Resposta de construção (contam 2) | 19 pontos | 38 |
|  |  | Total | 200 |

**▸ Pág. 37**

**1.** Numa eleição havia 5000 eleitores inscritos e a abstenção foi de 20 %. Dos votantes, 100 votos foram brancos ou nulos (não contam como válidos). O candidato A obteve 1700 votos. O candidato A venceu com: (A) maioria absoluta (B) maioria relativa (C) maioria qualificada de dois terços (D) unanimidade

**2.** Duas listas obtiveram 640 e 300 votos e têm de repartir 5 mandatos pelo método de Hondt. O n.º de mandatos de cada lista é: (A) 3 e 2 (B) 4 e 1 (C) 5 e 0 (D) 2 e 3

**3.** Num estudo bivariado obteve-se r = −0,92. Isto indica uma associação linear: (A) positiva forte (B) negativa forte (C) fraca (D) inexistente

**4.** Uma população de 200 indivíduos duplica todos os anos. Ao fim de 3 anos terá: (A) 600 (B) 1600 (C) 800 (D) 1200

**▸ Pág. 38**

**5.** As notas de dez alunos são 5, 7, 7, 8, 9, 10, 12, 13, 14 e 25. (a) Determine, com a calculadora, a média, a mediana e o desvio-padrão amostral (às centésimas). (b) Determine os quartis e a amplitude interquartil e averigue se há valores atípicos. (c) Calcule a média sem o valor atípico, às centésimas.

**6.** Registaram-se os pares (x, y): (1; 9,8), (2; 8,1), (3; 6,3), (4; 4,2) e (5; 2,4). (a) Determine a reta de regressão de y sobre x e o coeficiente de correlação (às milésimas). (b) Estime y para x = 6. (c) Interprete o declive no contexto da correlação encontrada.

**7.** (a) Um trabalhador tem salário bruto de 1650 €, com desconto de 11 % para a segurança social e retenção de 15 % de IRS sobre o bruto. Calcule o salário líquido. (b) Depositam-se 3000 € a juro composto, à taxa anual de 2 %, durante 6 anos. Calcule o valor acumulado e o juro, às centésimas.

**▸ Pág. 39**

**8.** Cinco localidades A, B, C, D e E estão ligadas duas a duas, com as distâncias (km): AB 8, AC 23, AD 16, AE 14, BC 6, BD 18, BE 7, CD 11, CE 15, DE 21. (a) Quantos circuitos de Hamilton distintos existem? (b) Aplique o algoritmo do vizinho mais próximo a partir de A. (c) Verifique que A–D–C–B–E–A é melhor e calcule a diferença, em percentagem do custo deste circuito (às centésimas). (d) Determine a árvore geradora de custo mínimo.

**9.** Numa turma de 25 alunos há 14 raparigas e 11 rapazes. (a) De quantas maneiras se pode escolher uma comissão de 3 alunos? (b) Qual a probabilidade de a comissão ter 2 raparigas e 1 rapaz (às milésimas)? (c) Sabe-se que P(A) = 0,55, P(B | A) = 0,4 e P(B | não A) = 0,3. Calcule P(B) e P(A | B), às milésimas.

**10.** A massa de pacotes de arroz segue N(500, 12), em gramas. (a) Calcule a probabilidade de um pacote ter menos de 480 g (às milésimas). (b) Calcule a probabilidade de ter mais de 520 g. (c) Determine a massa mínima dos 5 % mais pesados, às centésimas. (d) Numa amostra de 64 pacotes, a média foi 497,6 g. Admitindo σ = 12, determine o intervalo de confiança a 95 % para a média e diga se 500 g está nele.

**▸ Pág. 40** (itens opcionais: responde apenas a dois)

**11.** Cem eleitores ordenaram os candidatos A, B e C: 40 votaram A > B > C; 15 votaram B > A > C; 20 votaram B > C > A; 25 votaram C > B > A. Determine o vencedor pelo método da pluralidade, pelo de Borda (3, 2 e 1 pontos), pelo run-off sequencial e pelo de Condorcet.

**12.** Repartem-se 7 lugares entre três listas com 5900, 4800 e 1100 votos. Aplique o método de Hondt e o de Hamilton e comente a diferença.

**13.** Uma população de 3000 indivíduos cresce 120 por ano (modelo linear) ou 3 % ao ano (modelo exponencial). Calcule a população de cada modelo ao fim de 10 anos e determine ao fim de quantos anos o modelo exponencial passa a dar um valor superior ao linear.

**14.** Numa sondagem a 400 pessoas, 150 declararam apoiar uma medida. Determine o intervalo de confiança a 90 % para a proporção de apoiantes (às milésimas) e interprete-o.

**Fim da prova.**

## Prova modelo 2

**Prova de Matemática Aplicada às Ciências Sociais (835) — prova modelo 2.** Duração: 150 minutos, mais 30 minutos de tolerância. Material, formulário e regras de resposta como na prova modelo 1: itens 1 a 10 obrigatórios e dois dos itens 11 a 14.

| Itens | Tipo | Cotação por item | Subtotal |
| --- | --- | --- | --- |
| 1 a 4 | Escolha múltipla | 15 pontos | 60 |
| 5 a 7 | Resposta de construção | 15 pontos | 45 |
| 8 a 10 | Resposta de construção | 19 pontos | 57 |
| 11 a 14 | Resposta de construção (contam 2) | 19 pontos | 38 |
|  |  | Total | 200 |

**▸ Pág. 41**

**1.** Um candidato obteve 3200 votos em 8000 votos válidos. A sua percentagem é: (A) 25 % (B) 32 % (C) 40 % (D) 2,5 %

**2.** Duas listas obtiveram 700 e 300 votos e repartem 4 mandatos pelo método de Sainte-Laguë. O n.º de mandatos de cada lista é: (A) 3 e 1 (B) 2 e 2 (C) 4 e 0 (D) 1 e 3

**3.** Num estudo bivariado obteve-se r = 0,05. Isto indica uma associação linear: (A) positiva forte (B) negativa forte (C) perfeita (D) praticamente nula

**4.** O n.º de indivíduos de uma população é dado por P(n) = 400 + 25n, com n em anos. Ao fim de 12 anos é: (A) 625 (B) 700 (C) 412 (D) 4800

**▸ Pág. 42**

**5.** Perguntou-se a 25 alunos quantos livros leram: 0 livros, 3 alunos; 1 livro, 6; 2 livros, 9; 3 livros, 5; 4 livros, 2. (a) Construa a tabela de frequências relativas em percentagem. (b) Determine a média, a mediana, a moda e o desvio-padrão amostral (às centésimas). (c) Qual a percentagem de alunos que leu pelo menos 2 livros?

**6.** Registaram-se os pares (x, y): (2; 15), (4; 22), (6; 24), (8; 33) e (10; 38). (a) Determine a reta de regressão de y sobre x e o coeficiente de correlação (às milésimas). (b) Estime y para x = 12 e diga se a estimativa é fiável, justificando.

**7.** (a) Um artigo custa 80 € sem IVA. Com IVA a 23 %, qual o preço final? (b) Um artigo custa 123 € com IVA a 23 %. Qual o preço sem IVA? (c) Depositam-se 2500 € a 3 % ao ano, durante 4 anos. Calcule o juro a juro simples e o valor acumulado a juro composto (às centésimas).

**▸ Pág. 43**

**8.** Um grafo tem os vértices A, B, C e D e as arestas AB, AC, BC, BD e CD, com os pesos (km) AB 4, AC 5, BC 3, BD 6 e CD 7. (a) Indique o grau de cada vértice e justifique que existe um caminho de Euler, mas não um circuito de Euler. (b) Indique um caminho de Euler e o seu peso total. (c) Determine a árvore geradora de custo mínimo e o seu custo.

**9.** (a) A variável X toma os valores 1, 2, 3 e 4 com probabilidades 0,2; 0,3; 0,4 e 0,1. Verifique que é uma distribuição de probabilidades, calcule o valor médio e P(X ≥ 3). (b) Lançam-se dois dados clássicos; calcule a probabilidade de a soma ser 8. (c) Sabe-se que P(A) = 0,4, P(B) = 0,5 e P(A ∩ B) = 0,2. Calcule P(A ∪ B) e averigue se A e B são independentes.

**10.** As alturas de um grupo seguem N(70, 8). (a) Calcule P(60 < X < 80) (às milésimas). (b) Determine o valor abaixo do qual estão 10 % dos elementos (às centésimas). (c) Numa amostra de 600 pessoas, 270 responderam "sim". Determine o intervalo de confiança a 95 % para a proporção (às milésimas).

**▸ Pág. 44** (itens opcionais: responde apenas a dois)

**11.** Cem eleitores ordenaram X, Y e Z: 10 votaram X > Z > Y; 30 votaram Y > Z > X; 35 votaram X > Y > Z; 25 votaram Z > Y > X. Determine o vencedor pela pluralidade, pelo método de Borda (3, 2 e 1 pontos), pelo run-off sequencial e pelo de Condorcet.

**12.** Repartem-se 6 lugares entre três listas com 4700, 3800 e 3000 votos. Aplique os métodos de Hondt e de Hamilton e comente a diferença.

**13.** Uma população segue o modelo logístico P(t) = 1000 ÷ (1 + 9e^(−0,5t)), com t em anos. Calcule P(0) e P(4), indique o valor-limite e determine em que instante a população atinge 500 (às centésimas).

**14.** (a) Uma escola tem 800 alunos: 300 no 10.º ano, 280 no 11.º e 220 no 12.º. Quantos de cada ano entram numa amostra estratificada proporcional de 80 alunos? (b) Numa amostra de 100 alunos, a média do tempo de estudo foi 72 min, com σ = 10 min. Determine os intervalos de confiança a 95 % e a 99 % para a média.

**Fim da prova.**

## Soluções dos exercícios propostos

Cada linha indica a página onde está o exercício, o seu número e a solução. Quando vários exercícios estão na mesma página, a página só aparece na primeira linha do grupo e fica em branco nas seguintes, voltando a aparecer quando a numeração da página muda. Os valores aproximados estão arredondados só no fim.

### Parte I: 10.º ano

**T1. Modelos matemáticos nas eleições**

| Pág. | Ex. | Solução |
| --- | --- | --- |
| 2 | 1.1 | Abstenções 750 (30 %); válidos 1700; maioria absoluta 851; A vence (42,35 %) sem maioria absoluta; 28,8 % |
|  | 1.2 | (B) 31 |
|  | 1.3 | Maioria simples: A (12). Borda: A 62, B 62, C 56 (empate entre A e B). A>B 20-10, B>C 22-8, C>A 18-12: há ciclo, logo não há vencedor de Condorcet |
|  | 1.4 | (a) A (10); (b) A 63, B 92, C 96, D 79: vence C; (c) elimina C e depois B: D vence A por 23-10; (d) B vence todos (B>A 23-10; B>C 18-15; B>D 18-15) |
|  | 1.5 | (B) |
| 3 | 1.6 | (a) 800 e 401 (maioria absoluta só com mais de metade dos votos); (b) A tem maioria absoluta, com 960 votos e mínimo 481; (c) mais de metade: total/2 + 1 se o total é par e (total − 1)/2 + 1 se é ímpar |
|  | 1.7 | (a) mínimo 4501, logo ninguém; (b) A 4175 e B 4340; B vence com 50,97 % (8515 votos válidos) |
|  | 1.8 | (a) 15; (b) 1800, média 360; (c) 420 |
|  | 1.9 | (a) 456, 372 e 264; (b) 9 %; (c) 3 pontos percentuais; 7,89 % |
|  | 1.10 | (a) V; (b) F; (c) V; (d) F |

**T2. Modelos matemáticos na partilha**

| Pág. | Ex. | Solução |
| --- | --- | --- |
| 5 | 2.1 | Hondt: \[4, 2, 1, 0, 0\] |
|  | 2.2 | Sainte-Laguë: \[3, 2, 1, 1, 0\]; A perde 1 lugar e D ganha 1 |
|  | 2.3 | Divisor 714,29; quotas 5,768; 3,892; 2,562; 1,778; Hamilton: \[6, 4, 2, 2\] |
|  | 2.4 | (A) |
|  | 2.5 | Com 6 lugares: \[2, 2, 2\]; com 7 lugares: \[1, 3, 3\]; A perde um lugar (paradoxo do Alabama) |
| 6 | 2.6 | A Paula fica com o barco e o quadro, o Rui com o piano; a Paula paga 1500 e o Rui recebe 1500 |
|  | 2.7 | (A) |
|  | 2.8 | Hondt: \[5, 3, 1, 0\]; último quociente com mandato 1280; primeiro sem mandato 1150 |
|  | 2.9 | (a) \[5, 2, 1, 0\]; (b) trocar (mandatos\[i\] + 1) por (2 × mandatos\[i\] + 1): \[4, 2, 1, 1\] |
|  | 2.10 | (a) V; (b) F; (c) V; (d) V |

**T3. Estatística: dados univariados**

| Pág. | Ex. | Solução |
| --- | --- | --- |
| 8 | 3.1 | (a) discreta; (b) contínua; (c) qualitativa nominal; (d) qualitativa ordinal; (e) contínua |
|  | 3.2 | População: 900 alunos; amostra: 40 alunos; variável: hábitos de leitura (por exemplo, livros lidos); amostra enviesada (conveniência: quem está na biblioteca lê mais); melhor: amostra aleatória simples ou estratificada por ano |
|  | 3.3 | fa 3, 7, 8, 4, 2; fr 12,5 %; 29,17 %; 33,33 %; 16,67 %; 8,33 %; fr acumulada 12,5; 41,67; 75; 91,67; 100; média 1,79; mediana 2; moda 2; 3 ou mais vezes: 25 % |
|  | 3.4 | (A) |
|  | 3.5 | Q1 15,5; Me 18,5; Q3 21,5; AIQ 6; limites 6,5 e 30,5, logo 45 é atípico; com o valor: média 20,42 e s 8,44; sem: média 18,18 e s 3,52 |
| 9 | 3.6 | Média 172,2; classe modal \[170, 180\[; classe mediana \[170, 180\[ |
|  | 3.7 | (a) 21 e 3; (b) 72 e 12; (c) 35 e 6 |
|  | 3.8 | Média 13,625; mediana 14,0; desvio-padrão amostral 2,88 |
|  | 3.9 | Amplitude 18; AIQ 6; 75 %; 50 %; limites 5 e 29, sem atípicos |
|  | 3.10 | A (desvio-padrão menor, 1,1) |

**T4. Estatística: dados bivariados**

| Pág. | Ex. | Solução |
| --- | --- | --- |
| 11 | 4.1 | Positiva forte; negativa forte; praticamente nula; positiva perfeita |
|  | 4.2 | r ≈ −0,996; y = −1,543x + 10,4 |
|  | 4.3 | y(3,5) = 5,0 (fiável, dentro do intervalo dos dados); y(10) ≈ −5,03 (absurdo: extrapolação); resíduo em x = 4: ≈ −0,229 |
|  | 4.4 | (A) |
|  | 4.5 | Com o ponto: y = 2,86x − 2,36 e r = 0,83; sem ele: y = 1,5x + 1,71 e r ≈ 0,997; o ponto (8, 30) é atípico |
| 12 | 4.6 | Não: associação não implica causalidade; variável perturbadora: a temperatura (calor) |
|  | 4.7 | 108 milhares por ano; +10,38 %; desceu só em 2020 |
|  | 4.8 | r ≈ 0,999; y = 2,14x + 12,69; por cada °C a mais, cerca de 2,14 bebidas a mais; y(22) ≈ 59,74 |
|  | 4.9 | Imprime −0,996, −1,543 e 10,4 (r, declive e ordenada na origem) |
|  | 4.10 | (a) V; (b) F; (c) F; (d) V |

**T5. Salários e impostos**

| Pág. | Ex. | Solução |
| --- | --- | --- |
| 14 | 5.1 | Segurança social 198; IRS 306; líquido 1296 |
|  | 5.2 | Bruto ≈ 1662,16 |
|  | 5.3 | ≈ 8,24 €/h |
|  | 5.4 | Escalão 2: IRS 1295; taxa média ≈ 13,63 % |
|  | 5.5 | (A) |
| 15 | 5.6 | Rendimento ≈ 19 769,23 (4.º escalão, de 18 000 a 25 000); taxa média ≈ 17,70 % |
|  | 5.7 | Separadas: Ana 1210 + Rui 6840 = 8050; conjunta: 2 × 3560 = 7120; a tributação conjunta é mais vantajosa em 930 |
|  | 5.8 | IVA 7,20 e 41,40; total 48,60; a pagar 348,60 |
|  | 5.9 | 603,75 € |
|  | 5.10 | (a) 1058,5; (b) líquido anual = 14 × líquido (por exemplo, print(round(14 \* liquido, 2)) dá 14 819,0) |

**T6. Poupança e crédito**

| Pág. | Ex. | Solução |
| --- | --- | --- |
| 17 | 6.1 | Juro 300; capital final 2300 |
|  | 6.2 | ≈ 2318,55 |
|  | 6.3 | Simples 10 %; composto ≈ 7,18 % |
|  | 6.4 | (B) |
|  | 6.5 | Simples ≈ 1388,89; composto ≈ 1385,77 |
| 18 | 6.6 | A ≈ 10 863,74; B ≈ 10 842,72; a melhor é A |
|  | 6.7 | 7 anos (6,49) |
|  | 6.8 | Brutos 612,08; líquidos 440,70 |
|  | 6.9 | ≈ 93,65 €; ≈ 854,28 € |
|  | 6.10 | (a) 5635,46; (b) com m = 12: 5636,81 |

### Parte II: 11.º ano

**T7. Modelos de grafos**

| Pág. | Ex. | Solução |
| --- | --- | --- |
| 20 | 7.1 | Graus A 2, B 3, C 3, D 4, E 2, F 2; soma 16 = 2 × 8 |
|  | 7.2 | Não há circuito (B e C têm grau ímpar); há caminho de Euler: começa em B e acaba em C (ou vice-versa) |
|  | 7.3 | (B) 60 |
|  | 7.4 | P, Q, R, T, S, P = 4 + 5 + 13 + 14 + 24 = 60 |
|  | 7.5 | CF 2, DE 6, AB 7, AC 9, EF 9; custo 33 |
| 21 | 7.6 | Ótimo P, Q, S, T, R, P = 57 (12 circuitos); diferença 3 km, 5,3 % do ótimo |
|  | 7.7 | PQ 4, QR 5, RT 13, ST 14 e depois PS 24: 60 |
|  | 7.8 | Graus P 2, Q 3, R 3, S 2; caminho de Euler de Q a R, com peso 20; circuito repetindo QR: 22 |
|  | 7.9 | (a) V; (b) F; (c) F; (d) V |
|  | 7.10 | DE 3, CD 4, AC 5, BC 6; custo 18 mil € |

**T8. Modelos populacionais**

| Pág. | Ex. | Solução |
| --- | --- | --- |
| 23 | 8.1 | P(n) = 3200 + 45n; 3740; 18 anos (17,78) |
|  | 8.2 | P(t) = 2500 × 2ᵗ; 160 000 |
|  | 8.3 | ≈ 24 368; 17 anos (16,42) |
|  | 8.4 | (B) |
|  | 8.5 | (i) linear, P(n) = 100 + 50n; (ii) exponencial, P(n) = 100 × 1,5ⁿ |
| 24 | 8.6 | ≈ 33 242; 17 anos (16,98) |
|  | 8.7 | P(0) = 100; limite 800; P(10) ≈ 709; t ≈ 4,86 |
|  | 8.8 | P(t) ≈ 79,96 × 1,20ᵗ; P(6) ≈ 238,71 |
|  | 8.9 | 12 360; 12 731; 13 113; 13 506; 13 911; exponencial (+3 % ao ano) |
|  | 8.10 | (a) V; (b) V; (c) F; (d) V |

**T9. Probabilidades**

| Pág. | Ex. | Solução |
| --- | --- | --- |
| 26 | 9.1 | 26³ × 10² = 1 757 600 |
|  | 9.2 | (a) 120; (b) 2 × 4! = 48 |
|  | 9.3 | ¹⁰C₄ = 210; ⁶C₂ × ⁴C₂ = 90; P = 90/210 = 3/7 ≈ 0,43 |
|  | 9.4 | (A) |
|  | 9.5 | P(lê) = 0,5; P(mulher \| lê) = 60/150 = 0,4; P(lê \| homem) = 90/150 = 0,6; não são independentes (0,6 ≠ 0,5) |
| 27 | 9.6 | P(azul) = 0,5 × 0,6 + 0,5 × 0,2 = 0,4; P(urna A \| azul) = 0,3/0,4 = 0,75 |
|  | 9.7 | Soma 1; valor médio 1,7 |
|  | 9.8 | P(positivo) = 0,0582; P(doente \| positivo) ≈ 32,65 % |
|  | 9.9 | (a) probabilidade de a soma de dois dados ser 7: 6/36 ≈ 0,1667; (b) trocar sum(c) == 7 por sum(c) >= 10: também 6/36 ≈ 0,1667 |
|  | 9.10 | (a) V; (b) F; (c) V; (d) V |

**T10. Modelo Normal**

| Pág. | Ex. | Solução |
| --- | --- | --- |
| 29 | 10.1 | 0,68; 0,95; 0,025 |
|  | 10.2 | 0,1587; 0,0228; 0,8186 |
|  | 10.3 | Nota ≥ 10: 74,75 %; nota < 10: 25,25 % |
|  | 10.4 | (A) |
|  | 10.5 | 0,0668; cerca de 67 pacotes |
| 30 | 10.6 | ≈ 75,38 |
|  | 10.7 | Rita z = 1,5; Tiago z = 2; o Tiago foi melhor |
|  | 10.8 | 0,6827; 0,0228 |
|  | 10.9 | (a) P(154 < X < 186) com N(170, 8): 0,9545; (b) print(round(1 - d.cdf(178), 4)) dá 0,1587 |
|  | 10.10 | (a) V; (b) V; (c) F; (d) V |

**T11. Estatística inferencial**

| Pág. | Ex. | Solução |
| --- | --- | --- |
| 32 | 11.1 | (a) estatística; (b) parâmetro; (c) estatística |
|  | 11.2 | 24, 21 e 15 |
|  | 11.3 | n = 25: média 70 e desvio 3; n = 100: média 70 e desvio 1,5; maior n, menor variabilidade |
|  | 11.4 | (B) |
|  | 11.5 | p̂ = 0,3; E ≈ 0,0402; IC \]0,260; 0,340\[ |
| 33 | 11.6 | E = 0,294; IC \]7,906; 8,494\[ |
|  | 11.7 | 90 %: \]7,953; 8,447\[ (amplitude 0,493); 95 %: \]7,906; 8,494\[ (0,588); 99 %: \]7,814; 8,586\[ (0,773) |
|  | 11.8 | n ≥ 1067,1, logo 1068 |
|  | 11.9 | (a) IC a 95 % para a proporção 0,58 com n = 400: imprime 0,5316 e 0,6284; (b) com z = 2,576: 0,5164 e 0,6436 |
|  | 11.10 | (a) V; (b) F; (c) F; (d) V |

### Capítulo de exames

| Pág. | Ex. | Solução |
| --- | --- | --- |
| 34 | E1 | Votantes 10 300; abstenção 3700/14 000 ≈ 26,43 %; vence A com 32 % dos 10 000 votos nos candidatos: maioria relativa |
|  | E2 | Pluralidade: Z (45). Run-off: elimina Y e Z vence X por 70-30. Condorcet: Y (Y>X 60-40; Y>Z 55-45). Borda: X 170, Y 215, Z 215 (empate entre Y e Z). Os métodos dão vencedores diferentes |
|  | E3 | Hondt: A 4, B 2, C 1, D 1; A tem 4/8 = 50 % dos mandatos contra 12 000/28 000 ≈ 42,86 % dos votos |
|  | E4 | Divisor 1066,67; quotas 3,844; 2,531; 1,406; 1,219; Hamilton: \[4, 3, 1, 1\] |
| 35 | E5 | Média 17,9; mediana 15,5; s ≈ 9,18; Q1 12, Q3 22, AIQ 10; limites −3 e 37, logo 40 é atípico; média sem 40 ≈ 15,44 |
|  | E6 | y = 2,02x − 0,02; r ≈ 0,9991; y(8) ≈ 16,14 |
|  | E7 | SS 198; IRS 324; líquido 1278 €; recebe 71 % do bruto |
|  | E8 | Composto ≈ 6755,40; simples 6720; diferença ≈ 35,40 |
| 36 | E9 | (a) 12; (b) A-B-E-C-D-A = 5 + 7 + 14 + 15 + 18 = 59 km; (c) 5 + 13 + 15 + 14 + 10 = 57 km, melhor em 2 km; (d) AB 5, BE 7, BC 9, BD 13: 34 km |
|  | E10 | Modelo A: 2600; modelo B: ≈ 2960,49; 24 anos (23,45) |
|  | E11 | P(atraso) = 0,038; P(autocarro \| atraso) ≈ 0,79 |
|  | E12 | 0,0668; 0,6827; ≈ 76,45 |

### Prova modelo 1

| Pág. | Item | Solução |
| --- | --- | --- |
| 37 | 1 | (B) |
|  | 2 | (B) |
|  | 3 | (B) |
|  | 4 | (B) |
| 38 | 5 | (a) média 11; mediana 9,5; s ≈ 5,70; (b) Q1 7, Q3 13, AIQ 6, limites −2 e 22, logo 25 é atípico; (c) ≈ 9,44 |
|  | 6 | (a) y = −1,87x + 11,77; r ≈ −0,999; (b) y(6) = 0,55; (c) correlação negativa muito forte: por cada unidade a mais em x, y diminui cerca de 1,87 |
|  | 7 | (a) SS 181,50; IRS 247,50; líquido 1221 €; (b) 3378,49 €; juro 378,49 € |
| 39 | 8 | (a) 12; (b) A-B-C-D-E-A = 8 + 6 + 11 + 21 + 14 = 60 km; (c) 16 + 11 + 6 + 7 + 14 = 54 km, diferença 6 km ≈ 11,11 %; (d) BC 6, BE 7, AB 8, CD 11: 32 km |
|  | 9 | (a) 2300; (b) 1001/2300 ≈ 0,435; (c) P(B) = 0,355; P(A \| B) ≈ 0,620 |
|  | 10 | (a) ≈ 0,048; (b) ≈ 0,048; (c) ≈ 519,74 g; (d) \]494,66; 500,54\[ g; sim, 500 está no intervalo |
| 40 | 11 | Pluralidade: A (40). Borda: A 195, B 235, C 170, logo B. Run-off: elimina C e B vence A por 60-40. Condorcet: B (B>A 60-40; B>C 75-25) |
|  | 12 | Hondt: \[4, 3, 0\]; Hamilton: \[3, 3, 1\] (quotas 3,50; 2,85; 0,65); Hondt favorece as listas maiores e a lista C fica sem lugar |
|  | 13 | 10 anos: linear 4200; exponencial ≈ 4031,75; o exponencial passa a ser maior ao fim de 20 anos (5418,33 contra 5400) |
|  | 14 | p̂ = 0,375; E ≈ 0,0398; \]0,335; 0,415\[: com 90 % de confiança, a proporção de apoiantes está entre 33,5 % e 41,5 % |

### Prova modelo 2

| Pág. | Item | Solução |
| --- | --- | --- |
| 41 | 1 | (C) |
|  | 2 | (A) |
|  | 3 | (D) |
|  | 4 | (B) |
| 42 | 5 | (a) 12 %; 24 %; 36 %; 20 %; 8 %; (b) média 1,88; mediana 2; moda 2; s ≈ 1,13; (c) 64 % |
|  | 6 | (a) y = 2,85x + 9,3; r ≈ 0,988; (b) y(12) = 43,5, pouco fiável por ser extrapolação (os dados vão de x = 2 a x = 10) |
|  | 7 | (a) 98,40 €; (b) 100 €; (c) juro simples 300 €; composto ≈ 2813,77 € |
| 43 | 8 | (a) A 2, B 3, C 3, D 2: são dois os vértices de grau ímpar, logo há caminho de Euler (de B a C) mas não circuito; (b) B-A-C-B-D-C: 4 + 5 + 3 + 6 + 7 = 25 km; (c) BC 3, AB 4, BD 6: 13 km |
|  | 9 | (a) soma 1; valor médio 2,4; P(X ≥ 3) = 0,5; (b) 5/36 ≈ 0,139; (c) P(A ∪ B) = 0,7; são independentes (0,4 × 0,5 = 0,2) |
|  | 10 | (a) ≈ 0,789; (b) ≈ 59,75; (c) p̂ = 0,45; \]0,410; 0,490\[ |
| 44 | 11 | Pluralidade: X (45). Borda: X 190, Y 220, Z 190, logo Y. Run-off: elimina Z e Y vence X por 55-45. Condorcet: Y (Y>X 55-45; Y>Z 65-35) |
|  | 12 | Hondt: \[3, 2, 1\]; Hamilton: \[2, 2, 2\] (quotas 2,45; 1,98; 1,57); Hondt favorece a lista maior |
|  | 13 | P(0) = 100; P(4) ≈ 450,85; limite 1000; t = 2 ln 9 ≈ 4,39 anos |
|  | 14 | (a) 30, 28 e 22; (b) 95 %: \]70,04; 73,96\[; 99 %: \]69,42; 74,58\[ |
