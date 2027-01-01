---
type: inbox
cssclasses:
  - hq-inbox
kind: question
project: claude-hq
from: claude
status: closed
done: true
priority: med
created: 2026-11-22
closed: 2026-11-22
---
## Ask
Phase 3 needs a `finance-app` repo. How should I set it up?

## Context
[[claude-hq-D006-repo-claude-md-import]] · [[#Detail]]

## Q1. Where does the `finance-app` code come from?
- [x] a. New empty folder, git init **(recommended)**
- [ ] b. Clone an existing GitHub repo
- [ ] c. Copy from a folder you name
> Answer:

## Q2. Launch command name?
- [x] a. `hq-finance` **(recommended)**
- [ ] b. Other (write it below)
> Answer:

Outcome: `~/Documents/Repos/finance-app` created (git init, thin `CLAUDE.md` with D006 import and pilot log line); `hq-finance` alias added to `~/.zshrc`; `repo:` set in [[finance-app.project]].

## Detail
- The repo goes in `~/Documents/Repos/finance-app`, with a thin `CLAUDE.md` containing `@~/Documents/Claude-HQ/CLAUDE.md` plus the line pointing to its state file (blueprint §4.3).
- The launch alias is added to `~/.zshrc`: `alias hq-finance='cd ~/Documents/Repos/finance-app && claude --add-dir ~/Documents/Claude-HQ'`. Editing `~/.zshrc` is outside the vault, so it's included in this ask.
- For b, paste the GitHub URL on Q1's Answer line. Nothing is pushed anywhere without a separate approval.
