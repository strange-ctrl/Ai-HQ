---
type: decision
project: claude-hq
id: D005
status: accepted
date: 2026-11-22
supersedes: D003 (who sets status and decision)
---

## Context
Rick ticked every answer in an approval item, but `decision` still said `pending`, so the boot scan skipped it. Typing `status` or `decision` in the frontmatter is easy to forget. He rejected a hotkey and asked for a checkbox in the note itself, with the frontmatter still kept up to date.

## Decision
- Every inbox item has a `done: false` checkbox property, shown at the top of the note and in the inbox table. Rick ticks it when he has finished with the item.
- Approval items end with `## Decision`: tick Approve, Changes or Reject, with a `> Changes:` line beneath.
- The scan treats `done: true` as answered, as well as `status: answered` and `decision` ≠ pending. It is still frontmatter only.
- When Claude processes an item, it writes `decision` (copied from the tick) and `status: closed`, then adds the Outcome line. An fyi with `done: true` is simply closed.
- The `inbox-status` hotkey template was withdrawn and moved to `.claude/scratch/`.

## Consequences
The four open items gained `done: false`, the theme approval gained a Decision block, and the Ask lines now say "tick `done`". The home view hides items with `done` ticked.
