---
name: tech-docs
description: Write, standardize, or audit engineering documents with one house standard - one-pagers, six-page narrative memos, architecture overviews, runbooks, feature requests, and explainers - each with a fixed template, a shared header and TL;DR, Mermaid diagrams, and a chosen destination (by default Markdown under docs/). Optionally stages reusable excerpts for the user's knowledge base. Use when asked to write or restructure a design doc, one-pager, six-pager, runbook, playbook, feature request, proposal, PRD, explainer, or architecture document, or to make existing docs consistent. ADRs go through the adr skill and tickets through readable-writing. For an implementation plan, use principal-engineer-planner; for an investigation write-up before work, use codebase-research.
license: MIT-0
metadata:
  routing-tier: balanced
  routing-effort: medium
  tags: [documentation, architecture, runbooks, proposals, writing]
---

# Tech Docs

One standard for every engineering document, so a reader always finds the same
things in the same places. The document type decides the template; the shared
rules below decide everything else.

## 1. Choose the document type

Pick the type from what the reader needs to do with it. If two types fit, the
document is probably two documents.

| Reader needs to | Type | Template | Default location |
|---|---|---|---|
| decide on a small or medium change | **one-pager** (mini design doc) | [one-pager](references/one-pager.md) | `docs/design/` |
| decide on a large or strategic change, read in a meeting | **narrative memo** (six-pager) | [narrative-memo](references/narrative-memo.md) | `docs/design/` |
| know why one hard-to-reverse decision was made | **ADR** | use the `adr` skill | `docs/adr/` |
| understand how the system is built now | **architecture overview** | [architecture-overview](references/architecture-overview.md) | `docs/architecture/` |
| respond to an alert or run an operation | **runbook** | [runbook](references/runbook.md) | `docs/runbooks/` |
| agree what a feature should do before building it | **feature request** | [feature-request](references/feature-request.md) | `docs/proposals/` |
| understand a concept, subsystem, or "why it is like this" | **explainer** | [explainer](references/explainer.md) | `docs/explainers/` |
| track one piece of work | **ticket** | use the `readable-writing` skill | the issue tracker |

Tutorials, step-by-step how-to guides, and API reference are separate document
kinds (the Diátaxis framework). This skill does not template them. Keep them
apart from the types above and link between them.

## 2. Apply the shared standard

Every document, whatever its type:

```md
# <Title that states the subject or the decision>

Type: <type> · Status: <status> · Owner: <name or team> · Last reviewed: <YYYY-MM-DD>

> **TL;DR:** <two or three sentences: what this is, the conclusion or ask, and who must act.>

<body from the type's template>
```

- **Header line.** Status values come from the type's template. `Last reviewed`
  changes only when someone checks the content against reality.
- **TL;DR.** Written last, read first. A reader who stops there must know the
  conclusion and whether they need to act.
- **Readability.** Follow the `readable-writing` skill: the first screen holds the
  point, essentials stay visible, and long detail goes into `<details>` blocks or
  an appendix. If that skill is not installed: short paragraphs, specific
  headings, and nothing the reader must act on hidden.
- **Diagrams.** Use Mermaid in fenced `mermaid` blocks, following the
  `mermaid-diagrams` skill when it is installed. Give every diagram a one-line
  caption saying what question it answers, and keep it small.
- **Files.** One document per file, kebab-case name stating the subject
  (`seat-hold-expiry.md`, not `doc1.md` or `notes.md`). Link related documents
  both ways.
- **Facts.** Cite code as `path` or `path:line`, link issues, dashboards, and
  ADRs, and mark anything unverified as such. Never invent numbers, owners, or
  decisions: ask, or leave a visible `TODO(owner):` the author must resolve.

## 3. Choose the destination

Resolve where the document goes before writing it:

1. If the repository overlay for this skill (`.ai/overlays/tech-docs.md`) names a
   destination for this type, use it.
2. If the request names a path, or the repository already keeps this type in a
   folder, use it.
3. Otherwise, ask the user, offering the default location from the table and any
   destination they have named before. Remember the answer for the session.
4. Destinations other than local Markdown (a wiki, a shared docs tool) need a
   connector or tool that can write there, and the user's explicit request. Without
   one, write the Markdown locally and say where it would need to go.

Create a folder only when writing its first document. If the folder has a
`README.md` index, add the new document to it. See
[references/publishing.md](references/publishing.md) for the overlay format and
index conventions.

## 4. Modes

- **write**: gather the facts (ask for what is missing), fill the template, run the
  checklist. Outside the repository (a wiki or shared docs tool), show the draft
  before writing it; in the repository, write the file and show the diff.
- **standardize**: convert an existing document to its type's template. Move
  content, do not drop it. List every passage you removed or could not place, and
  keep the original's facts and decisions. One document per change, so the diff stays reviewable.
- **audit**: list the documents under the chosen folders with their detected type,
  status, and last-reviewed date, and report what does not meet the standard
  (missing TL;DR, missing header, stale review date, wrong folder, two types in one
  file). Change nothing until the user picks what to fix.

## 5. Knowledge-base excerpt (optional)

When the user asks, or accepts your one-line offer after a document with reusable
lessons, prepare a knowledge-base excerpt. Follow
[references/publishing.md](references/publishing.md#knowledge-base-excerpts): keep
only knowledge that holds beyond this repository, strip project names and private
details, and hand it to the knowledge base's own ingest workflow. Never edit the
knowledge base unless the user explicitly asks in this session.

## 6. Checklist before handing back

- [ ] The type is right, and the document holds one type.
- [ ] Header line and TL;DR are present; the TL;DR states the conclusion or ask.
- [ ] Every required section of the template is filled or explicitly marked not applicable.
- [ ] Essentials are visible; only detail is folded.
- [ ] Diagrams have captions and render (no syntax errors).
- [ ] Facts are cited or marked unverified; no invented owners, numbers, or decisions.
- [ ] The file is in the chosen destination and linked from its index or parent document.

Report what was written or changed, where, and anything left as a `TODO` for the
author. Do not commit unless asked.
