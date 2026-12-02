---
name: "Product-first, sustainable open source"
type: framework
schema_version: 1
aliases:
  - "Product first"
  - "Product-first reuse"
  - "Sustainable open source"
  - "Reuse before build"
workflow_stages:
  - "Product-first reuse"
credit: "Attributed to a named originator"
credited_to: "Tekdi Technologies"
purpose: "Reuse open products, building blocks, digital public goods and digital public infrastructure before building, build what you must as reusable product, and give improvements back so the open source stays sustainable."
related_frameworks:
  - as-is-to-be
  - persona-analysis
  - human-centred-design
licence: CC-BY-4.0
attribution: "Tekdi Technologies. A lightweight public version of Tekdi Technologies' Product First, Sustainable Open Source principle; CC-BY-4.0 — reuse with credit to Tekdi Technologies."
sources:
  - source: authored
    method: authored
    ref: "Lightweight public version, written for this brain, of Tekdi Technologies' Product First, Sustainable Open Source principle"
    verified: "2026-12-02"
first_logged: "2026-12-02"
last_updated: "2026-12-02"
---

# Product-first, sustainable open source

*A lightweight public version of a principle from Tekdi Technologies,
published under CC-BY-4.0. It carries the core idea; it is not Tekdi's full
practice.*

Most of what a public-interest solution needs has already been built
somewhere: identity, payments, registries, forms, messaging, learning,
health records, credentials. Rebuilding those capabilities spends money and
years on things that are not the problem you set out to solve, and leaves a
system nobody else can maintain.

The principle has two halves that only work together:

- **Product first** — reuse what exists before building, and when you must
  build, build a reusable product, not one-off project code.
- **Sustainable open source** — improve the open things you reuse and give
  the improvements back, so the commons gets stronger instead of being used
  up.

## The pyramid

Picture the solution as a pyramid.

- **The base** is what you should not build: open standards, open
  frameworks, digital public infrastructure already running in the country,
  and reusable open-source products and building blocks, including digital
  public goods.
- **The apex** is what is genuinely new about your solution — and only
  **if it is actually needed**. Many solutions need little or no apex.

The bigger and lower the common base, the less you build and maintain
yourself, and the more of your effort goes into what is genuinely new.

## When to use it

After discovery, persona analysis and human-centred design, when you have a
list of the capabilities the solution needs — and **before** technical
design. Picking building blocks before the problem and the people are
understood is solution-first thinking with an open-source badge.

## The steps

### 1. List the capabilities

Take the capability list from the design stage. Write each as something the
solution must do ("register a household", "verify a person", "pay a
benefit", "work offline and sync").

### 2. Look for what already exists, from the bottom up

For each capability, ask in this order:

- **Standards** — is there an open standard for this data or exchange?
- **DPI** — is there digital public infrastructure in this country that
  already does it (national ID, payments, data exchange, registries,
  credentials)?
- **Building blocks** — is there an open-source product or building block,
  perhaps a recognised digital public good, that does it?

In this brain: look in [`building_blocks/`](../building_blocks.md) for open-source
reusable blocks, with their licences and whether the Digital Public Goods
Alliance registry recognises them (`dpg_status`, and `dpg_expiry` where the
registry states one); in [`dpi/`](../dpi.md) for DPI by country; and in
`countries/<your-country>.md` for what points at your country.

### 3. Check fit, honestly

For each candidate:

- Does it actually do what this capability needs, for these personas?
- What is its licence, and does it allow what you plan to do?
- Is it alive — recent releases, active maintainers, a community?
- Can people in your country run, host and support it?
- Does it meet your languages, accessibility, data protection and
  connectivity needs?

**Recognition is not proof of fitness.** A digital public good met a
standard when assessed; that says nothing about quality, maturity or fit
for your context. A country appearing in a block's self-reported
deployments is not evidence it runs there.

### 4. Decide: reuse, extend or build

For each capability, record one of:

- **Reuse** as is, or with configuration;
- **Extend** an existing block, and plan to contribute the extension back;
- **Build** — only where nothing fits, with the reason written down.

### 5. Build what you build as product

- Keep configuration, content and anything specific to one deployment
  **separate** from the code, so the next team changes settings, not code.
- Design changes to shared blocks so they can go back upstream. Decide this
  while designing: reusability retrofitted into a shipped system is a
  rewrite.
- Publish under an open licence, with documentation someone else can follow.

### 6. Plan for sustainability

- Who maintains each block you depend on, and how will you contribute back?
- Who maintains what you build after the project ends?
- What does it cost to run each year, and who pays?

### 7. Capture the non-functional requirements

Scale, performance, availability, offline use, languages, security, privacy,
data residency and hosting. These drive the technical design, so write them
down here.

## Know when it does not apply

Some situations require closed code, or keep differentiating parts
proprietary on top of open foundations. Recognise that early rather than
forcing the principle. Even where code is open, data and local knowledge
usually are not.

## What a good output looks like

A table with one row per capability: the need, the candidates considered
(standard, DPI, building block), the decision (reuse, extend or build), the
reason, licence and maintenance notes — plus the non-functional
requirements and a short list of what you will contribute back.

## Common mistakes

- Choosing a favourite platform first and fitting the problem to it.
- Treating a DPG badge as a quality guarantee.
- Forking a block and never contributing back, so you maintain it alone
  forever.
- Building a one-off "for now", planning to make it reusable later.
- Forgetting the running and maintenance cost.

## What comes next

Move to the **Tech design** stage: architecture, data, integration with the
chosen DPI and building blocks, security and deployment, driven by the
non-functional requirements captured here. This brain has no tech design
framework yet. This stage follows
[AS-IS to TO-BE discovery](as-is-to-be.md),
[persona analysis](persona-analysis.md) and
[human-centred design](human-centred-design.md).

*Licence: CC-BY-4.0. Credit "Principle: Tekdi Technologies; public version:
AI Commons coalition brain".*

---

## Related

<!-- Generated by scripts/build_backlinks.py — edits between the markers will be overwritten. -->
<!-- BEGIN GENERATED LINKS -->

**Related frameworks**

- [AS-IS to TO-BE discovery](../frameworks/as-is-to-be.md)
- [Persona analysis](../frameworks/persona-analysis.md)
- [Human-centred design](../frameworks/human-centred-design.md)

**Frameworks**

- [AS-IS to TO-BE discovery](../frameworks/as-is-to-be.md)
- [Human-centred design](../frameworks/human-centred-design.md)
- [Persona analysis](../frameworks/persona-analysis.md)

<!-- END GENERATED LINKS -->
