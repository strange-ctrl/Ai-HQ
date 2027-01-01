---
type: handover
project: world-geology
status: used
created: 2026-12-19
---

**Goal:** S5c, the third of five build chats for height map **v4 rev 2**: the uniformity fixes, plus savanna and floor relief.

**Known:** S5b is built and accepted by Rick (2026-12-19). Start from the S5b map. All choices are settled; don't reopen them.

**Files:** [[world-geology-p3-audits-and-satellite.spec]] (S5 work list step 5, hold list) · the WG-UN `patch:` notes in [[2026-12-17-uniformity-world-geology]] · `Mapping/drafts/v4r2/` (S5b README in `dem/`, `scripts/`, `work/`).

**First action:** check the S5b map's decoded hash against its README, run the probe and `hold.py`, then measure which findings S5a and S5b already fixed.

**Done when:** every accepted finding is closed, the hold list passes against **rev 1**, the S5a and S5b landforms are intact, and Rick has seen before-and-after images.

## Detail
- Height map only: no maps or notes (S5e). Never edit `Mapping/current-v4/` or `drafts/v4r1/`. Give the S5c files their own names; keep the S5b map until S5c is accepted.
- **Order:** floor and savanna relief first, then the channels, because new relief moves the water.
- **Straight channels:** S5b redrew the fan channels from the mountain front to ~1,050 m. Left: the toes, the lower fans and the floor. Hold the toes and spring line.
- **Shorelines:** S5b cut benches at 1,100, 1,064, 1,051 and 1,038 m, tilted with the floor (`tilt()` in `scripts/s5b/wlib.py`). WG-UN-006 only needs the faint ones on the flat floor below them.
- **Seen, not touched:** slot valley (134-140, 102-109) · straight stub (262.3, 276-278) · step (262, 263) · arc round the delta basin.
- **Tight spots:** section B has single points up to 435 m off rev 1; don't add to it. The lake catchment is now 7,002 km² (rev 1 6,996): fan gullies near its divide shift it easily.
- **Traps from S5b:** lowering slopes above gentle valley floors leaves deep pits (no cell may end up below the one it drains to); blurring a cut near a cliff shaves the cliff. Compare against the S5b map outside your edits.
- **Probe:** pass the keep mask in `work/` (unpack to a boolean `.npy`). "lake_outlet" names a cell on the new island. "Trench depth" at 2, 10, 50 and 60 km misreads; compare the same cells instead.
- The map is over 300 MB: the first staging call may time out, so call it again. Run `hold.py` on rev 1 first, without `--base`. The workspace has 8 GB: work in windows (`WIN` in `wlib.py`). Ship a patch in parts under 25 MB and rebuild on the Mac (`scripts/s5b/pack_s5b.py`, `r2_s5b_apply_patch.py`; hashes and names are written in).
