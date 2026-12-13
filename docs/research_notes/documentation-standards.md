# Documentation Standards, Readability, Skill Feedback, and Plugin Marketplaces (as of 2026-12-13)

> **TL;DR:** No single industry standard covers engineering documents, but each
> document type has a well-known reference format: MADR for ADRs, Google-style
> design docs for one-pagers, Amazon narratives for six-pagers, Diátaxis for
> explainers, SRE playbooks for runbooks, and Shape Up, OpenSpec, or BMAD for
> feature requests. The `tech-docs` skill fixes one template per type and adds a
> shared header and TL;DR. Readability rests on BLUF (the point first) plus
> collapsible `<details>` blocks for depth. Skill feedback has no cross-tool
> standard, so `skill-feedback` borrows Uber's papercut fields and feeds the
> existing `evals.json`.

Research notes behind the `readable-writing`, `code-readability`, `tech-docs`,
`mermaid-diagrams`, and `skill-feedback` skills and the marketplace backlog issue.
ADR, Mermaid, OpenSpec, and Working Backwards research from 2026-11-07 is in
[`Agent skill repos comparison/`](Agent%20skill%20repos%20comparison/) and was not
repeated. Quality of sources is noted. Several areas have no authoritative source.

<details>
<summary>1. Document types: findings and sources</summary>

### Narrative memo (Amazon six-pager)

- Meetings start with a narrative memo that attendees read silently for up to
  about 30 minutes before discussion. Bezos's rationale: narrative structure forces
  clearer thinking about what matters and how things relate.
  ([anecdote.com](https://www.anecdote.com/2018/05/amazons-six-page-narrative-structure/),
  [slab.com](https://slab.com/blog/jeff-bezos-writing-management-strategy))
- Commonly cited sections: introduction, goals, tenets, state of the business,
  lessons learned, strategic priorities, plus an appendix outside the six-page
  limit. No real Amazon memo is public; all templates are reconstructions.
  ([jerz.setonhill.edu](https://jerz.setonhill.edu/?p=39912),
  [managementconsulted.com](https://managementconsulted.com/amazon-memo/),
  [maestra.ai](https://maestra.ai/blogs/how-to-write-an-amazon-6-pager)). Many
  search results are thin SEO pages; treat section lists as convention.
- Tenets are principles that guide decisions, "unless you know better ones":
  provisional, challengeable by the team, and they settle questions facts cannot.
  ([AWS blog](https://aws.amazon.com/blogs/enterprise-strategy/tenets-supercharging-decision-making),
  [Kindel](https://blog.kindel.com/2020/02/10/tenets/))

### One-pager (mini design doc)

- Google design docs: context and scope, goals and non-goals (non-goals are
  things that could reasonably be goals but are excluded), the design, a fixed
  "alternatives considered" section, and cross-cutting concerns such as security
  and privacy. A 1–3 page "mini design doc" is acceptable for smaller work.
  ([Industrial Empathy: Design Docs at Google](https://www.industrialempathy.com/posts/design-docs-at-google/))
- Common RFC sections: summary, motivation, detailed design, drawbacks,
  alternatives, open questions.
  ([Pragmatic Engineer](https://blog.pragmaticengineer.com/rfcs-and-design-docs/))

### Runbook

- Google SRE book: recording best practices in a playbook ahead of time gives
  "roughly a 3x improvement in MTTR" over improvising, but no playbook replaces
  engineers who can think on the fly. Paging alerts must be actionable.
  ([SRE book: Introduction](https://sre.google/sre-book/introduction/),
  [Being On-Call](https://sre.google/sre-book/being-on-call/))
- Practice: one runbook per failure mode, linked from the alert (`runbook_url`),
  with what the alert means, normal versus broken values, mitigation, and
  escalation. ([dev.to: anatomy of a great playbook entry](https://dev.to/tstromberg/the-anatomy-of-a-great-playbook-entry-35od),
  [GitLab runbook template](https://runbooks.gitlab.com/template-alert-playbook/),
  [PagerDuty](https://www.pagerduty.com/de/resources/automation/learn/what-is-a-runbook/)).
  GitLab's handbook page could not be read (navigation only).

### Explainer

- Diátaxis splits documentation into tutorials, how-to guides, reference, and
  explanation. Explanation is understanding-oriented, discusses context,
  alternatives, and opinion, and keeps instruction and reference out; titles read
  "About ...". How-to guides are "action and only action".
  ([diataxis.fr/explanation](https://diataxis.fr/explanation/),
  [diataxis.fr/how-to-guides](https://diataxis.fr/how-to-guides/))

### Feature request

- Shape Up pitch: problem, appetite, solution, rabbit holes, no-gos.
  ([Basecamp, Shape Up ch. 6](https://basecamp.com/shapeup/1.5-chapter-06))
- OpenSpec proposal (Why, What Changes, Capabilities, Impact) and spec format
  (`### Requirement:` with SHALL, `#### Scenario:` with WHEN/THEN): see the
  2026-11-07 OpenSpec note.
- BMAD publishes PRD, architecture, epics, and story templates; the current
  section list was not verified.
  ([BMAD docs](https://docs.bmad-method.org/plan/write-a-prd/),
  [Plannotator review](https://docs.plannotator.ai/frameworks/bmad-method))

### Architecture diagrams

- C4 levels: context, container, component, code; context and container are
  enough for most teams. Mermaid C4 support exists with manual layout and fixed
  styling. ([Mermaid C4](https://mermaid.js.org/syntax/c4),
  [freeCodeCamp](https://www.freecodecamp.org/news/how-to-create-software-architecture-diagrams-using-the-c4-model/))

</details>

<details>
<summary>2. Readability: findings and sources</summary>

- BLUF (bottom line up front) comes from US military writing; journalists call it
  the inverted pyramid. Critics note it can skip the problem statement, so the
  TL;DR here states the problem and the conclusion.
  ([Wikipedia: BLUF](https://en.wikipedia.org/wiki/BLUF_(communication)),
  [ABA Journal, Garner](https://www.abajournal.com/columns/article/should-the-bottom-line-be-up-front-only-with-context-says-bryan-garner))
- GitHub renders collapsible sections with `<details>` and `<summary>`; Markdown
  inside needs a blank line after the summary; `open` expands it by default.
  ([GitHub Docs](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/organizing-information-with-collapsed-sections))
- Tickets: no authoritative "best" template was found. Recurring patterns in
  current issue forms: required acceptance criteria as checkboxes, explicit
  out-of-scope, separate forms per work type, small story size; invalid forms are
  silently dropped from GitHub's chooser.
  ([example issue forms discussion](https://github.com/BRIDGE-ALLAH/arsy/issues/146))
- Code: Google's review guide asks for clear names and comments that explain why,
  not what. ([Google eng-practices: what to look for](https://google.github.io/eng-practices/review/reviewer/looking-for))
  The SOLID table in `code-readability` is a synthesis, not a sourced standard.

</details>

<details>
<summary>3. Skill feedback: findings and sources</summary>

- skill-creator writes `feedback.json` from its review viewer:
  `{"reviews": [{"run_id", "feedback", "timestamp"}], "status"}`; empty feedback
  means fine; the next iteration shows previous output and feedback.
  ([anthropics/skills skill-creator](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md))
- Claude Code `claude plugin eval` uses its own case format (`prompt.md`,
  `case.yaml`, `graders/`), distinct from skill-creator's `evals/evals.json`, and
  runs cases with and without the plugin.
  ([Claude Code plugin evals](https://code.claude.com/docs/en/plugin-evals))
- Uber (2026-11-23): telemetry per skill invocation; agents file "papercuts" that
  state what was tried, expected, happened, and would fix it; they moved past
  manual feedback to eval suites (mostly real prompts graded on trajectory).
  ([Uber blog](https://www.uber.com/us/en/blog/optimizing-ubers-agent-skills/))

</details>

<details>
<summary>4. Plugin marketplaces: findings and sources</summary>

- Claude Code: `.claude-plugin/marketplace.json` (`name`, `owner`, `plugins[]`
  with `name` and `source`); plugins have optional `.claude-plugin/plugin.json`
  and default folders `skills/`, `agents/`, `hooks/hooks.json`, `.mcp.json`;
  components are namespaced `<plugin>:<name>`; `claude plugin validate`.
  ([marketplaces](https://code.claude.com/docs/en/plugin-marketplaces),
  [plugins reference](https://code.claude.com/docs/en/plugins-reference))
- Codex: portable `plugin.json` (agent-plugins.org schema) with
  `.codex-plugin/plugin.json` as a fallback; marketplace at
  `.agents/plugins/marketplace.json`, and `.claude-plugin/marketplace.json` is read
  as legacy-compatible; entries should carry `policy` and `category`; components
  listed are skills, MCP servers, assets, and hooks (no subagents);
  `codex plugin marketplace add|upgrade`.
  ([OpenAI: build plugins](https://developers.openai.com/plugins/build/plugins);
  the Codex plugins page redirected to learn.chatgpt.com)

</details>
