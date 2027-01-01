---
type: handover
project: world-geology
status: used
created: 2026-12-28
---

**Goal:** the last step of the Vale simulation: the supernatural drought, 397–400, worked out year by year, and the year 400 map. **Drought only**; names for towns and the Red Hand conversion are separate.

**Known:**
- The start is fixed: [[world-geology-D044-true-history-run-36]]. Year 397: 122,097 humans, 643 settlements, only the Tail hold alive. Don't rerun the history.
- What must happen is in [[Vale History]], "In the last drought" and "Why the climate events are plausible": no rain, more heat; the lake falls ~15 m (4 evaporation, 2 through the deepened outlet, 9 supernatural) and mostly reveals the Lake City; water from the cut could feed very roughly 60,000–90,000 people for one year; springs, wells and river pools keep some farming going; the wine is superb.
- The cause is the fallen cleric's curse ([[fallen-cleric]]). Every water he blessed in 384–386 anchors it; waters his successor re-blessed after 386 may still hold a little.
- The simulation runs in 5-year steps and its last state can't be continued directly (soil wear isn't saved). Start a yearly model from the saved 397 layers instead.

**Ask Rick first, one at a time:**
1. Does the drought cover the mountains too? (If not, mountain rivers and springs still run.)
2. How many people are left in 400? Vale History and [[Campaign Demographics]] both say ~120,000. Is that after the drought's deaths and departures, or before?
3. Does the horde (staged 399–400) already affect where people are on the map, or is year 400 the drought alone?

**Rules:** connect both folders. Decide small things, then list choices. Never edit the height map; read [[world-geology-known-map-issues.spec]] before drawing. Save only when Rick asks.

**Files:** `Mapping/drafts/v4r2-simulation/vale13_v4r2_sim_stage5_scripts_data.tgz` (start with README_stage5; `full/jF_36/397.npz` holds settlements, fields, herds, paths and roads; `maps5.py` draws in the approved style) · height map and lake surface (1,016 m) in `Mapping/current-v4r2/dem/` · [[Farming Notes]] for crops and cattle.

**First action:** ask question 1. Then load `397.npz` and check it gives 122,097 humans in 643 settlements.

**Done when:** Rick has reviewed what happens in 398, 399 and 400 (water, harvests, herds, deaths, moves), the year 400 map with the shrunken lake and the Lake City showing, and a short account of the three years.
