---
type: handover
project: world-geology
status: used
created: 2026-12-21
---

**Goal:** S5c2 chat 5: one drainage clean-up, bed widening (UN-015), all tests, ship `vale13_range_heightmap_v4r2_s5c2_*`. Rick's image look at stage 4 is still to come (images in `drafts/v4r2/work/vale13_v4r2_s5c2_stage4_*.jpg`, 7 with the river ridges); the 4b judgement calls are settled ([[2026-12-21-world-geology-s5c2-4b-judgement-calls]]).

**Known:** 4b done: map `vale13_range_heightmap_v4r2_s5c2_stage4_*`, decoded hash `1bda102258402cf2dc59f4fe02a0fc1a316afb50b45a6068ba50268ede8e20f8`; all 4b tests pass on the packed map. New lake surface file `work/vale13_v4r2_s5c2_stage4_lake_surface_1016m_50m.npz`.

**Files:** [[world-geology-s5c2-work-order.spec]]: Common rules, Tracker, Chat 5 · `scripts/s5c2_stage4b/README_BUILD.txt` (traps) · `dem/vale13_range_heightmap_v4r2_s5c2_stage4_README.txt`.

**First action:** stage the stage 4 TIF, check the hash, run chk.sh with the new `LMASK`.

**Done when:** Chat 5's steps and tests pass, SP-030 re-run after widening, stage shipped.

## Detail
- Margins are thin: SP-032 31.6 % (≥30; aim is half, Rick asked about it), UN-008 3.1 % (≤3.5), UN-004 3 (≤3). Widening and clean-up can tip them; test the packed map.
- Keep mask for the clean-up: lake, the two closed saucers, the big saucer's pond, swamp. The swamp now drains to its exit by design.
- River at km 32 must stay ~14,300 km² (SE streams through the reedswamp).
- Rev 1 hold base not kept: rebuild it or check against stage 4a.
- Nothing from the 4b workspace survives: work only from the vault (scripts `s5c2_stage4b/`, patch, lake surface file).
- Open from Rick (22:50): SP-032 is short of the aim of half the floor; he hasn't decided whether that matters.
