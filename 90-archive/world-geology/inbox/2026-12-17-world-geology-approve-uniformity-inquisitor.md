---
type: inbox
cssclasses:
  - hq-inbox
kind: approval
project: world-geology
from: claude
status: closed
done: true
decision: approve
priority: med
created: 2026-12-17
closed: 2026-12-17
---
## Ask
Approve [[uniformity.charter]] and [[uniformity.rubric]] (Law 8). On approval, Claude removes `status: draft` and adds `uniformity` to `inquisitors:` in [[world-geology.project]].

## Context
Check the choices you didn't make, listed in [[#Detail]]; we'll go through them in chat.

## Decision
- [x] Approve
- [ ] Changes (write them below)
- [ ] Reject
> Changes:

Outcome: approved 2026-12-17 as drafted (all 8 choices in Detail); `status: draft` removed; `uniformity` added to `inquisitors:` in [[world-geology.project]]; [[world-geology-D024-uniformity-inquisitor-approved]].

## Detail
Agreed earlier ([[world-geology-D021-p3-s0-inputs]], spec S3–S4): targets world-geology only; persona and satellite-image question; DEM and implied drainage only, no science verdicts; owns straight valleys, D8 paths and seams; measured checks from spec S4; Copernicus tiles as reference; separate agent.

Drafted by Claude, not yet agreed:
1. Severity by visibility: at a glance = high; close look or outside reference range = med; slight or very local = low.
2. Same 0–4 ×5 scale, anchors and "not assessable" rule as the science rubric.
3. Five criteria: channel direction, channel planform, texture, drainage network, regularity and seams.
4. Reference range = spread across reference windows of the same zone type; a pattern the tiles show too is never a finding.
5. Blind visual check by a second agent shown images only.
6. Science-affecting findings carry a `science note:` for the S5 diff audit.
7. First run full, then diff; IDs `WG-UN-###`; images in `Claude outputs/`.
8. Target is the promoted map or a rev Rick names (S4: v4 rev 1).
