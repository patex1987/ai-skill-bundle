# Publishing and Knowledge-Base Excerpts

## Destinations

The default destination is Markdown files in the repository. Other
destinations (a wiki, a shared docs tool) are used only when the user asks and a
connector or tool can write there. Even then, keep the Markdown copy in the
repository as the source unless the user says otherwise.

### Repository overlay

A repository fixes its destinations in `.ai/overlays/tech-docs.md`, so nobody is
asked twice. Example:

```md
# tech-docs overlay

| Type | Destination |
|---|---|
| one-pager, narrative memo | docs/design/ |
| architecture overview | docs/architecture/ |
| runbook | docs/runbooks/ (link from the alert's runbook_url) |
| feature request | openspec/changes/ (this repository uses OpenSpec) |
| explainer | docs/explainers/ |

Owners default to: <team>.
Diagrams must render on: GitHub.
```

Without an overlay, ask once per session and offer the defaults from the skill's
type table.

### Indexes

- A folder with three or more documents gets a `README.md` listing each document
  with its title, status, and one-line TL;DR. Update it in the same change as the
  document.
- `docs/README.md`, if present, links each folder's index.
- Never rename or move existing documents silently: links from issues and other
  documents break. Propose moves, and leave a one-line pointer file if the user agrees.

## Knowledge-base excerpts

A knowledge base keeps knowledge that outlives one repository: patterns, lessons,
trade-offs. Offer an excerpt only when a document holds such knowledge, and only
write one when the user asks or accepts.

1. **Select.** Pick the reusable claims: a pattern and when it applies, a lesson
   with its evidence, a trade-off and its deciding factors. Leave out facts true
   only of this repository.
2. **Generalize and redact.** Remove project and product names, people, hostnames,
   customer data, and anything the user marked private. Keep the evidence, described
   generically.
3. **Format.** One excerpt per idea:

   ```md
   # <Pattern or lesson as a short phrase>

   Summary: <one or two sentences>
   Applies when: <conditions>
   Does not apply when: <conditions>
   Evidence: <what was observed, generically>
   Source: <document title and date; the repository link only if the user allows>
   Tags: [<kebab-case>, <tags>]
   ```

4. **Hand over.** Knowledge bases own their ingest process. If the user's knowledge
   base has instructions (for example an `AGENTS.md` or an ingest command, or the
   `programming-kb` skill's knowledge base if that skill is installed), follow them only
   when the user explicitly asks you to ingest in this session. Otherwise save the
   excerpt where the user chooses (by default next to the document, as
   `<document>-kb-excerpt.md`, untracked unless they decide otherwise) and tell them
   to run their knowledge base's ingest workflow. Never claim an excerpt is
   ingested when it was only staged.
