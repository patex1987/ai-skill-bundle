# One-Pager (Mini Design Doc)

For a decision on a small or medium change: one team, weeks not quarters, a few
reasonable options. Based on the design doc structure described in "Design Docs at
Google" (context and scope, goals and non-goals, the design, alternatives
considered, cross-cutting concerns), cut to fit one page.

**Budget:** the visible body fits one printed page, about 500 words plus one
diagram. Depth goes into `<details>` blocks or an appendix. If the visible body
will not fit, write a narrative memo instead.

**Status:** `draft` → `in review` → `accepted` | `rejected` | `superseded by <link>`.
When accepted, extract any decision that passes the ADR significance test into an
ADR with the `adr` skill.

~~~md
# <Proposal as a short imperative phrase>

Type: one-pager · Status: draft · Owner: <name> · Last reviewed: <YYYY-MM-DD>

> **TL;DR:** <proposal in one sentence>. <Why now in one sentence>. Decision needed from <who> by <date>.

## Context and scope

<The situation and the problem, in three to five sentences. Link the issue.
Facts only; the proposal comes later.>

## Goals and non-goals

- Goal: <measurable where possible>
- Non-goal: <something a reader could reasonably expect, deliberately excluded>

## Proposal

<The design in a few short paragraphs or bullets: the components touched, the
data or control flow, and the interfaces that change.>

```mermaid
flowchart LR
  ...
```
*Caption: <the question this diagram answers>.*

## Alternatives considered

| Option | Why not |
|---|---|
| <Alternative A> | <the deciding reason> |
| Do nothing | <cost of the status quo> |

## Risks and cross-cutting concerns

- Security and privacy: <impact or "none">
- Operations and observability: <new alerts, dashboards, runbooks>
- Migration and rollback: <how to undo it>

## Open questions

- <question>, owner: <name>

<details>
<summary>Detail: <what is inside, e.g. "capacity estimate and API sketch"></summary>

<supporting analysis, estimates, API shapes, data>

</details>
~~~

Review focus: are the non-goals real, is at least one serious alternative named
with an honest reason, and is rollback possible?
