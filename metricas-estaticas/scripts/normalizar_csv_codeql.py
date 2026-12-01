#!/usr/bin/env python3
"""Write a CodeQL CSV copy with absolute repository paths made relative.

Usage: python3 scripts/normalizar_csv_codeql.py REPOSITORY INPUT.csv OUTPUT.csv
The input is never modified. Absolute paths outside REPOSITORY are rejected.
"""
from __future__ import annotations

import argparse
import csv
from pathlib import Path


def normalize_file(value: str, repository: Path) -> str:
    if not value:
        return value

    path = Path(value)
    resolved = path.resolve() if path.is_absolute() else (repository / path).resolve()
    try:
        return resolved.relative_to(repository).as_posix()
    except ValueError as error:
        raise ValueError(f"arquivo fora do repositório: {value}") from error


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repository", type=Path, help="raiz do repositório")
    parser.add_argument("input_csv", type=Path, help="CSV CodeQL original")
    parser.add_argument("output_csv", type=Path, help="novo CSV de saída")
    parser.add_argument("--column", default="arquivo", help="coluna de caminho (padrão: arquivo)")
    args = parser.parse_args()

    repository = args.repository.resolve(strict=True)
    input_csv = args.input_csv.resolve(strict=True)
    output_csv = args.output_csv.resolve()
    if input_csv == output_csv:
        parser.error("o arquivo de saída precisa ser diferente do original")

    try:
        with input_csv.open("r", encoding="utf-8-sig", newline="") as source:
            reader = csv.DictReader(source)
            if reader.fieldnames is None or args.column not in reader.fieldnames:
                parser.error(f"CSV sem a coluna {args.column!r}")
            rows = list(reader)

        for row in rows:
            row[args.column] = normalize_file(row.get(args.column, ""), repository)

        output_csv.parent.mkdir(parents=True, exist_ok=True)
        with output_csv.open("w", encoding="utf-8", newline="") as target:
            writer = csv.DictWriter(target, fieldnames=reader.fieldnames, lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
    except (OSError, UnicodeError, csv.Error, ValueError) as error:
        parser.error(str(error))

    print(f"CSV normalizado salvo em: {output_csv}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
