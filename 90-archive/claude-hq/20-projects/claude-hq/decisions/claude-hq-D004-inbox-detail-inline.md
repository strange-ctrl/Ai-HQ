---
type: decision
project: claude-hq
id: D004
status: accepted
date: 2026-11-22
supersedes: D003 (companion .detail.md files only)
---

## Context
[[claude-hq-D003-inbox-format]] put detail in a companion `<item>.detail.md`. In practice that doubled the inbox file count and made it hard to see which file went with which item. Rick asked for one file per item, without Claude spending extra tokens on reads.

## Decision
- Detail goes under a final `## Detail` heading in the item itself. The 120-word cap applies to everything above that heading.
- The boot scan is a single `awk` pass that reads frontmatter only: it stops at the closing `---`, so text in the body can't cause a false match. It returns unclosed items for the slug that are answered (`status: answered` or `decision` ≠ pending), plus open `from: me` requests.
- Claude reads a returned item only above `## Detail` (`sed '/^## Detail$/,$d'`), and opens Detail only when the task needs it.
- The rest of D003 stands.

## Consequences
The four `.detail.md` files were merged back into their items, with headings demoted one level, and the originals moved to `.claude/scratch/`. `archive-sweep` no longer needs to pair files.
