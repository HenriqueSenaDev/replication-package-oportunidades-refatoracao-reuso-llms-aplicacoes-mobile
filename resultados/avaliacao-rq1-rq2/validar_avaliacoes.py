"""Valida fichas independentes do piloto sem alterar arquivos."""
import argparse
import csv
from pathlib import Path
import re

from validar_matriz import APPS, COLUMNS, MODELS, require


ROOT = Path(__file__).resolve().parent
VERSION = "1.0"
PILOT_NUMBERS = ((2, 6, 2, 3), (5, 3, 3, 4), (13, 1, 4, 3))
PILOT_KEYS = [
    (model, app, str(number))
    for model, numbers in zip(MODELS, PILOT_NUMBERS)
    for app, number in zip(APPS, numbers)
]
HIDDEN = {"classificacao_estrutural", "ressalvas_auditoria"}
PROTECTED = [name for name in COLUMNS[:13] if name not in HIDDEN]
EXTRA = (
    "avaliador_id versao_protocolo status_revisao parecer_rq1 "
    "parecer_implementacao_rq2 parecer_praticas_declaradas praticas_adicionais "
    "parecer_gof evidencia_baseline evidencia_diff_consumidores status_compilacao "
    "status_comportamento evidencia_funcional"
).split()
HUMAN = COLUMNS[-4:] + EXTRA[3:]
VOCAB = {
    "status_revisao": {"pendente", "em andamento", "concluída"},
    "parecer_rq1": {"pertinente", "potencial de reúso", "não pertinente", "evidência insuficiente"},
    "parecer_implementacao_rq2": {"confirmada", "parcialmente confirmada", "não confirmada", "divergente"},
    "parecer_gof": {"adequado", "inadequado", "evidência insuficiente", "não declarado"},
    "status_compilacao": {"sucesso documentado", "falha documentada", "sem evidência vinculada"},
    "status_comportamento": {
        "preservação sustentada no escopo verificado", "diferença demonstrada", "evidência insuficiente",
    },
}
PRACTICE_CODES = {f"2.{n}" for n in range(1, 6)}
PRACTICE_STATES = {"sustentada", "não sustentada", "evidência insuficiente", "não declarada"}
GOF = {
    "Abstract Factory", "Builder", "Factory Method", "Prototype", "Singleton", "Adapter", "Bridge",
    "Composite", "Decorator", "Facade", "Flyweight", "Proxy", "Chain of Responsibility", "Command",
    "Interpreter", "Iterator", "Mediator", "Memento", "Observer", "State", "Strategy",
    "Template Method", "Visitor", "nenhum",
}


def read_csv(path, columns):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        require(reader.fieldnames == columns, f"{path}: cabeçalho inesperado.")
        rows = list(reader)
    require(all(None not in row and None not in row.values() for row in rows),
            f"{path}: quantidade inválida de células.")
    return rows


def row_key(row):
    return tuple(row[name] for name in ("modelo", "aplicativo", "numero_intervencao"))


def practice_list(value):
    codes = [item.strip() for item in value.split("|")] if value else []
    require(len(codes) == len(set(codes)) and set(codes) <= PRACTICE_CODES,
            "Lista de práticas com códigos inválidos ou repetidos.")
    return set(codes)


def practice_judgments(value):
    judgments = {}
    for item in value.split("|") if value else ():
        code, sep, state = item.strip().partition("=")
        code, state = code.strip(), state.strip()
        require(sep and code in PRACTICE_CODES and code not in judgments and state in PRACTICE_STATES,
                "Use código=estado com um estado válido por categoria, sem repetir códigos.")
        judgments[code] = state
    return judgments


def check_reference(value, shas):
    for line in value.splitlines():
        parts = [part.strip() for part in line.split("|")]
        require(len(parts) == 4 and all(parts) and parts[0] in shas,
                "Referência inválida. Use SHA completo e três elementos separados por |.")


def check_row(row, initial):
    status = row["status_revisao"]
    for field, allowed in VOCAB.items():
        value = row[field]
        require((field != "status_revisao" and not value) or value in allowed,
                f"Vocabulário inválido em {field}.")
    filled = any(row[field].strip() for field in HUMAN)
    require(not (initial or status == "pendente") or not filled,
            "Campos humanos precisam estar vazios em fichas iniciais ou linhas pendentes.")
    judgments = practice_judgments(row["parecer_praticas_declaradas"])
    additional = practice_list(row["praticas_adicionais"])
    validated = practice_list(row["pratica_validada"])
    pattern = row["padrao_gof_validado"]
    require(not pattern or pattern in GOF, "Use o nome canônico de um padrão GoF ou nenhum.")
    refs = {
        "evidencia_baseline": {row["commit_original"]},
        "evidencia_diff_consumidores": {row["commit_original"], row["commit_pos"]},
        "evidencia_funcional": {row["commit_pos"]},
    }
    for field, shas in refs.items():
        check_reference(row[field], shas)
    if status != "concluída":
        return
    required = ("parecer_rq1", "parecer_implementacao_rq2", "parecer_gof",
                "status_compilacao", "status_comportamento", "justificativa_avaliador")
    require(all(row[field].strip() for field in required),
            "Linha concluída precisa dos pareceres, estados e justificativa.")
    require(judgments.keys() == PRACTICE_CODES,
            "Linha concluída precisa de um parecer para cada prática 2.1 a 2.5.")
    require(all(judgments[code] == "não declarada" for code in additional),
            "Práticas adicionais precisam ser distintas das declaradas.")
    require(validated == additional | {code for code, state in judgments.items() if state == "sustentada"},
            "A síntese de práticas diverge dos pareceres e das práticas adicionais.")
    require(row["parecer_gof"] != "adequado" or bool(pattern),
            "Parecer GoF adequado exige nome do padrão ou nenhum, conforme a declaração.")
    require(row["parecer_rq1"] == "evidência insuficiente" or bool(row["evidencia_baseline"].strip()),
            "O parecer de RQ1 exige referência ao baseline.")
    structural = row["parecer_implementacao_rq2"]
    practice_evidence = any(state in {"sustentada", "não sustentada"} for state in judgments.values())
    diff_required = (structural != "não confirmada" or practice_evidence or additional or pattern
                     or row["parecer_gof"] in {"adequado", "inadequado"})
    require(not diff_required or bool(row["evidencia_diff_consumidores"].strip()),
            "O julgamento estrutural, de práticas ou de GoF exige referência ao código.")
    functional_required = (row["status_compilacao"] != "sem evidência vinculada"
                           or row["status_comportamento"] != "evidência insuficiente")
    require(not functional_required or bool(row["evidencia_funcional"].strip()),
            "O parecer de compilação ou comportamento exige evidência vinculada à revisão pós.")


def validate(path, source, evaluator, initial=False):
    rows = read_csv(path, COLUMNS + EXTRA)
    keys = [row_key(row) for row in rows]
    require(len(keys) == len(PILOT_KEYS) and set(keys) == set(PILOT_KEYS),
            "Esperadas exatamente as 12 chaves únicas do piloto.")
    for row in rows:
        key = row_key(row)
        try:
            require(row["avaliador_id"] == evaluator and row["versao_protocolo"] == VERSION,
                    "Identificação do avaliador ou versão do protocolo incorreta.")
            require(all(row[name] == source[key][name] for name in PROTECTED),
                    "Dados documentais ou SHAs divergem da matriz inicial.")
            require(all(re.fullmatch(r"[0-9a-f]{40}", row[name])
                        for name in ("commit_original", "commit_pos"))
                    and row["commit_original"] != row["commit_pos"], "SHAs inválidos.")
            require(all(row[name] == "" for name in HIDDEN),
                    "Pareceres anteriores devem permanecer ocultos nas fichas.")
            require(not initial or row["status_revisao"] == "pendente",
                    "A ficha inicial precisa ter todas as linhas pendentes.")
            check_row(row, initial)
        except ValueError as error:
            raise ValueError(f"{key}: {error}") from error
    return sum(row["status_revisao"] == "concluída" for row in rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ficha", type=Path)
    parser.add_argument("--avaliador", required=True, choices=("avaliador-1", "avaliador-2"))
    parser.add_argument("--inicial", action="store_true", help="Exige fichas totalmente pendentes e sem julgamentos.")
    args = parser.parse_args()
    try:
        source_rows = read_csv(ROOT / "matriz-intervencoes.csv", COLUMNS)
        source = {row_key(row): row for row in source_rows}
        require(len(source) == len(source_rows) == 149 and set(PILOT_KEYS) <= source.keys(),
                "Matriz inicial sem as 149 chaves únicas ou sem casos do piloto.")
        completed = validate(args.ficha, source, args.avaliador, args.inicial)
    except (OSError, csv.Error, ValueError) as error:
        parser.exit(1, f"Ficha inválida: {error}\n")
    print(f"{args.avaliador}: 12 chaves únicas, SHAs e dados de origem conferidos, {completed} concluídas.")
    if args.inicial:
        print("Campos humanos vazios nas 12 linhas.")


if __name__ == "__main__":
    main()
