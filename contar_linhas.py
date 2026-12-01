#!/usr/bin/env python3
"""Conta linhas com código Java/Kotlin em arquivos rastreados pelo Git."""
import subprocess
from pathlib import Path

from pygments.lexers.jvm import JavaLexer, KotlinLexer
from pygments.token import Comment

ROOT = Path(__file__).resolve().parent
PROJECTS = ("SeriesGuide", "AntennaPod", "nextcloud-android", "Signal-Android")


def code_lines(path, lexer):
    text = path.read_text(encoding="utf-8", errors="replace")
    # O lexer informa a categoria de cada fragmento, preservando as quebras.
    flags = [False] * len(text.splitlines())
    line = 0
    for token, value in lexer.get_tokens(text):
        for part in value.splitlines(keepends=True):
            if line < len(flags) and token not in Comment and part.strip():
                flags[line] = True
            line += part.count("\n")
    return sum(flags)


print("projeto,java,kotlin")
for project in PROJECTS:
    repo = ROOT / "repositorios" / project
    tracked = subprocess.check_output(
        ["git", "-C", str(repo), "ls-files", "-z", "--", "*.java", "*.kt"]
    ).decode("utf-8").split("\0")
    counts = {".java": 0, ".kt": 0}
    for name in filter(None, tracked):
        path = repo / name
        lexer = JavaLexer(ensurenl=False) if path.suffix == ".java" else KotlinLexer(ensurenl=False)
        counts[path.suffix] += code_lines(path, lexer)
    print(f"{project},{counts['.java']},{counts['.kt']}")
