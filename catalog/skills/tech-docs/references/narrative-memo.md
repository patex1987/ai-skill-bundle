# Narrative Memo (Six-Pager)

For a large or strategic decision that a group will read together, in the style of
Amazon's six-page narrative: meetings start with everyone reading the memo in
silence, then discuss it. The format forces the author to reason in full
sentences, where slides let gaps hide between bullets.

No authoritative public template exists: Amazon's real memos are internal, and
published section lists vary. The sections below are the common core (purpose,
goals, tenets, current state, lessons learned, proposal, and an appendix outside
the page limit) with a decision section added. Adapt the headings; keep the
narrative.

**Budget:** at most six pages of body (roughly 3,000 words), plus an appendix that
does not count. If it fits in one page, write a one-pager instead.

**Status:** `draft` → `in review` → `accepted` | `rejected` | `superseded by <link>`.

## Rules that differ from other types

- **Prose, not bullets,** in the body. Bullets are allowed for lists of facts
  (metrics, options), not for reasoning. Tables are fine for data.
- **Data in the text.** Claims carry numbers with their source and date.
- **Lead with the ask.** The TL;DR and the first section state what the reader
  will be asked to decide. A narrative is not a mystery novel.
- **Fold only the appendix.** The body is read in full, so it is never collapsed.
  The appendix (FAQ, data tables, detailed designs) goes in `<details>` blocks or
  a linked file.

```md
# <Decision or strategy as a statement>

Type: narrative memo · Status: draft · Owner: <name> · Last reviewed: <YYYY-MM-DD>

> **TL;DR:** <the recommendation and the decision asked of the readers, in two or three sentences.>

## Purpose

<Why this memo exists and what the readers will be asked to decide.>

## Goals

<What success looks like, with measurable targets and dates.>

## Tenets

<Optional. Three to five principles that settle trade-offs in this area, each one
sentence, worded so a reasonable team could choose the opposite. "Unless you know
better ones": readers may challenge them.>

## Current state

<The situation today, with data: usage, costs, incidents, user evidence. A
diagram of the current system if it helps.>

## Lessons learned

<What has been tried, what worked, what did not, and why. Honest, including our own mistakes.>

## Proposal

<The recommended approach in narrative form: what changes, in what order, at what
cost, and what it unlocks. Include one diagram of the target state.>

## Alternatives

<Each serious alternative in a short paragraph, with the reason it is not recommended.>

## Risks and mitigations

<What could go wrong, how likely, and what we will do about it.>

## Decision requested and next steps

<The exact decision, the owners, and the next milestones with dates.>

## Appendix

<details>
<summary>FAQ (<n> questions)</summary>

**Q: <hard question a reader will ask>**
A: <answer>

</details>

<details>
<summary>Supporting data: <what tables or analyses></summary>

<tables, detailed designs, estimates>

</details>
```

Review focus: can a reader state the decision after the first paragraph, does
every claim carry data, and does the FAQ answer the hardest questions rather than
the easiest?
