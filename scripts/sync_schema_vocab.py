#!/usr/bin/env python3
"""Regenerate SCHEMA.yml's vocabulary block from MASTERS.md.

SCHEMA.yml describes this brain's entity model for machines: the validator
reads the field definitions, and build_site.py renders whatever the model
declares. It needs the controlled vocabularies too -- but MASTERS.md is where
those live, edited by people in prose, and two hand-maintained copies of one
list is exactly the drift this repo keeps paying for elsewhere.

So the values are generated. MASTERS.md stays the source; this writes what it
says into the block between the markers in SCHEMA.yml, and nothing else in the
file is touched. Keys are the master ids the validator already uses ("1a",
"1b/Public", "9"), so a field saying `vocab: "1c"` means the same thing to
every tool that reads either file.

Variants are dropped. `parse_masters` deliberately accepts both `Market` and
`Market (Commercial)` when checking a value, because only a human can
tell a gloss from a full name -- but a site rendering both as separate bars
would be showing an artefact of the parser rather than the vocabulary. Only
terms that are not a variant of some other term survive.

Usage:
    sync_schema_vocab.py .            rewrite the block
    sync_schema_vocab.py . --check    exit 1 if it is out of date
"""

from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path

BEGIN = "  # BEGIN GENERATED — from MASTERS.md by scripts/sync_schema_vocab.py"
END = "  # END GENERATED"


def load_validator(scripts: Path):
    """Import the sibling validator for its MASTERS parser.

    Registered in sys.modules before execution: a module loaded by spec alone
    has no entry there, and dataclass() looks itself up by __module__ while the
    class body is being processed.
    """
    spec = importlib.util.spec_from_file_location("validate_wiki", scripts / "validate_wiki.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules["validate_wiki"] = module
    spec.loader.exec_module(module)
    return module


EMPHASIS = re.compile(r"^[*`_]+|[*`_]+$")


def tidy(term: str) -> str:
    """Drop markdown emphasis the MASTERS parser carries through.

    MASTERS.md is prose, and `- **Direct** — we contracted with the client`
    yields the term `Direct**`. The validator tolerates it because no file ever
    writes that spelling, so nothing is flagged either way; a vocabulary list
    renders it as a category, which is how it surfaced. Cleaned here rather
    than in the shared parser: changing what the parser accepts changes
    validation for 615 files, and that deserves its own decision.
    """
    return EMPHASIS.sub("", term).strip()


def values_in_use(repo: Path, folders) -> set[str]:
    """Every scalar string the wiki actually writes into frontmatter."""
    import yaml
    used: set[str] = set()
    for folder in folders:
        for path in (repo / folder).glob("*.md"):
            if path.name in {"README.md", "index.md"}:
                continue
            text = path.read_text(encoding="utf-8")
            if not text.startswith("---"):
                continue
            try:
                fm = yaml.safe_load(text.split("---")[1]) or {}
            except Exception:
                continue
            for value in fm.values():
                if isinstance(value, str):
                    used.add(value)
                elif isinstance(value, list):
                    used.update(v for v in value if isinstance(v, str))
    return used


def canonical(terms: set[str], variants_of, used: set[str]) -> list[str]:
    """One entry per term, spelled the way this wiki actually writes it.

    MASTERS.md glosses some terms and writes others out in full, and only a
    human can tell which is which -- `Market (Commercial)` is tagged as
    `Market`, while `POC (Proof of Concept)` is tagged in full. The validator
    sidesteps this by accepting both. A vocabulary list cannot: the page orders
    and buckets values by exact match, so the wrong spelling produces a chart
    with no bars, which is how this was found.

    So the wiki decides. For each term, the spelling that appears in the data
    wins; where none does -- a value nobody has used yet -- MASTERS.md's own
    spelling stands.
    """
    keep = []
    terms = {tidy(t) for t in terms} - {""}
    for term in terms:
        if any(other != term and term in variants_of(other) for other in terms):
            continue
        group = {term} | (variants_of(term) & terms)
        seen = sorted(group & used, key=len, reverse=True)
        keep.append(seen[0] if seen else term)
    return sorted(set(keep))


def render(vocabularies: dict[str, set[str]], variants_of, used: set[str]) -> str:
    lines = [BEGIN]
    for master in sorted(vocabularies):
        values = canonical(vocabularies[master], variants_of, used)
        if not values:
            continue
        lines.append(f'  "{master}":')
        for value in values:
            escaped = value.replace('"', '\\"')
            lines.append(f'    - "{escaped}"')
    lines.append(END)
    return "\n".join(lines)


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    check = "--check" in sys.argv
    if "--help" in sys.argv or "-h" in sys.argv:
        print(__doc__)
        return 0
    repo = Path(args[0] if args else ".")

    schema_path = repo / "SCHEMA.yml"
    if not schema_path.is_file():
        print(f"no SCHEMA.yml in {repo}", file=sys.stderr)
        return 2

    validator = load_validator(Path(__file__).resolve().parent)
    vocabularies = validator.parse_masters(repo / "MASTERS.md")
    used = values_in_use(repo, validator.ENTITY_FOLDERS)
    block = render(vocabularies, validator.term_variants, used)

    text = schema_path.read_text(encoding="utf-8")
    if BEGIN not in text or END not in text:
        print("SCHEMA.yml has no generated-vocabulary markers; add them first:",
              file=sys.stderr)
        print(f"{BEGIN}\n{END}", file=sys.stderr)
        return 2

    start = text.index(BEGIN)
    end = text.index(END) + len(END)
    updated = text[:start] + block + text[end:]

    if updated == text:
        print(f"vocabularies are current — {len(vocabularies)} masters")
        return 0
    if check:
        print("SCHEMA.yml's vocabularies are out of date with MASTERS.md", file=sys.stderr)
        print("run:  python3 scripts/sync_schema_vocab.py .", file=sys.stderr)
        return 1
    schema_path.write_text(updated, encoding="utf-8")
    print(f"rewrote the vocabulary block — {len(vocabularies)} masters")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
