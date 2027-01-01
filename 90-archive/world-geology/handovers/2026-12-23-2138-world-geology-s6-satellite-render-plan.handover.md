---
type: handover
project: world-geology
status: used
created: 2026-12-23
---

**Goal:** plan the satellite render (S6) with Rick. Planning only: no full render.

**Known:** v4 rev 2 is current and frozen ([[world-geology-D038-v4r2-promoted]]). In `Mapping/current-v4r2/dem/`: height map (decoded `bbe5c0dc…499a23c`), lake surface, rainfall. The outlet bed lies below the lake, so use the stored lake surface. Vegetation and wetland rules: `current-v4r2/scripts/` (`m12.py`, `layers.py`). Rainfall, so vegetation, covers only x 47–351, y 48–352: a wider view needs a rule for the rest.

**Files:** [[world-geology-known-map-issues.spec]] (read first) · [[world-geology-p3-audits-and-satellite.spec]], S6 · [[Landscape Notes]]: Soils, Wetlands, Vegetation.

**First action:** ask Rick the S6 choices, one at a time, with implications. Start with the view: straight down or oblique.

**Done when:** every choice is settled, and Rick has approved a written plan: ground colours, resolution, preview windows (include the y 118 step and the SE front), and stages.
