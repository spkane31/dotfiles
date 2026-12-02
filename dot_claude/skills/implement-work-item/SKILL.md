---
name: implement-work-item
description: Picks up a work-item note from an Obsidian vault's Tasks folder and does the work it describes, keeping the note current so another agent can resume. Use when Sean points at a task note or says work on X, pick up X, implement the work item for X, continue X, or hands over a path under Tasks/. For creating or querying notes without doing the work, use work-item.
---

# implement-work-item

A work-item note is the shared memory for a piece of work: what it is, what done looks like, what has happened and what comes next. This skill reads that memory, does the next step in the real repo or system, and writes back what changed. The note format, status rules and file moves come from the `work-item` skill; read it first if you have not this session. Both skills run in Claude Code, Codex and Pi (in Pi, `/skill:implement-work-item`); if the harness cannot load `work-item` by name, read `~/.claude/skills/work-item/SKILL.md` directly.

## 1. Load the item

1. Find the note: a path Sean gave, or search the vaults listed under "Finding the vault" in `work-item` by name or issue key. If several match, ask which.
2. Read the vault root's `AGENTS.md` or `CLAUDE.md` for vault-specific rules.
3. Read the note in full — including its `## Plan` section if it has one — then its `parent`, its `project` hub, its open sub-items, and every `blocked_by` target. Read linked sources only as far as the next step needs.
4. Stop and report instead of starting when any of these hold:
   - a `blocked_by` item is not `done`, or `status` is `blocked` and the reason still holds;
   - `status` is `done` or `dropped`;
   - there is no "Done when", or `next_action` is empty and the next step is not obvious from Current state. Propose a "Done when" and a next action and ask Sean to confirm.

## 2. Find where the work happens

Take the repo or system from `artifacts`, `prs`, `issues` and `touches`. Look for a local checkout under `~/git/github.com/<owner>/<repo>` (or wherever the vault's rules say). If there is none, ask before cloning. Read that repo's own `AGENTS.md`, `CLAUDE.md` or contributing docs; its rules govern the code work. Check the live state of linked PRs and issues (`gh pr view`, `gh issue view`) before acting, since the note may be stale.

## 3. Mark the start

Run `date`. If `status` is `todo` or `backlog`, set it to `in-progress`. Add a dated Current state bullet naming the step being started, and set `last_updated`. Do this before the code work so a parallel agent sees the item is taken.

## 4. Do the work

Do `next_action`, then keep going toward "Done when" as far as Sean asked. When the note has a `## Plan` section (written by `plan-work-item`), work its phases in order and update the plan as reality diverges, recording what changed and why under Design and decisions rather than rewriting the plan silently. Follow the user's and repo's rules for branches, commits, pushes and PRs: commit, push or open a PR only when those rules or Sean allow it.

Write back at each checkpoint, not only at the end:

- **PR opened or issue filed:** add the URL to `prs` or `issues`.
- **Decision made, or option rejected:** add it under Design and decisions with the reason.
- **New work found:** create a sub-item (or a separate item) with the `work-item` skill. Do not grow a to-do list inside the note.
- **Blocked:** set `status: blocked`, give the reason in a dated bullet, set `next_action` to what unblocks it, and stop.

## 5. Hand off

When you stop, for any reason, leave the note so the next agent needs nothing from this conversation:

1. Add a dated Current state bullet: what changed, what was verified and how (tests run, CI state, PR state), and what is still unverified.
2. Set `status`: `in-review` when the work waits on someone else (PR review, App Store review), `done` only when "Done when" is met (a merged PR is not a shipped release), otherwise leave it `in-progress`.
3. Once the implementation is complete and the result waits on Sean — at this handoff, whether the status ends up `in-review` or `done` — write the `## Manual review` section: a checklist of the code, tests and architecture decisions Sean should review by hand (per the global "After Plan Completion" rule), whether or not the item ever had a `## Plan` section. If the item shipped nothing Sean could review by hand — no code, tests or architecture changes — leave the section out.
4. Set `next_action` to the single next concrete step, or clear it when done. Set `last_updated`.
5. If done or dropped, move the note to `Tasks/Completed/` as `work-item` describes.
6. Tell Sean, in a few sentences, what changed, what's verified, and the next action, with links to the note and any PRs.

## Rules

- The note is for people reading it later. Record results, decisions and evidence links, not a transcript of commands or tool calls.
- Never delete a work item, never use checkbox lists in it, and never invent due dates, owners or statuses.
- If the live state contradicts the note (PR already merged, issue closed), trust the live state, record the correction in a dated bullet, and continue from there.
