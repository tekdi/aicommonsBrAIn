# Conventions — AI Commons coalition brain

The schema and rules for this brain, written so any tool or person can follow
them without a particular assistant installed. `SCHEMA.yml` is the
machine-readable model; this file is the reasoning behind it. Controlled
values come from **`MASTERS.md`** only.

## Scope

This brain is a **public, read-only demonstration** of a coalition brain for
organizations building public-interest digital solutions: what digital public
infrastructure exists in which country, which open digital public goods and
standards can be reused rather than rebuilt, and lightweight design frameworks
published under CC-BY that carry a solution from discovery to tech design. It
is read from AI surfaces and a web surface; readers do not write to it.

It does **not** hold people, contact details or anything personal; private,
commercial or unpublished material from any organization; client work,
engagement records or any vendor's internal methodology in full; or claims
about the quality, maturity or suitability of any good or system beyond what
a cited source states. Content that belongs to one organization stays in that
organization's own brain. Nothing enters this brain that its author has not
cleared for CC-BY publication, or that a third-party source does not publish
under a licence allowing it.

## Schema version

Current schema version: **1**

Every entity file carries `schema_version: N`. Whoever bumps the version adds a
field-level mapping from the previous one below, and ships the migrator with
the bump.

### Version history

- **v1** (2026-12-01): Initial schema — organizations, countries,
  building_blocks, dpi, standards, frameworks, glossary.

Planned, not declared until a real source exists for them: AI models and
field evaluations, scaling patterns, adoption pathways, lessons, open
problems, policies. Declaring a type with nothing honest to put in it invites
invented entries.

## Entity types

| Folder | What one entry is |
|---|---|
| `organizations/` | A body that maintains, operates or publishes something here — never a member list |
| `countries/` | A country, created only when something here needs it |
| `building_blocks/` | An open-source reusable building block; whether it is a recognised DPG, and until when, is a field |
| `dpi/` | One DPI system in one country, at the status its source supports |
| `standards/` | A published technical or data standard |
| `frameworks/` | A lightweight CC-BY framework for one or more workflow stages |
| `glossary/` | A term of art and the meaning used here |
| `activities/` | Generated monthly log; entries live in `activities/entries/` |

`skills/` is not an entity folder: it holds agent skills that walk a team
through the workflow stages using this brain's frameworks.

`SCHEMA.yml` holds each type's full `description:` — what it means and what it
must not be cited as. Read it before drawing anything out of an entry.

## Slugs

Lowercase, hyphenated, from the name. A DPI entry's slug is
`<country-slug>-<system>` (`kenya-maisha-namba`), because the same name can
recur across countries. Country slugs are the common English short name
(`kenya`, `india`); the ISO 3166 short name is kept in `aliases`.

## Dates

| Field | Means |
|---|---|
| `status_as_of` | When the source stated a DPI's status. Required — an undated status cannot be told from a stale one. |
| `first_logged` | When the entry was added. Bookkeeping only. |
| `last_updated` | When it was last touched. Bookkeeping only. |
| `last_reviewed` | When a person confirmed it is still true. |

## Licensing and attribution

Every entry carries `licence` and `attribution`.

- **Content written for this brain** is `CC-BY-4.0`, attributed to its author.
- **Seeded third-party content keeps its source's licence.** It is never
  relicensed to CC-BY because CC-BY is this brain's default; if the source's
  terms do not allow redistribution, the entry holds facts and a link, not the
  source's text.
- A building block's own licence goes in `open_licences`, copied exactly as
  its source declares it, NC and SA licences included. That is a different
  thing from the licence of the entry describing it.

## Provenance

Every factual field rests on a `sources` entry —
`{source, method, ref, verified}` — naming a `SOURCES.md` id, a method
(`public` for a published page or registry, `document` for a cited report,
`authored` for a framework written for this brain), the exact page or record,
and the date it was read. An entry that cannot say where a fact came from
leaves the field blank.

## Contributions

Closed for the demo. When they open: anyone may propose; every proposal lands
on a staging branch; one steward reviews and promotes. Nothing reaches `main`
without that promotion, and the promote/reject log is kept, because it is the
only measure of whether contribution works.

## Rules

1. **Leave unknowns blank.** A plausible guess becomes indistinguishable from
   fact within weeks.
2. **A source's claim is only as strong as the source.** An MoU is `Planned`,
   a registry listing is not a deployment, a recognition is not an endorsement.
3. **Read before writing.** Never overwrite a file you have not read.
4. **One commit per logging event.**
5. **Never commit** credentials, tokens or keys.
6. **No personal information of any kind.**
7. **Prefer merging to duplicating.** One body registered per country is the
   usual way a brain like this degrades.
8. **Don't invent vocabulary.** Propose the term in `MASTERS.md`.
9. **Absence is not permission.** No clearance, no publication.

## Activity log format

```
- {YYYY-MM-DD}: [{type}] {name} — {one-line summary}
```
