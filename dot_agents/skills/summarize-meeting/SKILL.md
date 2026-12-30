---
name: summarize-meeting
description: Turns a meeting transcript into a linked meeting note in Sean's Obsidian vault and syncs action items into the daily note and related project or area notes. Use when Sean says summarize this meeting, summarize this transcript, turn this transcript into a note, log this meeting, or equivalent.
---

# summarize-meeting

This skill is a pointer to the source-of-truth command file in Sean's Obsidian vault. All reads, writes, edits, and vault-scoped shell commands run against the vault even when this skill is invoked from another workspace (such as Datadog Studio or a code repo).

1. Locate the vault root. Check `~/Documents/Obsidian Vault` (or the current working directory if it contains `06_Metadata/Claude/CLAUDE.md`). If the vault is not accessible, stop and ask Sean where it is mounted or located.
2. Read `06_Metadata/Claude/CLAUDE.md` from the vault root.
3. Read `06_Metadata/Claude/Commands/summarize-meeting.md` from the vault root in full and follow it exactly. Do not reconstruct the command from memory or summarize it instead of running it.
4. Resolve every vault path in the command file relative to the vault root, and run any vault-scoped shell commands (such as `git`) from the vault root.
5. If the command references `.claude/skills/work-item/SKILL.md` and it is not present at the vault root, use `~/.claude/skills/work-item/SKILL.md`.
