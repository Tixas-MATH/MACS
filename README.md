# Sebentas de preparação para exame (MACS 835 e Matemática B 735)

Cada pasta contém:
- `book.md` – o conteúdo (Markdown); edita aqui o texto e os exercícios.
- `print.css` – o estilo de impressão (A4, 2 colunas nos exercícios, rodapé com número de página).
- `build.py` – gera `sebenta.pdf`: converte o Markdown em HTML, imprime com Chromium e
  calcula as páginas reais (índice, plano e soluções) em várias passagens.

## Como correr
```bash
pip install -r requirements.txt
playwright install chromium
sudo apt-get install poppler-utils fonts-liberation   # pdftotext e tipo de letra
python macs/build.py      # -> macs/sebenta.pdf
python mat-b/build.py     # -> mat-b/sebenta.pdf
```
Em cada push, o GitHub Actions (`.github/workflows/build.yml`) gera os dois PDF
e disponibiliza-os como artefacto da execução.

## Convenções do `book.md`
- `## Parte ...`, `### Tn. Título (sessões a e b)`, exercícios `**n.m.**`, exame `**En.**`, provas `**n.**`.
- Nas soluções, a coluna `Pág.` é recalculada automaticamente (só aparece quando muda).
