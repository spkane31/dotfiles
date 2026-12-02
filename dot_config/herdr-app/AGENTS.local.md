# Notes on this machine's Herdr app setup

- The **Agents sidebar** is a custom mod: `mods/agents-title` (a clone of the
  shipped `agents` mod). It groups agents by their **tab's title** and shows
  only the name (without the `· <directory>` space suffix), instead of grouping
  by the space's folder (directory). Rows under a header name the agent's
  program. Managed via chezmoi from the dotfiles repo — edits here survive
  `chezmoi apply`.
- The layout `agents-title` (a clone of the shipped `main`) references that mod.
  One-time setup on a new machine: `herdr-app do layout.switch --name agents-title`.
- Shipped mods/layouts are rewritten by Herdr on updates; this clone is mine and
  is left alone. After a Herdr update, re-check it:
  `herdr-app check ~/.config/herdr-app/mods/agents-title`.
- Everything else in this folder (view.json, shared.json, installed.json,
  AGENTS.md, herdr.d.ts, frame/, etc.) is written by Herdr and is machine-local —
  don't manage it from dotfiles.
