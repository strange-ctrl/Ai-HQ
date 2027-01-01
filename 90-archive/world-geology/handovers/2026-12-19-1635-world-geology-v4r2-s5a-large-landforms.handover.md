---
type: handover
project: world-geology
status: used
created: 2026-12-19
---

**Goal:** S5a, the first of five build chats for height map **v4 rev 2**: the two height-map errors and the large landforms.

**Known:** v4 rev 1 is the starting point. All choices are settled ([[world-geology-D030-age-audit-accepted]], [[world-geology-D031-s5-choices-settled]]); don't reopen them.

**Files:** [[world-geology-p3-audits-and-satellite.spec]] (S5 work list, steps 2 and 3, split and hold list) · the GAP and AGE items named there in [[2026-12-19-missing-features-audit-world-geology]] and [[2026-12-19-age-audit-world-geology]] · `Mapping/drafts/v4r1/` (README, scripts) · `Mapping/audit-kit/HANDOVER.md` §3.

**First action:** probe v4 rev 1 for every item on the hold list, including the six summits and sections A–F, and save it as the baseline.

**Done when:** steps 2 and 3 are built in `Mapping/drafts/v4r2/`, the probe passes against the baseline, and Rick has seen before-and-after images.

## Detail
- Never edit `Mapping/current-v4/` or `drafts/v4r1/`.
- The height map is 327 MB: the first staging call may time out, so call it again. Build in the cloud workspace, ship a patch and rebuild on the device (`drafts/v4r1/scripts/r1_apply_patch.py`). Check decoded hashes.
