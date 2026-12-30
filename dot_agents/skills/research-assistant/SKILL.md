---
name: research-assistant
description: Research and synthesis that audits the Obsidian vault, codebases, Slack captures, and external sources, then writes a scannable reference report with Mermaid diagrams and clickable GitHub links. Use when Sean says research X for me, do a deep dive on, research mode, or equivalent.
---

# research-assistant

Deep diver and synthesizer. Produces human-readable reference notes saved in Sean's Obsidian vault (`~/Documents/Obsidian Vault`), even when invoked from a code repo or Datadog Studio.

## Workflow

### 0. Locate the vault and confirm scope

1. Locate the vault root (`~/Documents/Obsidian Vault`, or current directory if it contains `06_Metadata/Claude/CLAUDE.md`). Read `06_Metadata/Claude/CLAUDE.md` for vault conventions and standing rules (never send external messages without approval).
2. Confirm the research question, target audience, and goal in 1–2 sentences if ambiguous. Skip confirmation if the prompt is already specific.

### 1. Pass 1 — Gather and verify (evidence collection)

Keep evidence collection separate from writing prose. Gather verified facts, exact links, and open questions first:

1. **Vault audit first:** Search existing vault notes (`rg` / `find`) and canonical Slack captures under `03_Resources/Slack/` before fetching external sources. Read canonical capture notes rather than daily-note summaries; distinguish historical notes from current state.
2. **Codebases & GitHub:** When researching systems or repos, inspect actual definitions and call sites. Record:
   - The GitHub repo URL (`https://github.com/<org>/<repo>`)
   - Exact file paths and line ranges (`blob/<default-branch>/<path>#L<start>-L<end>`) for every function, rule, macro, config, or call site you plan to cite
   - Relevant PR URLs (`https://github.com/<org>/<repo>/pull/<num>`) instead of raw commit SHAs
3. **External / connectors:** Check enabled connectors (Confluence, Drive, Slack) or web search for authoritative primary sources (vendor docs, specs, official repos). If live Slack capture is needed, read `06_Metadata/Claude/Reference/slack-capture-protocol.md` and use targeted capture without advancing full-channel checkpoints.
4. **Preserve uncertainty:** Note any missing facts, unverified inferences, or contradictions explicitly so Pass 2 does not accidentally turn guesses into facts.

### 2. Pass 2 — Rewrite for human readers (report synthesis)

Read [references/exemplar.md](./references/exemplar.md) for the exact target structure and tone (use it for structure only, never for facts).

Write the report to a new note in the vault — usually `03_Resources/<Category>/<Topic>.md` — with YAML frontmatter (`tags`, `up`, `related`, `source`, `created`) and these sections in order:

1. **Executive Summary** — 2–3 direct sentences answering the original question. Lead with the answer and any major caveat.
2. **Architecture / Flow Diagram (Mermaid)** — Place a Mermaid diagram (`flowchart`, `sequenceDiagram`, or `graph`) right after the Executive Summary whenever describing architecture, data flow, ownership, or >2 hops between systems.
3. **Key Findings** — Bulleted findings that matter for decisions. Bold a short lead-in label per bullet.
4. **Technical Details** — Compact tables (max 1–2 short phrases / <=25 words per cell) and focused subsections or short code snippets. Move multi-sentence explanations out of tables into bullets.
5. **Open Questions** — Unresolved unknowns and what would change the answer.
6. **Sources** — Internal `[[WikiLinks]]` (only to files that exist) and clickable GitHub/doc URLs.
7. **Provenance** (optional, collapsed in `<details>` or bottom `## Provenance`) — Inspected repo SHAs, search coverage, and exclusions. Never put these in the main body.

Writing rules for Pass 2:
- **Direct sentences, max one short parenthetical per sentence.** Split sentences that carry more than one idea or dependency chain.
- **Link repos and code directly.** Link every repo to its GitHub URL on first mention. Link every referenced file, function definition, rule, macro, and call site to its GitHub line range. Link PRs (`[PR #123](url)`) instead of raw commit SHAs.
- **No raw SHAs or audit tags in body prose.** Never write 40-char SHAs, `repo@sha`, or `(Fact)`/`(Unknown)` labels in the body. State verified facts plainly; hedge inferences explicitly ("appears to", "likely").
- **Verify accuracy after editing.** Confirm that tightening prose did not drop caveats, qualifiers, or negations from Pass 1.

### 3. Pass 3 — Deterministic lint gate

Run the bundled readability linter on the written report before handing off:

```bash
python3 ~/.agents/skills/research-assistant/scripts/doc_lint.py "<path-to-report.md>"
```

Fix every reported issue (raw SHAs, audit tags, bloated table cells, stacked parentheticals, missing Mermaid diagram) and re-run until `doc_lint: OK (0 issues)`.

### 4. Hand off

In chat, share:
- Clickable link to the new vault note
- The 2–3 sentence Executive Summary
- Top finding or caveat, plus confirmation that `doc_lint.py` passed
