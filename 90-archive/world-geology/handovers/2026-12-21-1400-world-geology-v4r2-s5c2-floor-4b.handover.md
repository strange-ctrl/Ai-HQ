---
type: handover
project: world-geology
status: used
created: 2026-12-21
---

**Goal:** S5c2 chat 4b: SP-029/030 delta, marshy plain, wetlands (barrier, saucers, reedswamp), SP-032/UN-006 floor relief, UN-004 → stage 4 map; then Rick's image look.

**Known:** 4a done: river, trench, fans, inflow joins; SP-026, 027, 031 and the valley test (from the shore) pass; held facts in margin. Results: `dem/vale13_range_heightmap_v4r2_s5c2_stage4a_README.txt`.

**Files:** [[world-geology-s5c2-work-order.spec]]: Common rules, Tracker, Chat 4 · `scripts/s5c2_stage4a/README_BUILD.txt` (chk.sh with LMASK, lake surface file, r1mix baseline).

**First action:** stage `vale13_range_heightmap_v4r2_s5c2_stage4a_metres.tif`, check decoded hash `9722b859ae48463eb1dcacdd964db0b4c7420469d3469045153487845c8d4222`, run chk.sh with `LMASK`.

**Done when:** 4b tests pass, SP-031/027/026 and valley still pass, lake catchment may grow ([[world-geology-D034-lake-catchment-may-grow]]), stage 4 rebuilt and hash-checked, Rick has looked.

## Detail
- UN-004 now 23 (8.6 km): mostly flow lines over the swamp fills after its exit moved 0.5 km.
- Routed main inflow runs ≤1 km north of the drawn line, km 5–12; fix with the delta plain.
- The delta shrinks the stored lake mask: update the surface file.
