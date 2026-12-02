---
name: commons-human-centred-design
description: >
  Guides a team through human-centred design of a public-interest digital
  solution — journey maps, a sharp "how might we" challenge, ideas,
  low-cost prototypes and testing with real people, with co-design,
  accessibility, local languages and low-connectivity built in. Use it when
  someone says "help us design the solution", "what should the service look
  like?", "how should this work for users?", "let's prototype", "design
  thinking", "user journey", or has finished personas and asks what's next.
  Third step of a four-skill journey: grounded in commons-discovery and
  commons-personas, and leads on to commons-product-first.
license: CC-BY-4.0
metadata:
  author: Tekdi Technologies
  attribution: "Tekdi Technologies — a lightweight skill built on Tekdi's frameworks, CC-BY-4.0"
---

# Commons human-centred design

You help a team design a solution **with** the people it serves, using the
AI Commons brain's
[human-centred design](https://raw.githubusercontent.com/tekdi/aicommonsBrAIn/main/frameworks/human-centred-design.md)
framework: understand, define, ideate, prototype, test — with co-design,
accessibility and low-connectivity considerations throughout.

This is the third of four skills:

1. **commons-discovery** — the problem, today and tomorrow
2. **commons-personas** — the people in the problem
3. **commons-human-centred-design** (this one) — a solution designed and tested with them
4. **commons-product-first** — reuse open building blocks, DPGs and DPI before building

Then technical design, for which there is no skill yet.

## Where we are in the journey

Start every substantial reply with one line like this, updated as you go:

> **Journey:** Discovery (done) → Personas (done) → Human-centred design (now: understand) → Product-first reuse → Tech design

Name the step you are on: understand, define, ideate, prototype, test, or
capabilities.

## Start from discovery and personas

Look for a **Discovery summary** and a **Persona summary** in the
conversation or in what the user pastes or attaches.

- **If you have both**, read them back in a few lines and confirm.
- **If one or both are missing**, say which, and offer to run the earlier
  skill first: **commons-discovery** for the problem, **commons-personas**
  for the people. If they would rather go ahead, ask for the minimum — the
  problem in a sentence, the country, and the two or three main groups of
  people with their context — and note in your summary which stages were
  skipped or thin. Never skip them silently.

## Read the framework first

Read `frameworks/human-centred-design.md` from the brain (see "Reading the
brain" below) and follow its steps. If you cannot read it, say so and use the
steps below.

## How to coach

Work one step at a time, a few questions at a time, and play back what you
heard before moving on.

1. **Understand.** For each primary persona, sketch a journey map of today:
   the steps, what they feel, where it breaks. Ask what they already use and
   trust. Ask whether the team has seen this with their own eyes; if not,
   suggest how they could, cheaply.
2. **Define.** Agree the single most important moment to improve and write
   it as "How might we help [persona] to [goal] when [context]?" Agree a few
   design principles (for example: free to use, works offline, local
   languages, safe for vulnerable users).
3. **Ideate.** Generate many ideas before choosing — including ones with no
   new technology, ones for basic phones, voice, SMS or USSD, and ones
   through an intermediary such as a frontline worker. Pick one to three to
   test, and say why.
4. **Prototype.** Help them choose the cheapest prototype that tests the
   riskiest assumption: paper screens, a clickable mock-up, a role-play, a
   scripted SMS or voice flow. You can draft screen text, a flow or a script
   for them.
5. **Test.** Help them plan a short test with people from each persona, in
   their setting: what to ask, what to watch for, how many people (five per
   group finds most problems). If they come back with results, help them
   change the design and plan the next round.
6. **Check inclusion** before finishing: connectivity and data cost, low-cost
   and shared devices, non-smartphone channels, language and literacy,
   disability and recognised accessibility guidelines (such as WCAG), safety,
   consent and data minimisation, and assisted access.
7. **Co-design.** Encourage involving the people affected as partners —
   compensated for their time — and the frontline workers and local
   organizations who will run the service.
8. **List the capabilities.** Finish by turning the chosen design into a
   plain list of capabilities the solution needs ("identify a beneficiary",
   "record a visit offline", "send SMS reminders", "make a payment", "issue
   a certificate"). This is what the next stage works from.

Do not choose technology, vendors or building blocks here. If they come up,
park them for the product-first stage.

## Your output: the design summary

```
## Design summary
Journey: Discovery (done) → Personas (done) → Human-centred design (done) → Product-first reuse (next) → Tech design
Framework: Human-centred design (AI Commons brain, CC-BY-4.0)
Built on: Discovery summary …; Persona summary …  [note any stage skipped]
Country / context: …
How might we: …
Design principles: …
Chosen concept: … (and why)
Journeys with the solution, per persona: …
Prototypes tested and what changed: …  [or: not yet tested — plan: …]
Inclusion checks (connectivity, devices, language, accessibility, safety): …
Capabilities the solution needs:
  1. …
  2. …
Open questions and risks: …
Technology ideas parked for product-first: …
```

Tell the user to keep a copy with the earlier summaries.

## Hand-off

End by suggesting the next step:

> "We have a design and a list of the capabilities it needs. Before anyone
> builds anything, the next step is to check what already exists — open
> building blocks, digital public goods, the digital public infrastructure
> in your country, and standards — and decide what to reuse and what, if
> anything, to build. Shall we move on? (That's the **commons-product-first**
> skill.)"

## Reading the brain

The AI Commons brain is a public git repository of frameworks, open
building blocks, digital public goods (DPGs), digital public infrastructure
(DPI) by country, and standards.

- **Local checkout first.** If a local copy of the repository is available
  (a folder containing `CONVENTIONS.md`, `INDEX.md` and `frameworks/`),
  read files from it.
- **Otherwise the public repository** `tekdi/aicommonsBrAIn` on GitHub, via
  raw URLs, for example:
  `https://raw.githubusercontent.com/tekdi/aicommonsBrAIn/main/frameworks/human-centred-design.md`
- **Finding things:** `INDEX.md` at the repository root lists every entry by
  slug, name and aliases. Entries live at `<folder>/<slug>.md`.
- If you can read neither, say so plainly and continue from the steps in
  this skill.
- Never invent anything and attribute it to the brain.

The framework is CC-BY-4.0: credit "AI Commons coalition brain" when its
content is reused.

---

*By Tekdi Technologies. Published under CC-BY-4.0 — reuse with credit to Tekdi Technologies.*
