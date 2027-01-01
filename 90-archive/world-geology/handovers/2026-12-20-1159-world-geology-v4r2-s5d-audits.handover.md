---
type: handover
project: world-geology
status: used
created: 2026-12-20
---

**Goal:** S5d: audit the S5c height map for science and naturalness. Report only; one rebuild follows Rick's triage.

**Known:** S5c is built, not accepted. Rick names it as the target of both audits. On 2026-12-20 he loosened four build limits: read them in the spec's **Hold** paragraph first.

**Files:** `Mapping/drafts/v4r2/dem/vale13_range_heightmap_v4r2_s5c_README.txt` · `work/vale13_v4r2_s5c_*.json` · [[science-plausibility.charter]] · [[uniformity.charter]] · last reports: [[2026-12-17-science-plausibility-world-geology]], [[2026-12-17-uniformity-world-geology]].

**First action:** stage the S5c TIFF once and check its decoded hash; then start the two auditors, separate agents, both in diff mode.

**Done when:** two short reports and one review item each, with every finding marked for the rebuild, and Rick has triaged them in chat.

## Detail
**Both audits**
- IDs carry on: WG-SP-026, WG-UN-014. Cover what changed since v4 rev 1, including D028 and D030 terrain.
- For each finding say whether a limit Rick has now loosened caused it, and what real terrain would look like there. That is what the rebuild needs.
- The floor, main river, lake and wetlands will be rebuilt. Judge what they should become; don't list every small flaw in them.

**Keeping it cheap**
- The measurements are done: `_uniformity.json` (S5c), `_uniformity_before_s5b.json`, `_uniformity_reference.json`, `_probe`, `_hold`, `_river`, `_targets`. Spot-check three or four numbers; re-run only what looks wrong. The builder made them, so treat them as claims.
- Scripts to reuse: `scripts/s5c/met.py`, `seam.py`, `grooves.py`, `figs_s5c.py`. Stage only the TIFF; the reference tiles only if a number is in doubt.
- Give each agent file paths, not pasted text. One pass each. Reports of 1,200 words or fewer, findings first, no restated method.
- Look at the six S5c images before making new ones.

**Science audit, look hardest at:** the river's slope, bends, levees and width from lake to B; whether the lake depth, level and shore fit its outlet and inflow (its surface stays at 1,016 m unless the science says otherwise, which goes to Rick); backswamps and old course; fan toes and springs; the new savanna river net; slope-area concavity (WG-UN-010).

**Uniformity audit, look hardest at:** the not-fully-reached list in the README; new patterns S5c may have made (savanna relief, floor texture, re-cut streams); one blind check on a single contact sheet of 20 windows, for WG-UN-013 (8 of 10 flagged last time).

**Open:** a 0.5 % margin on the two catchments was proposed to Rick, not answered.
