---
name: plan-work-item
description: Writes an implementation plan into a work-item note in an Obsidian vault's Tasks folder, so the vault is the single store for plans, tracking and results. Use when Sean asks to plan work, write an implementation plan, or break down a task before coding. For creating, updating or querying work items without a plan, use work-item; to execute a planned item, use implement-work-item.
---

# plan-work-item

The plan lives inside the work-item note, as a `## Plan` section between `## Sub-items` and `## Current state`. One note per piece of work, one plan per note: no plan files in the repo, no dated plan folders, no `.local` scratch directories. The note's status, next action and log (managed by the `work-item` skill) track the plan's life; this skill writes the plan itself.

Runs in Claude Code, Codex and Pi (in Pi, `/skill:plan-work-item`). Use only plain file reads, edits and shell commands so the steps work in all three. The vault-finding rules and note format come from the `work-item` skill; read it first if you have not this session.

## 1. Find or create the item

1. Search `Tasks/Active/` and `Tasks/Completed/` for an existing item on this work, via `work-item`'s "Finding the vault" — its rules also decide which vault this work belongs to, and a misfiled match (e.g. a Datadog item in the personal vault) is flagged to Sean, not used. A plan always belongs to a work item; if none exists, create one with the `work-item` skill first, with a "Done when" line.
2. Read the item in full, plus its `parent` and project hub if set. Reuse and update any plan already present rather than starting over.

## 2. Investigate

Plan from evidence, not from the conversation alone. Read the target repo's `AGENTS.md`, `CLAUDE.md` or contributing docs; check the live state of linked PRs and issues (`gh pr view`, `gh issue view`); read enough of the relevant code to name real files and modules in the plan. Keep investigation read-only on the main checkout — leave it on `main` and clean (implementation will happen in a git worktree). If the plan depends on a decision that has not been made, stop and ask Sean — do not guess.

## 3. Write the plan

Add or rewrite the `## Plan` section with:

- A short goal line tying the plan to the item's "Done when".
- Phases in execution order, each a `### Phase N — <name>` heading containing:
  - what changes, naming real files, modules or systems;
  - an example or code snippet for the non-trivial parts;
  - how the phase is verified (commands, tests, checks to run).
- What is deliberately out of scope.
- Open questions, if any remain.

Everything written into the note follows `work-item`'s secrecy rule — no secrets, credentials, tokens or large chunks of proprietary source; reference files, symbols and commits instead.

Break a phase out as a sub-item (with `work-item`) only when it has its own "Done when" and owner; otherwise it stays a phase in the plan. Keep the plan scoped: prefer the smallest change that meets "Done when", per the minimal-change rule in the global instructions.

Plans are living documents: update the `## Plan` section when reality diverges, and record what changed and why under `## Design and decisions` with a dated `## Current state` bullet — never rewrite a plan silently.

## 4. Get approval

Do not write any code before Sean approves the plan. Present a short summary — the goal, the phases, what is out of scope — and ask. Revise until approved.

## 5. Hand off

1. Set `next_action` to the first concrete step of phase 1 and add a dated Current state bullet: "Plan approved" (or the revision outcome). Set `status` to `todo` only when it was `backlog`; when re-planning an item that is `in-progress`, `in-review`, `in-rollout` or `blocked`, leave the status alone — dropping it to `todo` would pull it out of the In progress or Blocked views.
2. From here `implement-work-item` drives execution: it creates or reuses a dedicated git worktree (keeping the main checkout on `main`), works the phases, writes results back to the note, and finishes with a `## Manual review` checklist for Sean.
