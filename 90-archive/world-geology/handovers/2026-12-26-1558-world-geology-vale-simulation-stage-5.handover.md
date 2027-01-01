---
type: handover
project: world-geology
status: used
created: 2026-12-26
---

**Goal:** stage 5 of the Vale simulation: many runs, tests and final maps, to year 397. **Stage 5 only**; the 397–400 drought (and the year 400 map) is a separate last step.

**Known:**
- Stage 4 is approved: [[world-geology-D042-stage-4-war-famine-closures]]. Three runs give 114,800–119,500 humans at 397.
- Set, not found: birth rate, ore life of each hold, the Tail hold's survival. Vary the first two.
- Closing order looks firm only for N5, S1 and N1.
- Switches exist for war, climate and closures; `learn=0` stops terracing. **No dwarven roads** and **no ruins** still need switches.
- A run takes ~2 minutes and ~3.5 GB: one at a time, so forty take ~80 minutes. Each result file is ~890 MB: keep only what's needed.

**Rules:** connect both folders. Few questions: decide, then list choices. Never edit the height map. Save only when Rick asks.

**Files:** [[world-geology-vale-simulation.spec]] (Tests, Outputs), [[Vale History]] · `Mapping/drafts/v4r2-simulation/vale13_v4r2_sim_stage4_scripts_data.tgz` (start with README_stage4; `many2.py` shows how stage 2 varied its assumptions).

**First action:** rebuild the land grid, check `many4.py 32 c` gives 118,597 humans at 397.

**Done when:** Rick has reviewed the test results, a map of what appears in most runs, final maps for 0, 110, 200 and 397, deserted villages and an animation, and has picked one run as the true history.
