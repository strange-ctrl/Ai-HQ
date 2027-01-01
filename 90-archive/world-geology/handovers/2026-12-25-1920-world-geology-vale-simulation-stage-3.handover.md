---
type: handover
project: world-geology
status: used
created: 2026-12-25
---

**Goal:** build stage 3 of the Vale simulation: trips wear paths, busy paths become roads, and easier travel changes where people settle. **Stage 3 only.**

**Known:**
- Stage 2 has straight-line distances between villages; only the port, gorge and Pass town have real travel times.
- Dwarven roads all exist by year 0. Boats: main river and lake.
- War, climate, hold closures and lowest-caste merging are stage 4.

**Rules:** connect both folders. Few questions: decide, then list choices. Never edit the height map. Save only when Rick asks.

**Files:** [[world-geology-vale-simulation.spec]] · in `Mapping/drafts/v4r2-simulation/`: `vale13_v4r2_sim_stage2_scripts_data.tgz` (start with README_stage2) · in `Mapping/drafts/v4r2-paths/`: `vale13_v4r2_paths_work.tgz` (`walk.c`).

**First action:** rebuild the land grid, check `show0.py 32` gives 135,107 humans at 397. The height map (295 MB) may need a second staging call.

**Done when:** Rick has reviewed path and road maps for years 0-110 and 397, food holds every step, and the run time is measured.
