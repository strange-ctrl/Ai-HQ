---
type: decision
project: claude-hq
id: D002
status: accepted
date: 2026-11-22
supersedes:
---

## Context
Blueprint §8 Q3 assumes that subagents **don't** inherit `CLAUDE.md`, so the slim worker boot in `.claude/agents/<name>.md` is all a worker carries (§4.1).

## Test
1. Appended a temporary line to `CLAUDE.md`: the test word `basalt-heron-4471`.
2. Spawned a fresh general-purpose subagent with no tools allowed, and asked it to repeat any "HQ test word" line and say whether it saw any `CLAUDE.md` or LAWS content.

## Result (run 1, 2026-11-22 ~17:00): not inherited, but inconclusive
- The subagent answered "NO TEST WORD IN CONTEXT". It saw no `CLAUDE.md` heading and no LAWS, only the git status listing `CLAUDE.md` as a filename.
- **Caveat:** `CLAUDE.md` didn't exist when this Claude Code session started; it was created mid-session. The subagent may get the `CLAUDE.md` that was loaded at session start, which here was none. Run 2 has to happen after a restart.
- The test line has been **left in `CLAUDE.md` deliberately** so that it loads at the restart. It's removed after run 2.

## Run 2 (new session, CLAUDE.md loaded at start, 2026-11-22 19:31): INHERITED
- A fresh general-purpose subagent with no tools repeated `basalt-heron-4471` and quoted the `# Claude-HQ: boot file` and `# LAWS` headings.
- **Verdict:** subagents in Claude Code **do** inherit `CLAUDE.md` and its `@` imports. Run 1 was an artefact of `CLAUDE.md` not existing at session start. This contradicts blueprint §4.1 and §8 Q3, so the §8 fallback applies.
- The TEMP-TEST-LINE has been removed (`CLAUDE.md` is now 52 lines).

## Impact on Phases 2–7 (run 2 result)
- **Phase 2:** none for scripts. Anything temporary added to `CLAUDE.md` now reaches every worker, so keep it out.
- **Phase 3:** none.
- **Phase 6:** every Inquisitor/Warden spawn pays for `CLAUDE.md` + `LAWS.md` (~63 lines). Agent definitions in `.claude/agents/` should **not** repeat the law one-liners (they'd be duplicates); they carry only the output contract, the charter pointer and "skip boot steps 2–4". The ≤60-line `CLAUDE.md` check becomes a cost control for every worker, not just the lead.
- **Phase 7:** none.
- Blueprint §4.1 "Worker boot" is superseded on this point. Not yet edited in the blueprint body; logged in §8.

## Consequences (as written before run 2)
- **If run 2 also says "not inherited":** the blueprint assumption holds. Agent definitions must carry the law one-liners themselves (§4.1 worker boot). No change.
- **If run 2 says "inherited":** this contradicts blueprint Q3. Impact: each worker pays for the full `CLAUDE.md` plus `LAWS.md` (about 55 lines). The fallback in §8 applies (keep `CLAUDE.md` ≤60 lines), and the law one-liners in agent definitions become duplicates. No redesign now; this gets recorded for Rick.
