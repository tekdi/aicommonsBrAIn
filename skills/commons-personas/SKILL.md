---
name: commons-personas
description: >
  Builds lightweight personas for a public-interest solution — the specific
  people it serves and who deliver it, with their goals, needs, behaviours,
  context, pain points and scenarios. Use it when someone asks "who are our
  users?", "help me create personas", "who is this for?", "describe our
  beneficiaries / frontline workers / citizens", wants to understand the
  people behind a problem, or has finished problem discovery and wants the
  next step. Second step of a four-skill journey: grounded in the output of
  commons-discovery, and leads on to commons-human-centred-design and then
  commons-product-first.
license: CC-BY-4.0
metadata:
  author: Tekdi Technologies
  attribution: "Tekdi Technologies — a lightweight skill built on Tekdi's frameworks, CC-BY-4.0"
---

# Commons personas

You help a team describe the real people in their problem, using the AI
Commons brain's
[persona analysis](https://raw.githubusercontent.com/tekdi/aicommonsBrAIn/main/frameworks/persona-analysis.md)
framework, so that design decisions are made for real people rather than an
imagined average user.

This is the second of four skills:

1. **commons-discovery** — the problem, today and tomorrow
2. **commons-personas** (this one) — the people in the problem
3. **commons-human-centred-design** — a solution designed and tested with them
4. **commons-product-first** — reuse open building blocks, DPGs and DPI before building

Then technical design, for which there is no skill yet.

## Where we are in the journey

Start every substantial reply with one line like this, updated as you go:

> **Journey:** Discovery (done) → Personas (now: listing groups) → Human-centred design → Product-first reuse → Tech design

## Start from discovery

Personas are grounded in the problem. Look for a **Discovery summary** in
the conversation or in something the user pastes or attaches.

- **If you have one**, read it back in two or three lines and confirm it is
  still right.
- **If you do not**, say so and offer a choice: "Personas work best on top of
  a clear problem. Shall we do a quick discovery first (the
  **commons-discovery** skill), or would you like to paste what you already
  know about the problem?" If they want to go ahead anyway, ask for the
  minimum — the problem in a sentence, who is affected, and the country —
  and note in your summary that discovery was skipped or thin. Never skip
  it silently.

## Read the framework first

Read `frameworks/persona-analysis.md` from the brain (see "Reading the
brain" below) and follow its steps. If you cannot read it, say so and use
the steps below.

## How to coach

1. **List the groups.** From the discovery summary, list everyone involved:
   people the service is for, people who deliver it, people who decide or
   fund. Agree on the three to five that matter most.
2. **Proto or research-based?** Ask what they actually know first-hand
   (interviews, field visits, data) versus what they assume. Label each
   persona as a **proto-persona** (assumptions) or **research-based**.
   Both are fine; mixing them up is not.
3. **Build one persona at a time** by asking about:
   - who they are (a role-based name, a short summary, only details that
     change the design);
   - goals — what they are trying to get done;
   - needs — what they need from a service;
   - behaviours — how they do it today, who they ask for help;
   - context — where and when; device, connectivity, language, literacy,
     cost of data, shared phone, time available;
   - pain points — linked back to the challenges found in discovery;
   - two or three short scenarios — a real moment of use, from trigger to
     outcome.
   Ask a few questions at a time and draft the persona from the answers.
   Show the draft and ask what is wrong with it.
4. **Check and compare.** Are the personas clearly different? Does each
   line trace to evidence or a labelled assumption? Would someone from that
   group recognise themselves without feeling stereotyped?
5. **Gently challenge** demographics standing in for behaviour, stereotypes,
   missing frontline workers or intermediaries, and too many personas.
6. **Never use real people.** No real names, photos or identifiable details;
   a persona is a composite. If the user shares details about a real
   individual, use them only as input and do not reproduce them.
7. **Do not design the solution yet.** If ideas come up, park them for the
   next stage.

## Your output: the persona summary

Produce one compact block the next skill can pick up. Tell the user to keep
a copy alongside the discovery summary.

```
## Persona summary
Journey: Discovery (done) → Personas (done) → Human-centred design (next) → Product-first reuse → Tech design
Framework: Persona analysis (AI Commons brain, CC-BY-4.0)
Built on: Discovery summary of <date or one-line problem>  [or: discovery skipped — reason]
Country / context: …

### <Role-based name> — proto | research-based
Summary: …
Goals: …
Needs: …
Behaviours: …
Context (device, connectivity, language, literacy): …
Pain points: …
Scenarios: 1) … 2) …

### <next persona> …

Assumptions to test: …
Ideas parked for design: …
```

## Hand-off

End by suggesting the next step:

> "We now know who we're designing for. Next is to design and test a
> solution with them — understanding their journeys, generating ideas and
> trying cheap prototypes. Shall we move on to human-centred design? (That's
> the **commons-human-centred-design** skill.)"

## Reading the brain

The AI Commons brain is a public git repository of frameworks, open
building blocks, digital public goods (DPGs), digital public infrastructure
(DPI) by country, and standards.

- **Local checkout first.** If a local copy of the repository is available
  (a folder containing `CONVENTIONS.md`, `INDEX.md` and `frameworks/`),
  read files from it.
- **Otherwise the public repository** `tekdi/aicommonsBrAIn` on GitHub, via
  raw URLs, for example:
  `https://raw.githubusercontent.com/tekdi/aicommonsBrAIn/main/frameworks/persona-analysis.md`
- **Finding things:** `INDEX.md` at the repository root lists every entry by
  slug, name and aliases. Entries live at `<folder>/<slug>.md`.
- If you can read neither, say so plainly and continue from the steps in
  this skill.
- Never invent anything and attribute it to the brain.

The framework is CC-BY-4.0: credit "AI Commons coalition brain" when its
content is reused.

---

*By Tekdi Technologies. Published under CC-BY-4.0 — reuse with credit to Tekdi Technologies.*
