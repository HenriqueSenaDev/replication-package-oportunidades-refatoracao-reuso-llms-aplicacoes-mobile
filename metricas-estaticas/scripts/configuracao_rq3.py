"""Configuração compartilhada da exportação Git e da análise local da RQ3."""

import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
CLAUDE = Path(__file__).with_name("rq3") / "claude.json"


def ler_configuracao(caminho):
    return json.loads(caminho.read_text(encoding="utf-8"))
