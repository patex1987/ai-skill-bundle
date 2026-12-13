# Skill Feedback

> **TL;DR:** Repositories record feedback on catalog skills as one small Markdown
> file per entry in `.ai/feedback/` (via the `skill-feedback` skill). The catalog
> maintainer collects those files into `feedback/inbox/` (gitignored) with
> `aibundle.py feedback collect`, ranks them with `feedback summary`, fixes the
> skill, and turns repeatable failures into eval cases.

```mermaid
flowchart LR
  use["Skill used in a repository"] --> entry["skill-feedback writes .ai/feedback/DATE-skill-slug.md"]
  entry --> collect["aibundle.py feedback collect"]
  collect --> inbox[("feedback/inbox/REPO/")]
  inbox --> summary["aibundle.py feedback summary"]
  summary --> fix["Fix the catalog skill"]
  fix --> evalcase["Add an eval case to evals/evals.json"]
  fix --> log["Note it in docs/REVIEW-LOG.md"]
```
*Caption: how one complaint becomes a skill fix and a regression check.*

## Why this shape

There is no cross-tool standard for human feedback on agent skills. The closest
practices, and what this design takes from each:

- **Eval suites** (skill-creator's `evals/evals.json`, Claude Code's
  `claude plugin eval`) are the durable check. Feedback is the cheap input that
  tells you which eval cases to write. This catalog already uses `evals.json`.
- **skill-creator's `feedback.json`** records free-text feedback per eval run; an
  empty entry means "fine". It is tied to eval iterations, not to real use in
  other repositories.
- **Uber's skill "papercuts"** record what the agent tried, what it expected, what
  happened, and what would fix it. The entry body here uses the same four parts,
  plus a 1–5 rating.

One file per entry (not one shared table) means no merge conflicts, collection is a
copy, and each entry can carry a redacted excerpt. The version fields
(`catalog-revision`, `entity-sha256` from `.ai/bundle-lock.json`) show whether
feedback was given against a version of the skill that has since changed.

## In a consuming repository

1. Install the `core` pack (it includes `skill-feedback`) and render.
2. Add `.ai/feedback/` to `.gitignore`, unless the team wants to commit feedback.
3. When a skill's output is bad (or notably good), ask the assistant to "log
   feedback on `<skill>`". It shows the entry before writing it. `plan-sweep` also
   offers skill feedback as a destination for lessons.

The entry format is in
[`catalog/skills/skill-feedback/references/entry-format.md`](../catalog/skills/skill-feedback/references/entry-format.md).

## In the catalog

```sh
# Copy new entries; existing identical ones are skipped, changed ones are reported.
python3 scripts/aibundle.py feedback collect --repo ../service-a --repo ../service-b

# Ratings per entity, lowest mean first, then the entries rated 1 or 2.
python3 scripts/aibundle.py feedback summary

# Every entry for one entity.
python3 scripts/aibundle.py feedback summary --entity skills/adr
```

`older-version` in the summary counts entries whose `entity-sha256` differs from
the skill's current digest: the skill changed since that feedback was given, so
check whether the complaint still applies.

### Triage

For each low-rated entity:

1. Read its entries. Separate catalog problems from repository facts. A
   repository fact belongs in that repository's overlay; tell its owner.
2. Fix the skill on a branch, one skill per pull request.
3. If the failure is repeatable, add an eval case to the skill's
   `evals/evals.json` with the entry's prompt (generalized) and the expectation that
   failed. Tag it `feedback`.
4. Note the change and the entries it addresses in `docs/REVIEW-LOG.md`.
5. Move handled entries from `feedback/inbox/<repo>/` to `feedback/done/<repo>/`.
   `collect` skips any entry already in `done/`, so it is not collected twice. Ask
   the repository's owner to delete handled entries from `.ai/feedback/` when
   convenient. `feedback/` is gitignored, so nothing in it is shared or kept by git.

## Privacy

Entries can contain excerpts of a repository's code or documents. The skill
redacts secrets and personal data before writing, and `feedback/` is never
committed here. Review entries before pasting any into an issue or pull request.
