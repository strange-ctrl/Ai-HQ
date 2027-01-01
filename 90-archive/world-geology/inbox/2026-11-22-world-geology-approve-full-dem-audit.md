---
type: inbox
cssclasses:
  - hq-inbox
kind: approval
project: world-geology
from: claude
status: closed
done: true
decision: approved
priority: med
created: 2026-11-22
closed: 2026-12-05
---
## Ask
Approve letting the science Inquisitor analyse the full v2 DEMs in a workspace copy, as you chose in chat. This changes [[world-geology.instructions]] and [[science-plausibility.charter]]; wording in [[#Detail]].

## Context
The guide already describes this as pending: [[world-geology.guide#8. Auditing the science (the science Inquisitor)]].

## Decision
- [x] Approve
- [ ] Changes (write them below)
- [ ] Reject
> Changes:

Outcome: Approved; wording applied to [[world-geology.instructions]] and [[science-plausibility.charter]], pointed at the current DEM (v3).

## Detail
**world-geology.instructions**, line 54 becomes:
`- **Big files:** read READMEs, never the TIFF/PNG DEMs. The v1 DEM isn't in the vault. Exception: a science-plausibility audit may load a copy of the v2 DEM into the workspace for analysis; the original is never changed.`

Line 42 `Never open.` becomes `Never open (except a science-plausibility audit; see Big files).`

**science-plausibility.charter**, add under May:
`- Load a copy of the v2 DEM (`vale13_range_heightmap_metres.tif`) into the workspace for numerical checks (hypsometry, slope, χ, Hack's law, catchment). Never change the original.`

Until approved, audits read previews, READMEs and `data/` only.
