#!/usr/bin/env python3
"""Bring a wiki's vendored copies of this skill's files up to date.

A brain vendors things the skill owns: the validators CI runs, the visualiser
page and its builder. Each was copied at some past version that nothing records,
so fixing the skill leaves every connected wiki running the old copy -- silently,
which is the part that costs. `build_backlinks.py --check` wrote to the wiki for
weeks after the fix existed, because the fix was in the skill and CI ran the copy.

What this does NOT do, deliberately:

  - It never touches entity files. Data is the wiki's own; this is code.
  - It never overwrites a file the brain declares as its own. A schema-driven
    brain legitimately has its own validator and rollup builder, and replacing
    those with the generic ones is a regression wearing an upgrade's clothes.
    Declare them in SCHEMA.yml:

        vendored:
          owns: [scripts/validate_wiki.py, scripts/build_rollups.py]

  - It writes no commit. A code-only change is easy to review and belongs in a
    commit of its own, with a human deciding when.

The boundary (roadmap 37). A brain's `scripts/` holds core files only, each
byte-identical to the skill at the version the brain records; its own code
lives in `scripts/local/`, which this never reads or writes. Every apply writes
`.skill-vendor.json` -- the skill version and a sha256 per vendored file -- so
the brain's CI can prove, without access to the skill, that no core file was
edited in place. That file is machine-written; nobody edits it by hand.

Usage, from the skill (the copy that knows what current is):
    upgrade_wiki.py <repo>            copy over what is stale, write the manifest
    upgrade_wiki.py <repo> --check    report only; exit 1 if anything is stale
    upgrade_wiki.py <repo> --all      include files the brain does not have yet
    upgrade_wiki.py <repo> --stats    how much of what the brain runs is core

Usage, from the brain's own vendored copy (CI):
    upgrade_wiki.py . --verify        exit 1 if a vendored file no longer matches
                                      the manifest, or the manifest is missing
"""

from __future__ import annotations

import argparse
import filecmp
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent

# What a wiki may vendor, and where it lands. Everything here is owned by the
# skill unless a brain says otherwise.
# The scripts a wiki runs against itself (CI, or a person in a clone), plus
# the ones they import, plus this file -- so the brain's CI can run --verify.
_SCRIPTS = (
    "validate_wiki", "build_rollups", "build_backlinks", "find_duplicates",
    "build_site", "build_index", "build_activity_log", "log_activity",
    "quality_report", "seed_people_from_crm", "audit_sources", "write_gate",
    "which_brain", "brain_config", "upgrade_wiki", "sync_schema_vocab",
)
VENDORED = [(f"scripts/{s}.py", f"scripts/{s}.py") for s in _SCRIPTS] + [
    ("site/index.html", "site/index.html"),
    ("site/style.css", "site/style.css"),
    ("site/app.js", "site/app.js"),
]
MANIFEST = ".skill-vendor.json"
LOCAL = "scripts/local"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def skill_version() -> str | None:
    text = (SKILL / "SKILL.md").read_text(encoding="utf-8") if (SKILL / "SKILL.md").is_file() else ""
    match = re.search(r"^  version:\s*([0-9][0-9.]*)\s*$", text, re.M)
    return match.group(1) if match else None


def read_manifest(repo: Path) -> dict | None:
    try:
        data = json.loads((repo / MANIFEST).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return data if isinstance(data, dict) else None


def manifest_data(repo: Path, owned: set[str]) -> dict:
    files = {target: sha256(repo / target) for _, target in VENDORED
             if (repo / target).is_file() and target not in owned}
    # Bytecode is a by-product of running the brain's code, not the brain's
    # code: listed, it made the manifest depend on whether anything had run.
    local = sorted(p.relative_to(repo).as_posix()
                   for p in (repo / LOCAL).rglob("*")
                   if p.is_file() and "__pycache__" not in p.parts
                   and p.suffix not in (".pyc", ".pyo")) \
        if (repo / LOCAL).is_dir() else []
    return {
        "_": "Written by upgrade_wiki.py. Do not edit: CI compares these hashes.",
        "skill_version": skill_version(),
        "files": dict(sorted(files.items())),
        "owned": sorted(owned),
        "local": local,
    }


def write_manifest(repo: Path, owned: set[str]) -> dict:
    data = manifest_data(repo, owned)
    (repo / MANIFEST).write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    return data


def verify(repo: Path) -> int:
    """What a brain's CI runs, with no access to the skill: has any vendored
    file been edited in place since the last apply?"""
    manifest = read_manifest(repo)
    if manifest is None:
        print(f"{MANIFEST} is missing or unreadable, so nothing records which core "
              "files this brain runs. Run upgrade_wiki.py from the skill to write it.",
              file=sys.stderr)
        return 1
    problems = []
    for rel, digest in (manifest.get("files") or {}).items():
        path = repo / rel
        if not path.is_file():
            problems.append(f"  MISSING  {rel}")
        elif sha256(path) != digest:
            problems.append(f"  EDITED   {rel}  -- a core file changed in place; move the "
                            f"change to {LOCAL}/ or into the skill")
    recorded = set(manifest.get("files") or {}) | set(manifest.get("owned") or [])
    for _, rel in VENDORED:
        if (repo / rel).is_file() and rel not in recorded:
            problems.append(f"  UNRECORDED {rel}  -- present but not in {MANIFEST}")
    version = manifest.get("skill_version") or "?"
    if problems:
        print("\n".join(problems), file=sys.stderr)
        print(f"\nvendored files do not match {MANIFEST} (skill {version}).", file=sys.stderr)
        return 1
    print(f"{len(manifest.get('files') or {})} vendored file(s) match skill {version}; "
          f"{len(manifest.get('local') or [])} local, {len(manifest.get('owned') or [])} owned.")
    return 0


def stats(repo: Path, owned: set[str]) -> None:
    def lines(p: Path) -> int:
        try:
            return sum(1 for _ in p.open(encoding="utf-8", errors="ignore"))
        except OSError:
            return 0
    core = [repo / t for _, t in VENDORED if (repo / t).is_file() and t not in owned]
    mine = [repo / o for o in owned if (repo / o).is_file()]
    local = [p for p in (repo / LOCAL).rglob("*.py")] if (repo / LOCAL).is_dir() else []
    loose = [p for p in (repo / "scripts").glob("*.py")
             if p.relative_to(repo).as_posix() not in {t for _, t in VENDORED}]
    groups = {"core (vendored)": core, "owned (forked core)": mine,
              f"local ({LOCAL}/)": local, "other scripts/ files": loose}
    total = sum(lines(p) for g in groups.values() for p in g) or 1
    for name, group in groups.items():
        n = sum(lines(p) for p in group)
        print(f"  {name:24} {len(group):3} files {n:6} lines  {100 * n // total:3}%")
    if loose:
        print(f"\n  brain-owned code outside {LOCAL}/: " + ", ".join(
            p.name for p in sorted(loose)))


def owned_by_brain(repo: Path) -> set[str]:
    """Paths the brain has claimed, which an upgrade must leave alone."""
    schema = repo / "SCHEMA.yml"
    if not schema.is_file():
        return set()
    try:
        import yaml
    except ImportError:
        return set()
    try:
        data = yaml.safe_load(schema.read_text(encoding="utf-8")) or {}
    except yaml.YAMLError:
        return set()
    vendored = data.get("vendored") or {}
    return set(vendored.get("owns") or [])


def survey(repo: Path, include_missing: bool) -> tuple[list, list, list]:
    owned = owned_by_brain(repo)
    stale, current, skipped = [], [], []
    for source_rel, target_rel in VENDORED:
        source, target = SKILL / source_rel, repo / target_rel
        if not source.is_file():
            continue
        if target_rel in owned:
            # A claim that outlives its reason exempts a file from every
            # upgrade, silently: an owned file identical to the skill's is
            # not a fork, it is a stale declaration.
            why = ("the brain owns this file -- but it is identical to the skill's, "
                   "so the claim looks stale") if target.is_file() and filecmp.cmp(
                       source, target, shallow=False) else "the brain owns this file"
            skipped.append((target_rel, why))
            continue
        if not target.exists():
            # This file always goes: it is what the brain's CI runs to verify
            # the rest, and a manifest nothing can check is a promise.
            if include_missing or target_rel == "scripts/upgrade_wiki.py":
                stale.append((target_rel, "missing"))
            else:
                skipped.append((target_rel, "not vendored here"))
            continue
        if filecmp.cmp(source, target, shallow=False):
            current.append(target_rel)
        else:
            stale.append((target_rel, "differs"))
    return stale, current, skipped


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("repo", type=Path)
    ap.add_argument("--check", action="store_true", help="report only; exit 1 if stale")
    ap.add_argument("--all", action="store_true",
                    help="also copy files this wiki does not vendor yet")
    ap.add_argument("--verify", action="store_true",
                    help="CI, from the brain's own copy: vendored files match the manifest")
    ap.add_argument("--stats", action="store_true",
                    help="how much of what the brain runs is core, owned, or local")
    args = ap.parse_args()

    repo = args.repo.resolve()
    if not (repo / "CONVENTIONS.md").is_file():
        print(f"{repo} does not look like a wiki (no CONVENTIONS.md)", file=sys.stderr)
        return 2
    if args.verify:
        return verify(repo)
    if args.stats:
        stats(repo, owned_by_brain(repo))
        return 0

    stale, current, skipped = survey(repo, include_missing=args.all)
    manifest = read_manifest(repo)
    version = skill_version()
    if manifest is None or manifest.get("skill_version") != version:
        recorded = (manifest or {}).get("skill_version") or "nothing"
        print(f"  manifest  records {recorded}; the skill is {version}")

    for rel, why in skipped:
        print(f"  skipped  {rel:32} {why}")
    for rel in current:
        print(f"  current  {rel}")
    for rel, why in stale:
        print(f"  STALE    {rel:32} {why}")

    # Behind also when it no longer describes the tree: a local file added or
    # removed since it was written. Comparing only the version left a manifest
    # listing a file that no longer existed, because "up to date" never rewrote it.
    manifest_behind = manifest is None or {k: v for k, v in manifest.items() if k != "_"} \
        != {k: v for k, v in manifest_data(repo, owned_by_brain(repo)).items() if k != "_"}
    if not stale and not manifest_behind:
        print(f"\n{repo.name} is up to date with the skill.")
        return 0

    if args.check:
        if not stale:
            print(f"\n{MANIFEST} does not describe this tree (version or file list); "
                  "run without --check to rewrite it.",
                  file=sys.stderr)
            return 1
        print(f"\n{len(stale)} vendored file(s) behind the skill.", file=sys.stderr)
        print(f"run:  python3 {Path(__file__).name} {repo}", file=sys.stderr)
        return 1

    for rel, _ in stale:
        target = repo / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(SKILL / rel, target)
    write_manifest(repo, owned_by_brain(repo))
    print(f"\nupdated {len(stale)} file(s) and wrote {MANIFEST} (skill {version}).")
    print("Nothing is committed -- review the diff, then commit it on its own,")
    print("without data changes mixed in.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
