# Runbook

Read at 3 a.m. by a tired on-call engineer who may not know this service. Google's
SRE book reports that recording best practices ahead of time in a playbook gives
roughly a 3x improvement in mean time to repair over improvising, and also that no
playbook replaces an engineer who can think. Write for fast, safe first actions,
then for diagnosis.

**Scope:** one runbook per alert or failure mode, or per operational task (rotate a
key, restore a backup). Link it from the alert itself, for example through the
alerting tool's `runbook_url` annotation.

**Status:** `active` | `deprecated`. Add `Last tested: <YYYY-MM-DD>` to the header:
an untested runbook is a guess.

## Rules that differ from other types

- **Never fold the triage and mitigation steps.** Only background and deep
  diagnosis go into `<details>`.
- Steps are numbered, each with one action, the exact command, and the expected
  result. Commands are copy-pasteable, with `<PLACEHOLDERS>` in capitals.
- Read-only checks come before changes. Mark every step that changes state, and
  give its undo next to it.
- State when to stop and escalate, with a time limit ("if not mitigated within
  15 minutes").
- Link dashboards and log queries directly; do not describe how to find them.
- Every command comes from the source material or the repository. Do not add a
  check or command of your own, however standard; write `TODO(owner): <what is
  needed>` and list it in the hand-back.

```md
# <Alert name or task>: <what it means in plain words>

Type: runbook · Status: active · Owner: <team> · Last reviewed: <YYYY-MM-DD> · Last tested: <YYYY-MM-DD>

> **TL;DR:** <what is broken and the user impact>. First action: <the single safest mitigation>. Escalate to <team or rota> if <condition> or after <minutes>.

## Severity and impact

<Who is affected and how badly; how to tell this from a false alarm. Normal vs
broken values, e.g. "p99 normally ~40 ms; this alert fires above 2 s for 5 min".>

## Triage (first 5 minutes)

1. Open <dashboard link>. Confirm <symptom>.
2. Check recent deploys: `<command>`. Expected: <output>.
3. <...>

## Mitigate

1. **(changes state)** <action>: `<command>`. Expected: <result>.
   Undo: `<command>`.
2. <...>

## Escalate

- When: <conditions or time limit>
- Who: <team, rota, or channel>
- Include: <what to paste into the escalation>

## Verify recovery

- <metric back under threshold for N minutes>
- <user-facing check>

<details>
<summary>Diagnosis: finding the root cause</summary>

<likely causes in order of frequency, how to confirm each, log queries>

</details>

<details>
<summary>Background: how this part of the system works</summary>

<short explanation and a diagram, links to the architecture overview>

</details>

## Follow-up

- File an incident record or post-incident review per the team's process.
- Update this runbook with anything that was missing or wrong.
```

Review focus: can someone new to the service mitigate using only this page, is
every state-changing step reversible or clearly marked as not, and was it tested?
