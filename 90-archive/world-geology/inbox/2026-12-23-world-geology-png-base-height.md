---
type: inbox
cssclasses:
  - hq-inbox
kind: question
project: world-geology
from: claude
status: closed
done: true
closed: 2026-12-23
priority: med
created: 2026-12-23
---
## Q1. What should happen to the savanna below the PNG's lowest height?
- [x] a. Lower the PNG's base height **(recommended)**
- [ ] b. Raise that ground slightly
- [ ] c. Leave it
> Answer: a (Rick, in chat, 17:25)

Why: a leaves the land alone; the conversion formula changes.

## Context
[[vale13_range_heightmap_v4r2_s5c2_README]] (known fault)

Outcome: done, base 480 m: [[world-geology-D035-png-base-height-480]].

## Detail
1,234 km2 of the outer savanna (lowest 486 m) lies under 560 m, the lowest height the 16-bit PNG can store, so it reads as flat 560 m there. The TIFF is right. Stage 4 had the same fault (1,212 km2).
a: every place that quotes m = 560.0 + value x 0.0579843 for this map gets the new base; the map must be re-exported, not rebuilt.
b: changes the height map, so it must come before the chat 6 audits.
