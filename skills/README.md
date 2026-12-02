# AI Commons skills

Four agent skills that walk a team from "we want to build something" to the
point where technical design can start — problem first, people next, design
with them, and reuse before build. Each skill applies one of this brain's
CC-BY frameworks and reads the brain for what it needs.

| Skill | Stage | Framework it applies | What it produces |
|---|---|---|---|
| `commons-discovery` | Discovery | [AS-IS to TO-BE discovery](../frameworks/as-is-to-be.md) | Discovery summary: the problem, how it works today, root causes, the future wanted |
| `commons-personas` | Persona analysis | [Persona analysis](../frameworks/persona-analysis.md) | Persona summary: three to five personas, proto or research-based |
| `commons-human-centred-design` | Human-centred design | [Human-centred design](../frameworks/human-centred-design.md) | Design summary: chosen concept, prototypes, inclusion checks, and the capabilities the solution needs |
| `commons-product-first` | Product-first reuse | [Product-first, sustainable open source](../frameworks/product-first-sustainable-open-source.md) | Reuse summary: per capability, the standards, DPI and building blocks in the brain, and a reuse / extend / build decision |

## The chain

```
commons-discovery → commons-personas → commons-human-centred-design → commons-product-first → technical design
```

- `commons-discovery` starts on everyday words — "I want to create an app
  for…", "we want to build a platform…", "help me design a solution…" — and
  insists on understanding the problem before any talk of solutions.
- Each skill ends with a short summary in a fixed shape, which the next
  skill picks up, and suggests the next skill.
- Each skill shows a one-line "where we are in the journey" marker.
- If a skill is started without the earlier stage's summary, it offers to
  run the earlier skill first. It never skips a stage silently.
- After `commons-product-first`, the next stage is technical design. There
  is no skill for it yet; the four summaries together are the brief for
  whoever does it.

Most AI tools do not remember between conversations, so keep a copy of each
summary and paste it in when you continue.

## How the skills read the brain

From a local checkout of this repository if one is available; otherwise
from the public repository `tekdi/aicommonsBrAIn` on GitHub, through raw
URLs such as
`https://raw.githubusercontent.com/tekdi/aicommonsBrAIn/main/frameworks/as-is-to-be.md`.
`INDEX.md` at the root lists every entry by name and alias. The skills never
invent a building block, digital public good or DPI system that is not in
the brain, and say so when nothing fits.

## Installing

The skills follow the common agent-skills format: one folder per skill, each
with a `SKILL.md` whose frontmatter has a `name` and a `description`. They
use no tool-specific features, so any AI tool that loads `SKILL.md` folders
can use them.

1. Get the skills: clone or download this repository, or copy the four
   folders under `skills/`.
2. Copy the four skill folders (`commons-discovery`, `commons-personas`,
   `commons-human-centred-design`, `commons-product-first`) into your AI
   tool's skills directory. Check your tool's documentation for where that
   is — often a `skills` folder in its user or project configuration
   directory. Some tools take a zipped skill folder uploaded through their
   settings instead.
3. Start a new conversation and say what you want to build. Discovery
   should start on its own; you can also ask for a skill by name.

If your tool does not support skills, you can paste a `SKILL.md` into the
conversation, or into a project's custom instructions, and ask the
assistant to follow it.

The skills need to read files from the web (or a local checkout) to use the
brain. Without that, they still coach from their own steps and say that
they could not read the brain.

## Licence

The skills and frameworks are by **Tekdi Technologies**, published under
CC-BY-4.0: reuse, adapt and share them, crediting Tekdi Technologies. They are
lightweight public versions; the product-first framework is a public version
of Tekdi's Product First, Sustainable Open Source principle.
