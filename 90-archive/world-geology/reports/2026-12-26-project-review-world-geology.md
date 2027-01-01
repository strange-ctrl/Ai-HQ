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

# Geology project review

**Period:** 25 Oct to 24 Dec 2026. **Evidence:** [[2026-12-26-project-review-world-geology-evidence]]. This is Claude reviewing Claude. A separate agent tried to disprove the conclusions, and its corrections are in.

## The answer
The landscape came out well, but cost far more than it needed to. About two thirds of Claude's working time (1,659 of 2,454 minutes) went into 28 redos. That is an upper limit, because some redos also made the map better.

Claude built faults that its own tests didn't catch, and most of the big ones were found after the full build. You were never the main cause.

Next time: get the whole land right while it is rough, show it to you as pictures, build your focus places first, then do one full build.

## Results

| Part | Verdict |
|---|---|
| Height map | Good enough, scientifically sound, 14 known faults logged. The mountains look made when seen close up |
| Maps | Good, but only four are current; 15 show the older v4 |
| Notes | The strongest part *(opinion)* |
| Satellite image | The best-looking result. Not for measuring |

## What worked
- **Your eye.** You caught 13 of the 28 redos, often from one picture.
- **The missing-features and age audits.** 24 findings, all accepted, for about half an hour of work.
- **Fixing only what you could see.** The satellite copy took 75 minutes. The last height map rebuild (S5c2) took 819, though it also gave you the delta, swamps and lake you wanted.

## What went wrong

**Claude**
- Building errors were the most common cause: 10 of the 28.
- It told you "the long straight rivers are gone" on 20 Dec. They weren't, and you found them on the 23rd.
- It mentioned v4's dead-straight streams near the end of a message, the day before v4 was promoted.
- It sent v3 with faults its own fix had caused.
- It never showed you the price of fixing nine things against fixing everything in S5c2.

**The process**
- Weak or missing tests cost the most time: 1,315 minutes, nearly all in two rebuilds (S5c and S5c2).
- Nobody tested for a natural look until v4 was finished.
- Scores set the finish line. The same map scored 80, then 65 on a stricter test.
- A failed blind check didn't stop promotion.

**The brief**
- Your focus places and must-have features weren't settled before v4 was built. Claude should have asked.
- Limits were kept after they stopped helping, and at least two recorded as yours began as Claude's or the auditor's suggestions.
- The 80+ target and "fix everything" made S5c2 bigger. Claude should have said what that would cost.

## The new process

| Stage | What happens | You |
|---|---|---|
| 1. Brief | One page: concept, focus places, features and ages, limits | Up to 5 questions |
| 2. Rough land | The whole land on a coarse grid, tested against real landscapes | **Picture check 1** |
| 3. Full build | Focus places first, then the rest, one audit, one round of fixes | **Picture checks 2 and 3** |
| 4. Finish | Maps, notes and satellite image, made once | Enjoy them |

It is finished when your focus places are done and it looks right to you, whatever the scores say.

**Stop doing:** scores and score targets, a re-audit after every round, map sets before the land is final, and fixes only a test can see.

## Would it have helped?
The process was replayed against all 28 redos. The cautious reading gives no credit for Claude promising to behave better.

| | Cautious | Hopeful |
|---|---|---|
| Prevented | 10 | 22 |
| Caught earlier | 11 | 5 |
| Still missed | 7 | 1 |
| Redo time saved, before the new steps' cost | 25 % | 78 % |

The new steps cost an estimated 3 to 5½ hours of Claude's time, so on the cautious reading it saves little overall. The firmer gain is yours: of the 13 you caught, 4 would still reach you. This is hindsight, since the process was designed from the same list.

## Recommendations, in order
1. **One test suite,** run after every build step and first proven on real terrain and on v4's known faults. Acts on 14 redos. 1–2 chats.
2. **A preview maker:** one command for the satellite-style view, the big rivers alone and each focus place. Acts on 4, all of which you caught by eye or by asking. 1 chat.
3. **One project file** for brief, limits and progress, with a check that nothing accepted is dropped. Acts on 3, but only if Claude uses it well. Half a chat.
4. **The four stages above** as the standard workflow, with a failed blind check stopping "ready", and no fault called fixed without a test. Acts on 9. Half a chat.
5. **Fix the inbox template** that hid items from you (B001). Minutes.

Not now: the start-of-chat script (B011) and the coordinator (B016). Neither would have prevented a recorded redo.

## What isn't known
- Tokens: the chat export has no counts, so time stands in for them.
- Whether you would have accepted S5c by eye.
- Minutes saved rest on assumed shares; the counts are judgements.
