# Masters — AI Commons coalition brain

The controlled vocabularies every entry is tagged against. `SCHEMA.yml`
carries a generated copy (`scripts/sync_schema_vocab.py`); edit here, never
there.

## Writing terms so they can be checked

- **One term per bullet.** A term buried in a sentence is invisible to every
  automated check.
- **Keep prose out of value lists.** Notes go in their own paragraph.

## Leaving a field blank is legitimate

If nothing fits, propose a term. Never invent an uncontrolled one: it looks
authoritative and matches nothing.

**Several terms below contain commas.** In frontmatter, quote them or use a
block list — `sdgs: [Peace, justice and strong institutions]` is read by YAML
as two values and fails the vocabulary check.

---

## 1. Sustainable Development Goal

The 17 UN SDGs, by official short title, in goal order (SDG 1 first). Sources
that tag by number map one-to-one by position.

- No poverty
- Zero hunger
- Good health and well-being
- Quality education
- Gender equality
- Clean water and sanitation
- Affordable and clean energy
- Decent work and economic growth
- Industry, innovation and infrastructure
- Reduced inequalities
- Sustainable cities and communities
- Responsible consumption and production
- Climate action
- Life below water
- Life on land
- Peace, justice and strong institutions
- Partnerships for the goals

---

## 2. Public sector function

The ten divisions of the UN Classification of the Functions of Government
(COFOG). Chosen over an invented govtech list because it is the standard
public-finance taxonomy and every government already budgets against it.
Draft — open to a finer list once real queries show where these are too coarse.

- General public services
- Defence
- Public order and safety
- Economic affairs
- Environmental protection
- Housing and community amenities
- Health
- Recreation, culture and religion
- Education
- Social protection

---

## 3. DPI category

The function a DPI system or building block performs. Draft, following the
categories CDPI and the wider DPI literature use. To be checked against
docs.cdpi.dev before seeding; a category that does not hold up is removed, not
kept for completeness.

- Identity
- Payments
- Data exchange
- Registries
- Verifiable credentials
- Consent and data empowerment
- Discovery and open networks

---

## 4. DPI status

As strong as the source that states it. An MoU, a pledge or an announcement is
`Planned`.

- Live
- Piloting
- Planned
- Discontinued

---

## 5. Building block type

The DPG registry's four categories, as it uses them. Standards are their own
entity type here, not a building block type.

- Open software
- Open data
- Open content
- Open AI system

---

## 6. DPG status

The DPG registry's verdict, copied, never judged here.

- Recognised DPG
- Nominee
- Not assessed

---

## 7. Organization type

- Government
- Multilateral
- Nonprofit
- Foundation
- Company
- Open-source community
- Standards body
- Academic

---

## 8. UN region

UN M49 macro-regions.

- Africa
- Americas
- Asia
- Europe
- Oceania

---

## 9. Workflow stage

The stages of the solution-design workflow a framework serves, in order:
problem-first discovery, the people it is for, a human-centred design, then
reuse before build — and only then technical design.

- Discovery
- Persona analysis
- Human-centred design
- Product-first reuse
- Tech design

---

## 10. Content licence

The licence of an entry's own content. The brain's default is CC-BY-4.0;
seeded third-party content keeps the licence its source publishes it under.

- CC-BY-4.0
- CC-BY-SA-4.0
- CC0-1.0
- Source terms unstated

`Source terms unstated` marks an entry that carries a source's own text
(a description, say) where the source publishes no licence for it. The text
is reproduced with attribution on trust in the source, not under CC-BY.

---

## 11. Framework credit

Whose thinking a framework records. A generic framework is common practice
and is credited to no one; a named one says who in `credited_to`.

- Generic practice
- Attributed to a named originator
