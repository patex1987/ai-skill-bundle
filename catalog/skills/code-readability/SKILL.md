---
name: code-readability
description: Write and quickly review code that a newcomer can understand from names, signatures, and doc comments alone, without the author or domain knowledge. Applies the newcomer test, intention-revealing names, small single-purpose functions, doc comments that state contracts and reasons, and SOLID used where it pays rather than everywhere. Use when asked whether code is readable or self-documenting, for a lightweight readability pass, when asked to make code clearer or more SOLID, or when writing code in a language without an installed style skill. Language style skills (typescript-style, rust-style, python-tooling) refine it; the readability-maintainability agent does the full review.
license: MIT-0
metadata:
  routing-tier: balanced
  routing-effort: medium
  tags: [readability, maintainability, naming, documentation, review]
---

# Code Readability

Code is read far more often than it is written, and most often by someone who
was not there when it was written. Write for that person.

## The newcomer test

Picture an engineer who knows the language well but has never seen this
codebase or its business domain: a new joiner, possibly a junior. Give them only
the names, the signatures, and the doc comments of a module. Can they answer:

1. **What does this unit do?** One sentence, from its name and doc comment.
2. **Why does it exist?** What breaks or is missing without it.
3. **What can I rely on?** Inputs, outputs, units, errors, and side effects.
4. **Where do I change X?** The place a likely change belongs, without reading
   every file.

A "no" is the finding. Fix the name, the signature, or the doc comment before
adding prose elsewhere. When a domain term is unavoidable, define it once (doc
comment or glossary) and use exactly that word everywhere.

## Order of authority

1. The repository's conventions, formatter, linter, and overlay for this skill
   (`.ai/overlays/code-readability.md`).
2. The language style skill when installed: `typescript-style` or `rust-style`.
   For Python, the nearest guidance is `python-tooling`'s CLI and control-flow
   conventions. Language idiom wins over the generic rules below.
3. This skill.

## Names carry the meaning

- Name things for what they mean in the domain, not for their type or shape:
  `reservedSeats`, not `list2` or `data`. Never use `data`, `info`, `item`,
  `obj`, `temp`, `manager`, `helper`, or `utils` as a whole name outside a short
  local scope.
- Functions are verb phrases that say what they do: `cancelExpiredHolds`,
  `parseBookingRequest`. Booleans are predicates: `isExpired`, `hasCapacity`.
- Put the unit in the name when the type cannot carry it: `timeoutMs`,
  `priceCents`.
- Name length follows scope: `i` in a three-line loop is fine; a module-level
  constant needs a full name.
- A name that promises less or more than the code does is a bug waiting to
  happen: `getUser` that also writes, `validate` that also saves.
- No abbreviations a newcomer must decode, except ubiquitous ones (`id`, `url`).

## Functions and modules tell a story

- One function, one job, at one level of abstraction. The top-level function
  reads like a summary; helpers below it hold the detail (step-down order).
- Return early on guard conditions instead of nesting.
- Few parameters. Replace boolean flag arguments with two named functions or an
  options object with named fields.
- Separate deciding from doing: pure calculation apart from I/O makes both
  readable and testable.
- Name intermediate values instead of chaining five calls inline.
- Replace magic numbers and strings with named constants or types.
- A module groups code that changes for the same reason. If its name needs
  "and", or you list more than one reason it would change, propose a split.

## Doc comments say what the code cannot

Write a doc comment on every public function, type, and module whose name and
signature do not already state the whole contract (units, errors, side effects,
invariants), in the language's standard form (docstring, TSDoc, rustdoc, Javadoc).

- **Module or file:** what lives here and why, in one or two sentences, plus the
  domain terms a newcomer needs.
- **Function or type:** the contract. What it returns, what it requires, units,
  errors it raises, side effects, and invariants it keeps.
- **Why, not what.** Do not restate the code ("increments the counter"). Explain
  the reason a non-obvious choice was made, and link the issue or ADR behind it.
- Keep examples short and correct; prefer doctests where the language runs them.
- A comment that needs to explain *what* a block does is a request for a
  well-named function.

## SOLID, applied where it pays

SOLID principles are tools against specific pains, not goals. Apply each one when
the pain is present, and say which pain.

| Principle | Apply it when | Over-applied looks like |
|---|---|---|
| Single responsibility | a unit changes for two unrelated reasons | one class per line of logic |
| Open/closed | a variation point already has two or more real cases | plug-in frameworks for one case |
| Liskov substitution | a subtype or implementation is used through its base | — (always respect it) |
| Interface segregation | callers depend on methods they never use | one-method interfaces everywhere |
| Dependency inversion | domain logic depends on I/O, frameworks, or the clock | interfaces wrapping every pure function |

Every abstraction costs the newcomer a jump to another file. Add one when it
removes more confusion than it adds: prefer the rule of three to speculative
generality, and composition to inheritance. Functional and data-oriented code
reaches the same goals with modules and pure functions; do not force classes.

## Tests are documentation too

Test names state behaviour ("rejects a hold on a sold seat"), each test shows
its setup in plain sight, and expected values are literals, not recomputed with
production code.

## Quick review procedure

For a lightweight pass (the full one is the `readability-maintainability` agent):

1. Read only names, signatures, and doc comments of the changed units. Apply the
   newcomer test and write down every question you could not answer.
2. Then read the bodies. Note where the code surprised you.
3. Report at most five findings, most costly first. Each names `path:line`, the
   newcomer question that fails, and the smallest fix (a rename, an extracted
   function, a missing doc comment). Fold naming nits into one line.
4. Skip what the formatter, linter, or type checker already enforces.

When writing code, apply the same test to your own output before handing back.
