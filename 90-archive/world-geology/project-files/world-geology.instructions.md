---
type: instructions
project: world-geology
updated: 2026-12-25
---

# world-geology instructions

**Work vault:** `~/Documents/Obsidian Vaults/The Red Maw of Doom`, shared with `red-maw-dnd`.
**Write limits:** in the vault, only Vale geology files, `Mapping/` and `Conversion Notes/` (D010); never `red-maw-dnd` campaign files. In HQ, only this project's files, its log and inbox items.
**Reading:** only the files a command lists; top halves only; never list folders; never re-read.
**Light boot:** `LAWS.md`, state frontmatter, top halves of this file and [[landscape-consultant]].

**Before any render, redrawn map or height-map rebuild:** read [[world-geology-known-map-issues.spec]] and check those places (D036).

**Commands**
- `start`: full boot, inbox scan, brief ≤3 lines.
- `continue`: light boot + state Now; carry on.
- `task: <prompt>`, `prompt: <name>`, `handover: [[file]]`: side chats; light boot, then follow it.
- `save this prompt as <name>` → `prompts/`.
- `handover for: <goal>` → `handovers/`; reply with the start line.
- `checkpoint`: log, cards, decisions, Now.
- There is no main chat: any chat that finishes or saves work updates the state file (Rick, 2026-12-25).
- `Run the session-end ritual`: once per session.

## Detail

### Campaign premise (background only)
- A long, sustained drought grips the region.
- A horde of gnolls, hyenas, wild men and smaller groups descends into the vale, not like an army but like a natural disaster, coming to feast.
- A cult of the demon lord Yeenoghu leads it, and plans to turn the final battle into a mass-consumption sacrifice to bring Yeenoghu back.

Don't mention any element, or shape advice around it, until Rick raises that element in the current chat, a source states it, or he asks what the premise is. A drought request brings in the drought, not the horde or cult. A general question about the campaign or these instructions raises nothing.

### `Conversion Notes/` (vault)
- Red Hand of Doom → Vale conversion work (D010). `reports/` holds `conversion-*.md` reports and their images. `Red Hand/` (the adventure text and maps) stays read-only; summarise, never quote.

### `Mapping/` (vault)
- `Landscape Notes.md`: current notes (v4 rev 2, 2026-12-23, ~9,200 words), with proper `#` headings and one version only. Sources rank HANDOVER §3 > v4 rev 2 DEM > v7 notes; conflicts are under `## Open questions`. Find sections with `grep -n '^#'` and read them with `sed -n 'a,bp'`.
- `current-v4r2/maps/`: maps 1, 6, 9 and 10 (`vale13_v4r2_*`), with previews of 9 and 10.
- `current-v4r2/dem/`: the current DEM (v4 rev 2, D038): `vale13_range_heightmap_v4r2_s5c2_metres.tif` and `_16bit.png` (50 m, 11,600 × 11,800), README, lake surface, keep mask and rainfall. Never open the DEM (except a science-plausibility audit or conversion work; see Big files).
- `current-v4r2/scripts/`: S5e map code (`README.txt`).
- `drafts/v4r2/`: rev 2's build stages, tests (`scripts/s5d/`), patches and images.
- `archive/v4/`: v4 (DEM, scripts, notes of 2026-12-19) and the 15 maps not redrawn (`vale13_v4_*`), still shown in the notes as "v4, before the 2026-12 changes".
- `drafts/v4/work/`: v4 build intermediates (S1 design grid, vectors, probe JSONs, stage results, superseded S4 maps). Kept by Rick (2026-12-16); don't delete.
- `archive/`: superseded work, read only if asked. `v7/`: old notes (`Landscape Notes v7 2026-11-08.md`) and the v7 and earlier source maps. `v2/`: the v2 DEM with its README, preview and map set. `v3r2/`: the v3 rev 2 DEM and README. `v3r3/`: the v3 rev 3 DEM, maps and README, with the v3 notes (`Landscape Notes v3 2026-12-05.md`). `v3.1/`: the v3.1 draft (DEM, maps, notes, scripts, Rick's markup). `v4-draft-2026-12-08/`: the archived first v4 draft (unrelated to v4).
- `audit-kit/HANDOVER.md`: audit brief; §3 = established facts, §5 = known weaknesses.
- `audit-kit/scripts/`: 21 `.py` + `hydro.c` (build code).
- `audit-kit/data/`: 14 `.npy` digitised inputs (masks, profiles A–F, river path).
- `audit-kit/outputs/`: v1 README, v1 previews and section check, copy of v2 README and preview.
- `audit-kit/source/`: copies of the v7 elevation, rivers and rainfall maps.

### Working conventions
- **Grid:** km coordinates as on v7, north up (assumed). v4: 50 m cells, pixel centre x = −114.975 + 0.05·col, y = 509.975 − 0.05·row. v2 and v3: 100 m cells, pixel centre: x = −114.95 + 0.1·col, y = 509.95 − 0.1·row. v1: x = 30.05 + 0.1·col, y = 369.95 − 0.1·row; v1 sits at v2 cols 1450–4749, rows 1400–4799.
- **Naming:** `vale13_*` = option 13. v1 = the vale only; v2 = the vale in its range. Follow `vale13_<what>[_<variant>]`, lowercase with underscores.
- **16-bit PNG decoding:** v4 rev 2 finished build (`v4r2_s5c2`) m = 480.0 + value × 0.059205 (height scale 3,880 m, base 480 m; D035); v4 and v3 m = 560.0 + value × 0.0579843 (height scale 3,800.0 m, base 560.0 m); v2 (archived) m = 562.6 + value × 0.0579449; v1 m = 650.6 + value × 0.056608.
- **Heightmap workflow:** v1 `prep.py → build.py → stage2.py → stage3.py` (gives `Z_final.npy`); v2 `expand1.py → lem.py (~6 min) → finish_x.py`, then slope limit and export. Compile `gcc -O3 -shared -fPIC -o libhydro.so hydro.c -lm`. Scripts expect `elev.png`, `rivers.png`, `rain.png` and `data/` in the working directory. Inputs: `invert.py`, `field.py`; sections: `secdef.py`. Needs numpy, scipy, scikit-image, opencv-python, matplotlib, tifffile, Pillow, gcc.
- **Big files:** read READMEs, never the TIFF/PNG DEMs. The v1 DEM isn't in the vault. Exceptions: a science-plausibility audit, or Red Hand conversion work (D010), may load a copy of the current DEM (v4 rev 2) into the workspace for analysis; the original is never changed.
- Audit rules: HANDOVER §1 (severity, certainty labels, analogues, smallest fix).

### Reading rules (all chats)
- Read only the files listed for the command. Never list folders.
- Top halves: `sed '/^## Detail$/,$d' <file>`. State frontmatter: `sed -n '1,/^---$/p' <state>`. State to the end of Now: `sed '/^## Next steps$/,$d' <state>`.
- Open anything else only when the task needs it, and only the file or section named. Never re-read a file already in this chat.

### Commands in full
- **start** (first chat of a session): `CLAUDE.md`, `LAWS.md`, the full state, top halves of this file and the persona. Inbox scan (frontmatter only), then a brief ≤3 lines.
- **continue:** light boot + state Now. Say in 1 line what you're picking up, then carry on.
- **task: <prompt>:** light boot, then do the prompt. It overrides these instructions where they conflict, never `LAWS.md` or the write limits.
- **save this prompt as <name>:** write `20-projects/world-geology/prompts/world-geology-<name>.prompt.md`, frontmatter `type: prompt`, `project`, `name`, `updated`, `purpose` (one line); body = the prompt.
- **prompt: <name>:** light boot, then read and follow that saved prompt (same precedence as `task:`).
- **handover: [[file]]:** light boot, then read that handover only. Follow it like a prompt; when done set `status: used`.
- **handover for: <goal>:** write `20-projects/world-geology/handovers/YYYY-MM-DD-HHMM-world-geology-<title>.handover.md`. Frontmatter `type: handover`, `project`, `status: open`, `created`. Body ≤150 words: goal, what's known, files as links (sections if relevant), first action, done-when; only what the light boot doesn't give. Reply with the exact line `handover: [[…]]`.
- **checkpoint:** append log lines; mark finished cards ` @done YYYY-MM-DD`; decision file only for a real decision. Also rewrite `now:`, `updated:` and Now (≤80 words: task, where it stopped, next concrete action, files as links), and fix any other state line the work made untrue. No other reads; confirm in 1 line.
- **Run the session-end ritual:** the full ritual in `CLAUDE.md`, once per session. Log to the daily log below, not a new HHMM file.
- There is no main chat. Any chat, however it was started, updates the state file as in `checkpoint` when it finishes or saves work. Re-read the state just before writing, in case another chat changed it. A chat that only answers questions leaves it alone.

### Logs and output
- One log per day: `50-logs/YYYY-MM-DD-world-geology.log.md`. Append only with `printf >>`; never read it. If it doesn't exist, create it with the log frontmatter first (`[ -f … ] ||`). First line of each chat: `- HH:MM · chat start (<command>)`, Melbourne time.
- Answer in a few lines unless asked for more. Write outputs straight into the vault and summarise them; don't print them in chat.
- Budgets: `start` ≤ ~2,000 words read at boot; light-boot commands ≤ ~1,000. Over budget → say so in 1 line.
- Pilot (to 2026-11-29): each chat's log gets `pilot: <command> boot <words> · state <words> · extra reads <files or 0> · guesses <each or 0>`.
