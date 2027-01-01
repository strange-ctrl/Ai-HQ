---
type: handover
project: world-geology
status: used
created: 2026-12-19
---

**Goal:** S5b, the second of five build chats for height map **v4 rev 2**: the smaller landforms.

**Known:** S5a is built and accepted by Rick (2026-12-19). Start from its height map, not rev 1. All choices are settled; don't reopen them.

**Files:** [[world-geology-p3-audits-and-satellite.spec]] (S5 work list step 4, hold list) · the GAP and AGE items named there in [[2026-12-19-missing-features-audit-world-geology]] and [[2026-12-19-age-audit-world-geology]] · `Mapping/drafts/v4r2/` (README in `dem/`, scripts, `work/`).

**First action:** check the S5a height map's decoded hash against its README, then run the probe and `hold.py` on it.

**Done when:** step 4 is built, the hold list passes against **rev 1**, the S5a landforms are intact, and Rick has seen before-and-after images.

## Detail
- Height map only: no maps or notes (S5e). Never edit `Mapping/current-v4/` or `drafts/v4r1/`. Keep the S5a height map until S5b is accepted, so give the S5b files their own names.
- Measure the hold list from rev 1, so changes don't add up across stages. `hold.py` needs a baseline `.npz` that wasn't shipped: run it on rev 1 first, without `--base`.
- **Tight spots:** section B already has single points up to 435 m off rev 1 (3 km means up to 178 m), accepted by Rick. Don't add to it.
- The probe's "trench depth" at 2 and 10 km reads ~9 and ~12 m. Its west sample falls in the new tributary trench; the main trench itself is unchanged.
- Fans: the straight channels on the floor-margin fans are S5c's job. GAP-05 reshapes the same fans, so leave the toes and spring line where they are.
- Run the **full** probe after any drainage clean-up, and look at hillshades: S5a's clean-up steps caused hidden pits, slot-like ditches and patches reverting to rev 1.
- The height map is over 300 MB: the first staging call may time out, so call it again. The workspace has 8 GB; whole-grid steps need care. Ship a patch in parts under 25 MB to `work/` (remote tools can't write to `.claude/`) and rebuild on the Mac (`scripts/pack.py`, `r2_apply_patch.py`; both have rev 1 and S5a hashes or file names written in, so update them). The Mac's shell needs `pip3 install tifffile imagecodecs`.
