---
type: decision
cssclasses:
  - hq-decision
project: world-geology
id: D030
status: accepted
date: 2026-12-19
supersedes:
---

## Context
The age audit ([[2026-12-19-age-audit-world-geology]]) tested the landscape against [[world-geology-D029-landscape-timeline]] and gave 8 findings (AGE-01 to 08: 0 A, 2 B, 3 C, 3 D).

## Decision
Rick, 2026-12-19, in chat: **everything in the report is implemented with the next map run** (S5, v4 rev 2). Nothing changes before then, notes included.

**AGE-01, the dammed lake (Rick, 2026-12-19, in chat): option a.** The dates stay: dam ~70,000 years ago, failure ~15,000. The dam leaked through its rubble, and the whole period was drier than today (roughly 10–25% less rain), with only weak wet spells. The leak carried some salt away, so the lake was less alkaline, with less tufa. AGE-04 goes ahead as reported.

**Savanna's age (Rick, 2026-12-19, in chat): option a.** It is the same old surface as the NW plateau, worn flat ~60–10 million years ago and left low while the range and plateau rose. It has deep red soils, iron-rich crusts and scattered rocky hills, with a younger gravel apron along the range foot (GAP-02).

**Defaults Claude took** where the report gave a choice (Rick can change any of them before the build):
- **AGE-02:** option a. The funnel is a fault-lowered arm of the basin, ~5–10 million years old; only the narrows above B and the gorge below are ~1.5 million. No map change.
- **AGE-03:** options a and c. The limestone was thicker at the start (~600–900 m), and the two SW patches are lowered descendants of the old surface. They get closed hollows and dry valleys, not streams.
- **AGE-05:** the NW-flank flats at (143, 267), (160, 270), (117, 212) and (194, 301) are cut into ridges like the High NE block, not added to the old-surface list.

## Why
Rick wants each part of the landscape to look its own age, and one combined run avoids drawing the maps twice.

## Consequences
- The S5 work list in [[world-geology-p3-audits-and-satellite.spec]] carries every finding.
- **Changes to D028 items:** GAP-14 (fainter 1,100 m benches, raised deltas on the larger rivers only), GAP-04 (an old, softened scar), GAP-05 (thin young fan lobes on older fans), GAP-09 (soil depth by ground age).
- **Changes to D029:** the funnel is older than the gorge (AGE-02 default); fill reads as 2–3 km on average, 4 km in the deepest parts.
- HANDOVER §3 holds throughout. AGE-05 must keep the 4,360 m summit and the catchment.
