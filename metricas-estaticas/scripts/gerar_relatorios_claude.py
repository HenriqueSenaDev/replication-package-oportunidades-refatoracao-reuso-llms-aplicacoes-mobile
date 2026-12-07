"""Publica em PDF os relatórios Markdown existentes do Claude Opus 5.5."""

from html import escape, unescape
from os.path import relpath
from pathlib import Path
import re
from urllib.parse import quote, urlsplit

from markdown import markdown
import pymupdf


MODELO = (
    Path(__file__).resolve().parents[2] / "resultados/pos-refatoracao/CLAUDE-OPUS-5.5"
)
CSS = """
body { font-family: serif; font-size: 10.5pt; color: #172334; line-height: 1.28; }
h1, h2 { font-family: sans-serif; color: #183954; }
h1 { font-size: 20pt; margin: 0 0 14pt; }
h2 { font-size: 13pt; margin: 14pt 0 6pt; }
p, ul { margin: 0 0 8pt; }
li { margin-bottom: 4pt; }
table { width: 100%; border-collapse: collapse; font-size: 9pt; margin: 5pt 0 12pt; }
th, td { border: 1px solid #c6d1db; padding: 4pt; }
th { color: #183954; border-bottom: 1.5pt solid #8c9dae; }
code { font-size: 8pt; }
a { color: #215c83; }
"""


def publicar(origem, destino):
    texto = origem.read_text(encoding="utf-8")
    html = markdown(texto, extensions=["tables"])
    # Resolve os links a partir do diretório em que o leitor abrirá o PDF.
    def ajustar_link(match):
        href = unescape(match[1])
        partes = urlsplit(href)
        if partes.scheme or partes.netloc or not partes.path:
            return match[0]
        relativo = relpath(origem.parent / partes.path, destino.parent)
        href = partes._replace(path=quote(Path(relativo).as_posix())).geturl()
        return f'href="{escape(href, quote=True)}"'

    html = re.sub(r'href="([^"]+)"', ajustar_link, html)
    pagina = pymupdf.paper_rect("a4")
    area = pagina + (48, 48, -48, -49)
    story = pymupdf.Story(html, user_css=CSS)
    with story.write_with_links(lambda *_: (pagina, area, None)) as pdf:
        pdf.set_metadata({
            "title": texto.splitlines()[0].removeprefix("# "),
            "subject": "Claude Opus 5.5 — análise estática pós-refatoração",
        })
        for i, folha in enumerate(pdf, start=1):
            folha.draw_line((48, pagina.height - 39), (pagina.width - 48, pagina.height - 39),
                            color=(.75, .79, .83), width=.5)
            folha.insert_text((48, pagina.height - 24), "Claude Opus 5.5", fontsize=8)
            folha.insert_text((pagina.width - 75, pagina.height - 24),
                              f"{i}/{len(pdf)}", fontsize=8)
        pdf.save(destino, garbage=4, deflate=True)


def main():
    for projeto in ("nextcloud", "signal", "rq3"):
        pasta = MODELO / "comparacao" / projeto
        origem = pasta / "relatorio.md"
        if projeto == "rq3":
            origem = MODELO / "metricas-estaticas/auditoria-rq3/README.md"
        publicar(origem, pasta / "relatorio.pdf")


if __name__ == "__main__":
    main()
