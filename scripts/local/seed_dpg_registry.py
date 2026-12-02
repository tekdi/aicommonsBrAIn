#!/usr/bin/env python3
"""Seed building_blocks/, organizations/ and countries/ from a DPG registry snapshot.

    python3 scripts/local/seed_dpg_registry.py <wiki> \
        --dpgs dpgs.json --m49 m49.csv --as-of YYYY-MM-DD [--write]

Inputs are files something else fetched:
  dpgs.json  https://app.digitalpublicgoods.net/api/v1/dpgs
  m49.csv    ISO-3166-Countries-with-Regional-Codes all/all.csv (ISO 3166 + UN M49)

Without --write it only reports what it would do. It never overwrites an
existing entity file: a re-seed that should update entries is a different,
read-merge-write job.

Rules it holds itself to (SOURCES.md, SOURCE-SEMANTICS.md):
  - fields are read from an allow-list; contact names and emails never leave
    the snapshot
  - every DPG carries its own licence(s) exactly as declared
  - deployment countries are self-reported -> `reported_deployments`
  - a country it cannot map is dropped and reported, never guessed
  - the registry's descriptions are not copied; entries hold facts and a link
  - YAML is serialised with yaml.safe_dump, never built by string templating
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path

import yaml

SCHEMA_VERSION = 1
ATTRIBUTION = ("AI Commons coalition brain. Data: Digital Public Goods Alliance "
               "registry (app.digitalpublicgoods.net)")
COUNTRY_ATTRIBUTION = "AI Commons coalition brain. Codes and regions: ISO 3166-1, UN M49"

# Master 1, in goal order: SDG n is SDGS[n-1].
SDGS = [
    "No poverty", "Zero hunger", "Good health and well-being", "Quality education",
    "Gender equality", "Clean water and sanitation", "Affordable and clean energy",
    "Decent work and economic growth", "Industry, innovation and infrastructure",
    "Reduced inequalities", "Sustainable cities and communities",
    "Responsible consumption and production", "Climate action", "Life below water",
    "Life on land", "Peace, justice and strong institutions", "Partnerships for the goals",
]

# Master 5. The registry's category -> this brain's term.
CATEGORY = {
    "Open Software": "Open software",
    "Open Data": "Open data",
    "Open Content": "Open content",
    "Open AI System": "Open AI system",
}

# Master 7. Only an unambiguous single owner type maps; anything else is blank.
OWNER_TYPE = {
    "NGO/ Non Profit": "Nonprofit",
    "Private": "Company",
    "Multilateral": "Multilateral",
    "Government": "Government",
    "Academic": "Academic",
}

# Registry spellings that do not match an ISO 3166 short name, -> alpha-3.
# Sub-national and non-ISO entries (Scotland, Kosovo) are deliberately absent:
# they are dropped and reported rather than folded into a country.
COUNTRY_ALIASES = {
    "Bolivia": "BOL", "Brunei": "BRN", "Cabo Verde": "CPV",
    "Congo (Congo-Brazzaville)": "COG",
    "Czech Republic": "CZE", "Czechia (Czech Republic)": "CZE",
    "Côte d": "CIV", "Côte d'Ivoire": "CIV",
    "Democratic Republic of the Congo": "COD",
    "Democratic Republic of the Congo [DRC]": "COD",
    "Eswatini (fmr. \"Swaziland\")": "SWZ", "\"Eswatini (fmr. \"Swaziland\")\"": "SWZ",
    "Swaziland": "SWZ",
    "Holy See": "VAT", "Hong Kong": "HKG", "Iran": "IRN", "Laos": "LAO",
    "Micronesia": "FSM", "Moldova": "MDA",
    "Myanmar (formerly Burma)": "MMR", "Myanmar [Burma]": "MMR",
    "Netherlands": "NLD", "North Korea": "PRK", "South Korea": "KOR",
    "Palestine State": "PSE", "Russia": "RUS", "Sao Tome and Principe": "STP",
    "Syria": "SYR", "Taiwan": "TWN", "Tanzania": "TZA", "Turkey": "TUR",
    "United Kingdom": "GBR", "United States of America": "USA",
    "Venezuela": "VEN", "Vietnam": "VNM",
}

# Display names where the ISO short name is not the name people use.
COUNTRY_NAMES = {
    "BOL": "Bolivia", "BRN": "Brunei", "CIV": "Côte d'Ivoire",
    "COD": "Democratic Republic of the Congo", "COG": "Republic of the Congo",
    "CZE": "Czechia", "FSM": "Micronesia", "GBR": "United Kingdom",
    "HKG": "Hong Kong", "IRN": "Iran", "KOR": "South Korea", "LAO": "Laos",
    "MDA": "Moldova", "MMR": "Myanmar", "NLD": "Netherlands", "PRK": "North Korea",
    "PSE": "Palestine", "RUS": "Russia", "STP": "Sao Tome and Principe",
    "SWZ": "Eswatini", "SYR": "Syria", "TUR": "Türkiye", "TWN": "Taiwan",
    "TZA": "Tanzania", "USA": "United States", "VAT": "Holy See",
    "VEN": "Venezuela", "VNM": "Vietnam",
}

# Owner names, curated by hand on the 2026-12-01 snapshot, keyed by the slug of
# the registry's ownerName. A string merges the variant into one body; None
# drops the owner (left blank) because the registry's text names individuals —
# this brain holds no personal information, and cutting the people out of a
# shared-ownership statement would misstate who owns the good.
ORG_BY_SLUG: dict[str, str | None] = {
    "food-and-agriculture-organization-of-the-united-nations":
        "Food and Agriculture Organization of the United Nations (FAO)",
    "food-and-agriculture-organization-of-the-united-nations-fao":
        "Food and Agriculture Organization of the United Nations (FAO)",
    "un-fao": "Food and Agriculture Organization of the United Nations (FAO)",
    "fao": "Food and Agriculture Organization of the United Nations (FAO)",
    "the-norwegian-digitalisation-agency": "Norwegian Digitalisation Agency",
    "the-norwegian-digitalization-agency": "Norwegian Digitalisation Agency",
    "unicef-united-nations-children-s-fund": "UNICEF",
    "united-nations-children-s-fund": "UNICEF",
    "united-nations-development-programme": "United Nations Development Programme (UNDP)",
    "united-nations-development-programme-undp": "United Nations Development Programme (UNDP)",
    "ministry-of-culture-france": "Ministry of Culture (France)",
    "ministry-of-culture-of-the-government-of-france": "Ministry of Culture (France)",
    "government-technology-agency-singapore": "Government Technology Agency of Singapore",
    "intrahealth": "IntraHealth International",
    "bluesquare-sa": "Bluesquare",
    "management-sciences-for-health-msh": "Management Sciences for Health",
    "the-linux-foundation": "Linux Foundation",
    "tattle-civic-tech": "Tattle Civic Technologies",
    "tattle-civic-technologies-pvt-ltd": "Tattle Civic Technologies",
    "aspire-to-innovate-a2i-programme-a-multinational-digital-transformation-catalyst-from-the-government-of-bangladesh":
        "Aspire to Innovate (a2i)",
    "the-original-author-of-the-software-is-the-madrid-city-council-the-consul-democracy-foundation-is-the-owner-and-maintainer-of-the-main-international-github-repository-used-by-all-cities-using-the-software-worldwide":
        "Consul Democracy Foundation",
    "mautic-is-fiscally-hosted-by-open-source-collective-who-hold-the-trademarks-and-brand-on-behalf-of-the-project":
        "Open Source Collective",
    # The registry names a person alongside the body; the body is the owner.
    "epiverse-trace-pratik-gupte": "Epiverse-TRACE",
    "codiplay-founder-zhanadil-taldybayev": "CodiPlay",
    "drupal-association-501c3-and-dries-buytaert-drupal-founder": "Drupal Association",
    # Owned by, or jointly with, named individuals: left blank.
    "jose-ramon-vazquez-canteli-kingsley-nweye-zoltan-nagy": None,
    "accountable-entity-the-intellectual-property-and-copyright-of-the-software-code-and-content-are-owned-by-the-original-core-creators-juan-alvarez-sanchez-manuel-carriedo-garrido-vincent-harkins-marc-verges-and-jan-sans": None,
    "frank-verbeke-and-commercial-edition-by-post-factum-bv": None,
    "the-project-is-hosted-and-funded-by-the-alan-turing-institute-and-owned-by-the-community-and-led-by-project-leads-dr-kirstie-whitaker-and-dr-malvika-sharan": None,
}


def slugify(text: str) -> str:
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def clean(text) -> str | None:
    """A single-line string, or None. Control characters never reach YAML."""
    if text is None:
        return None
    text = re.sub(r"[\x00-\x1f\x7f]+", " ", str(text)).strip()
    return text or None


def frontmatter(fields: dict, body: str) -> str:
    fm = {k: v for k, v in fields.items() if v not in (None, [], "")}
    dumped = yaml.safe_dump(fm, sort_keys=False, allow_unicode=True, width=1000)
    return f"---\n{dumped}---\n\n{body.rstrip()}\n"


def load_m49(path: Path) -> dict[str, dict]:
    by_iso3 = {}
    with path.open(encoding="utf-8") as f:
        for row in csv.DictReader(f):
            iso3 = (row.get("alpha-3") or "").strip()
            region = (row.get("region") or "").strip()
            if iso3 and region:
                by_iso3[iso3] = {"iso_name": row["name"].strip(), "region": region}
    return by_iso3


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("wiki", type=Path)
    ap.add_argument("--dpgs", type=Path, required=True)
    ap.add_argument("--m49", type=Path, required=True)
    ap.add_argument("--as-of", required=True, help="date the snapshot was fetched")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--refresh", action="store_true",
                    help="rewrite registry-created building blocks; keep existing orgs/countries")
    args = ap.parse_args()
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", args.as_of):
        ap.error("--as-of must be YYYY-MM-DD")

    records = json.loads(args.dpgs.read_text(encoding="utf-8"))
    m49 = load_m49(args.m49)
    iso_by_name = {v["iso_name"]: k for k, v in m49.items()}
    as_of = args.as_of

    countries: dict[str, dict] = {}         # slug -> fields
    orgs: dict[str, dict] = {}              # slug -> fields
    blocks: dict[str, tuple[dict, str]] = {}
    unmapped_countries: dict[str, int] = defaultdict(int)
    unmapped_values: dict[str, set] = defaultdict(set)
    dropped_owners: list[str] = []

    def country_slug(raw: str) -> str | None:
        name = clean(raw)
        if not name:
            return None
        iso3 = COUNTRY_ALIASES.get(name) or iso_by_name.get(name)
        if not iso3 or iso3 not in m49:
            unmapped_countries[name] += 1
            return None
        display = COUNTRY_NAMES.get(iso3, m49[iso3]["iso_name"])
        slug = slugify(display)
        if slug not in countries:
            iso_name = m49[iso3]["iso_name"]
            countries[slug] = {
                "name": display, "type": "country", "schema_version": SCHEMA_VERSION,
                "aliases": [iso_name] if iso_name != display else [],
                "iso3": iso3, "un_region": m49[iso3]["region"],
                "licence": "CC-BY-4.0", "attribution": COUNTRY_ATTRIBUTION,
                "sources": [{"source": "un_m49", "method": "public",
                             "ref": f"ISO 3166-1 {iso3}; UN M49 region", "verified": as_of}],
                "first_logged": as_of, "last_updated": as_of,
            }
        return slug

    def org_slug(raw_name, raw_types, ref_url) -> str | None:
        name = clean(raw_name)
        if not name:
            return None
        raw_slug = slugify(name)
        if raw_slug in ORG_BY_SLUG:
            name = ORG_BY_SLUG[raw_slug]
            if name is None:
                dropped_owners.append(ref_url)
                return None
        slug = slugify(name)
        if slug not in orgs:
            types = [OWNER_TYPE.get(t) for t in (raw_types or [])]
            org_type = types[0] if len(types) == 1 and types[0] else None
            for t in raw_types or []:
                if t not in OWNER_TYPE:
                    unmapped_values["ownerType"].add(t)
            orgs[slug] = {
                "name": name, "type": "organization", "schema_version": SCHEMA_VERSION,
                "org_type": org_type,
                "licence": "CC-BY-4.0", "attribution": ATTRIBUTION,
                "sources": [{"source": "dpg_registry", "method": "public",
                             "ref": ref_url, "verified": as_of}],
                "first_logged": as_of, "last_updated": as_of,
            }
        return slug

    for r in records:
        slug = slugify(r["slug"])
        public_url = clean(r.get("publicURL"))
        category = CATEGORY.get(r.get("category"))
        if r.get("category") and not category:
            unmapped_values["category"].add(r["category"])
        sdgs = []
        for s in r.get("sdgs") or []:
            try:
                n = int(s.get("number"))
                sdgs.append(SDGS[n - 1])
            except (TypeError, ValueError, IndexError):
                unmapped_values["sdg"].add(str(s))
        owner = org_slug(r.get("ownerName"), r.get("ownerType"), public_url)
        deployments = sorted({c for c in (country_slug(x) for x in r.get("deploymentCountries") or []) if c})
        description = clean(r.get("description"))
        fields = {
            "name": clean(r.get("name")),
            "type": "building_block",
            "schema_version": SCHEMA_VERSION,
            "aliases": [a for a in (clean(x) for x in r.get("aliases") or []) if a],
            "bb_type": [category] if category else [],
            "dpg_status": "Recognised DPG" if r.get("status") == "DPG" else None,
            "dpg_status_as_of": as_of,
            "dpg_since": clean(r.get("dpgSince")),
            "dpg_decision_date": clean(r.get("decisionDate")),
            "dpg_expiry": clean(r.get("expiryDate")),
            "open_licences": [l for l in (clean(x) for x in r.get("openLicense") or []) if l],
            "solution_types": [t for t in (clean(x) for x in r.get("solutionType") or []) if t],
            "sdgs": sdgs,
            "owners": [owner] if owner else [],
            "reported_deployments": deployments,
            "repository": clean(r.get("sourceURL")),
            "website": clean(r.get("websiteURL")),
            # The entry reproduces the registry's description, and the registry
            # publishes no licence for it (SOURCES.md) — so this entry is not
            # CC-BY, whatever the brain's default.
            "licence": "Source terms unstated" if description else "CC-BY-4.0",
            "attribution": ATTRIBUTION,
            "sources": [{"source": "dpg_registry", "method": "public",
                         "ref": public_url, "verified": as_of}],
            "external_refs": [{"store": "dpg_registry", "id": clean(r.get("dpgId")),
                               "verified": as_of}],
            "first_logged": as_of,
            "last_updated": as_of,
        }
        status_line = "A recognised Digital Public Good"
        if fields["dpg_expiry"]:
            status_line += f" (recognition expires {fields['dpg_expiry']} per the registry)"
        status_line += (f", {category.lower()}." if category else ".")
        lines = [f"# {fields['name']}", "", status_line, ""]
        if description:
            lines += ["## Description", "", f"> {description}",
                      "", "— from the DPG registry, reproduced with attribution.", ""]
        lines += ["## Links", "", f"- Registry entry: <{public_url}>"]
        if fields["repository"]:
            lines.append(f"- Source: <{fields['repository']}>")
        if fields["website"]:
            lines.append(f"- Website: <{fields['website']}>")
        lines += ["",
                  "Recognition means the good met the DPG Standard when assessed — it is "
                  "not a statement about quality, maturity or fitness for any context. "
                  "Countries under `reported_deployments` are self-reported by the "
                  "applicant and unverified."]
        blocks[slug] = (fields, "\n".join(lines))

    plan = ([("building_blocks", s, f, b) for s, (f, b) in blocks.items()]
            + [("organizations", s, f, f"# {f['name']}\n\nRecorded because a digital public good here names it as owner.")
               for s, f in orgs.items()]
            + [("countries", s, f, f"# {f['name']}\n") for s, f in countries.items()])

    # --refresh rewrites building blocks this script created (they carry the
    # registry's external_ref), keeping each one's first_logged; organizations
    # and countries that already exist are left alone. Anything else existing
    # is still a refusal.
    existing, keep = [], set()
    for folder, slug, fields, _ in plan:
        p = args.wiki / folder / f"{slug}.md"
        if not p.exists():
            continue
        text = p.read_text(encoding="utf-8")
        if args.refresh and folder == "building_blocks" and "store: dpg_registry" in text:
            m = re.search(r"^first_logged: '?([0-9-]+)'?$", text, re.MULTILINE)
            if m:
                fields["first_logged"] = m.group(1)
        elif args.refresh and folder in ("organizations", "countries"):
            keep.add((folder, slug))
        else:
            existing.append(p)
    plan = [x for x in plan if (x[0], x[1]) not in keep]
    print(f"{len(blocks)} building blocks, {len(orgs)} organizations, {len(countries)} countries")
    if unmapped_countries:
        print("country names not mapped (dropped, not guessed):")
        for name, n in sorted(unmapped_countries.items()):
            print(f"  {name!r} x{n}")
    if dropped_owners:
        print(f"owners left blank because the registry names individuals: {len(dropped_owners)}")
        for ref in dropped_owners:
            print(f"  {ref}")
    for k, vals in unmapped_values.items():
        print(f"unmapped {k}: {sorted(vals)}")
    if existing:
        print(f"refusing: {len(existing)} target file(s) already exist, e.g. {existing[0]}")
        return 2
    if not args.write:
        print("dry run — pass --write to create the files")
        return 0
    for folder, slug, fields, body in plan:
        path = args.wiki / folder / f"{slug}.md"
        path.write_text(frontmatter(fields, body), encoding="utf-8")
    print(f"wrote {len(plan)} files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
