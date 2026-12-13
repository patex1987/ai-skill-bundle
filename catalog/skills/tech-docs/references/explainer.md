# Explainer

Builds understanding of a concept, subsystem, or design: the "explanation" kind in
the Diátaxis framework. It answers "Can you tell me about ...?" and "Why is it like
this?", not "How do I ...?".

**Status:** `current` | `outdated`.

## Rules

Following Diátaxis's guidance for explanation:

- **Title it "About <subject>"** or as the "why" question it answers. A why
  question keeps the scope bounded.
- **Give context:** history, design decisions, constraints, and the alternatives
  that were rejected. Explanation can and should discuss alternatives and admit
  opinion, labelled as such.
- **Make connections** to neighbouring concepts and documents.
- **Keep instructions and reference out.** Step-by-step procedures belong in a
  how-to guide or runbook, and exhaustive option lists in reference docs. Link them.
- **Start with the mental model:** one diagram and a paragraph that a newcomer can
  hold in their head, then add detail in layers.

~~~md
# About <subject>

Type: explainer · Status: current · Owner: <name or team> · Last reviewed: <YYYY-MM-DD>

> **TL;DR:** <the one idea a reader should leave with, in two or three sentences.>

## The mental model

<A short paragraph and one diagram showing the moving parts and how they relate.>

```mermaid
flowchart LR
  ...
```
*Caption: <what the diagram shows>.*

## Key terms

| Term | Meaning here |
|---|---|
| <term> | <one-line definition> |

## How it works

<The mechanism in a few short sections, each answering one question a newcomer
would ask. Use a sequence diagram for interactions over time.>

## Why it is like this

<Decisions, constraints, and rejected alternatives, linking ADRs.>

## Common misconceptions

- <misconception>: <what is actually true>

<details>
<summary>Deeper detail: <topic></summary>

<edge cases, history, performance notes>

</details>

## Related

- How-to: <link> · Reference: <link> · ADRs: <links>
~~~

Review focus: after the TL;DR and the mental model, can a newcomer explain the
subject to someone else, and is there no step-by-step procedure hiding in the text?
