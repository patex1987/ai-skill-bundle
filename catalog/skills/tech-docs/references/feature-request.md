# Feature Request

Agrees what a feature should do, and why, before anyone designs how. It combines
three established formats:

- **Shape Up pitch** (Basecamp): problem, appetite, solution sketch, rabbit holes,
  and no-gos. The appetite (how much time the problem is worth) bounds the solution.
- **OpenSpec change proposal**: behaviour written as requirements (`SHALL`) with
  `#### Scenario:` blocks of WHEN/THEN steps.
- **Working Backwards** (Amazon PR/FAQ): start from the customer and the outcome.

**Status:** `proposed` → `accepted` | `rejected` → `shipped` (link the PR or release).

## When the repository already uses a framework

- An `openspec/` folder exists: write an OpenSpec change instead
  (`openspec/changes/<change>/proposal.md` plus delta specs) and follow its
  conventions. Put the problem and appetite into `proposal.md` as `## Why` and
  `## What Changes` (plus `## Impact`), and move each `### Requirement:` block
  under `## ADDED Requirements` in `specs/<capability>/spec.md`. Every requirement
  needs SHALL or MUST and at least one `#### Scenario:`.
- BMAD planning artifacts exist (a PRD with epics and stories): write or extend the
  BMAD PRD. This template is lighter and suits a single feature, not a product.
- The team writes PR/FAQs: draft the press release first, then this template's
  requirements as the internal FAQ's answer to "what exactly will it do?".

```md
# <Feature as the user-visible outcome>

Type: feature request · Status: proposed · Owner: <name> · Last reviewed: <YYYY-MM-DD>

> **TL;DR:** <who> can <do what> so that <outcome>. Appetite: <timebox>. Decision needed from <who> by <date>.

## Problem

<One concrete story showing why the status quo fails, with evidence: support
tickets, metrics, user quotes. Who is affected and how often.>

## Appetite

<How much time this is worth, e.g. "2 weeks, one engineer". The solution must fit.>

## Proposed solution

<The core elements, in a form a reader understands immediately: a short flow, a
rough sketch, or a diagram. Not a detailed design.>

## Requirements

### Requirement: <stable name>
The system SHALL <behaviour>.

#### Scenario: <name>
- **WHEN** <trigger or context>
- **THEN** <observable outcome>

## No-gos (out of scope)

- <thing deliberately not covered, to fit the appetite>

## Rabbit holes and risks

- <known unknown or tricky detail>: <how the proposal avoids or bounds it>

## Success measure

<metric, baseline, target, and when it will be checked>

## Open questions

- <question>, owner: <name>

<details>
<summary>Evidence and alternatives considered</summary>

<research, data, competitor notes, options rejected and why>

</details>
```

Review focus: is the problem one concrete story with evidence, does every
requirement have a scenario a tester could run, and do the no-gos protect the appetite?
