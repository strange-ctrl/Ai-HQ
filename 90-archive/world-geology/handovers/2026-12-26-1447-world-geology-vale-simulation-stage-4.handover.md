---
type: handover
project: world-geology
status: used
created: 2026-12-26
---

**Goal:** build stage 4 of the Vale simulation: war, climate, decline and hold closures, to year 397. **Stage 4 only**; the 397–400 drought is a separate last step.

**Known:**
- Raid danger already falls after 110–125, but no war destroys villages yet.
- Dwarves never decline yet; `dwarf.py` runs them.
- Must hold at 397: ~120,000 people (now ~134,000), only the Tail hold alive, port the capital, vineyards.

**Rules:** connect both folders. Few questions: decide, then list choices. Never edit the height map. Save only when Rick asks.

**Files:** [[world-geology-vale-simulation.spec]], [[Vale History]] (timeline) · `Mapping/drafts/v4r2-simulation/vale13_v4r2_sim_stage3_scripts_data.tgz` (start with README_stage3) · events and climate factors: `Mapping/Civilisation/vale13_v4r2_dwarven_data.json`.

**First action:** rebuild the land grid, check `many3.py 32 on` gives 134,123 humans at 397. One run at a time (memory).

**Done when:** Rick has reviewed maps for 110, 200 and 397, the closure order and deserted villages; food shortages occur only in the disasters.
