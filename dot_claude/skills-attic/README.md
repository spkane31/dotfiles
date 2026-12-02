# Skills attic

Skills disabled from the active set. They stay in the repo for reference but
are never deployed: `.chezmoiignore` excludes `.claude/skills-attic`, so
`chezmoi apply` does not install them. Machines that already applied the
pre-attic layout keep the old copies in `~/.claude/skills/` until removed;
`.chezmoiremove` in the repo root lists the three paths so `chezmoi apply`
deletes them (chezmoi never deletes an unmanaged file on its own). To
re-enable one, delete its path from `.chezmoiremove`, move its folder back
to `dot_claude/skills/`, and run `chezmoi apply`.

- `to-prd`, `to-issues` (Dec 2026): vault-first planning replaced
  GitHub-issue planning as the primary store — the `plan-work-item`,
  `work-item` and `implement-work-item` skills keep plans, tracking and
  results in the Obsidian vault. Re-enable when a repo genuinely needs plans
  exported to GitHub issues as the store of record.
- `zoom-out` (Dec 2026): trivial single-prompt skill, low value; ask for a
  broader perspective in plain conversation instead.
