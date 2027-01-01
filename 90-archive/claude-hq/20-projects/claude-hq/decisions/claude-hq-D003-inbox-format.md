---
type: decision
project: claude-hq
id: D003
status: accepted
date: 2026-11-22
supersedes:
---

## Context
The first inbox format failed in [[2026-11-22-claude-hq-approve-project-slugs]]: questions were copied into Reply, answers ended up in two places, follow-ups became "Reply 2" and "Reply 3", typed answers could have been ticks, and the file ran to about 2,700 words. Claude scans the inbox at every boot, so length costs tokens as well as Rick's time. This changes a workflow contract (Law 8). Rick approved it in the task brief and in the sample item, 2026-11-22.

## Decision
- **Format:** answer in place. Each `## Qn.` has tick-one options (`- [ ] a. …`, one marked **(recommended)**) and a `> Answer:` line. There's no Reply section. Approvals carry a `decision: pending | approved | rejected | changes` property, set from the Properties dropdown, plus a `> Changes:` line. By kind: question · approval · review (report link, `## F1.` per finding group, tick accept / dismiss / later) · request (Ask only) · fyi (Rick closes it once read).
- **Length limits:** body ≤120 words, excluding links and frontmatter. Ask 1–2 lines. Context is links only, or one line ≤15 words. ≤5 questions per item, each one line, options ≤8 words. Why: none by default, else one line ≤15 words. No evidence, tables, examples or restated answers. Detail goes in a linked `<same-filename>.detail.md`, which is archived with the item.
- **Answered rule:** read from frontmatter alone: `status: answered`, or `decision` ≠ `pending`. Open `from: me` requests are also picked up (sample Q1 = a). Closed items are excluded. The boot scan is in `CLAUDE.md`.
- **One-round rule:** when Claude processes the answers, it sets `status: closed` and adds one `Outcome: …` line with links. Follow-ups go in a new linked item.
- **Review findings:** each finding group gets three boxes and Rick ticks one (sample Q2 = a).

## Consequences
- Template, `CLAUDE.md` (Inbox items section and boot step 3) and blueprint §3.2, §4.1, §4.4, §4.6 and §8 have been updated. The four open items were converted, with their original text kept in `.detail.md` files.
- `confirm-project-status-priority` became a `question` with tick-any lists. Nine priorities don't fit "tick one, ≤5 questions" any other way.
- Phase 2: `hq-scan` must apply the same answered rule, and `archive-sweep` must move `.detail.md` files with their items.
