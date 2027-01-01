---
type: state
project: claude-hq
status: active
phase: phase-3
progress: 15
priority: high
now: AI HQ rebuild stages 0 to 2, 4 and 5 done; stages 3 and 6 built, not ticked. Stage 1's 03:00 test result left over
blocker:
needs_me: 1
open_findings: 10
updated: 2027-01-01T17:30
session_by: claude-desktop
---

## Now
**Task:** rebuild Claude-HQ as AI HQ. Rick approved the plan on 1 Jan, 11:05: [[ai-hq-rebuild-plan.spec]] (91 decisions, 15 approved proposals, tracker at the top). Evidence: [[ai-hq-rebuild-findings.spec]]. Stages 0 to 2, 4 and 5 are done. Stages 3 and 6 are built but not ticked.

## Next steps
1. Stage 6: see whether the 17:45 daily check ran by itself, then ask Rick if AI HQ is ready.
2. Stage 3: Rick works in `red-maw` over several chats, then agrees to tick it.
3. After 2 Jan, 03:00, record the asleep test's result (plan tracker, stage 1).
4. Open points are in the plan's section D.

## Blockers / waiting on you
![[inbox.base#This project]]

## Key decisions
- [[claude-hq-D011-phase-2-contracts]]: contracts active; lead copies `open_findings` (Law 5); dated board-archive names
- [[claude-hq-D010-sweep-and-audit-rules]]: all inbox kinds; `closed:` and `@done` dates; `phase:` in reports; scratch cleared after 24h
- [[claude-hq-D009-hooks-live-test]]: hooks pass; heredoc false positive is safe
- [[claude-hq-D008-scheduled-task-shell-deferred]]: Q4 re-test in Phase 7
- [[claude-hq-D006-repo-claude-md-import]]: repos import HQ via `@`

## Watch out for
- The planning doesn't use the inbox. The review item [[2026-12-31-claude-hq-review-system-audit]] is superseded by the rebuild.
- The hooks protect Claude Code sessions only. In Claude Desktop the laws are instructions, not blocks.
- `Claude outputs/`: 58 of its 123 files may be the only copy. Don't clear it or ignore it in git until they are sorted.
- The chat workflow rollout approved on 22 Nov was never done (HQ-AU-010).
- The roadmap still says "pilot week, day 1". Don't rely on it until it's updated.
- The archive sweep has only been dry-run. 41 moves are due.
- Migration order for the rest: `roll-smith` → `guards-wwn` → `red-maw-dnd` → `vault-creator` → `long-ebb` → `toolkit`. `red-maw-dnd` shares its vault with `world-geology`.
- Git writes in the finance-app repo are allowed, but commit or push only when Rick asks.
- `outputs/inbox-status.md` is an old Templater helper; sort it out in Phase 4.
- `~/Documents/Repos/hq-import-test/` exists until Rick deletes it (not checked since 22 Nov).
