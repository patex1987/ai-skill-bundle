# Feedback Entry Format

One Markdown file per entry, with flat `key: value` frontmatter (no nested
objects, no multi-line values) so the catalog's collector can parse it.

Path: `.ai/feedback/<YYYY-MM-DD>-<entity-name>-<slug>.md`, for example
`.ai/feedback/2026-12-13-adr-invented-alternative.md`.

```md
---
date: 2026-12-13
repo: <repository directory or short name>
entity: skills/adr
rating: 2
task: Record an ADR for the token bucket decision
catalog-revision: <catalog.revision from .ai/bundle-lock.json>
entity-sha256: <first 12 characters of entities["skills/adr"].sha256 from .ai/bundle-lock.json>
tool: <claude-code | codex | cursor | gemini | other>
model: <model name if known, otherwise omit the line>
---

## What happened

<One to three sentences: what the skill produced.>

## What was expected

<One to three sentences.>

## What worked

<Optional. What to keep when fixing it.>

## Suggested fix

<The change to the skill: which section, rule, or template line, and how.>

<details>
<summary>Evidence (redacted excerpt)</summary>

<minimal excerpt or description>

</details>
```

## Field rules

| Field | Required | Notes |
|---|---|---|
| `date` | yes | `YYYY-MM-DD` |
| `repo` | yes | the repository's directory name or short name; no URLs with tokens |
| `entity` | yes | `skills/<name>`, `agents/<name>`, or `rules/<name>` |
| `rating` | yes | integer 1–5 (see the scale in the skill) |
| `task` | yes | one line |
| `catalog-revision` | yes, if the lock exists | ties the entry to the catalog version it judged |
| `entity-sha256` | yes, if the lock exists | shows whether the skill changed since |
| `tool`, `model` | no | which assistant and model produced the output |

Read the version fields from `.ai/bundle-lock.json`: `catalog.revision`, and
`entities["<entity>"].sha256` truncated to 12 characters. If the entity is a local
fork (listed in `bundle.json` `local`), write `entity-sha256: local`: the catalog
cannot act on a fork's text without the fork.
