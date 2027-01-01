---
type: report
cssclasses:
  - hq-report
auditor: uniformity
project: world-geology
target: world-geology
phase: "S5c2 proposal review (nothing built)"
date: 2026-12-20
---

## 1. Verdict
Yes, the package can reach 80+; I expect about 85. I put the chance at roughly two in three if it is built in checked stages, and one in three if it is built in S5c's order (**judgement**). The list of changes is sound. The order of work is what decides it.

## 2. Score forecast
| Criterion | Now | Likely | If it goes badly | Likely still open |
|---|---|---|---|---|
| 1 Channel direction | 15 | 20 | 15 | 015 as low |
| 2 Channel planform | 15 | 15 | 15 | one med: new bends look alike |
| 3 Texture | 10 | 15 | 10 | 005 and one of 006, 008, 018; 007 low |
| 4 Drainage network | 20 | 20 | 15 | 010 low; badly: new med from re-erosion |
| 5 Regularity, seams | 5 | 15 | 5 | 013, plus one new join; badly: divide still straight |
| **Total** | **65** | **85** | **60** | |

80 needs no `high`, and no more than two `med` in any criterion. The divide alone is worth 10 points. Likely new faults are joins between rebuilt and old ground, and fans or bends that look stamped.

## 3. Why the marks came back, and conflicts

**Causes, from the scripts and a test on invented terrain:**
- **Clean-up cuts the grooves.** The tool that drains hollows cuts one-cell channels, mostly at 45°. On two invented 10,000 km² terrains with no grooves, one run made 189 and 85. Invented ground has many hollows, so real numbers are lower.
- **It ran last, nine times,** with ground being bent between runs. In my test, bending finished ground and cleaning it again brought grooves back (2 → 112, 0 → 106).
- **Only the vale floor got its stream banks widened.** That is why grooves remain on the plateau, the savanna and in the mountains.
- **Flats:** the tool also fills deep hollows level. Level ground grew from 7 to 2,197 km² on the hillier test. S5a's plateau valley cutting may add to them. This cause is likely, not proven.
- **Stripes:** the mountain grain filter ran first, skipped the floor, and never ran after the drainage cuts. Where the stripes start is not proven.
- **Blur:** S5c halved fine detail on the SE front instead of re-eroding it.

**What stops it:** shapes first, then erosion, then the grain filter, then one clean-up, then widening of every bed by *lowering only*. In the test, widening removed 70–100% of the grooves and made no new hollows, so no second clean-up was needed.

**Can things move within the margins?**

| Move | Check | Result |
|---|---|---|
| SW divide, area | swings of 2–3 km shift 60–95 km² each way; chance imbalance up to ~15 km² | fits ±220 km² |
| SW divide, summits and sections | nearest summit (3,470 m) is 9 km away, nearest section 38 km | safe |
| SW divide, height | ground 3 km outside is ~700 m (W) and ~1,100 m (S) below the crest | don't raise a new crest; see 014 |
| E mountain foot | section D ends 5 km from it; ground climbs 300–400 m between x 270 and 273 | keep shifts under 1 km south of y 220 |
| Fans near the lake | lake margin is only ±35 km² | tightest limit; check at every stage |

**Conflicts:**
- **006 and 032:** my floor test (3–6 m median roughness) clashes with science's flats. Drop mine and use theirs: today no 3 km box on the lower floor varies under 1.5 m; they want half.
- **008:** my pass test is wrong. Rough ground with no stripes also sets off the detector, on 3–6% of its area, so "under 2,000 km²" can't be met. Replace it as below.
- **015 and 027:** the river's first reach is 45–70 m wide, one cell. Exempt it from the width test. Its 0.5–0.8 km bends are 10–16 cells, so they will look stepped.
- **014:** the limestone patches at (71, 110) and (68, 121), with their hollows, lie within ~5 km of the divide and must move with it.
- **019:** use science's wavelength (1.8–2.6 km) with my variation in angle.

**Blind check:** realistic only if marks really go. With 10 + 10 windows the result is partly luck:

| Chance a Vale window is flagged | Passes "references + 2" |
|---|---|
| 90% (now) | 1–3% |
| 50% | 50–60% |
| 40% | 70–75% |
| 30% (same as references) | 85–90% |

With 30 + 30 windows and "+6", 40% passes 83% of the time and 30% passes 97%.

## 4. Change list
| Item | Mark | Risk | Better version |
|---|---|---|---|
| 014 SW divide | essential | high | Shift ground sideways 1.5–2 km at most. Let streams cut 0.5–1.5 km through the crest, some inward, some outward. Pick the line by trial: random wander of this size passes the 25 km test only about half the time |
| 018 SE front | essential | medium | Restore S5b's detail, then re-erode the whole front, not patches |
| 015 grooves | essential | low | One clean-up, then widen beds to 2–5 cells in every zone |
| 006 with 032 floor | essential | medium | Science's version and test |
| 017 plateau flats | essential | medium | Drain hollows by eroding outlets, not filling; keep real river plains |
| 012 mountain foot | essential | medium | Foot and fans drawn as one line; bays 2–4 km; no two fans alike |
| 016 straight valleys | worth doing | medium | Bend the 10 longest; leave the rest if they pass on references |
| 019 savanna river | worth doing | low | As in section 3 |
| 005 savanna | worth doing | medium | Carve with streams; aim for science's broad 20–50 m rises, not for a roughness figure |
| 008 stripes | worth doing | low | New test: 45° power on gentle ground no higher than the references' |
| 007 | drop | – | – |
| 010, 013 | re-measure | – | – |
| Science 026, 028–031, 033, 034 | help naturalness too | medium | The delta and swamp need ragged, lobed edges |

## 5. Pathway
Save the map after each stage. A fault goes back to the stage that made it; no late patches.

| Stage | Work | Go on only if |
|---|---|---|
| 0 Tests | Freeze all test scripts. Run them on S5c and the reference tiles | Every test passes on the references, or is corrected |
| 1 Lines, 200 m grid | Divide, foot, fans, valleys, rivers, lake, swamp. **Rick looks** | Straight-line tests for 012, 014, 016 pass; net area change under 0.25% |
| 2 Big shapes | Move ground, then erode | Both catchments within 0.3%; sections within 150 m; summits exact |
| 3 Detail | Front, plateau, savanna; grain filter last | 018 and stripe tests pass; 10 + 10 trial windows, at most 5 Vale flagged |
| 4 Floor and water | River, delta, swamp, fans, ridges. **Rick looks** | Science's tests pass |
| 5 Clean-up, once | Drain hollows; cuts over 4 m listed | New flats under 50 km²; held facts exact |
| 6 Widen beds | Lowering only | Under 100 grooves; no new hollows |
| 7 Final | Frozen tests, both audits, blind check | 80+ and no `high` |

Stage 0 matters most: my tests for 008 and 014–018 have never been run on reference terrain. Stage 1 is the cheapest place for Rick to say no.

## 6. What would still fall short
- **Texture:** references include tree canopy, so floor and savanna will still look smoother.
- **Small rivers:** anything under ~100 m wide stays one or two cells and slightly stepped.
- **New eyes:** my first audit missed the divide. The final one may find something else old. Frozen tests limit this but don't remove it.

**Questions for Rick**
1. Use 30 + 30 blind windows with "references + 6"? *I recommend yes: same standard, less luck.*
2. If one item fails its check twice, may it go back to S5c's ground and be accepted as a known flaw? *I recommend yes, except for 014, 015 and 018. It keeps this the last rebuild.*

![[uniformity-s5c2-fig01-sketch.png]]
