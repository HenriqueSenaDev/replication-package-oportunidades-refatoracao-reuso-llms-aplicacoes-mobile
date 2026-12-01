#!/usr/bin/env python3
"""Compare tracked Java/Kotlin sources with paths recorded in a CodeQL src.zip.

Usage: python3 scripts/auditar_cobertura_codeql.py REPOSITORY DATABASE/src.zip
This is a source-list comparison, not proof of successful semantic extraction.
Missing files are reported for review; they are not automatically treated as errors.
"""
from __future__ import annotations

import argparse
import subprocess
import zipfile
from collections import defaultdict
from pathlib import Path, PurePosixPath

EXTENSIONS = {".java", ".kt"}
GENERATED_PARTS = {"build", ".gradle", "generated", "generated_sources"}


def tracked_sources(repo: Path) -> list[str]:
    raw = subprocess.check_output(["git", "-C", str(repo), "ls-files", "-z"])
    return sorted(
        path.decode("utf-8", "surrogateescape")
        for path in raw.split(b"\0")
        if path and Path(path.decode("utf-8", "surrogateescape")).suffix in EXTENSIONS
    )


def scope(path: str) -> tuple[str, str]:
    """Return module and exact source-set name from paths such as app/src/test/…"""
    parts = PurePosixPath(path).parts
    src_index = next((i for i, part in enumerate(parts[:-1]) if part == "src"), None)
    if src_index is None:
        module = "." if len(parts) == 1 else parts[0]
        return module, "(no src/<set>)"
    module = "/".join(parts[:src_index]) or "."
    return module, parts[src_index + 1]


def archive_paths(src_zip: Path) -> set[str]:
    with zipfile.ZipFile(src_zip) as archive:
        return {name.replace("\\", "/").lstrip("/").rstrip("/") for name in archive.namelist()}


def in_archive(path: str, entries: set[str]) -> bool:
    # Entries can include an absolute checkout prefix. Require the full relative
    # path suffix to avoid falsely matching unrelated files with the same basename.
    return any(entry == path or entry.endswith("/" + path) for entry in entries)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repository", type=Path)
    parser.add_argument("src_zip", type=Path)
    args = parser.parse_args()
    repo = args.repository.resolve()
    sources = tracked_sources(repo)
    entries = archive_paths(args.src_zip)
    present = {path for path in sources if in_archive(path, entries)}

    groups: dict[tuple[str, str], list[str]] = defaultdict(list)
    for path in sources:
        groups[scope(path)].append(path)
    print(f"Repository: {repo}")
    print(f"Source archive: {args.src_zip.resolve()}")
    print(f"Tracked Java/Kotlin files: {len(sources)}")
    print("\nCoverage by module and source set (present / tracked):")
    for (module, source_set), files in sorted(groups.items()):
        found = sum(path in present for path in files)
        print(f"  {module:24} {source_set:20} {found:4}/{len(files):4}")

    missing = [path for path in sources if path not in present]
    generated = [
        path for path in missing
        if any(part in GENERATED_PARTS for part in PurePosixPath(path).parts)
    ]
    review = [path for path in missing if path not in generated]
    print(f"\nMissing tracked files: {len(missing)}")
    print(f"  In generated/build paths (review whether in scope): {len(generated)}")
    print(f"  Other missing paths (review; not presumed errors): {len(review)}")
    for path in review:
        print(f"    {path}")
    print("\nInterpretation: absent paths may be outside the selected variant or not compiled. "
          "Archive presence alone does not prove semantic extraction; inspect CodeQL logs, "
          "database elements, and representative Java/Kotlin results. Generated code "
          "must be assessed against the study's exclusion policy separately.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
