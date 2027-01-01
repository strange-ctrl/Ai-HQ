---
type: handover
project: world-geology
status: used
created: 2026-12-24
---

**Goal:** simulate people walking the Vale and see where paths emerge (version 1: settlements fixed, roads not).

**Known:**
- Walkers have reasons to travel (market, water, fields, pasture, trade) and see only so far ahead. Use wears a path in; disuse fades it. Wet and dry seasons.
- Settlements, camps and gateways: `vale13_v4r2_settlements_data.json`. Its roads are for comparison at the end, never input.
- Tune by testing a range of wear and fade rates, not by looks. Many runs: which paths always appear?

**Rules:** connect the vault's `Mapping` folder. Work on a copy of the height map. Save only when Rick asks.

**Files:** `Mapping/Civilisation/` ([[Settlement Notes]], data, scripts with README) · `Mapping/current-v4r2/dem/` · [[world-geology-known-map-issues.spec]] before any map.

**First action:** propose the walker rules in chat, briefly; get Rick's OK before building.

**Done when:** Rick has an animation, a map of the paths that always appear, and a comparison with the drawn roads.
