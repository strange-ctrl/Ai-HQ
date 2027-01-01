---
type: handover
project: world-geology
status: used
created: 2026-12-25
---

**Goal:** build stage 2 of the Vale simulation: humans and farming, from year 0. **Stage 2 only.**

**Known:**
- Stage 1 is built and saved: ~22,300 dwarves at year 0, about one second a run. Dwarf numbers: [[world-geology-D041-dwarf-numbers]] (peak ~30,000 around year 100).
- Fields near the port are almost full by year 0, so dwarven growth after that needs human grain.
- The port is founded around -50. The data file's -100 is wrong.
- Ignore every town and road in the old settlement draft. Only the port, fortress town and Pass town are fixed.
- War, climate events and hold closures are stage 4; worn paths and new roads are stage 3.

**Rules:** connect both folders (Claude-HQ and The Red Maw of Doom). Rick wants few questions: decide what makes sense and list the choices at the end. Never edit the height map. Drafts go in `Mapping/drafts/v4r2-simulation/`. Save only when Rick asks.

**Files:** [[world-geology-vale-simulation.spec]] · [[Vale History]] · [[Farming Notes]] · in `Mapping/drafts/v4r2-simulation/`: `vale13_v4r2_sim_stage1_scripts_data.tgz` (README, scripts, year 0 state) · in `Mapping/Civilisation/`: `vale13_v4r2_dwarven_data.json`, `vale13_v4r2_farming_scripts.tgz`, `vale13_v4r2_settlements_scripts.tgz`.

**First action:** rebuild the land grid from the README, check that `sim.py 32` gives the saved year 0, then add humans. The height map is 295 MB and may need a second staging call.

**Done when:** Rick has reviewed maps of human settlements, fields, herds, vineyards and terraces for years 0-110 and a trial run to 397 without war or climate events, every step has enough food, and the run time is measured.
