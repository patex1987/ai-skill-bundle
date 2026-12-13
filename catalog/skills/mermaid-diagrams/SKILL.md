---
name: mermaid-diagrams
description: Draw small, correct Mermaid diagrams for engineering documents - flowcharts for processes and activities, sequence diagrams for interactions, state diagrams for lifecycles, ER diagrams for data, and flowchart-with-subgraphs or C4 for system design - chosen by the question the reader asks, written to render on common Markdown hosts, and checked before handing back. Use when a document, ticket, PR, or answer needs a diagram, or when a Mermaid diagram fails to render or is unreadable.
license: MIT-0
metadata:
  routing-tier: balanced
  routing-effort: low
  tags: [diagrams, mermaid, documentation, architecture]
---

# Mermaid Diagrams

A diagram answers one question faster than prose can. A diagram that tries to
answer every question answers none. Choose the type from the question, keep it
small, and make sure it renders where the reader will see it.

## 1. Choose the diagram from the question

| The reader asks | Use | Notes |
|---|---|---|
| How does this process or activity flow, where does it branch? | `flowchart` | Activity diagrams map here. Use subgraphs as swimlanes for who does what. |
| Who calls whom, in what order? | `sequenceDiagram` | API calls, async messages, retries. |
| What states can this thing be in, and what moves it? | `stateDiagram-v2` | Order, booking, or job lifecycles. |
| What are the data entities and their relations? | `erDiagram` | Singular entity names. |
| What are the building blocks and boundaries of the system? | `flowchart` with `subgraph` boundaries | The most portable choice for system design. |
| The same, in C4 terms (context, container, component) | `C4Context`, `C4Container` | Experimental: syntax may change and layout is manual. Prefer the flowchart version unless the team requires C4 notation. |
| How do types or classes relate? | `classDiagram` | Only when the type structure is the point. |
| When does what happen? | `gantt` or `timeline` | Plans and histories. |

Avoid beta diagram types (for example `architecture-beta`) in documents meant to
last, unless the user accepts that the syntax may change and that some hosts do
not render them.

For system design, draw separate diagrams per level instead of one large one: a
system context diagram (users and external systems), then a container diagram
(deployable units and stores), then a component diagram only for the part a reader
will change. Templates for each type are in
[references/recipes.md](references/recipes.md).

## 2. Keep it readable

- **One question per diagram,** stated in a caption line under it: `*Caption: how a
  booking request reaches the payment provider.*`
- **About 15 nodes at most.** More means split by level, by concern, or by
  happy path versus error path.
- **Direction:** `flowchart LR` for pipelines and request flows, `TD` for
  hierarchies and decision trees.
- **Short IDs, readable labels:** `api["Booking API"]`. Label edges with verbs:
  `api -->|reserves seats| db`.
- **Shapes with meaning, used consistently:** `[(Database)]` for stores,
  `([Actor])` for people, `[[External system]]` for third parties, `{Decision?}`
  for branches.
- **No hard-coded colours** unless they encode meaning; diagrams must read in
  light and dark themes. If colour encodes meaning, add a legend line in the caption.
- **Accessibility:** add `accTitle:` and `accDescr:` lines, and say in the text
  what the diagram shows. Never let a diagram carry the only copy of a fact.

## 3. Avoid the syntax traps

- Quote any label with spaces, punctuation, or parentheses: `id["Text (with) parens"]`.
- Lowercase `end` as a node ID or label breaks flowcharts and sequence diagrams:
  write `End` or quote it. (It is correct as the keyword that closes a `subgraph`
  or an `alt` block.)
- A node ID starting with `o` or `x` right after `---` or `-->` is read as an edge
  marker (`A---oB`): add a space or capitalize.
- `%%` comments go on their own line and must not contain `{}`.
- A `direction` inside a subgraph is ignored when its nodes link outside it.
- Declare every ID once; a typo in an ID silently creates a second node that takes
  the edge.
- Misspelled config keys are ignored silently; a misspelled keyword breaks the
  whole diagram.
- Mermaid 12 changed default layout and look. If appearance matters, set it
  explicitly in the diagram's frontmatter (for example
  `config: {layout: dagre, look: classic}`) rather than relying on defaults.

## 4. Check before handing back

1. If the Mermaid CLI (`mmdc`) is available, render each diagram (`mmdc -i
   diagram.mmd -o /tmp/out.svg` or the repository's own docs check) and fix any
   error. It needs a headless browser; do not install one without agreement.
2. Otherwise, check every diagram against section 3 line by line, and say in the
   hand-back that it was not rendered.
3. Hosts lag behind Mermaid releases. If you are unsure what a host supports,
   suggest the user renders a block containing only `info` there, which prints the
   host's Mermaid version.

## Fixing a broken diagram

Read the error line if there is one, then check the traps in section 3 in order:
unquoted labels, `end`, edge-marker IDs, undeclared IDs, comments. Change one thing
at a time. If the type itself is unsupported on the host, fall back to a
`flowchart` that answers the same question.
