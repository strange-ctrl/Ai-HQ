---
type: report
cssclasses:
  - hq-report
auditor: landscape-consultant
target: world-geology
date: 2026-12-05
scope: rainfall consistency with height map v3 (HANDOVER §5.9)
---

## Summary
A check of the v7 rainfall map against the vale as it now sits in its range (height map v3), per [[HANDOVER]] §5.9. Method: a linear orographic rain model (Smith & Barstad 2004) with upwind moisture depletion, run on a 1 km copy of the v3 DEM (read-only; Rick approved the copy for this check), calibrated only on the upwind values (savanna foot 850 mm), then compared inside the vale. Map: `vale13_v3_rainfall_model_check.png` in `Mapping/`.

**Verdict: the pattern holds; two amounts need a stated cause.**
- *In kind* the v7 map matches the physics: wettest on the outer SE face, a rain shadow on the floor, a second maximum where air rises again over the NW flank, and a dry lee to the NW *(established)*.
- *In amount*, forced uplift alone gives a catchment mean of ~750 mm, not ~1,500 mm. The gap has to be convective rain made over the mountains themselves. That's normal in the tropics *(plausible)*, but it's an assumption the notes should state.
- The **SW block** (1,700–2,600 mm throughout) is the one real mismatch: only its south-facing rim is wet in the model.

## Assumptions
- Northern-hemisphere tropics, Earth-like circulation, rainy-season wind from ~170° at ~10 m/s, deep moist layer (~50 mm precipitable water).
- PET falls ~220 mm per 1,000 m from ~1,500–1,700 mm at 1,000 m.
- **Flag:** if the monsoon's moist layer were shallow (moist only below ~2 km), the mountain convection below couldn't make up the difference. The catchment would get ~750 mm and the river at B ~150 m³/s, a quarter of the stated flow. That changes the verdict in kind.

## Model against v7 (wind 170°, mean and 10th–90th percentile, mm/yr)

| Area | Model | v7 / §3 | Read |
|---|---|---|---|
| Outer SE face | 2,030 (1,300–2,760) | 1,800–3,300 | fits (calibration check) |
| Savanna foot | 850 (calibrated) | ~850 | — |
| Inner NW slopes | 1,210 (330–2,230) | 1,500–2,400 | fits at the upper end |
| High NE block | 880 (320–1,840) | 1,200–1,900 | fits on the upper slopes |
| Inner SE slopes (lee) | 640 (330–1,740) | 1,100–2,100 | drier, spillover near the crest |
| Floor | 590 (350–890) | ~1,000 (850–1,250) | drier |
| **SW block** | **600 (350–1,030)**; south rim ~1,800, interior ~390 | **1,700–2,600** | **mismatch** |
| Outer NW face | 350 (280–350) | 350–800 | fits (800 only as spillover at the crest) |
| NW plateau | 360 (280–510) | <400 suggested | fits |
| Catchment mean | 750 | ~1,500 | needs convective rain |

Sensitivity (wind 160–180°, 10–15 m/s, τ 500–2,000 s, Cw 0.004–0.008): catchment mean 700–910 mm, floor 420–740 mm, SW block 560–800 mm. The conclusions don't change.

## Findings

### C1. SW block rainfall *(med; possible but unlikely as drawn)*
v7 makes the whole SW block one of the wettest parts of the vale. In the model, the block's south-facing rim (the lower southern rim, ~1,500–2,600 m) takes the southerlies' rain (~1,800 mm). The interior, 10–40 km behind it, sits in that rim's shadow at ~400–1,000 mm. v7 drew the block when nothing was mapped south of it. In v3 the SW range extension also lies upwind of the block's western half (ridges to ~3,250 m down to y ≈ −60).
- **Needs:** strong local convection over the block, plus moist inflow through the gorge opening.
- **patch:** either (a) keep the figures and state that cause in the notes, or (b) grade the block from ~2,000–2,600 mm on its south rim to ~1,200–1,600 mm inside. (b) also lowers the catchment mean by roughly 80–120 mm. §3 is Rick's, so this is his call.

### C2. Catchment mean ~1,500 mm rests on convective rain *(low; an unstated assumption)*
Forced uplift gives ~750 mm. The water balance only works with the wetter figure: with Budyko (Fu, ω 2.6–3.0) and the PET above, P = 1,500 mm gives a runoff ratio of 0.26–0.35, so 535–740 m³/s against the stated ~600 m³/s and 0.28 *(plausible)*. P = 750 mm would give ~80–150 m³/s. So the stated 1,500 mm, 0.28 and 600 m³/s are consistent with each other, as long as about half the mountain rain is afternoon convection over the slopes. The notes' "Valley weather" section already describes that convection, but doesn't tie the rain totals to it.
- **patch:** one line under Climate › Rainfall: most rain on the inner slopes falls from afternoon thunderstorms built over the mountains, fed by a deep moist monsoon layer, not from air forced over the SE flank *(assumed)*.

### Not findings
- **Floor gradient (SW wettest, NE driest).** The model reverses it: SW floor ~380 mm, NE floor ~840 mm. But it can't represent gap flow. The opening through the lower southern rim around the gorge is 20–30 km wide below 1,100–1,300 m and 40–55 km below 1,500 m. That's wide enough for moist up-valley flow in the wet season *(plausible)*, so v7's gradient stands. *Uncertain:* this needs a model with low-level flow to test.
- **Runoff ratio 0.28** fits the climate implied (C2).
- **NW rain shadow** under 400 mm on the plateau is consistent. The model gives 280–510 mm, with up to ~800 mm only on the south faces of the dry ranges.
- **Coverage gap.** The v7 map stops short of the v3 range extensions. In the model, their S and SE faces get 2,000–3,000+ mm, and their lee sides and interiors 300–600 mm. That isn't a plausibility problem.

## Limits
A linear, steady model with uniform wind. It has no convection, no gap or valley winds, no seasonal cycle and no recycling of moisture. Absolute values depend on the calibration. It tests the forced-uplift part of the pattern only.
