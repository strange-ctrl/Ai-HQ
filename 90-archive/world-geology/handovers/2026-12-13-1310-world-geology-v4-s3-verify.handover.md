---
type: handover
project: world-geology
status: used
created: 2026-12-13
---

**Goal:** v4 stage S3 of [[world-geology-v4-rollout.spec]]: verify height map v4 at 50 m. This is the gate before the maps.

**Known:** S2 is done ([[vale13_range_heightmap_v4_README.txt]]). Decoded sha256 `e7ff91c9…ec7fea5`. The 50 m probe matches S1 ([[vale13_probe_v4s2.json]]). Median slope is 13.8° (100 m: 12.0°), and cells over 60° cover 68 km² (100 m: 31 km²). Notes to check: the col now reads 1,515.5 m; a one-cell pocket sits at (254.6, 265.3); S1's 27 and 7 km² swamps read as one 36 km² swamp; the delta and levee belt are upsampled, not redrawn.

**Files** (`Mapping/drafts/v4/`): `dem/` TIFF, `work/vale13_v4s2_kept_swamps_mask_50m.tif`, `scripts/probe/` (`--cell 0.05`), `maps/vale13_v4s2_detail_check.png`. For `--ref`, use the v3 rev 3 TIFF (`current-v3r3/dem/`).

**First action:** stage the TIFF, mask and probe. Run the probe with `--ref` (v3 upsampled ×2, nearest), then concavity and Hack's law.

**Done when:** all S3 checks and cell-size shifts are reported, Rick approves, `checkpoint` is done and the S4 handover is written.
