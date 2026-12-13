# Architecture Overview

Describes how the system is built **now**, not what is planned. A new session or a
new joiner reads it instead of reverse-engineering the code.

`plan-sweep` and `plan-validation` propose edits to this same document; they keep
the header line and the sections below.

**Status:** `current` | `outdated`. Instead of `Last reviewed`, this type uses the
"Last verified against <commit>" line, because it is checked section by section
against the code.

## Layout

- `docs/architecture/overview.md` is the entry point and links every other
  architecture document.
- Split a topic into its own document (`data-model.md`, `integrations.md`) only
  when its overview section outgrows about a screen.
- Decisions live in ADRs (`docs/adr/`). Link them; do not restate them.

## Template

~~~md
# Architecture Overview

Type: architecture overview · Status: current · Owner: <team>
Last verified against <commit> on <YYYY-MM-DD>.

> **TL;DR:** <what the system does, its main parts, and its most important constraint, in two or three sentences.>

## Purpose and boundaries

<What this system does and what it deliberately does not do.>

## System context

```mermaid
flowchart LR
  user([Customer]) --> web[Web app]
  web --> api[API service]
  api --> db[(Database)]
  api --> ext[[Payment provider]]
```
*Caption: who and what the system talks to.*

## Components

| Component | Responsibility | Entry point |
|---|---|---|
| <name> | <one line> | `<path>` |

## Data and control flow

<How a typical request or job moves through the components. A sequence diagram
for the most important flow.>

## External dependencies

<Services, stores, queues, and third-party APIs, and how each is reached.>

## Key decisions

- [NNNN. <Title>](../adr/NNNN-kebab-title.md)

## Known gaps

<Known limits, debt, and unverified areas, each with a link to an issue.>
~~~

## Rules

- Describe what the code does now, with `path` references. Future work goes under
  known gaps, with a link.
- When updating a section, check it against the code and update the "last
  verified" line. Do not change that line for sections you did not check.
- Diagrams follow the C4 idea of levels: a system context diagram and a container
  (deployable units) diagram are enough for most teams. Draw component-level
  diagrams only for the part a reader is likely to change.
