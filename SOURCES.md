# Sources — AI Commons coalition brain

Every system this brain may be seeded from or checked against.
`SOURCE-SEMANTICS.md` says what each one means; this file says which exist,
how to tell one is usable, and what each may be trusted for.

The ids below appear inside entity data. Renaming one orphans every
reference to it.

## Rules that apply to every source

**Read-only.** This brain never writes to a source.

**A probe must confirm data, not connection.** A page that loads but lists
nothing is unavailable, not quiet.

**A source's licence travels with what is taken from it.** Check it before
seeding, and record it on every entry (`CONVENTIONS.md`, Licensing).

**Say which sources were used.** Silence about a source reads as corroboration.

Machine-readable trust blocks (`fields:` with `from:`) are added per source
once its field names have been observed in a real fetch — not written from
memory of an API.

---

## Registry

### `dpg_registry`

| | |
|---|---|
| **What** | The Digital Public Goods Alliance registry of recognised DPGs and nominees |
| **Access** | `read` |
| **Cost** | cheap |
| **Probe** | Fetch the registry listing; it must return a non-empty list of goods |
| **Licence** | No licence statement for the registry's content (registry page read 2026-12-01; `/terms` and `/legal` return 404). Entries therefore record facts only, in this brain's words, credited "Data: Digital Public Goods Alliance registry" with a link — never the registry's descriptions. |

**Trust for:** `building_blocks` — name, description (reproduced with
attribution; the registry runs its own QA on submissions — Parth Lawate,
2026-12-02), dpg_status, dpg_decision_date, dpg_expiry, bb_type, sdgs,
repository, website, dpg_since, aliases, owners (as named), and above all
`open_licences`, copied exactly as declared. A DPG entry without them fails
validation.

**Do not trust for:** maturity, quality, scale of use; deployment — its
country list is self-reported and goes to `reported_deployments`, never
anywhere that reads as fact; owner naming (the same body appears under several
names); `sectors`, which uses the registry's own taxonomy, not COFOG.

**Never import:** `contactName`, `contactEmail`, `publicEmail` — personal
data, and this brain holds none.

### `cdpi`

| | |
|---|---|
| **What** | Centre for Digital Public Infrastructure — cdpi.dev and docs.cdpi.dev |
| **Access** | `read` |
| **Cost** | cheap |
| **Probe** | docs.cdpi.dev loads and its DPI section lists categories or building blocks |
| **Licence** | **Unverified** |

**Trust for:** the meaning of DPI categories (Master 3), glossary definitions,
design guidance cited from frameworks.

**Do not trust for:** which systems are live in which country — it is a
knowledge base, not a deployment tracker.

### `india_stack_global`

| | |
|---|---|
| **What** | indiastack.global — India Stack solutions offered to other countries |
| **Access** | `read` |
| **Cost** | cheap |
| **Probe** | The site lists at least one solution and one partner country |
| **Licence** | **Unverified** |

**Trust for:** which India-origin DPI solutions exist, and which countries
have an agreement covering one.

**Do not trust for:** live status anywhere outside India. An agreement or MoU
is `Planned`, never `Live`.

### `sunbird_org`, `elevate_shikshalokam`, `mosip_io`

| | |
|---|---|
| **What** | The building blocks' own sites: sunbird.org, elevate.shikshalokam.org, mosip.io |
| **Access** | `read` |
| **Cost** | cheap |
| **Probe** | The site lists at least one building block with a description |
| **Licence** | Not stated per page; facts and short descriptions taken with attribution |

Declared trusted by Parth Lawate (curator), 2026-12-02, for the building
blocks each one publishes.

**Trust for:** `building_blocks` — what the block does, its components, its
website and repository, and any adoption the site itself states.

**Do not trust for:** `open_licences` (read the repository's licence file
instead — see `github`), or deployment claims about countries, which are the
publisher's own account and go to `reported_deployments`, never `dpi`.

### `github`

| | |
|---|---|
| **What** | A building block's source repository on GitHub, read through the API |
| **Access** | `read` |
| **Cost** | cheap |
| **Probe** | `repos/{owner}/{repo}` returns the repository with a `license` object |
| **Licence** | Facts only |

**Trust for:** `building_blocks.open_licences` (the SPDX id GitHub detects in
the licence file; `NOASSERTION` is recorded as blank, never guessed),
`repository`.

### `un_m49`

| | |
|---|---|
| **What** | ISO 3166-1 codes and UN M49 regions, read from the ISO-3166-Countries-with-Regional-Codes dataset (github.com/lukes) |
| **Access** | `read` |
| **Cost** | cheap |
| **Probe** | The CSV has a row per ISO country with `alpha-3` and `region` filled |
| **Licence** | Codes and regions are facts from public standards; nothing else is taken |

**Trust for:** `countries.iso3`, `countries.un_region`, the ISO short name kept
in `aliases`.

### `authored`

| | |
|---|---|
| **What** | Content written for this brain — the CC-BY frameworks and glossary entries |
| **Access** | n/a |
| **Probe** | n/a |
| **Licence** | CC-BY-4.0 by construction |

**Trust for:** frameworks and glossary entries its author has cleared.

### `official`

| | |
|---|---|
| **What** | A government's or operating agency's own page about its own system — a ministry, central bank, ID authority or programme site |
| **Access** | `read` |
| **Cost** | cheap |
| **Probe** | The cited page loads and names the system |
| **Licence** | Facts only, in this brain's words |

**Trust for:** `dpi.status`, `dpi.operator`, `dpi.website`, `dpi.access_model`
— for that operator's own system. The most direct source there is, so it
outranks every tracker.

**Do not trust for:** claims about other countries, or adoption figures it
does not date.

### `world_bank_id4d`

| | |
|---|---|
| **What** | World Bank Identification for Development (ID4D) — country ID system data and diagnostics — and the World Bank's own project documents on national ID programmes (implementation status reports) |
| **Access** | `read` |
| **Cost** | cheap |
| **Probe** | The cited ID4D page loads and covers the named country |
| **Licence** | World Bank content is generally CC-BY-4.0; confirm on the page cited |

**Trust for:** existence and status of a country's foundational ID system,
as of the date the page states.

**Do not trust for:** anything newer than its own publication date.

### `fifty_in_five`

| | |
|---|---|
| **What** | The 50-in-5 campaign — countries committed to designing, launching and scaling DPI |
| **Access** | `read` |
| **Cost** | cheap |
| **Probe** | The campaign site lists participating countries |
| **Licence** | Facts only |

**Trust for:** that a country has committed to the campaign.

**Do not trust for:** the status of any system — a commitment is not a
deployment; at most `Planned`, and only where a specific system is named.

### Candidates — not yet declared

GovStack building-block specifications; the DPI Map (country-level DPI
tracking). Declare one here, with a probe and its licence, before an entry
rests on it.

---

## Where authority sits

| Field | Ask |
|---|---|
| `building_blocks.dpg_status` | `dpg_registry` |
| `building_blocks.sdgs` | `dpg_registry` |
| `dpi.status` | the most direct source for that country — a government page beats a tracker beats an MoU |
| `dpi.dpi_category` | `cdpi` categories, applied by a person |
| `frameworks.*` | `authored` |

```yaml
never_automated:
  - frameworks.credit        # whose thinking it is is decided by a person
  - dpi.status               # a status claim is read and judged, never scraped
```
