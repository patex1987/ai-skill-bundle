---
name: skill-feedback
description: Record structured feedback on a catalog skill, agent, or rule after it produced a poor or notably good result - one small Markdown file per entry in .ai/feedback/ with the rating, task, what happened, what was expected, and a suggested fix - so the skill catalog can collect and act on it. Use when the user says a skill's output was bad or good, asks to log, record, or send feedback on a skill or agent, or when plan-sweep routes a lesson about a skill.
license: MIT-0
metadata:
  routing-tier: fast
  routing-effort: low
  tags: [feedback, skills, quality]
---

# Skill Feedback

Catalog skills improve only when the people who use them say where they failed.
This skill turns a complaint ("that ADR was useless") into one small, structured
entry that the catalog maintainers can collect from every repository and turn into
fixes and eval cases.

## When to record

- The user asks to record feedback, or says a skill's or agent's output was bad,
  wrong, or unusually good.
- `plan-sweep` routes a lesson whose cause is a catalog skill's behaviour.
- You notice the user heavily rewriting a skill's output. Offer once, in one line:
  "Want me to log feedback on `<skill>`?" Write only if they agree.

Feedback is about the **catalog entity** (its instructions, templates, or
defaults), not about the repository's code. Repository-specific corrections belong
in the repository's overlay (`.ai/overlays/<skill>.md`) instead. Say so when that is
the better fix, and offer both if unsure.

## What to record

Ask only for what you cannot infer from the conversation. Fill the rest yourself
and show the entry before writing it.

1. **Entity:** `skills/<name>`, `agents/<name>`, or `rules/<name>`. Check that it
   exists under `.ai/skills/`, `.ai/agents/`, or `.ai/rules/`. If it does not (a
   built-in or plugin skill, say), it is not a catalog entity: say so and record
   nothing.
2. **Rating, 1 to 5,** of the output as delivered:
   1 unusable or harmful · 2 needed major rework · 3 usable after real edits ·
   4 minor edits · 5 used as is.
3. **Task:** what the user asked for, in one line.
4. **What happened, what was expected, what worked, and the suggested fix.**
   Concrete and short: name the section, rule, or template line that misled.
5. **Evidence:** a minimal excerpt of the output, if it helps. Redact secrets,
   personal data, customer data, and anything the user marks private. Prefer a
   description to a paste.

The format and the version fields are in
[references/entry-format.md](references/entry-format.md).

## Where it goes

- Write one file per entry: `.ai/feedback/<YYYY-MM-DD>-<entity-name>-<slug>.md`.
  One file per entry avoids merge conflicts and makes collection a copy.
- `.ai/feedback/` is local by default. If it is not in `.gitignore`, suggest adding
  it, unless the team wants to commit feedback. Do not edit `.gitignore` without
  agreement.
- Never edit `.ai/skills/`, `.ai/agents/`, `.ai/rules/`, or the rendered tool folders
  (for example `.claude/skills/`) to "fix" the skill: they are managed by the catalog, and a local edit blocks the next install. The fix
  happens in the catalog.

## Hand back

Show the path of the entry and tell the user how it reaches the catalog: the
catalog maintainer runs `aibundle.py feedback collect --repo <path to this
repository>` in the catalog. Do not commit unless asked.
