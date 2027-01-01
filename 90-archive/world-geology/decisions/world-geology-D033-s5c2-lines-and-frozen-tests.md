---
type: decision
cssclasses:
  - hq-decision
project: world-geology
id: D033
status: accepted
date: 2026-12-20
supersedes:
---

## Context
S5c2 chat 1 ran the audit tests on six real tiles and drew the lines for the rebuild. Nothing was built.

## Decision
**Rick, in chat, 2026-12-20:**
- 18:42 and 18:55: the lines are accepted, if they make scientific sense, including cuts of up to ~90 m on the second river near (261, 275), not ~70.
- 18:57: the N rim, 35 km from (247, 326) to (212, 330), stays as it is.
- 19:00 and 19:09: the SE floor edge, 24 and 23 km near (242, 181) and (216, 163), is bent. New line accepted.

**Test limits corrected because real ground failed them, then frozen** (the work order allows this):

| Test | Was | Now |
|---|---|---|
| UN-004 straight floor streams | 0 over 4.4 km | 3 or fewer, none over 5.5 km |
| UN-012 mountain foot | under 15 km | under 20 km (lines drawn to 15) |
| UN-016 straight valleys | 5, none over 6 km | 14, none over 6.5 km (aim still 5) |
| UN-017 plateau flats | all level patches without a river | only those with an abrupt edge |
| UN-018 front roughness | 50–80 m | 40–80 m (aim still 50–80) |
| UN-010 concavity (guide) | 0.35–0.65 | 0.25–0.65 |
| SP-028 wall share | 0.30 | 0.35 |
| SP-032 flat boxes | 40–65 % | 30–65 % (aim still half) |
| UN-008 stripes | 5 % | 3.5 % (stricter) |

## Why
- Real divides have straight stretches of mostly 13–35 km, one of 44; real mountain feet reach ~20 km. The N rim is inside that range, the SE edge just outside.

## Consequences
- Not checked on real ground: UN-005, UN-006, UN-019, trench width, river-bend tolerance.
- S5c still fails every uniformity gate with the new limits.
- The lake's depth against its sediment supply is an open question for S5e (work order).
