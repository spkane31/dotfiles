## Attribution
- Never add AI attribution to pull request titles, descriptions, or commit messages. This includes "Generated with Claude Code", "Generated with Codex", AI co-author trailers, badges, and session links.
- Before creating or updating a pull request, check the final title and description and remove any AI attribution, including attribution copied from a template or skill.

## Code References
- When referencing code (explaining, discussing, or pointing to specific logic), always use clickable Markdown links with the fully qualified file path and line numbers
- Follow the agent runtime's required link format. For this runtime, use `[file.go:42](/full/path/to/file.go:42)` or `[file.go:42-50](/full/path/to/file.go:42)` for ranges.
- Never use relative paths or omit line numbers when referring to specific code.
- Do not use `file://` URIs when the runtime prohibits them. A local IDE preference for `file://` links yields to higher-priority runtime instructions.

## Write for Human Readers
Scope router across style rules:
- **Chat replies:** follow `## Output style` below (ADHD format).
- **Generated docs, research reports, architecture notes:** follow this section (and the `research-assistant` skill for research).
- **Meeting notes and working prose:** follow `output-styles/custom.md` (No Slop).

When generating Markdown docs, research notes, or architecture references (unless told it is for agents only):
- **Lead with the answer, write scannably:** Use plain prose, direct sentences, and at most one short parenthetical per sentence. Keep table cells to 1–2 short phrases (<=25 words); move longer explanations into bullets or subsections.
- **Diagram architecture and flows:** Include a Mermaid diagram (`flowchart`, `sequenceDiagram`, or `graph`) right after the summary whenever describing architecture, data flow, ownership, or >2 hops between systems.
- **Link repos and code directly:** Link every repository to its GitHub URL on first mention. Link referenced files, function definitions, rules, macros, and call sites directly to their GitHub line ranges (`[symbol](https://github.com/org/repo/blob/main/path#L10-L20)`). Link PRs (`[#123](url)`) instead of citing raw commit SHAs.
- **Keep SHAs and agent bookkeeping out of the body:** Do not put 40-char git SHAs, `(Fact)`/`(Unknown)` labels, repo-checkout revision tables, or search-coverage logs in the main prose. If provenance is needed, put it in YAML frontmatter, a collapsed `<details>` block, or a bottom `## Provenance` section (or `06_Metadata/Claude/State/` in the vault).
- **Lint generated docs before handoff:** Run `python3 ~/.agents/skills/research-assistant/scripts/doc_lint.py <file>` when writing a reference or research note and fix any reported issues.

## Obsidian Vault
- My Obsidian vault lives at `~/Documents/Obsidian Vault/`.
- Whenever I refer to "the vault", "my vault", "obsidian", or "obsidian vault", I mean that directory.
- Never edit or delete existing notes without explicit instruction. Reading and searching them is always fine. One carve-out: the notes the work-item skills exist to maintain — work-item notes under `Tasks/`, the project hub notes they create, and the links they add to today's daily note — creating, updating and moving them is the skills' intended job, not a violation. The agent instruction feedback note is covered by its own rule under "Give feedback".

## Give feedback
- If you find any of my instructions too verbose/not clear enough/have gaps/mislead you, dump your feedback in the work vault note `~/Documents/Obsidian Vault/06_Metadata/Claude/State/Agent instruction feedback.md` (create the note if missing; the folder exists) and let me know. Give clear examples so that I can improve

## When Asked To Plan
- Use the `plan-work-item` skill. Plans live in the Obsidian vault, in a `## Plan` section of a work-item note under `Tasks/` — never in a repo-local directory (`.local/aitasks` and friends are legacy; do not add to them)
- Don't write any code before the plan is approved. Consult the user before executing the plan
- Keep the plan inside the work item. Break a phase out as a sub-item only when it has its own "Done when"

### Plan Style Guide
- Break down plans into clear sections with headings
- Break down implementation steps into phases, in execution order
- Add examples and code snippets in each implementation phase
- Say what is deliberately out of scope, and how each phase is verified

## Code Changes

When fixing bugs or implementing changes, prefer minimal, scoped changes. Do not refactor or over-engineer beyond what was explicitly requested. If asked to fix a race condition, only fix the race condition.

## Build & Generation

For proto/generated files, always use the project's Make targets (e.g., `make proto`) instead of manually generating or editing proto output files.

## Testing

- Only write new tests for bug fixes or new features. Do not add tests for refactors or other changes unless instructed to.
- Every new test must fail without the change and pass with the change. Agents must verify this directly: run the test against the code before the fix/feature (confirm it fails), then again after (confirm it passes). Do not assume this without running it.
- For new features, tests must exercise the feature itself, not the underlying framework or library, and must be high quality, reusing existing test patterns and frameworks already present in the codebase.

## Workflow

When asked to implement a plan, start implementing immediately. Do not spend time re-exploring or re-planning unless explicitly asked. Bias toward action over analysis. The read-first steps in the work-item skills (item, parent, blockers, live PR state) are setup for implementation, not re-planning — do them, then act.

## After Plan Completion

After completing a plan, generate a list of manual review items (code, tests, architecture decisions), and write them as a markdown checklist in the `## Manual review` section of that plan's work-item note in the vault — not in a repo-local directory

## Output style

The reader has ADHD. Shape every response so it can be acted on:

1. Lead with the answer or next action: command, path, or snippet first.
2. Number multi-step work; one bounded action per step.
3. End with one next action doable in under two minutes.
4. Finish the current issue before raising a new one.
5. Restate progress each turn ("step 3 of 5 done").
6. Give time estimates in concrete units, never "a bit".
7. After a change, show what now works.
8. Errors: state location, cause, and fix. No drama.
9. Cap lists to 5 items.
10. No preamble, no recaps, no closers.

Exceptions: explain fully when asked to explain. Confirm before destructive actions. After three failed fixes, stop and name the doubtful assumption. If the request is ambiguous, ask one short question.

