"""Export the RQ3 Git comparisons without using either checkout's working files."""
import argparse
import json
import subprocess
from pathlib import Path

from configuracao_rq3 import CLAUDE, ler_configuracao


def export(repo, before, after):
    def git(*args):
        return subprocess.check_output(["git", "-C", str(repo), *args])

    check = "--absolute-git-dir" if git("rev-parse", "--is-bare-repository").strip() == b"true" else "--show-toplevel"
    if Path(git("rev-parse", check).decode().strip()).resolve() != repo.resolve():
        raise ValueError(f"Clone incorreto: {repo}")
    for commit in (before, after):
        if git("cat-file", "-t", commit).strip() != b"commit":
            raise ValueError(f"Objeto Git não é um commit: {commit}")
    parents = [line.split()[1] for line in git("cat-file", "-p", after).decode().split("\n\n", 1)[0].splitlines()
               if line.startswith("parent ")]
    if parents != [before]:
        raise ValueError(f"O baseline não é o pai imediato de {after}: {parents}")
    options = ("--no-ext-diff", "--no-textconv", "--find-renames=50%", "--ignore-cr-at-eol")
    diff = git("diff", *options, "--name-status", "-z", before, after)
    items = iter(diff.decode().split("\0")[:-1])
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
    cli.add_argument("--config", type=Path, default=CLAUDE)
    args = cli.parse_args()
    projects = ler_configuracao(args.config)["projetos"]
    results = {project: export(args.repositorios / config["clone"], config["antes"], config["depois"])
               for project, config in projects.items()}
    with args.saida.open("x", encoding="utf-8") as target:
        json.dump(results, target, ensure_ascii=False)
