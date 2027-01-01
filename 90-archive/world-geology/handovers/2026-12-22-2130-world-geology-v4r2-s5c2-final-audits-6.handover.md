---
type: handover
project: world-geology
status: used
created: 2026-12-22
---

**Goal:** S5c2 chat 6: the final audits of the finished map, then Rick's decision. He accepted the chat 5 images on 2026-12-23.

**Known:** map `vale13_range_heightmap_v4r2_s5c2_*`, decoded hash `bbe5c0dccc3158b2a32a937156eefec04f0adbb0a70b87f1689649cd5499a23c`. All frozen tests pass on it.

**Files:** [[world-geology-s5c2-work-order.spec]]: Common rules, Tracker, Chat 6 · `dem/vale13_range_heightmap_v4r2_s5c2_README.txt` (results, judgement calls, known fault).

**First action:** stage the TIFF, check the hash, `prep.py` with `--lake-mask` (`work/vale13_v4r2_s5c2_lake_surface_1016m_50m.npz`).

**Done when:** both audits scored, UN-010 and UN-013 settled, Rick has decided.

## Detail
- This map's PNG has a new scale, m = 480.0 + value × 0.059205 ([[world-geology-D035-png-base-height-480]]). The TIFF is unchanged.
- Open, Rick: SP-032 is 30.3 % (limit 30, aim half).
- UN-010 inner 0.70 is over the 0.65 guide (stage 4: 0.66).
- UN-012's box is still unticked: only the fans' outer edge (chat 4) was left; the foot tests pass.
- Auditors should look hardest at the filled pockets, e.g. (235.9, 284.5), (236, 176), (204, 152), and at widened slots on fans, e.g. (237.5, 178).
