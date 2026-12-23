---
name: daily-review
description: "End-of-day review in Sean's Obsidian vault: connector context pull, inbox triage, task reconciliation and migration, daily summary. Use when Sean says run the daily review, end of day, wrap up the day, let's review the day, or equivalent."
---

# daily-review

This skill is a pointer to the source-of-truth command file in Sean's Obsidian vault. All reads, writes, edits, and vault-scoped shell commands run against the vault even when this skill is invoked from another workspace (such as Datadog Studio or a code repo).

1. Locate the vault root. Check `~/Documents/Obsidian Vault` (or the current working directory if it contains `06_Metadata/Claude/CLAUDE.md`). If the vault is not accessible, stop and ask Sean where it is mounted or located.
2. Read `06_Metadata/Claude/CLAUDE.md` from the vault root.
3. Read `06_Metadata/Claude/Commands/daily-review.md` from the vault root in full and follow it exactly. Do not reconstruct the command from memory or summarize it instead of running it.
4. Resolve every vault path in the command file relative to the vault root, and run any vault-scoped shell commands (such as the `git log`/`git status` vault-changes check) from the vault root.
5. If the command references `.claude/skills/work-item/SKILL.md` and it is not present at the vault root, use `~/.claude/skills/work-item/SKILL.md`.
