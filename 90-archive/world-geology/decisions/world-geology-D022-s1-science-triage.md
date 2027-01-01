---
type: decision
cssclasses:
  - hq-decision
project: world-geology
id: D022
status: accepted
date: 2026-12-17
supersedes:
---

## Context
P3 S1 ([[world-geology-p3-audits-and-satellite.spec]]): diff science audit of v4, [[2026-12-17-science-plausibility-world-geology]] (90/100; WG-SP-022 to 025, 1 med, 3 low). Review item [[2026-12-17-world-geology-review-science-audit-v4]].

## Decision
Rick, 2026-12-17:
1. **F1, WG-SP-022 (trench depth):** the trench stays ~30 m deep at the gorge head; no terrain change. HANDOVER §3 (vault copy) updated from ~40 m to ~30 m.
2. **F2, WG-SP-023 and 024 (notes mismatches: lake size, rim slopes, A–A′, "draft" map subtitles):** dismissed.
3. **F3, WG-SP-025 (lake deep is a V):** accepted with the auditor's patch: a flat basin floor 1–2 km wide at ~200 m depth at the foot of the fault wall.

## Why
Rick: F3 is the only finding worth addressing. Keeping §3 in line with the DEM stops future audits re-raising F1.

## Consequences
- S2 runs: build v4 rev 1 in `Mapping/drafts/v4r1/` with the flat lake floor; `current-v4/` untouched. Probe (lake area, depth, volume, catchments) and Rick approves the height map; maps wait for S5.
- The notes keep the dismissed mismatches (lake ~28 × 10 km, slopes 15–25°, A–A′ ±200 m) until Rick says otherwise; a later audit may raise them again.
