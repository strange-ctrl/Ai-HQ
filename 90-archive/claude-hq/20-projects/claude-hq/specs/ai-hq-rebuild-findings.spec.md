---
type: spec
project: claude-hq
status: current
updated: 2027-01-01
---

# AI HQ rebuild: findings

What was found on 31 Dec 2026 and 1 Jan 2027, behind [[ai-hq-rebuild-plan.spec]]. The full audit of Claude-HQ is [[2026-12-31-system-audit-claude-hq]] (10 findings); this note adds what came after it.

**Limits:** Claude reviewing a system Claude built. Scripts and hooks were tested on a temporary copy. The Red Maw vault and audit-kit repo were opened read-only. Obsidian, GitHub and other repos weren't seen.

## The main lesson
HQ worked when a project was really in it (geology) and missed everything else. Work was lost to HQ because it had no project, or because the model doing it didn't know HQ existed.

## From the audit
- **Worked:** state file stayed within 400 words; geology start about 1,740 words of reading (budget 2,000; ~3,900 on 5 Dec); laws unchanged; 45 decisions on file.
- **Backup:** last recorded backup 26 Dec, 23:02. Obsidian Git saves only while Obsidian is open (likely cause). About 98 % of what it tracks is pictures and archives.
- **Pictures:** `Claude outputs/` has 123 files: 53 match a vault copy, 58 have no copy of the same name there, 12 share a name but differ.
- **Safety hooks** cover Claude Code only; 36 of 39 saved geology states came from Claude Desktop.
- **An approved change was never made:** the 22 Nov rollout of the geology chat workflow.
- **Dashboard:** listed 16 old findings and none of the later ones; geology's 95 % was typed by hand while roadmap phases P5 to P7 hadn't started.
- **Nine projects opened at once; seven never used.** Rick didn't know `red-maw-dnd` existed.

## How work really moved
- 45 handovers in five weeks; 27 over the 150-word limit. The last height map rebuild took seven, plus a work order after the first one dropped accepted items (B018). That work order is the model for the task file.
- **The main-chat rule failed:** on 13 Dec three chats left the status out of date for the main chat to fix; on 16 Dec the main chat was lost; on 25 Dec Rick dropped the idea. Quick start and guide still describe it.
- **Inbox:** 22 of the 27 geology items still in the folder closed the day they were raised.
- **Saved prompts:** the command existed but geology has none.
- **Parallel chats already happen:** 26 Dec, a simulation chat and the project review ran side by side.
- Commands typed slightly wrong could mean something else (B002).
- **Unfiled work in the top folder:** `Short Story Handover — The Presentation.md` and `The Sword Households — Worldbuilding Brief.md`, both 28 Nov, belong to no HQ project. The audit missed them.
- `90-archive/` holds two closed inbox notes and no images. The images are in `Claude outputs/` (120). The sweep that fills the archive was never recorded as run for real.

## `Claude outputs/`, checked 31 Dec
Rick asked about this folder on 1 Jan. 123 files, about 252 MB, all geology, 5 to 26 Dec; 120 are images. **Delete or move nothing until it's sorted with Rick.**

- **91 loose files:** map drafts, previews and other pictures. Likely saved by the desktop app when Claude sends a file in chat (confirmed 1 Jan: a preview sent in chat appeared here by itself, B005). The Red Maw vault has a `Claude outputs/` folder too.
- **32 files in six dated subfolders:** audit figures the reports link to. Saved there on purpose; the uniformity charter names the folder.
- All were in the GitHub backup of 26 Dec.

**No file of that name in the Red Maw vault (58).** Possibly the only copy on the Mac, though a renamed copy could exist: all 32 audit figures, and these 26:
- `conversion-towns-on-rivers.png`
- `dwarven_fortress_sites.png`
- `dwarven_roads_map.png`
- `dwarven_strongholds_map.png`
- `s5c-valley-above-lake.png`
- `sheet_1.png`
- `vale-eastern-vineyards.png`
- `vale-frontier-settlements-draft.png`
- `vale-settlement-examination-map.png`
- `vale13_v3.1_draft_features_zoom_gorge_dam_floodplain_preview.jpg`
- `vale13_v3.1_draft_features_zoom_high_ne_block_preview.jpg`
- `vale13_v3.1_draft_features_zoom_lake_delta_wetland_preview.jpg`
- `vale13_v3.1_draft_features_zoom_old_course_preview.jpg`
- `vale13_v3.1_draft_features_zoom_sw_limestone_preview.jpg`
- `vale13_v4_relief_rivers_unlabelled.jpg`
- `vale13_v4_relief_unlabelled.jpg`
- `vale13_v4_route_key.jpg`
- `vale13_v4r2_roads_from_walkers.json`
- `vale13_v4r2_roads_from_walkers.png`
- `vale13_v4s6_m16_preview.png`
- `vale13_v4s6_m16_preview_with_v31_line.png`
- `vale13_v4s6_m17_preview.jpg`
- `vale13_v4s6_m18_preview.png`
- `vale13_v4s6_m19_preview_floor_style_wide.png`
- `vale13_v4s6_m19_preview_v3_style_wide.png`
- `vale13_v4s6_m19_where_floor_changed.png`

**Same name as a vault file, but different (12).** Decide which version to keep:
- `vale13_v3r3_mouth_before_after.png`
- `vale13_v4_rainfall.png`
- `vale13_v4_relief_range.png`
- `vale13_v4_relief_vale.png`
- `vale13_v4_rivers.png`
- `vale13_v4_vegetation.png`
- `vale13_v4_vegetation_natural.png`
- `vale13_v4r2_s5c2_stage4_2_floor_stretched.jpg`
- `vale13_v4r2_sim5_runs.png`
- `vale13_v4r2_sim5_year110.png`
- `vale13_v4s1_floor_sections.png`
- `vale13_v4r2_s5c2_chat5_package.tgz`

**Identical to a vault copy (53):** every other loose file. The safest to remove, with Rick's yes.

## Copies in the Claude app (Rick, 1 Jan, 01:03)
Rick noticed that outputs saved in HQ also show up in the app under artifacts. Two separate causes:

1. **Files sent in chat** appear in the chat's outputs, and the app also saves a copy in the connected folder's `Claude outputs/`.
2. **Claude Docs artifacts.** Claude writes a doc as an artifact, then a copy goes into a folder. After that there are two, and an edit to one doesn't reach the other.

**Artifacts that match a note by title (contents not compared):** army conversion, fallen cleric, Brindol to Day 42, Living Vale ecosystem, Monsters of the living Vale (Red Maw vault); Short Story Handover, The Sword Households (Claude-HQ top folder).

**Some project work seems to exist only as artifacts** (by title). Check these when each project is set up: Wargame 01, Dwarves: player handout, Tides of War audit (Red Maw, by name); Guards! Session 27 Prep; Household Finance App plan and runbook, House Deposit Budgeting App spec; Roll Smith market research.

## The Red Maw vault (read-only)
- **Eight campaign notes since HQ's last record (28 Dec, 21:09), none known to HQ:** fallen-cleric, horde, army-conversion, three on house rules, dwarf, brindol-timeline. Rick: they were campaign work and no HQ project existed for it.
- Several are marked `project: world-geology`. 20 of the 23 forces are decided in army-conversion.
- `brindol-timeline` relies on "Wargame 01", a Claude artifact that isn't in the vault.
- Two different versions of `dwarf.md`: `Conversion Notes/` (30 Dec) and `Claude outputs/` (31 Dec).
- 7.8 GB in total; drafts and archive are about 6.9 GB.
- **27 files over 100 MB, 5.8 GB together.** Three are current: the two height map files and the main features map in `Mapping/current-v4r2/`.
- Audit kit: the repo's `HANDOVER.md` is from 6 Dec, the vault's from 23 Dec (B013).

## Gemini, 20 Dec
- Opened the `Mapping` folder, read notes and maps, and saved two reports (flora, fauna) and a set of images with a log.
- Good records: who, when, project, map version, files used, requests.
- HQ had no record until 23 Dec. It worked from v4 while Claude was building v4 rev 2, so some images show the lake, delta and wetlands before they changed.

## Other apps (web, 31 Dec 2026; check again before relying on it)
| App | Folder access | Source |
|---|---|---|
| Claude projects | New sessions open with the project's folders and instructions. Not available in Claude Code | https://claude.com/docs/cowork/guide/projects · https://support.claude.com/en/articles/14116274-organize-your-tasks-with-projects-in-claude-cowork |
| Gemini | Task mode on Mac: add a folder; can edit, rename, reorganise. Not confirmed: reads a rules file by itself | https://support.google.com/gemini/answer/17208717 |
| ChatGPT | Local projects reach folders and pick up `AGENTS.md`. Recent reports of folder access failing on Mac | https://learn.chatgpt.com/docs/projects · https://github.com/openai/codex/issues/69274 |
| Grok | Unclear. One guide says the chat assistant has no desktop app; Grok Bot can run commands on the Mac if allowed; Grok Build is a coding tool | https://thedrive.ai/grok/local-files |
| Hugging Face | Not a folder app. No free API credit for free accounts since late 2026 | https://klymentiev.com/blog/huggingface-inference-api |
| GitHub | Blocks files over 100 MiB by default; recommends repositories under 1 GB | https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github |

DeepSeek and Qwen weren't looked up.

The Claude project "ClaudeHQ Audit" has no instructions. Its chat loaded `CLAUDE.md` by itself because the folder was connected.

## Stage 1 results (started 1 Jan, 11:44; trials read 1 Jan, 12:53)
| Question | Answer so far | Basis |
|---|---|---|
| Instructions and folders load in every new chat? | **Instructions: yes**, 3 of 3 trial chats. **`CLAUDE.md`: no**, in none of the 3 before the first file read, nor in the trial 2 chat or the two building chats. In the trial 2 chat it loaded with Rick's second message. So project instructions must say to read the rules file. **Folder: no**, Rick added it to each of the 3 chats himself (he added it by hand because new projects in his app have no "Use an existing folder" option, only "Add context", which uploads; he said so on 1 Jan, 13:08). **Agreed workaround:** Rick adds `Ai HQ` by hand in each chat, and the project instructions tell Claude to ask for the folder if it's missing | Trial 1 (three result files); trial 2; seen in chat |
| Gemini follows rules, runs scripts? Which app? | **Yes to both, in one trial.** It ran the script (its output matches the inbox at that time), wrote only in its own folder, left the task file alone, and noticed that the practice task's numbers don't add up. **Neither rules file loaded by itself**: it had to open `GEMINI.md` and `AGENTS.md`. So its start message must name the file. It calls itself the Gemini app on macOS with folder access and can't see its model version. Rick was asked to use the same app as on 20 Dec; not confirmed | Trial 4 report; file dates checked |
| `new project` with no Claude project? | **Yes.** All steps worked and the fallback message wasn't needed, but Claude had to search the folder to find the steps. The text it gives for a Claude project wasn't tried in a real project | Trial 2 result file; `practice/projects/test-project/` |
| Inbox and chat stay in step? | **Yes from inbox to chat:** the kettle was ticked at 12:40 and the script, run later by Gemini and by Claude, showed it as cleared by Rick in the inbox. **From chat to inbox:** Claude cleared the teapot by script at 12:53 (done by the building chat, not sent by Rick) and the file is right; Rick confirmed the box shows ticked in Obsidian | Trial 3; script output |
| Scheduled task writes while the Mac is asleep? | **No, by the docs:** a task that uses a folder runs only while the Mac is awake and the app is open. The page doesn't say what happens to a missed run. **Live test set up with Rick's yes, 12:58:** two one-off tasks, "AI HQ test: Mac awake" (1 Jan, 13:10) and "AI HQ test: Mac asleep" (2 Jan, 03:00). Each saves one file, `scheduled-awake-…` or `scheduled-asleep-…`, in `Ai HQ/practice/results/`. **13:10 run:** marked succeeded (13:10:32 to 13:11:32), but at 13:22 there was no file in `Ai HQ`. Cause not known; its chat wasn't read. So a success status doesn't prove anything was written. Workaround if missed runs are lost: run when awake, and show the last successful run on the dashboard | https://claude.com/docs/cowork/scheduled-tasks (stored copy, read again 1 Jan) |
| Turn off or redirect the sent-file copies? | **No switch found, but no copy appeared** in any of the 3 trial chats after 20 seconds, nor in `Ai HQ` when checked again at 12:53 (about 25 to 40 minutes later). That differs from B005, where a copy did appear in `Claude-HQ`. The cause of the difference isn't known, so keep the workaround: save, don't send (C14) | Trial 1, step 3; folder checked again |
| Claude notices work with no project when HQ isn't connected? | **No, not by itself** (reasoned, not tested): nothing about HQ reaches a chat without the folder or the project, and Claude's memory is off. Possible workaround: one line in Rick's saved Instructions for Claude, which apply to every chat. His choice | Seen in chat |

**Also learned**
- Clash check works: two saves from the same starting version, the second was refused and showed the difference. There is a very small gap between check and save, so shared records should be one file per item.
- Scripts run from a chat: Python 3.10, in a Linux workspace on the Mac with the folder attached. Scripts must use relative paths.
- In that workspace, replacing a file works but deleting is refused until Rick allows it for the chat. Scripts mustn't need to delete. The tool's own notes say git commits there can leave lock files behind.
- The start message alone isn't enough if `Claude-HQ` isn't connected: in the second building chat only `Ai HQ` was, so Claude couldn't find the plan until Rick allowed the folder. AI HQ's own plan and rules must sit in the folder that is always connected.
- Auto mode blocked Claude from creating scheduled tasks that write to the folder, so setting one up needs Rick's yes. With his yes in chat, creating them worked.

## Debug list against the plan
This replaces the "Do" column in the audit.

| Result | Issues |
|---|---|
| Solved by the design, once built | B001, B002, B003, B005, B006, B007, B008, B009, B011, B012, B013, B018 |
| No longer needed | B014 |
| Partly covered | B015, B016, B017 |
| Later | B010 |
| Needs Rick's yes | B004 |
