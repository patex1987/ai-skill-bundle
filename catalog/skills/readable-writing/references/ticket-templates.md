# Ticket Templates

Five templates with one shared shape: a TL;DR first, the outcome and acceptance
criteria always visible, explicit out-of-scope items, and detail folded below.
Delete sections that would be empty. Do not leave placeholders in a filed ticket.

These combine patterns that recur in current practice rather than one official
standard: user stories with testable acceptance criteria, Given/When/Then
scenarios, explicit non-goals (Shape Up's "no-gos"), and timeboxed spikes. If the
repository has issue forms in `.github/ISSUE_TEMPLATE/`, they win.

## Bug

```md
**TL;DR:** <what is broken, for whom, since when>. Impact: <users or requests affected, severity>.

**Expected:** <one line>
**Actual:** <one line>

**Reproduce**
1. <step>
2. <step>

**Acceptance criteria**
- [ ] <the fixed behaviour, observable>
- [ ] A regression test covers <case>

**Out of scope:** <related problems this ticket will not fix>

<details>
<summary>Environment, logs, and investigation so far</summary>

- Version / commit: <...>
- Environment: <...>
- Logs (secrets redacted):

      <log lines>

</details>

Links: <dashboard>, <related issue>
```

## Feature or story

```md
**TL;DR:** <capability> so that <user outcome>. Ask: <decision or review needed, from whom, by when>.

**Story:** As a <role>, I want <capability>, so that <outcome>.

**Acceptance criteria**
- [ ] Given <context>, when <action>, then <observable result>.
- [ ] Given <context>, when <action>, then <observable result>.

**Out of scope**
- <thing a reader might reasonably expect, deliberately excluded>

<details>
<summary>Background and design notes</summary>

<why now, user evidence, sketches, links to the proposal or design doc>

</details>
```

Keep the story small enough to finish in one iteration (the INVEST checks:
independent, negotiable, valuable, estimable, small, testable).

## Task or chore

```md
**TL;DR:** <what changes> because <why>. Done when <observable end state>.

**Steps or scope**
- [ ] <step>
- [ ] <step>

**Out of scope:** <...>

<details>
<summary>Context</summary>

<background, links>

</details>
```

## Spike (research)

```md
**TL;DR:** Answer <question> within <timebox> so we can decide <decision>.

**Question:** <one question, answerable>
**Timebox:** <e.g. 2 days>
**Output:** <a short write-up, prototype branch, ADR draft, or recommendation>

**Done when**
- [ ] The question is answered, or the timebox ran out and what is still unknown is written down.
- [ ] Follow-up tickets are filed for the chosen option.

<details>
<summary>Known options and starting points</summary>

<links, candidate approaches>

</details>
```

## Epic

```md
**TL;DR:** <outcome for users or the business>. Measure of success: <metric and target>.

**Scope**
- [ ] #<child issue>: <one line>
- [ ] #<child issue>: <one line>

**Out of scope:** <...>
**Risks and dependencies:** <one line each, with links>

<details>
<summary>Background, options considered, and timeline</summary>

<...>

</details>
```

## GitHub issue forms

When the user wants templates enforced, offer YAML issue forms in
`.github/ISSUE_TEMPLATE/*.yml`. Make acceptance criteria and out-of-scope required
`textarea` fields, prefill the TL;DR line with `value`, and set
`blank_issues_enabled: false` in `config.yml` only if the team agrees. GitHub
silently drops an invalid form from the chooser, and forms take effect only on the
default branch, so test them on a branch or fork first.
