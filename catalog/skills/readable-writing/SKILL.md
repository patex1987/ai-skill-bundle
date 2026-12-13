---
name: readable-writing
description: Make tickets, issues, pull request descriptions, READMEs, and Markdown documents readable by engineers who skim. Put the point and the ask on the first screen, layer the detail below it, and fold logs, background, and analysis into collapsible details blocks. Use when writing or reviewing a ticket, issue, PR description, README, or other prose Markdown meant for human readers, when the user complains about walls of text, or when asked for a ticket template. Documents with their own template (design docs, runbooks, ADRs, plans) follow that skill and take only the readability rules from this one. For code readability, use code-readability.
license: MIT-0
metadata:
  routing-tier: balanced
  routing-effort: low
  tags: [writing, documentation, tickets, readability]
---

# Readable Writing

Engineers skim. A wall of text gets skipped, and the important line in its fourth
paragraph is never read. The fix is structure, not brevity alone: show what the
reader needs to decide or act on first, and fold everything else away so it is
there for the reader who wants it.

## Order of authority

1. The repository's own templates (`.github/ISSUE_TEMPLATE/`, PR template, doc
   templates) and its overlay for this skill (`.ai/overlays/readable-writing.md`).
2. For design docs, runbooks, and other documents (not tickets): the document-type
   templates of the `tech-docs` skill, when it is installed.
3. This skill.

## The first-screen rule

A reader who stops after the first screen (about ten lines) must know:

1. **What this is about.** The title states the outcome or the problem, not the
   topic: "Seat holds expire after 2 minutes instead of 10", not "Seat hold issue".
2. **Why it matters.** Impact in one sentence, with a number where there is one.
3. **What is asked of them.** A decision, a review, an action, or nothing (FYI).
   Name the person or role and the date if there is one.

Draft these as a two- or three-line **TL;DR** under the title, and rewrite it last
so it matches the body. Then layer:

| Layer | Holds | Form |
|---|---|---|
| 1. Summary | outcome, impact, the ask | 2–3 sentences, always visible |
| 2. Key facts | acceptance criteria, decision, steps, risks | bullets, checkboxes, or a small table, always visible |
| 3. Detail | background, analysis, alternatives, logs, data | collapsed `<details>` blocks or a linked document |
| 4. Sources | links to code, dashboards, related issues | a short link list at the end |

## Fold detail away, never the essentials

Collapse long material with a `<details>` block. GitHub and GitLab render it;
Markdown inside works only with a blank line after `</summary>`:

```md
<details>
<summary>Stack trace (42 lines)</summary>

    ...trace...

</details>
```

- **Collapse:** logs, stack traces, long reproduction scripts, raw data, query
  output, background and history, the analysis of alternatives, screenshots
  beyond the first.
- **Never collapse:** the ask, acceptance criteria, breaking changes, warnings,
  security or data-loss notes, and steps someone must run during an incident.
  Hidden essentials are worse than a wall of text.
- Write a summary line that says what is inside and how big it is, so the reader
  can decide whether to open it: "Benchmark results: p99 drops from 2.1 s to 180 ms".
- Where `<details>` does not render (some wikis, plain-text email, some tools),
  use a short "Details" heading at the end, or link to a separate document.
- More than about three collapsed blocks means the text holds two documents.
  Split it and link.

## Sentence and paragraph rules

- One idea per paragraph, at most about four lines. Prefer a list when items are
  parallel, a table when they are compared, and a heading when the reader may jump.
- Headings are signposts a reader scans: make them specific ("Rollback", "Why not
  Redis"), not generic ("Details", "Notes").
- Plain words, active voice, present tense. Name the actor: "the worker retries",
  not "a retry is performed".
- Concrete beats vague: numbers with units, names of services, versions, dates
  as `YYYY-MM-DD`.
- Define each acronym and domain term once, or link the glossary.
- Link instead of copying. A pasted spec goes stale; a link to the source does not.
- Put code identifiers, paths, and commands in backticks, and make commands
  copy-pasteable.
- Cut throat-clearing ("As discussed", "It is worth noting that"), hedges that
  add nothing, and repetition of the title.

## Tickets

Use the repository's issue templates when they exist. Otherwise use the matching
template in [references/ticket-templates.md](references/ticket-templates.md): bug,
feature or story, task, spike, and epic. They share one shape: a TL;DR, the
outcome, acceptance criteria as checkboxes, explicit out-of-scope items, and
everything else folded below. A ticket with more than about five acceptance
criteria usually holds more than one piece of work: suggest splitting it.

## Pull request descriptions

Lead with what changes and why, in two lines. Then: how to review it (the order
to read files, what to focus on), how it was tested, and risks or rollout notes.
Fold screenshots, benchmark output, and migration detail. Link the issue.

## Reviewing someone's text

When asked to review or tidy a ticket or document:

1. Read only the first screen and write down what you would conclude. If that is
   not the author's point, the top needs rewriting.
2. Propose the rewrite of the TL;DR and the layer-2 facts first.
3. Move, do not delete: put displaced content into `<details>` or a linked
   document, and list anything you cut on purpose.
4. Keep the author's facts, decisions, and voice. Flag claims you could not
   check rather than rewriting them into certainty.

## Checklist before handing back

- [ ] The title states the outcome or problem.
- [ ] The first screen holds the TL;DR and the ask.
- [ ] Acceptance criteria, warnings, and incident steps are visible, not folded.
- [ ] Every `<details>` block has a descriptive summary and a blank line after it.
- [ ] No paragraph runs over about four lines; lists and tables carry parallel items.
- [ ] Links replace pasted copies of other documents.
