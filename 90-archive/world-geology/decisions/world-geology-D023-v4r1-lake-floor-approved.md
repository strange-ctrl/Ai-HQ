---
type: decision
cssclasses:
  - hq-decision
project: world-geology
id: D023
status: accepted
date: 2026-12-17
supersedes:
---

## Context
P3 S2 ([[world-geology-p3-audits-and-satellite.spec]]): fix for WG-SP-025 (lake deep is a V), accepted in [[world-geology-D022-s1-science-triage]]. The auditor's patch could not hold all its numbers at once: a 1–2 km plain at ~200 m needs the ramp dug out (volume +0.8–2.5 km³), while filling keeps the ramp but makes the deep shallower.

## Decision
Rick, 2026-12-17:
1. **Form:** fill model (sediment ponds in the deep axis), basin plain **1 km** wide, measured from the deepest point. Not the keep-200-m option.
2. **Height map v4 rev 1 approved** (`Mapping/drafts/v4r1/`, README there; decoded tif sha256 0541083293…5f50bd). Lake: deepest 181.5 m (was 215.1), mean 88.9 m, volume 10.98 km³ (was 11.37); plain ~7.9 km², slope p50 0.2°, p90 0.55°; wall, ramp, shoreline and surface unchanged. Probe: nothing outside the lake changed.

## Why
Filling is the process the audit names; a 1 km plain is the smallest change that gives a real basin floor.

## Consequences
- Rev 1 is the height map for the S4 uniformity audit. It stays in `drafts/v4r1/` until promotion in S5; `current-v4/` untouched; maps wait for S5.
- At promotion, notes and HANDOVER §3 lake figures change: ~180 m deepest, mean ~89 m, ~11.0 km³, with a ~1 km basin plain at the fault foot.
