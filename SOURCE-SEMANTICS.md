# Source semantics — AI Commons coalition brain

What each source *means here*. Every claim is dated and says how it was
established. Nothing below has been measured yet: the coverage tables are
filled from the first real fetch, not from documentation.

---

## `dpg_registry`

### Terms that mean something particular here

- **Recognised DPG** means the good met the DPG Standard at assessment: open
  licence, SDG relevance, documentation, privacy and do-no-harm attestations.
  It does not mean mature, widely deployed or suitable for any given context.
- **SDG relevance** is self-declared by the applicant and reviewed against the
  Standard; it is not evidence of impact on that goal.

### Which fields are actually populated

Measured on the API snapshot of 2026-12-01 (`/api/v1/dpgs`, 259 records, all
status `DPG`).

| Field | Coverage | Usable? |
|---|---|---|
| `openLicense` | 259/259 | yes — ids as declared, some deprecated SPDX forms (`GPL-3.0`) |
| `sourceURL`, `websiteURL` | 259/259 | yes |
| `category` | 259/259 | yes — four values, Master 5 |
| `sdgs` | numbered, maps to Master 1 by number | yes |
| `ownerName`, `ownerType` | 259/259; 226 distinct names | names yes, after merging variants (FAO appears under two names) |
| `aliases` | 136/259 | yes |
| `deploymentCountries` | 240/259; 206 distinct strings | self-reported only; variants and a truncated `Côte d` |
| `sectors` | 119/259 | no — the registry's own taxonomy, untranslated to COFOG |
| `expiryDate` | 73/259 | not imported |

### Which fields are polluted, and how

Country names arrive in several spellings for one country (`Czech Republic`,
`Czechia (Czech Republic)`), sub-national names (`Scotland`), and truncations.
The seed maps them through an explicit alias table and drops, with a report,
whatever it cannot map — it never guesses a country.

### What this source structurally cannot answer

How well a good works, how many deploy it, or whether it is still maintained.
Those need a different source; until one is declared, those fields stay blank.

---

## `cdpi`

### Terms that mean something particular here

- **DPI** is used for shared, interoperable, society-wide digital systems —
  identity, payments, data exchange — distinct from any one application built
  on them. Map a system to Master 3 only where CDPI's own framing supports it.

### What this source structurally cannot answer

Deployment status by country. Cite it for meaning, never for "X is live in Y".

---

## `india_stack_global`

### Terms that mean something particular here

- **Partner country / MoU** records an agreement to cooperate on a solution.
  It is `Planned` here until a more direct source shows the system piloting or
  live.

### What this source structurally cannot answer

Whether a partner country deployed the solution, at what scale, or whether it
is still running.

---

## `authored`

Frameworks written for this brain are lightweight public versions. A framework
credited to a named originator is that originator's thinking at a public
depth, not their full practice; the entry's `description` in `SCHEMA.yml` says
so, and an answer drawing on it must too.
