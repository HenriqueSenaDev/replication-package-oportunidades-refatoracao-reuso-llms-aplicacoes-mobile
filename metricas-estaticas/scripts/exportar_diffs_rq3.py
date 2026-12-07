"""Export the RQ3 Git comparisons without using either checkout's working files."""
import argparse
import json
import subprocess
from pathlib import Path

PROJECTS = (
    ("nextcloud", "nextcloud-claude-opus-5.5",
     "846e22f76c10b2b156c5f9f3145d8643b85dbc79", "d3432835b10a2a597989d7dc67b57611c3eb0ca7"),
    ("signal", "Signal-Android-claude-opus-5.5",
     "2dd57038758b7630c028dcfd5eaf4e27acc0b11a", "2404e3769584de985a6e17e17c6ad8529daf9e2d"),
)


def export(repo, before, after):
    def git(*args):
        return subprocess.check_output(["git", "-C", str(repo), *args])

    if Path(git("rev-parse", "--show-toplevel").decode().strip()).resolve() != repo.resolve():
        raise ValueError(f"Clone incorreto: {repo}")
    parents = [line.split()[1] for line in git("cat-file", "-p", after).decode().split("\n\n", 1)[0].splitlines()
               if line.startswith("parent ")]
    if parents != [before]:
        raise ValueError(f"O baseline não é o pai imediato de {after}: {parents}")
    options = ("--no-ext-diff", "--no-textconv", "--find-renames=50%", "--ignore-cr-at-eol")
    items = iter(git("diff", *options, "--name-status", "-z", before, after).decode().rstrip("\0").split("\0"))
    files = []
    for status in items:
        path = next(items)
        old = None if status == "A" else path
        new = next(items) if status.startswith(("R", "C")) else None if status == "D" else path
        if not any(p and Path(p).suffix in {".java", ".kt"} for p in (old, new)):
            continue
        files.append({
            "status": status, "old": old, "new": new,
            "old_text": git("show", f"{before}:{old}").decode("utf-8") if old else None,
            "new_text": git("show", f"{after}:{new}").decode("utf-8") if new else None,
        })
    return {"before": before, "after": after, "parents": parents, "files": files}


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("repositorios", type=Path)
    cli.add_argument("saida", type=Path)
    args = cli.parse_args()
    results = {project: export(args.repositorios / clone, before, after) for project, clone, before, after in PROJECTS}
    with args.saida.open("x", encoding="utf-8") as target:
        json.dump(results, target, ensure_ascii=False)
