#!/usr/bin/env python3
"""Conta linhas com código Java/Kotlin em arquivos rastreados pelo Git nas worktrees neon."""
import argparse
import subprocess
from pathlib import Path

from pygments.lexers.jvm import JavaLexer, KotlinLexer
from pygments.token import Comment

ROOT = Path(__file__).resolve().parents[2]
PROJECTS = {
    "SeriesGuide": "neon-SeriesGuide",
    "AntennaPod": "neon-AntennaPod",
    "nextcloud-android": "neon-nextcloud-android",
    "Signal-Android": "neon-Signal-Android",
}


def code_lines(path: Path, lexer) -> int:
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


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--project",
        choices=list(PROJECTS.keys()),
        help="Contar apenas o projeto especificado",
    )
    args = parser.parse_args()

    selected = [args.project] if args.project else list(PROJECTS.keys())
    print("projeto,java,kotlin")
    for project in selected:
        repo = ROOT / "repositorios" / PROJECTS[project]
        tracked = subprocess.check_output(
            ["git", "-C", str(repo), "ls-files", "-z", "--", "*.java", "*.kt"]
        ).decode("utf-8").split("\0")
        counts = {".java": 0, ".kt": 0}
        for name in filter(None, tracked):
            path = repo / name
            lexer = JavaLexer(ensurenl=False) if path.suffix == ".java" else KotlinLexer(ensurenl=False)
            counts[path.suffix] += code_lines(path, lexer)
        print(f"{project},{counts['.java']},{counts['.kt']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
