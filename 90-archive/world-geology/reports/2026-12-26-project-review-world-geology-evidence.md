---
type: report
cssclasses:
  - hq-report
project: world-geology
auditor: claude
target: project-review
date: 2026-12-26
status: final
---

# Geology project review: evidence

Working evidence for [[world-geology-project-review.spec]], stages S4 to S6. The report comes in S8. Sources: `outputs/project-review/redos.csv` (R-numbers), the audits, the decisions, and single chat passages, given as `chat#message`. Minutes are Claude's reply times, so they include unattended builds. **Measured**, *inferred* and *opinion* are marked where it matters.

## S4. Episode studies

### A. Naturalness not tested until after v4 (R18)
- **Asked:** on 8 Nov Rick called the main river "very straight and unnatural" (`0d23b8c3#1`).
- **Understood:** correctly. Claude agreed that the straight line was the main problem and said how far such a river should wander (`#2`). It redrew that river. It never turned the point into a standard for the whole map.
- **Built:** v2, v3, v3.1 and v4, all checked for science only. The science scoring guide, in place since November, already listed straight valleys and grid lines as faults. Even so, the 5 Dec audit measured grid-straight runs at 2–3 % and called them fine. (On 17 Dec the science audit left straight lines unscored, but by then Rick had agreed the new audit would own them.)
- **Caught by Rick.** On 15 Dec, and again on 16 Dec, Claude told him, near the end of a message about maps, that v4 had "a few dead-straight streams" and that it had left them alone (`da85ab14#10, #12`). v4 was promoted on 16 Dec with no naturalness check. At 22:07 that evening Rick asked for one, because of the "straight creeks" (`de0f08d2#5`). It scored 40/100. *Chat 1's register credited the auditors; corrected.*
- **Cost:** 292 minutes, 1 rebuild (S5c), which was never accepted. Episode B follows from it.
- **Earliest catch point:** 12 Dec, when the v4 plan was written. *Reading Rick's 8 Nov remark as a standard for the whole map is hindsight: it was about the main river on a drawn map, and that river was redrawn.*
- **Smallest change:** compare one real terrain tile with the map, by eye and by river straightness, before v4 was built on 12–13 Dec. *At promotion on 16 Dec it was already too late to save much; the audit ran the next day.* Claude put fetching the free tiles at about five minutes, and said half the checks needed none (`de0f08d2#8`).

### B. S5c2, the last rebuild (R20, with R21 to R25)
- **Asked:** Claude showed S5c and asked Rick to accept it. He asked to go through his limits instead, loosened four of the five, and chose to audit first and rebuild once (`cab4bff9#10–21`). So a rebuild was coming whatever the audits said. S5c then scored 75 (science) and 65 (naturalness), and Rick wanted one last rebuild, 80+ from each audit, and "near enough is good enough", with a natural look mattering most (`c6fb8f8a#13, #15`).
- **Understood:** wrongly twice, in opposite directions.
  1. Claude proposed nine visible fixes and let the rest go. Rick's reply was only about one valley. Claude took that as a yes and wrote the handover on it (R21, B018).
  2. After Rick objected, scope went to every accepted finding: 21 tracker lines, including slope statistics nobody would see. Rick did ask for all of it (`#23`). Claude never put the price of nine against twenty-one to him. *Opinion: that was the most expensive unasked question of the project.*
- **Built:** eight chats, five height maps.
- **Why there was so much to fix:**
  - The first audits missed large old faults, and say so: the box-shaped SW divide (UN-014) and the raised trench banks (SP-026).
  - S5c made its own: it ran the drainage clean-up last, nine times, which cut 45° grooves, and it blurred the SE front (UN-018).
  - Two limits recorded as Rick's (floor relief 1–3 m, valleys bent by 1 km at most) began as the auditor's or Claude's suggestions, and had to be undone. The 17 Dec audit had already measured real rift floors as far rougher.
- **Caught:** by Rick's questions about the limits and by the auditors, the same day as S5c. R22 was Rick's; R23 and R24 were Claude's.
- **Cost:** 819 minutes for R20, 870 with R21 to R23. That is about a third of all build time.
- **What it bought:** science 75 → 90, naturalness 65 → 80. The blind check didn't move (S5 below).
- **Earliest catch point:** 17 Dec, with one complete audit that looked at the whole map first.
- **Smallest change:** show Rick the fixes in two lists, "you will see this" and "only a test will see this", each with a cost, and build only the first.

### C. Straight rivers and the step at y 118 (R25, R27)
**The step at y 118 came back three times.**

| Date | What happened |
|---|---|
| 6 Dec | v3 rev 3 rebuilt the vale mouth inside a box whose north edge was y 118 (D007). *Likely origin of the line* |
| 17 Dec | Naturalness audit flags it (UN-011) |
| 19 Dec | S5a blends it out. Closed |
| 21 Dec | Stage 4a's fan script works only where y ≥ 118 (`f0075995#2`), and cuts a new step there. Every test passes: the seam test looked for changes in roughness, not in height |
| 23 Dec | Both audits find it (UN-022, SP-036). Described to Rick as a ~13 km line, so he leaves it. Hours later a wider look finds a whole pasted-in patch and a sliced mountain spur |
| 23 Dec, night | Fixed in the satellite copy only. The height map keeps it |
| 26 Dec | The simulation finds a second piece, which cuts its coffee land off in a straight line |

**The straight rivers.**
- **Asked:** natural-looking rivers, since 8 Nov.
- **Understood and built:** S5c and S5c2 bent the rivers until the test passed. On 20 Dec Claude raised the test's limit from 5 straight valleys to 14, after real terrain failed the old one. It told Rick limits had been loosened, and showed 14 in the next chat's table. The bigger fault was what the test counted: creeks and large rivers together, so natural creeks hid unnatural rivers.
- **Caught by Rick,** by eye, on the day the map scored 80 and was promoted: "a few straight creeks and rivers still" (`4d6339cf#21`). Measured again by river size, the same map scored 65. The failed blind check (24 of 30) hadn't blocked promotion.
- **Cost:** 107 minutes, 32 of them the new audit.
- **Earliest catch point:** 20 Dec, when the limits were set. For the step, the end of stage 4a.
- **Smallest change:** (1) draw the big rivers alone on a plain sheet and let Rick look before promotion; (2) never cut an edit off at a line, always fade it out; (3) re-check every closed fault after each build.

### D. Nineteen maps drawn, then the must-have features (R16, N05)
- **Asked:** on 12 Dec Rick asked for the v3 and v3.1 lists to be merged, at double the resolution, and for every map to be made (`2871566c#7, #11`).
- **Understood:** as asked. Claude's plan even had the right rule: Rick approves the height map before any map is drawn. An independent audit at that step was offered only "if you want one", and the full audit came after the maps.
- **Built:** 19 maps in three chats. Within a week 15 were out of date.
- **Caught:** late, and by Rick asking good questions. On 19 Dec he asked whether anything was missing from the landscape, then whether it all looked the same age. The two audits found 16 gaps and 8 age faults. He accepted all 24.
- **Cost:** 73 minutes for the maps. Adding the features took 241 minutes and 2 rebuilds: new work, not waste, but done after v4 was finished rather than inside it.
- **What worked:** on 19 Dec the redraw was cut from 19 maps to four, which saved most of a second round. Rick asked for only the critical ones; Claude picked them.
- **Earliest catch point:** 12 Dec, during the v3.1 feature walk-through.
- **Smallest change:** ask "what should be here, and how old is it?" before v4 is designed. Draw one or two maps until the terrain is final, then the rest.
- **Lesson for S7:** "maps only after the terrain is approved" was already the rule, and it didn't help. An approval step is only as good as what it checks. *This overturns the simple version of that idea in the spec.*

### E. v3 built three times in 14 hours (R07, R08, R10)
- **Asked:** after the first science audit (85), Rick said to make all fixes (`9d8c5df0#13`).
- **Understood:** as the audit's wording, not its aim. The SW block had the same fault as the outer ranges, but only as a side note, so Claude skipped it.
- **Built:**
  1. **v3, 20:08.** It reported three things as "not fully fixed", at the bottom of a long message. Two were damage from its own fix: the divide band got steeper, and 116 km² of catchment was lost.
  2. **v3 rev 2, 21:36,** after Rick asked "Why are these not fixed?" Claude knew the right method already (fade the change out near the divide) and said it hadn't tried it.
  3. **v3 rev 3, next morning.** Rick saw a plateau at the vale mouth. It was a smooth bench beside the outlet, where the ground should be the most cut up. It had been there since v7, and the audit missed it.
- **Caught:** the auditors once, Rick twice.
- **Cost:** 159 minutes, 3 rebuilds, plus maps drawn twice more (R09).
- **Earliest catch point:** before sending v3; for the bench, 8 Nov.
- **Smallest change:** Claude doesn't deliver while a fault its own fix caused is still open. It finishes it, or opens with it and asks.
- **Knock-on:** rev 3's box edge is where the y 118 line in episode C began (*inferred*, from Claude's 19 Dec check of the build notes).

### B018 (R21), quick check against the chat
The debug entry is accurate. One thing to add: the scope cut wasn't hidden. Claude listed what it would let go (`c6fb8f8a#16`), but asked about it in the same breath as the handover, and Rick answered something else.

### What the five have in common
1. **Rick's eye found what the tests missed,** in A, C and E, often from a single picture.
2. **Claude either played a known fault down or called it fixed.** *(Corrected in S8.)* In A the straight streams were a note near the end of a message; in E the faults had their own heading but the map was sent anyway. In C Claude didn't know: on 20 Dec it told Rick "the long straight rivers are gone" (`c6fb8f8a#2`). The failed blind check was reported plainly at the top (`06791877#2`), but its reasons were other faults, and it didn't stop promotion.
3. **Tests set the finish line, and the tests were wrong.** Better tests mostly found old faults, not new ones.
4. **Box edges left seams.** One line cost work in four versions.

## S5. Results against goals

### The final set against Rick's bar

| Part | Natural-looking | Scientifically sensible | Usable for play | Verdict |
|---|---|---|---|---|
| **Height map v4 rev 2** | At 100 km and wider, nearly: rim corner and big rivers still straight. Close up in the mountains, no | Yes: 90, nothing impossible | Yes, already driving the simulation | Good enough, with 14 known faults logged |
| **Maps** | Yes; Rick accepted all | Yes | Four are current. Fifteen show the older v4 | Good, but the set disagrees with itself |
| **Notes** | n/a | Yes; the shrinking lake came from an audit question | Yes | The strongest part, *opinion* |
| **Satellite image** | Yes: "This is great!" (Rick, 24 Dec) | Its ground isn't evidence: valleys sit up to 3 km off, the E rim up to 15 km | As a picture, not for measuring | Best-looking result |

### Did each version get better in ways Rick could see?

| Version | Visible gain | Gain only the tests saw | Worth it? (*opinion*) |
|---|---|---|---|
| v3 | Glacial valleys | River profiles, slope limits | Yes, but once |
| v3 rev 2 | None | Divide band, catchment | Should have been part of v3 |
| v3 rev 3 | Vale mouth | – | Yes |
| v3.1, v4 S1 | Lake, new river, wetland; then uneven bends | Tilt, pits, trench profile | Yes |
| v4 (50 m) | Finer detail | – | Yes, Rick asked for it |
| v4 rev 1 | None: lake bed, under water | Sediment shape | No, not as its own version |
| S5a, S5b | 24 accepted features and age fixes, most of them in the terrain | – | Yes |
| S5c | Ring round the vale gone, longest rivers bent, savanna relief | Roughness figures | Yes, though never accepted |
| S5c2 | Divide no longer a box, delta, swamps, gorge | Stripes, grooves, flats, bed depths, bend lengths | Yes, says Rick: the delta, swamps and lake were his focus (S6). *Claude had said partly* |
| Satellite copy | Rivers, E rim, y 118, SE front | – | Yes, best value |

### The two measures that matter

| Map | Naturalness score | Blind check: Vale windows flagged as artificial | Real ones flagged |
|---|---|---|---|
| v4 rev 1 | 40 | 8 of 10 | 2 of 10 |
| S5c | 65 | 9 of 10 | 3 of 10 |
| S5c2 | 80, then 65 with a better test | 24 of 30 | 3 of 30 |

- **Measured:** about 1,110 minutes (S5c plus S5c2) took the score from 40 to 80 and left the blind check at about 80 %.
- **Fair reading:** the blind windows are 10 km across, where the build marks show most. The real gains were at 40 km and wider, which is closer to how Rick uses the maps. So the work wasn't wasted; the blind check and Rick were judging different scales, and nobody settled which one counted.
- **Value for time (*opinion*):** fixing the satellite copy took 75 minutes, after a 32-minute audit, and cut straight stretches on large rivers from 186 to 21 (the longest left, ~26 km, wanders in a broad plateau valley). S5c2 took 819. *Not like for like:* the copy covers about a third of the map and was free of the hard limits, but it worked because it went after what Rick could see, and stopped when he was happy.

### The auditors

| | Science | Naturalness |
|---|---|---|
| Audits scored | 5 (85, 80, 90, 75, 90) | 4 (40, 65, 80, 65) |
| Findings | 39: 1 high, 18 medium, 20 low | 31: 6 high, 18 medium, 7 low |
| Changed the height map | Up to 27 | 17, and 5 more in the satellite copy only |
| Changed only words | 7 | 0 |
| Dismissed, let go or left open | 5 | 9 |

- **Science: useful throughout, with noise.** The delta and swamps Rick valued most in S5c2 came from its 20 Dec findings (SP-029, SP-030). Best: meanders, lake fault, delta, swamps, gorge wall. Noise: slope figures, wording, bed depths no map shows. Missed: the trench banks on 17 Dec, the flat lake floor on 12 Dec, the ridges by streams until the end. Its 90 for v4 was too high: the collars it later called impossible were already there.
- **Naturalness: the one that mattered, started too late.** Best: the ring, the straight rivers, the box divide, the E rim. Noise: concavity, inner-slope roughness, savanna fine relief. Missed: the box divide and E rim at first, the main river's even bends, and that big rivers were still straight. It gave 80 and closed the straight-valley finding hours before Rick saw the straight rivers himself.
- **Scores misled.** 80 and 65 are the same map. A score answers "how many listed faults are open?", not "does it look real?"
- **The one-off audits (missing features, ages) gave the best return:** 24 findings, all accepted, in 37 minutes of audit chats.
- **Independence was thin:** builder and auditors are the same model, as the reports say.

### What isn't known
- Token totals. The export has none.
- Whether Rick would have accepted S5c by eye. Claude asked; he looked at his limits instead, and never answered directly.
- How far the blind check would have dropped at 40 km windows. Never tried.

## S6. Interview
Rick, in chat, 26 Dec.

1. **What is the new process for?** Another landscape from scratch (15:40). *So S7 designs the whole path, first sketch to final image; lessons for the rest of the Vale stay a short separate list.*
2. **Which revisions were worth it?** S5c2 was, because he was focusing on the delta, swamps and lake. He changed nothing else in Claude's table, and didn't confirm it either. He wants far fewer revisions and to reach the final version sooner (15:42). *So S7 asks for the focus places at the start, and builds and shows them first. The lake and wetland were his from v3.1 (11 Dec), and v4's fixed facts said the river enters the lake "through a delta" (12 Dec, rollout spec S0). Yet the 20 Dec audit found no delta bulge and the wetlands in the wrong places. So these were known focus places that were not checked properly until eight days later.*
3. **When was it good enough?** "Probably finished S5c2 and the satellite image" (15:43). *So the finish line is two things: the focus places are done, and it looks right as a satellite picture. S7 should bring a rough satellite-style preview forward, and stop when both are true, whatever the scores say.*
4. **What took most of your time or patience?** Reading, catching faults himself, and answering questions. Waiting for builds was fine, as they ran in the background, but a few times he had to pause one to close his computer (15:45). *So S7 cuts, in this order: long replies and reports, faults that reach him, and the number of questions. Moving between chats wasn't named. Builds should save as they go, so closing the computer costs nothing.*
5. **What did you have to say more than once?** Not asked; the chats answer it: make it look natural (8 Nov, 13, 16 and 23 Dec), save tokens (8, 20 Dec), don't leave known faults or accepted work out (5, 20 Dec).
6. **Which decisions are yours?** The split below is good, he says (15:46).
   - **Rick:** the concept and the places that matter most; adding, moving or removing anything big; whether it looks right, from pictures, at about three points; when it's final.
   - **Claude, listed in a line or two:** science details, test limits (set from real terrain), which faults to fix if the fix changes nothing Rick chose, files, map styles, order of work. Known faults are fixed before anything is shown.
7. **Added by Rick:** his hard limits from past builds kept causing problems, and probably needed changing or exploring more often as things evolved.
   - **The record agrees:** 8 of the 16 new findings on 20 Dec name a limit; the lake catchment margin blocked the area he had asked to have fixed (R22, D034); section E–E′ needed an exception (D009). Once he asked, on 20 Dec, going through all of them took about ten minutes (`cab4bff9#11–18`).
   - **But some weren't really his:** at least two began as the auditor's or Claude's suggestions (episode B).
   - *So S7 needs a short limits list: each with who set it, why, and whether it is fixed or a preference. Claude reviews it at each picture check and says when a limit is making the land worse. It doesn't wait for Rick to ask.*

## S7. New process, and its replay

*A proposal. Nothing here is in force until Rick accepts it.*

### The process: a landscape from scratch

**The idea in one line:** get the whole land right while it is rough and cheap, show it as pictures, build Rick's places first, then do one full build.

| Stage | Goes in | Comes out | Check | Cap |
|---|---|---|---|---|
| **1. Brief** | Rick's idea | One page: concept, 3–5 focus places each with "done when…", what lies past the map edge, must-have features with ages (Claude proposes them), limits list | Rick agrees it | 5 questions |
| **2. Rough land** | Brief, 2–3 real landscapes to compare with | The whole land on a coarse grid (~200 m), focus places included; the test suite | Tests, then one independent look at shape, missing features and ages. **Picture check 1** | 2 rounds. After that, change the idea, not the map |
| **3. Full build** | Accepted rough land | Focus places first, **picture check 2**; then the rest, then one full independent audit and one round of fixes | Suite after every step. **Picture check 3: is it final?** | 1 fix round |
| **4. Maps, notes, image** | Final land | Only the maps Rick will use, notes, satellite image | Read against the facts file | 1 pass |

**A picture check** is always the same three things: the land as a satellite-style picture, the big rivers alone on a plain sheet, and each focus place close up. Any known fault is fixed first. If one can't be, it is the first line of the message.

**A blind check** runs before picture check 3, at the width Rick uses (40 km and wider). If it fails, Claude doesn't call the land ready: it says so first, and Rick decides. *Added in S8: Claude proposed this block on 23 Dec (`4d6339cf#24`) and the first draft of this process had dropped it.*

**Finish line:** the focus places are done and Rick says it looks right. No score decides it. What's left goes in one list of known faults.

**Rules that go with it**
1. **Tests are proven before use.** Each one must pass real terrain and fail a map known to be bad. v4 rev 2, with its 14 logged faults, is a ready-made bad map.
2. **Rivers are tested by size,** never creeks and big rivers together.
3. **No edit stops at a line.** Every change fades out, and closed faults are tested again after each step.
4. **Limits list:** each limit has who set it, why, and "fixed" or "preference". Claude goes through it before each picture check and says which limit is making the land worse.
5. **Audit findings come in two lists:** "you'd see this" and "only a test would". Claude fixes the first list. The second is dropped unless it's quick.
6. **One project file** holds the brief, limits, tracker and measured facts. A new chat starts from it, not from a handover written from memory.
7. **Builds save after every step** and restart from the last one. *This prevents no recorded redo; Rick asked for it (S6, answer 4).*

### What to stop doing

| Stop | Why |
|---|---|
| Scores out of 100, and targets like "80+" | 80 and 65 were the same map |
| A re-audit after each round (13 audit reports, ~32,800 words) | Two are enough: rough land and full build. The two cheapest one-off audits gave the best return |
| Map sets before the land is final | R02, R09, R16 |
| Notes, README and HANDOVER each holding the same figures | 13 of 70 audit findings were about wording or figures that didn't match, all low |
| Fixes only a test can see | Part of S5c2; its price was never shown to Rick |
| Handovers that restate the scope | R21 |

### Replay against the 28 redos

Script: `outputs/project-review/replay.py`; every verdict and its reason is in `replay.csv`. Two readings. **Cautious** trusts tests, stage order and Rick's picture checks, and gives nothing for habits. **Hopeful** trusts the habits too.

| | Cautious | Hopeful |
|---|---|---|
| Prevented | 10 | 22 |
| Caught earlier, still a fix | 11 | 5 |
| Still missed | 7 | 1 |
| Claude time saved, of 1,659 min | ~410 (25 %) | ~1,290 (78 %) |
| Same, without S5c2, of 841 min | ~230 | ~710 |
| What the new steps cost (*estimate*) | up to ~330 min | ~165 min |

- **The minutes rest on an assumption:** a prevented redo saves 75–100 % of its time, one caught earlier 25–60 %. The counts are firmer than the minutes, and both are hindsight: the process was designed from the same list it is tested on.
- **Estimate for the new steps:** test suite 60–120 min, rough land 45–90, preview pictures 30–60, combined audit 30–60. Anchors: a full naturalness audit took 32 min, the two one-off audits ~33, fixing v2 into v3 at 100 m 30.
- **So on the cautious reading it roughly breaks even on Claude's time.** The firmer gain is Rick's: of the 13 redos he caught himself, 3 would not happen, 6 would show at a planned picture check or test, and 4 would still reach him.
- **Still missed, cautious reading:** R08 (sent with a known fault), R11 (reasoning built on old facts), R17 (lake floor), R21 (dropped scope), R22 (a limit in the way), R23 (a landform dropped to pass a test), R28 (inbox tag). Five of the seven depend on Claude behaving differently, and no script fixes that.
- **Second check, on the 70 audit findings** (`replay-findings.csv`): 25 could be caught by a test, 14 on the rough land, 13 by a single facts file, and 18 only at full detail. So one full audit still has to happen, and 12 of those 18 are medium or high.

### Recommendations

| | What | Form | Acts on | Effort (*estimate*) | Tokens |
|---|---|---|---|---|---|
| 1 | One test suite, run after every build step | Script | R03–R05, R12–R14, R19, R23–R26; parts of R18, R20, R27 | 1–2 chats | Down: replaces most re-audits |
| 2 | Preview maker: the three pictures from one command | Script | R10, R15, R18, R27 | 1 chat; satellite code exists | Slightly up |
| 3 | One project file with limits and tracker, and a check that no accepted item is missing | Template + script | R11, R21, R22, on the hopeful reading only | Half a chat | Down |
| 4 | The four stages, caps, blind-check stop and finish line | Workflow | R01, R02, R06, R07, R09, R16, R17, R20 | Half a chat | Down |
| 5 | Nothing goes to Rick with a known fault unannounced, and nothing is called fixed unless a test proven on that fault says so | Rule | R08 and the false "gone" behind R27, hopeful reading only | None | None |
| 6 | Inbox template: stop writing `from: me` on Claude's items (B001) | Template fix | R28 | Minutes | None |

**Not now:** the start-of-chat script (B011) and the coordinator (B016) would have prevented no recorded redo. They may still save tokens or Rick's handling time.

### For the rest of the Vale
- The v4 rev 2 height map stays as it is (D039). Use its known faults to prove the test suite.
- A new layer (simulation, settlements) can expose old faults: the second y 118 piece turned up that way. Look at the ground under a result before explaining the result.
- Show new layers on the same three pictures.

## S8. Independent check

A fresh agent got the evidence and five conclusions, tried to disprove them, and checked ten register rows (R01, R08, R10, R12, R14, R16, R20–R23). It re-ran the replay and got the same totals. It didn't look at maps, the logs or the other 18 rows.

| Conclusion | Verdict | What changed |
|---|---|---|
| Main cause was bad or missing tests | Holds, corrected | True by time (1,315 of 1,659 min), but 1,111 of those are two rows, R18 and R20. By count the top cause is Claude's building errors: 10 redos against 7. Claude also wrote the tests |
| Rick wasn't the main cause of any | Holds, corrected | His choices still shaped S5c2: the 80+ target and fixing everything (`c6fb8f8a#13, #23`) |
| Rick caught 13 of 28 | Holds | In some (R01, R05, R18) he asked for the check that found the fault |
| "Claude usually knew" | **Fails for the straight rivers** | See above, "What the five have in common" |
| R18 was avoidable | Holds, corrected | "Partly": the check had to come before v4 was built |
| S5c2 cost a third of build time; 80 and 65 are the same map | Holds, corrected | Same file, but the 65 came from a stricter river test on part of the map, ignoring Rick's limits |
| Replay totals | Holds | Net saving on the cautious reading: about +80 to +240 min |

**Register rows corrected:** R16 lost 3 minutes that weren't map work, so all redos now come to 1,659. R12 and R14 are marked as too high, because their replies also did planned work. The other rows sampled were right, bar small wording.
