"""Gera as duas figuras da RQ3 a partir do resumo CSV publicado."""

import argparse
import csv
from pathlib import Path

from matplotlib import pyplot as plt
from matplotlib.patches import Patch
from matplotlib.ticker import MaxNLocator, PercentFormatter


METRICAS = {
    "complexidade": "Complexidade",
    "acoplamento_total": "Acoplamento total",
    "acoplamento_codigo_fonte": "Acoplamento a código-fonte",
}
CORES = {
    "redução": "#94BBD1",
    "manutenção": "#E1E5EA",
    "aumento": "#EAB48E",
}


def desenhar_figuras(resumo, destino):
    dados = {(r["métrica"], r["projeto"]): r for r in resumo}
    projetos = list(dict.fromkeys(r["projeto"] for r in resumo))
    if not projetos:
        return
    passo = len(projetos) + 1
    posicoes = [g * passo + i for g in range(len(METRICAS)) for i in range(1, passo)]
    escala = max((abs(int(r["delta_líquido"])) for r in resumo
                  if r["comparáveis"] and r["delta_líquido"] not in ("", None)), default=0)
    limite = max(5, escala * 1.3)
    with plt.rc_context({
        "font.family": "DejaVu Sans", "font.size": 8, "pdf.fonttype": 42,
        "text.color": "#172334", "axes.labelcolor": "#172334",
    }):
        for liquida in (False, True):
            fig, ax = plt.subplots(figsize=(3.33, max(2.45, .35 * (len(posicoes) + 3))))
            fig.subplots_adjust(left=.24, right=.88, top=.86, bottom=.16)
            ax.set_ylim(posicoes[-1] + .48, -.65)
            ax.set_xlim((-limite, limite) if liquida else (0, 100))
            ax.set_axisbelow(True)
            ax.grid(axis="x", color="#E5E9EF", linewidth=.55)
            ax.spines[["top", "left", "right"]].set_visible(False)
            ax.spines["bottom"].set_color("#98A4B3")
            ax.set_yticks(posicoes, [p.capitalize() for p in projetos] * len(METRICAS))
            ax.tick_params(axis="y", length=0, pad=5, labelsize=7.5)
            ax.tick_params(axis="x", length=2, labelsize=7.5)
            if liquida:
                ax.axvline(0, color="#526175", linewidth=.8)
                ax.xaxis.set_major_locator(MaxNLocator(nbins=6, integer=True, symmetric=True))
                ax.set_xlabel("Variação líquida (pós − pré), em pontos")
            else:
                ax.set_xticks(range(0, 101, 25))
                ax.xaxis.set_major_formatter(PercentFormatter(xmax=100))
                ax.set_xlabel("Pares comparáveis (%)")

            for grupo, (metrica, rotulo) in enumerate(METRICAS.items()):
                topo = grupo * passo
                ax.text(-.34, topo, rotulo, transform=ax.get_yaxis_transform(),
                        va="center", fontweight="bold")
                for indice, projeto in enumerate(projetos, start=1):
                    y = topo + indice
                    linha = dados.get((metrica, projeto))
                    if not linha or not int(linha["comparáveis"]):
                        ax.text(.5, y, "Sem pares comparáveis", transform=ax.get_yaxis_transform(),
                                ha="center", va="center", fontsize=7)
                        if linha and not liquida:
                            ax.text(102.5, y, "n=0", va="center", fontsize=7)
                        continue
                    if liquida:
                        delta = int(linha["delta_líquido"])
                        lado = 1 if delta >= 0 else -1
                        cor = CORES["aumento" if delta > 0 else "redução"]
                        ax.barh(y, delta, height=.57, color=cor)
                        valor = f"{delta:+d}".replace("-", "−") if delta else "0"
                        ax.text(delta + lado * limite * .04, y, valor, va="center",
                                ha="left" if lado > 0 else "right", fontweight="bold")
                    else:
                        total = int(linha["comparáveis"])
                        inicio = 0
                        for chave, cor in CORES.items():
                            contagem = int(linha[chave])
                            if not contagem:
                                continue
                            largura = 100 * contagem / total
                            ax.barh(y, largura, left=inicio, height=.68, color=cor)
                            ax.text(inicio + largura / 2, y, str(contagem),
                                    ha="center", va="center", fontsize=7)
                            inicio += largura
                        ax.text(102.5, y, f"n={total}", va="center", fontsize=7)

            legenda = [("redução", "Redução"), ("manutenção", "Sem alteração"),
                       ("aumento", "Aumento")]
            if liquida:
                legenda = [legenda[0], legenda[2]]
            fig.legend(handles=[Patch(color=CORES[chave], label=rotulo)
                                for chave, rotulo in legenda],
                       loc="upper center", bbox_to_anchor=(.5, .99), ncols=len(legenda),
                       frameon=False, handlelength=1, columnspacing=1.2)
            nome = "variacao-liquida.pdf" if liquida else "direcao-variacoes.pdf"
            fig.savefig(destino / nome)
            plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("resumo", type=Path)
    args = parser.parse_args()
    with args.resumo.open(encoding="utf-8-sig", newline="") as arquivo:
        desenhar_figuras(list(csv.DictReader(arquivo)), args.resumo.parent)


if __name__ == "__main__":
    main()
