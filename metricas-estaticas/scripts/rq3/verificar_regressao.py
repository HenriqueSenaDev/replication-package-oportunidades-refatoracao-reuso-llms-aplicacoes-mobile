"""Compara o resumo reproduzido com as seis linhas validadas do Claude."""

import argparse
import csv
from pathlib import Path


def ler(caminho):
    with caminho.open(encoding="utf-8-sig", newline="") as arquivo:
        linhas = list(csv.DictReader(arquivo))
    por_chave = {(linha["projeto"], linha["métrica"]): linha for linha in linhas}
    if len(por_chave) != len(linhas):
        raise ValueError(f"Chaves de projeto e métrica duplicadas em {caminho}")
    return por_chave


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("resumo", type=Path)
    args = parser.parse_args()
    esperado = ler(Path(__file__).with_name("claude-referencia.csv"))
    obtido = ler(args.resumo)
    if esperado.keys() != obtido.keys():
        parser.exit(1, f"Conjunto de chaves divergente: {esperado.keys() ^ obtido.keys()}\n")
    divergencias = [f"{chave}: esperado {linha}, obtido {obtido[chave]}"
                   for chave, linha in esperado.items() if linha != obtido[chave]]
    if divergencias:
        parser.exit(1, "\n".join(divergencias) + "\n")
    print(f"Claude: {len(esperado)} combinações idênticas em todas as colunas.")


if __name__ == "__main__":
    main()
