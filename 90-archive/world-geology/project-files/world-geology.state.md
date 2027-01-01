---
type: state
cssclasses:
  - hq-state
project: world-geology
status: active
phase: P4, Vale simulation finished, drought included
progress: 95
priority: med
now: the 397-400 drought and year 400 map approved and saved (D045); next Rick's horde simulations
blocker:
needs_me: 0
open_findings: 14
updated: 2026-12-28T21:09
session_by: claude-desktop
---
## Now
**Task:** P4, [[world-geology-vale-simulation.spec]]. **Stopped at:** the simulation is finished, drought included, approved by Rick and saved in `Mapping/drafts/v4r2-simulation/` ([[world-geology-D045-last-drought-and-year-400]]). Year 400: ~100,100 humans, ~800 dwarves (estimate). **Next:** Rick plans horde simulations.

Rick's bar: natural-looking, near enough is good enough, scientifically sensible.

## Next steps
1. Horde simulations (Rick, next). Start from year 400: `vale13_v4r2_sim_drought_scripts_data.tgz` (README_drought; `drought_397_400.npz` has every settlement and camp).
2. The junction town and three living free towns need names; a fourth, (192, 114), is deserted in 399.
3. Held by Rick: repo HANDOVER copy (B013). Separate: four tools for the next landscape are on the board ([[world-geology-D043-landscape-process]])

## Blockers / waiting on you
![[inbox.base#This project]]

## Key decisions
- [[world-geology-D045-last-drought-and-year-400]]: the drought, ~100,100 people in 400
- [[world-geology-D044-true-history-run-36]]: true history, junction town, closing years
- [[world-geology-D043-landscape-process]]: new process and tools for the next landscape accepted
- [[world-geology-D042-stage-4-war-famine-closures]]: war, famine and hold closures approved
- [[world-geology-D041-dwarf-numbers]]: ~22,000 dwarves at year 0, peak ~30,000 around year 100

## Watch out for
- Simulation: the human total in 397 is set, not predicted. The year 400 total depends on Claude's rates (87,000-103,000 in most varied runs).
- For the horde work: [[fallen-cleric]] stages the routes in 399-400, but Rick now says 400; [[Campaign Demographics]] still totals 120,000.
- Closing order of the holds is mostly set by the ore lives Claude chose, not found. Free towns are mostly chance; the farming belt south-west of the port is firm. A town near (146, 122) in the varied runs sits on UN-022.
- `vale13_v4r2_dwarven_data.json` starts the port at -100; [[Vale History]] puts it after the northern holds. The simulation follows the history.
- Before any render, redrawn map or rebuild: [[world-geology-known-map-issues.spec]].
- No height map revisions; the satellite image isn't map evidence ([[world-geology-D039-satellite-image-accepted]]).
- The pristine baseline, `Mapping/current-v4r2/`, is never edited; new work goes in `drafts/`.
- 15 maps still show v4, before the 2026-12 changes (`archive/v4/maps/`). Where they differ, the notes rule.
- Files over 25 MB can't be committed from the cloud workspace: send parts and join them on the Mac. Check hashes.
- Spare files Rick can delete: round 1 satellite files in `drafts/v4r2/s6/` (51 MB; its README lists them).
- Inbox items by Claude need `from: claude`.
- Rick wants questions asked conversationally in chat, one at a time, no assumptions, implications discussed.
- Shared vault: touch only Vale geology files, `Mapping/` and `Conversion Notes/` (D010).
