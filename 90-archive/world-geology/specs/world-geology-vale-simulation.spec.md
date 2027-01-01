---
type: spec
cssclasses:
  - hq-spec
project: world-geology
status: approved
created: 2026-12-25
updated: 2026-12-25
---

# Simulation plan: populating the Vale

**Goal:** one simulation in which people, farming, settlements and roads shape each other over 500 years (P4). Approved by Rick in chat, 2026-12-25 ([[world-geology-D040-vale-history-and-simulation]]). Read first: [[Vale History]], [[world-geology-known-map-issues.spec]].

## Time
Year −100 (dwarves arrive) to 400 (story), in 5-year steps. The eruption (240–243) is applied as a harvest shock within one step. The main run ends at year 397; the supernatural drought (397–400: no rain, more heat, lake down ~15 m so that the Lake City is mostly revealed; people cut the lake outlet deeper to water the river farms) is a separate last step, worked out year by year.

## Inputs
- Height map v4 rev 2, rainfall, natural vegetation (map 6). Read only; work on copies.
- `vale13_v4r2_dwarven_data.json`: fixed towns, holds, beacons, ruins, roads, events, climate factors, limits.
- Climate and crops: [[Farming Notes]] (10–12°N, 24°C at 1,000 m, −6.5°C per 1,000 m).

**Ignore** every settlement and road in [[Settlement Notes]] and `vale13_v4r2_settlements_data.json`, the old city site included.

## Fixed, must hold, emerges
| Fixed | Must hold in year 397 | Emerges |
|---|---|---|
| Three towns, 13 holds, ruins, beacons, dwarven roads, event dates | ~120,000 people; port is the capital; only the Tail hold alive; vineyards exist | All other settlements, fields, herds, vineyards, paths and roads, order of hold closures |

## Rules, each step
1. **People.** Three groups: mountain dwarves, lowest-caste dwarves, humans. Births, deaths, newcomers. Families choose places by soil, water, safety, disease, neighbours and ease of travel. The lowest caste merges into human society, mostly after ~150.
2. **Land.** Fields, cattle (~1.25 per person), wood cutting. Soils tire; abandoned land regrows. Terracing spreads between neighbouring settlements from the lowest caste, and is built on 5–20° slopes where it pays. Hold founding clears forest for fuel once, then stops.
3. **Limits.** Human homes below ~1,400 m, farming below ~1,900 m. No-go: abandoned holds, their terraces and branch roads. Central hold excepted.
4. **Travel.** Trips wear paths; busy paths become roads. Easier travel feeds back into step 1. Boats on the main river and lake. Starts from the dwarven roads.
5. **Holds.** Ore runs down, food is bought, holds close. Lowest-caste families move down to the Vale.
6. **Danger.** Gnoll raids are worst near the gorge until the fortress is built (**the old model had this backwards**). Ruin danger shrinks as people settle nearby; the Lake City's never does. Floods, fever, climate factors.

## Reuse
- Settlement: `vale13_v4r2_settlements_scripts.tgz` (`sim.py`, `node.py`, `t.c`). Reverse the gorge danger.
- Paths: `vale13_v4r2_paths_work.tgz` (`walk.c`, `sim.py`). Drop its fixed towns and scattered hamlets.
- Farming: `vale13_v4r2_farming_scripts.tgz` (`farm2.py`). Add terraces.
- Roads and terrace land: `vale13_v4r2_dwarven_scripts.tgz`.

## Tests
- Many runs with varied assumptions; count what appears in most of them.
- One change at a time: no war, no dwarven roads, no ruins, no terrace learning, no climate events.
- Every run: enough food each step, believable town sizes, nothing fixed has moved.
- Distrust the grain land near (145, 120): it sits beside a known map flaw (UN-022).

## Outputs
Maps for years 0, 110, 200, 397 (before the drought) and 400 (three years in); a map of what appears in most runs; deserted villages; an animation; the data; one run Rick picks as the true history. All in `Mapping/drafts/`.

## Build stages
Each ends with Rick's review.
1. **Land and dwarves**, −100 to 0. Settle peak dwarf numbers with Rick. Measure the run time.
2. **Humans and farming.**
3. **Paths and roads.**
4. **War, climate, decline and hold closures.**
5. **Many runs, tests, final maps.**

## Not known yet
Whether the drought covers the mountains too, and how many people are left by year 400. Run time; peak dwarf numbers; the climate factors and trip numbers are assumptions.
