---
name: work-item
description: Creates, updates, completes and queries work-item notes in an Obsidian vault's Tasks folder, which feed the bases in Tasks/Views (open, in progress, blocked, backlog, sub-items, completed, all). Use when Sean says create a work item, track this, new task for X, update the work item for X, mark X done, what's open, what's blocked, what's waiting on review, or equivalent. To do the work a note describes, use implement-work-item.
---

# work-item

Keep one note per piece of work, with accurate frontmatter, so the bases in `Tasks/Views/` and any later agent can find the current state without reading chat history or daily notes. The notes are the memory of what exists and what is happening: write each one so another agent (Claude, Codex, Pi) can pick it up cold.

## Harnesses

The same skill files serve Claude Code (`~/.claude/skills/`), Codex (`~/.codex/skills/`, symlinked to the Claude copies) and Pi (`dot_pi/agent/settings.json` lists `~/.claude/skills`; invoke with `/skill:work-item`). Use only plain file reads, edits and shell commands so the steps work in all three. Where a harness has no question tool, ask in plain text and wait.

## Finding the vault

Work from the vault that holds the item. All paths below are relative to its root, the folder that contains `Tasks/Views/`.

1. If Sean gave a note path or vault, use it.
2. Otherwise walk up from the current directory for a folder containing `Tasks/Views/All.base`.
3. Otherwise check the known vaults: `~/Documents/Obsidian Vault` (work: Datadog; syncs to a Datadog remote) and `~/git/github.com/spkane31/obsidian-backup` (personal coding projects; syncs to a personal GitHub repo). Pick by subject, and never cross them — company content must not land in the personal vault. When an item name is given, search both, but reuse a match only from the vault this work belongs in: a misfiled item is flagged to Sean, not used or moved.
4. If none fits, ask.

Before writing, read the vault root's `AGENTS.md` or `CLAUDE.md` (and anything it imports) for vault-specific rules (issue trackers, Slack capture paths, daily-note location, deprecated folders). Those rules win over this skill where they conflict.

## Where things live

| What | Path |
| -- | -- |
| Open work items (`todo`, `in-progress`, `in-review`, `in-rollout`, `blocked`, `backlog`) | `Tasks/Active/<project>/` |
| Project hub (`type: project`) or ongoing area (`type: area`) | `Tasks/Active/<project>/<project> (project).md` or `<area> (area).md`. Holds cross-item status and context, and embeds `![[Tasks/Views/All.base#In this project]]` under `## Work items` |
| Finished work items (`done`, `dropped`) | `Tasks/Completed/<project>/` |
| One base per view | `Tasks/Views/` (Open, In progress, Blocked, Backlog, Sub-items, Completed, All `.base`). Each file repeats the same top-level `filters`, `formulas` and `properties`; change all seven together |
| Sub-items | `Tasks/Active/<project>/<parent name>/`, a folder named after the parent note |
| Dashboard | `Tasks/Tasks.md` |
| Template | `Tasks/Templates/Work Item.md` |

`<project>` is the folder name, e.g. `Scoopd`, and its hub note is `Scoopd (project).md`. When a project finishes, set the hub's `status: done` and move the whole folder to `Tasks/Completed/`. Items without a project go directly in `Tasks/Active/` or `Tasks/Completed/`. The bases read every note under `Tasks/` with `type: work-item`, except `Tasks/Templates/`, so moving a file between Active and Completed never hides it from search.

## Frontmatter fields

| Field | Type | Meaning |
| -- | -- | -- |
| `type` | text | Always `work-item` |
| `title` | text | Same as the file name |
| `status` | text | One of `backlog`, `todo`, `in-progress`, `in-review`, `in-rollout`, `blocked`, `done`, `dropped` |
| `parent` | link | The larger work item this is part of, e.g. `"[[Scoopd App Store release]]"`. Empty for top-level items |
| `project` | link | The hub note in the item's folder, e.g. `"[[Scoopd (project)]]"`. When the folder has no hub, link the closest system, team or project note |
| `owner` | text or link | Who is doing it. `Sean Kane` unless the item was handed to someone else |
| `people` | list of links | Others involved (reviewers, owners, requesters). Link to people notes when they exist, otherwise plain names |
| `touches` | list | Systems, services, repos or environments it changes or depends on |
| `issues` | list of URLs | Issue tracker links (GitHub, Linear, Jira) |
| `prs` | list of URLs | Pull/merge request links |
| `artifacts` | list | Outputs other than PRs: repos, worktrees (path + branch), docs, dashboards, builds, notes |
| `slack` | list | Related Slack conversations. When the vault keeps saved captures, link the capture note rather than the permalink, because Slack messages expire |
| `sources` | list | Where the work came from: meeting notes, conversations, docs |
| `blocked_by` | list of links | Other work-item notes that must reach `done` first |
| `next_action` | text | The single next concrete step, written so another agent could pick it up |
| `due` | date | Due-by date, `YYYY-MM-DD`. Leave empty unless someone set a date |
| `created` | date | Date the note was created |
| `last_modified` | datetime | Set automatically by the last-modified-tracking plugin. Never write it by hand |
| `tags` | list | Lowercase hyphenated topic tags |

Quote every wikilink in YAML (`"[[Note]]"`). Template placeholders must stay quoted (`"{{date:YYYY-MM-DD}}"`), otherwise YAML reads the braces as a map.

## Body

The template's sections, in order: a `> [!abstract] Done when` callout with one line, `## Sub-items` (the embed below), `## Plan` (on any item that has been planned; written by the `plan-work-item` skill, updated as reality diverges, and kept after completion as the record of what was planned — never added retroactively to a finished item), `## Current state` (dated bullets, newest first), `## Design and decisions`, `## Manual review` (written at handoff when the implementation is complete and waits on Sean — whether the status is `in-review` or `done`; a checklist of code, tests and architecture decisions to review by hand), `## Log`. Write for a person reading it: lead with the current state, use plain prose, and link to evidence (PRs, meeting notes, captures) instead of pasting it. No checkbox lists, no copied chat transcripts, no notes about how the note was made — the one exception is the `## Manual review` checklist, which is checkboxes by design.

Never paste secrets, credentials, tokens or large chunks of proprietary source into a note — reference files, symbols, commits and links instead, quoting at most small snippets. Vault notes sync to remotes, so treat everything written in one as leaving the machine. This applies to everything the work-item skills write: items, plans, current-state bullets, review checklists.

## Sub-items

A work item can have any number of sub-items, and a sub-item is an ordinary work item with `parent` set. Only the child holds the link, so never keep a list of children on the parent. Pick whatever unit has its own owner and its own "Done when" (a PR, a team review, a release step).

- The top-level views (Open, In progress, Blocked, Backlog) show only items without a `parent`. In progress covers `in-progress`, `in-review` and `in-rollout`, grouped by status. Their Sub-tasks column counts children as "done/total", where done means `done` or `dropped`.
- The Sub-items view lists every sub-item grouped by parent. Every parent note embeds `![[Tasks/Views/Sub-items.base#Sub-items of this note]]` under a `## Sub-items` heading, which shows only its own children.
- Sub-items can have sub-items of their own, and the same rules apply one level down.
- A parent's status is set by hand. When its last sub-item finishes, check its "Done when" before marking it done.

## Status rules

- `backlog` means the work needs doing but has no time pressure (deferred, low priority, a proposal waiting for someone to pick it up). Open leaves it out; the Backlog view lists it. Move it to `todo` once it's scheduled or someone sets a date.
- `in-review` means the work is done on Sean's side and waits on someone else's review or approval (open PRs, owner sign-off, App Store review).
- `in-rollout` means the change is merged and deploying or paused for a freeze/window, and only needs rollout monitoring and post-deploy verification rather than active coding. It appears in the `In progress` view grouped under its own status.
- `blocked` means something outside the vault stops progress (a tool, a freeze, a decision). Record the reason under Current state. Blocks by another work item go in `blocked_by` instead, and the Blocked view picks those up while the blocker isn't `done`, whatever this item's own status is.
- Use `done` only when the "Done when" line is met. A merged PR does not by itself mean a release, rollout or apply succeeded.
- Never delete a work item. Use `dropped` and say why.

## Creating a work item

1. Run `date` for today's date.
2. Search `Tasks/Active/` and `Tasks/Completed/` for an existing item on the same work. Update or reopen that one rather than creating a duplicate.
3. Decide whether this is part of an existing item. If so, set `parent` and create it in the parent's sub-item folder, `Tasks/Active/<project>/<parent name>/`. When the parent has no `## Sub-items` section yet, add one with the embed above.
4. Pick a short, specific file name that is unique across the vault. Put the issue key in parentheses when there is one, e.g. `RMS RPC docs (ENVACC-204)` or `Tidyroll photo picker (issue 12)`, and lead a sub-item's name with its parent's, e.g. `Scoopd App Store release - screenshots`. Never put `#`, `|`, `^`, `[` or `]` in a file name: Obsidian reads them as link syntax and creates an empty stub note when the link is clicked.
5. Create it from `Tasks/Templates/Work Item.md`, replacing the `{{title}}` and `{{date:...}}` placeholders. Fill every field you have evidence for and leave the rest empty. Do not guess due dates, owners or statuses. If the project folder has no hub yet, create one (`type: project`, with the `## Work items` embed).
6. Write a one-line "Done when". Take it from the issue's definition of done when there is one.
7. Under Current state, write dated bullets, newest first, saying who verified what (e.g. "GitHub verified", "Sean said"). Link to the canonical project or meeting note for history instead of copying it.
8. Add `blocked_by` links only to existing work-item notes. Verify each target exists.
9. If the vault keeps daily notes and today's exists, link the new item from it.

## Updating a work item

1. Read the note in full.
2. Check the live state when a tool can (GitHub PR and issue state via `gh`, issue tracker status). Say in the bullet which source you checked.
3. Add a new dated bullet at the top of Current state. Do not rewrite older bullets. They are the history.
4. Update `status`, `next_action`, `prs`, `issues` and `slack` to match.

## Completing or dropping a work item

1. Set `status` to `done` or `dropped`, clear `next_action`, and add a dated bullet saying what finished it (or why it was dropped).
2. Move the file from `Tasks/Active/<project>/` to `Tasks/Completed/<project>/`, creating the folder if needed. A finished sub-item moves to `Tasks/Completed/<project>/<parent name>/`, and a finished parent takes its sub-item folder with it. Keep file names so wikilinks keep resolving.
3. If the item used a dedicated git worktree and it is clean and no longer needed, remove it (`git worktree remove <path>`). Confirm with Sean first if it has uncommitted changes.
4. Reopening is the reverse: set the new status and move it back to `Tasks/Active/<project>/`.

## Answering questions about work

When Sean asks what's open, in progress, in review, blocked, in the backlog or completed, read the matching view's filter in `Tasks/Views/<view>.base` and apply it to the frontmatter of every note under `Tasks/Active/` and `Tasks/Completed/`. Report each item as a link with its `next_action`. For Blocked, name the unfinished blockers.
