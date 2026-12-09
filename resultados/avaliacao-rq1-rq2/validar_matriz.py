"""Validate the initial RQ1/RQ2 review matrix without writing to it."""
import argparse
from collections import Counter
import csv
from pathlib import Path
import re


COLUMNS = (
    "modelo aplicativo commit_original commit_pos numero_intervencao "
    "problema_original objetivo_reuso pratica_declarada padrao_gof_declarado "
    "arquivos_simbolos consumidores_identificados classificacao_estrutural "
    "ressalvas_auditoria decisao_avaliador pratica_validada padrao_gof_validado "
    "justificativa_avaliador"
).split()
APPS = ("AntennaPod", "SeriesGuide", "Nextcloud Android", "Signal Android")
MODELS = ("Claude Opus 5.5", "GPT-6.1 Sol Extra High", "Gemini 4 Neon High")
COUNTS = ((9, 11, 11, 9), (8, 6, 10, 8), (20, 19, 19, 19))
REQUIRED_NOTES = {
    (MODELS[0], APPS[1], "6"): ("sete propriedades", "oito declarações"),
    (MODELS[2], APPS[0], "13"): ("sete telas", "três chamam loadasync"),
    (MODELS[2], APPS[3], "3"): ("cinco migrações", "columnexists", "v265", "redundante"),
    (MODELS[2], APPS[3], "5"): ("sete chamadas", "seis declaradas"),
    (MODELS[2], APPS[2], "14"): ("falha de compilação", "trashbinlistadapter", "interface kotlin"),
}
PARTIAL_KEYS = set(REQUIRED_NOTES) - {(MODELS[2], APPS[2], "14")}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def validate(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        require(reader.fieldnames == COLUMNS, "Cabeçalho diferente das 17 colunas esperadas.")
        rows = list(reader)

    require(len(rows) == 149, f"Esperados 149 registros, encontrados {len(rows)}.")
    expected_keys = {
        (model, app, str(number))
        for model, counts in zip(MODELS, COUNTS)
        for app, count in zip(APPS, counts)
        for number in range(1, count + 1)
    }
    observed = {}
    revisions = {}
    for line, row in enumerate(rows, 2):
        require(None not in row and all(v is not None for v in row.values()),
                f"Linha {line}: quantidade inválida de células.")
        require(all(row[col].strip() for col in COLUMNS[:5]),
                f"Linha {line}: identificação incompleta.")
        key = tuple(row[col] for col in ("modelo", "aplicativo", "numero_intervencao"))
        require(key not in observed, f"Linha {line}: chave repetida {key}.")
        observed[key] = row
        shas = (row["commit_original"], row["commit_pos"])
        require(all(re.fullmatch(r"[0-9a-f]{40}", sha) for sha in shas) and shas[0] != shas[1],
                f"Linha {line}: SHAs inválidos.")
        require(revisions.setdefault(key[:2], shas) == shas,
                f"Linha {line}: revisões inconsistentes dentro de {key[:2]}.")
        require(all(row[col] == "" for col in COLUMNS[-4:]),
                f"Linha {line}: campo humano preenchido.")
    require(observed.keys() == expected_keys, "Distribuição ou numeração das intervenções incorreta.")
    classifications = Counter(row["classificacao_estrutural"] for row in rows)
    require(classifications == {"confirmada": 145, "parcialmente confirmada": 4},
            f"Classificações inesperadas: {dict(classifications)}.")
    require({key for key, row in observed.items()
             if row["classificacao_estrutural"] == "parcialmente confirmada"} == PARTIAL_KEYS,
            "Classificação parcial atribuída a intervenções diferentes das quatro auditadas.")
    for key, fragments in REQUIRED_NOTES.items():
        require(all(fragment in observed[key]["ressalvas_auditoria"].casefold()
                    for fragment in fragments), f"Ressalva obrigatória ausente ou incompleta: {key}.")
    return Counter(row["modelo"] for row in rows), classifications


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path, nargs="?",
                        default=Path(__file__).with_name("matriz-intervencoes.csv"))
    try:
        models, classifications = validate(parser.parse_args().csv)
    except (OSError, csv.Error, ValueError) as exc:
        parser.exit(1, f"Matriz inválida: {exc}\n")
    print("149 registros, 149 chaves únicas, cinco ressalvas e campos humanos vazios.")
    print(dict(models))
    print(dict(classifications))


if __name__ == "__main__":
    main()
