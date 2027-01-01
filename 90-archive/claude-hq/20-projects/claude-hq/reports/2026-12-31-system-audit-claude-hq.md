---
type: report
cssclasses:
  - hq-report
project: claude-hq
auditor: claude
target: claude-hq
rubric_version:
audit: full
phase: phase-3
score:
max_score:
date: 2026-12-31
open_findings: 10
---

## Summary
Claude-HQ works for one project at a time. Its core (state file, laws, decisions) held up through five weeks of heavy use on world-geology. What failed is everything around the core: backup, the dashboard, housekeeping, and HQ looking after itself.

Fix the small things, settle the rules that disagree, and prove HQ on a second project before adding features.

**Scope:** how HQ runs. The map work was reviewed on 26 Dec ([[2026-12-26-project-review-world-geology]]). No score: there is no rubric for this, and that review advised against scores.

## What worked
- **State file.** Every committed version stayed at or under the 400-word cap.
- **Boot.** About 1,740 words now for a geology `start`, under the 2,000 budget. It was ~3,900 on 5 Dec.
- **Rule files.** `LAWS.md` hasn't changed since setup. `CLAUDE.md` changed once since then, with Rick's approval.
- **Decisions.** 45 on file, each with its reason. No HQ-to-HQ links are broken.
- **Inbox.** Nothing is waiting. Scripts and hooks do what they were built to do when run in the right place.

## Findings
- [ ] HQ-AU-001 · high · **Nothing has been backed up since 26 Dec, 23:02.** Seven files exist only on the Mac, including D044, D045 and the current geology state. Obsidian Git saves only while Obsidian is open, which is the likely cause. → open Obsidian, check a new backup appears · patch: show the last backup time at each session end
- [ ] HQ-AU-002 · med · **The backup is almost all pictures.** Images and archives are ~272 MB of the ~276 MB tracked; notes are 0.9 MB. `Claude outputs/` is 252 MB. Only 53 of its 123 files are spare copies of vault files; 58, mostly audit figures and drafts, may be the only copy (B005). → keep pictures out of git, but not before the only copies have a home · patch: sort the 58 and the 12 that differ, then ignore the folder
- [ ] HQ-AU-003 · med · **The safety hooks don't run where the work happens.** They cover Claude Code only. 36 of 39 saved geology states came from Claude Desktop, where the laws are instructions, not blocks. Even in Claude Code, editing `CLAUDE.md` or a charter isn't blocked. No harm found so far. → say so in the blueprint, and add those files to the hook
- [ ] HQ-AU-004 · med · **Rules disagree with each other.** See the table below. → pick one answer for each
- [ ] HQ-AU-005 · med · **The dashboard misleads.** "Open findings" lists 16 from the old v3.1 and v4 audits and none from the five later ones, which don't use tickboxes. Geology shows 14 open, though the map is closed to changes (D039). All nine projects show as active; seven have never been used. → close findings when they are settled; mark unused projects `idea`
- [ ] HQ-AU-006 · med · **HQ stopped managing itself on 22 Nov.** The roadmap still says "day 1 of 7". The pilot review was waived (D005). The debug list holds 18 open issues, but the board is empty and the state file said nothing needed Rick, so none of them showed anywhere. → sort the list (below) and put the keepers on the board
- [ ] HQ-AU-007 · med · **HQ is proven on one project only.** The `finance-app` state file is untouched since setup, so HQ has no record of its pilot. (Its repo wasn't connected, so this wasn't checked there.) Phases 4 to 8 haven't started. → run finance-app next
- [ ] HQ-AU-008 · low · **Handovers became the real way work moves,** though the state file was meant to replace them. There are 45; 27 are over the 150-word limit, the longest 1,033. Seven still say open, at least three for finished work. → allow them, with a short form and a work-order form (B018)
- [ ] HQ-AU-009 · low · **Housekeeping never ran.** The first real archive sweep is a month late: 41 files and 2 board cards are due. The audit check counts only logs with a time in the name: 3 of 6 in a test. `audit-run` calls agents that don't exist. → run the sweep; the count fix is part of HQ-AU-010
- [ ] HQ-AU-010 · med · **An approved change was never made.** On 22 Nov Rick approved the geology chat workflow as the default for all projects ([[2026-11-22-world-geology-chat-workflow-default]]). Its four parts (`CLAUDE.md`, log template, `audit-due.sh`, sweeping used handovers) are still undone, which is why B002 and the log conflict exist. Nothing tracked it. → do it, using the 25 Dec "no main chat" rule

## Rules that disagree
| Topic | One place says | Another says | Suggested |
|---|---|---|---|
| Asking Rick | Law 2: raise an inbox item | Geology state: ask in chat, one at a time | Chat if he's there, inbox if not. 22 of the 27 geology items in the inbox folder closed the day they were raised |
| Main thread | Quickstart and guide: side chats never move it | Instructions, 25 Dec: there is no main chat | No main chat |
| Log files | `CLAUDE.md`: one per session, time in name | Geology instructions: one per day | One per day, already approved 22 Nov |
| Audit reports | Template: project folder | Charters and `audit-run`: `40-order/reports/` (B007) | Project folder |
| Commands | Used in every chat | Not mentioned in `CLAUDE.md` (B002) | Put the list in `CLAUDE.md` |

Geology's own records also differ: the state says 95 %, but the roadmap has P5, P6 and P7 still to do, and P2 unticked though it finished on 16 Dec.

## The debug list, checked
Each entry in [[claude-hq.debug-list]] was checked against the files on 2026-12-31. None is ticked as fixed. Its header still says updated 20 Dec, though it was edited on 26 Dec.

| Issue | What the files show now | Do |
|---|---|---|
| B001 hidden inbox items | Fixed: template and `CLAUDE.md` corrected, no hidden items left. Only an optional check remains | **Close** |
| B002 commands not in the boot | Still true. **The fix was approved on 22 Nov and never made** (HQ-AU-010) | **Fix now** |
| B005 files saved twice | Still true. 53 of 123 files are identical to a vault copy; 58 have no copy of the same name there; 12 share a name but differ | **Fix now**, with care |
| B007 audit reports in the wrong folder | Still true, now 9 reports. Two scripts also read only the old folder, so they must change too | **Fix now** |
| B008 no command list | Still true | **Fix now**, with B002 |
| B013 two copies drift apart | Still true. The repo's `HANDOVER.md` is from 6 Dec, the vault's from 23 Dec. Held by Rick | **Fix now**: pick a master |
| B018 accepted items dropped | No check exists. One is planned, but only for the next landscape (D043) | **Fix now**, for all projects |
| B003 new-project prompt | Not started | With the second project |
| B006, B009 `fresh` and `status` | Not started. `hq-scan.sh states` already does part of `status` | With the second project |
| B017 split auditors and Inquisitors | First project review done 26 Dec. The split itself isn't | With the second project |
| B014 nightly missed ritual | Less needed: since 25 Dec any chat that saves work updates the state | Park |
| B004, B012 renames | Not started. Large: 215 files carry `project:`, 183 mention Claude | Park, decide together |
| B010, B011, B015, B016 | Ideas, not faults. The project review found B011 and B016 would not have prevented a recorded redo | Park |

Not on the list, found by this audit: 001 (backup), 003 (hooks), 005 (dashboard), 009 (housekeeping).

## Limits
- This is Claude auditing a system Claude built and runs. Nobody independent has checked it.
- Corrected the same evening after a second check of the debug list: findings 002 and 010, and the list table. The first version missed that the B002 fix was already approved.
- Copies were matched by file name or exact content, so a renamed and re-saved picture would count as having no copy.
- The Red Maw vault and audit-kit repo were opened read-only, for B005 and B013 only. Not seen: other repos, Obsidian itself and GitHub. Dashboard findings come from reading its queries, not from the screen.
- Scripts were tested on a temporary copy.
- Token use can't be measured from the files.
