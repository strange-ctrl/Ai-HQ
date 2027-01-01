---
type: spec
project: claude-hq
status: current
updated: 2027-01-01
---

# AI HQ rebuild: plan

Planned with Rick in chat, 31 Dec 2026 to 1 Jan 2027. Evidence: [[ai-hq-rebuild-findings.spec]].

**Status:** approved by Rick, 1 Jan 2027, 11:05 (all 15 proposals). Stages 0 to 2 and 4 to 6 are done (1 Jan). Only stage 3 is open: it's built and in use, so there is nothing left to build.

## To build the next stage
Rick's start message, the same for every stage: `Read [[ai-hq-rebuild-plan.spec]] and build the next unfinished stage.`
Folders to connect: `AI-HQ` (new, empty at first) and `Claude-HQ`. Add the Red Maw vault only for stages 3 and 4, and for stage 5 if its test job uses it. Stages 1 and 2 use practice files, never real project files. That message is his go-ahead for that stage only.

**Tracker.** Tick a stage only when Rick agrees it meets its "finished when". Add a line on what was done and anything left over.
- [x] 0. Safety. Done 1 Jan, 11:04
- [x] 1. Test the unknowns. Ticked 1 Jan, 13:08, on Rick's word, without waiting for the 03:00 test
    - Results: "Stage 1 results" in [[ai-hq-rebuild-findings.spec]]. Don't rerun the trials.
    - **Left over, for whichever chat is open after 2 Jan, 03:00:** read `Ai HQ/practice/results/scheduled-*.md` (due 2 Jan, 03:00, Mac asleep). If it's missing, check that task's run history. The 13:10 test (Mac awake) is marked succeeded but left no file; look at that run's chat to find out why (fault F3 in AI HQ). Ask Rick whether the Mac really was asleep at 03:00. Record the answers in the findings. Leave the `practice/` folder where it is until then: the tasks save into it.
- [x] 2. Core. Ticked 1 Jan, 15:09, on Rick's yes
    - **Built 1 Jan, 13:22.** In `Ai HQ`: `rules.md`, `home.md` (dashboard), inbox, Library (10 commands, script `hq.py`, templates), six guides, projects `hq-care` and `tea-room` (practice). Don't rebuild it.
    - **Checked by script, on a throwaway copy:** all checks passed, including the four lost-chat tests (`30-library/scripts/test_hq.py`). Opening a chat is about 570 words against a limit of 800.
    - **Live test, reported by Rick 1 Jan:** it worked. Chat A asked for the folder when he left it out, and the old chat noticed the newer work. The task's log agrees: steps 2 to 4 saved one at a time, 13:35 to 13:39. The dashboard and Strata show properly in Obsidian.
    - **Backup, 1 Jan:** private GitHub repo `ai-hq`, Git plugin every 30 minutes. Checked: two backups made, the last at 14:57, and GitHub had it. Its inbox item is cleared.
    - **Fixed 1 Jan, 15:04:** the tea-room summary still said "Just set up" after four saved steps. The script now fills in "Now" at every save, from the task files and log. Every test passed, old and new, in five runs on a copy and one after installing. The new tests fail on the old script.
    - **Left over:** if two chats save the same task at the very same instant, both can get through and one overwrites the other (seen in some test runs with six at once; known since stage 1). Audits are a draft command only (stage 5). HQ care's lead and set-up answers are blank, since Rick hasn't been asked. The tea room's fifth step and its milestone are still open.
- [ ] 3. Red Maw campaign
    - **Built 1 Jan, 15:30.** Project `red-maw` in AI HQ: full set-up, guide, note list, three commands (`move to campaign vault`, `stat block`, `check notes`), three decisions. Opening a chat is 665 words (limit 800). Don't rebuild it. The set-up answers are in `Ai HQ/20-projects/hq-care/red-maw-setup-draft.md`.
    - **Notes settled (section D):** all of Conversion Notes, Vale History, House Rules and Theme belong to it. Settlement and farming notes weren't included. Tides of War doesn't belong; Rick will give it its own vault later. Wargame 01 and the dwarf player handout were copied from the Claude app into Conversion Notes, and those copies are now the masters.
    - **Not ticked:** it needs real work done in it over several chats, then Rick's yes.
    - **Vaults, 1 Jan, 15:25 (Rick):** the Red Maw vault is now `The Red Hand to Maw Conversion Workshop` (working vault). The new `The Red Maw` is the final campaign vault, empty. Both are in `Documents/Obsidian Vaults/`. Where this plan says "Red Maw vault", it means the Workshop.
    - **For stage 4, ask Rick first:** on 1 Jan he said "The old geology project is done" and that `Mapping/current-v4r2/` no longer needs to be off limits. What should stage 4 still cover? Its state file lists horde simulations as next. Some geology map scripts and old HQ geology notes still use the old vault name.
- [x] 4. World geology. Ticked 1 Jan, 16:23, on Rick's yes
    - **Smaller than planned (Rick, 1 Jan):** world geology is complete, so it was archived in AI HQ, not made a live project. Everything in it not done was closed as not done.
    - **Done:** 196 files copied to `Ai HQ/90-archive/world-geology/` and checked against the originals, with a one-page record (`world-geology.record.md`). 33 report pictures and two old build archives went to the Workshop's `Mapping/archive/`. Three tasks went to red-maw and four tools to the ideas list.
    - **Left over:** the "finished when" test, a new chat answering geology questions correctly, wasn't reported as tried when Rick ticked this.
- [x] 5. Gemini and audits. Ticked 1 Jan, 17:16, on Rick's yes
    - **Built 1 Jan, in `Ai HQ`, on Rick's yes (16:40).** Commands `audit`, `review` and `job for <model>`; shared auditor `continuity-checker`; two red-maw auditors; the Inquisitor; a lessons page; mistake lines in logs; an audits table on the dashboard. Don't rebuild it. What changed: `40-guides/change-audit.md`.
    - **Checked by script:** every test passed, old and new, on a copy and again after installing. That covers the files and steps, not how a real auditor or Gemini behaves.
    - **Both live runs finished, 1 Jan, 17:01.** The reports arrived without Rick carrying them, and the scripts read them. The auditor reported seeing only its two files. Gemini ran `hq.py` and wrote its set-up notes. Rick answered every finding and Gemini's questions, and the fixes are made.
    - **How they were set up:** two chats Rick ran: the audit `2027-01-01-red-maw-dwarf-player-handout` (Claude) and the job `2027-01-01-red-maw-year-400-mismatches` (Gemini, which also sets itself up). Their steps are on those pages, linked from the AI HQ dashboard. Then `hq.py findings <name>`, go through both with Rick, and ask him to tick this.
    - **Fixed 1 Jan, 17:00:** Gemini connects only one folder per chat (Rick). Its jobs and audits now hold exact copies of the files they need, left out of the GitHub backup.
    - **Look for in the live runs:** whether an auditor connected to one folder inside `Ai HQ` can see anything else there (its file has a place to say so), and whether the scripts read its findings.
    - **Left over:** neither the Inquisitor nor a two-message major audit has had a live run; geology had its review on 26 Dec. Opening a red-maw chat is close to the 800-word limit.
- [x] 6. Switch over. Ticked 1 Jan, 18:17, on Rick's yes
    - **Built 1 Jan, 17:30.** Don't rebuild it. Dashboard: milestones, planned projects, and when the daily check and the backup last ran. Daily check: `hq.py daily`, run by the scheduled task "AI HQ daily check", 17:45 Melbourne. Archive: 98 old HQ records copied to `Ai HQ/90-archive/claude-hq/` and checked, with a record page (`claude-hq.record.md`). What changed: `40-guides/change-audit.md`. The scripts as they were: `90-archive/versions/2027-01-01-before-stage-6/`.
    - **Checked by script:** every test passed, old and new (100), on a copy and again after installing. The health check is clean.
    - **The daily check works:** it started on schedule at 17:46, and saved its result at 18:07 once its folder was allowed.
    - **First run failed, 1 Jan, 17:46:** marked succeeded after 14 seconds, but no line was saved. Rick said at 17:43 that the folder seems to be connected. **Cause of the 17:46 failure, from that run's own message (Rick pasted it, 18:01):** the Mac was online, but "No folders are connected to this device for the current session." The task lists the folder, but it wasn't allowed there. Rick allowed it, and the next run (on demand, 18:07) saved its line: proven. Every new scheduled task that uses a folder needs this once. The 13:10 test probably failed the same way. Rick allowed the folder on the 03:00 test too (18:14).
    - **Backup (F5):** none after 14:57 on 1 Jan, though files kept changing. Likely cause, not confirmed: the Git plugin's option to back up only after edits stop. Rick's to turn off.
    - **Left over:** where the two story notes belong; sorting `Claude outputs/` with Rick (C11), so Claude-HQ can't be deleted; HQ care's lead and set-up answers.

**For the building chat**
- Connecting `Claude-HQ` loads its old `CLAUDE.md`. For the rebuild, this plan replaces its boot, session-end ritual, handover and inbox steps. Still follow: no deleting, no git writes there, no changes to the old HQ except this plan, its findings, the log and the `claude-hq` state file.
- Save progress in the tracker as you go. No chat is special (decision 46).
- Ask only what's needed (69), assume nothing (66), and never treat a yes to one point as a yes to others.
- Section D is not decided. Settle an item with Rick only when a stage needs it.

---

## A. Decisions (Rick, in chat)
Numbered as given in the chat. "Claude" means the lead model where it applies.

### Purpose
1. All four jobs stay, in this order: memory, running the work, rules (safety), overview (still very important; he likes to visualise projects).
2. Memory means complex projects can run across several chats in a Claude Desktop project, with everything recorded, centralised and worked from HQ.
3. Plans are recorded and managed in HQ.

### Claude projects and commands
4. Each HQ project has a matching Claude project. Its instructions say which HQ project to use and give it the commands.
5. Several projects can be worked on at once.
6. Project instructions hold the HQ project's name, a short command list and a pointer to the full steps in HQ.
7. There is a way to bring up the available commands in chat.

### Several models
8. HQ supports three ways of working: another model taking a turn, helping Claude, and giving a second opinion.
14. One lead at a time. The lead manages everything, including HQ's memory. Other models leave reports.
15. Other models can file their reports in the right place in HQ, with their reasoning and anything else useful to the lead.
17. Rick chooses the lead model for each project, as part of set-up.
18. Whichever model leads must be able to run HQ properly.
19. The new name is AI HQ. (Claude took Rick's message as confirmation and said so; he didn't object.)
22. General HQ commands work for every model. Project commands can be tailored to that project's lead model.
23. When a new model first uses HQ it can create its own set-up so the general commands work in its app. It writes only in its own area and can't change shared rules or commands (Rick agreed: safety is important).
24. No models run on Rick's Mac. Other AIs need a desktop app that connects to folders, or a free API another model can call.
25. Plan for Claude and Gemini now, with room for ChatGPT, Grok and others. DeepSeek and Qwen through their APIs are possible later helpers, not yet explored.

### Projects and sub-projects
9. Red Maw of Doom campaign development is its own project, separate from world geology.
10. New projects start with a set-up command Rick runs.
11. If work doesn't fit any project, Claude says so and offers to set one up.
12. The set-up command works like this: open a new chat, connect HQ and the work folder, run it.
13. Set-up also explores which commands the project needs, and asks whether it needs auditors or other tools.
26. AI HQ starts with world geology and the Red Maw campaign.
27. The Finance App comes next, once AI HQ works. The PDF-to-Obsidian tool and the Guards campaign also get projects; their order isn't set.
28. AI HQ supports sub-projects.
29. A sub-project is an ongoing part of the main project with its own short memory and commands, only for ongoing or extensive work (e.g. Red Maw's enemy forces; Guards NPCs and monsters).
30. Simple repeat jobs (e.g. Guards session recaps) are commands with saved steps.
31. Creating a sub-project from within a project is easy.
32. Vault Creator becomes the general tool and process for turning PDFs into Obsidian vaults.
33. Names and labels for projects and sub-projects get redesigned.
35. Every project is tracked on the dashboard.
36. Set-up asks whether a project is ongoing or has an end point, and designs its milestones.
37. Milestones can be changed at any time.
53. Claude can suggest a sub-project, but creates one only with Rick's yes.
54. Every project has a clear user guide.
55. One page per project covers what's special to it; one HQ guide covers what works the same everywhere. Both are about working with projects in AI HQ.
59. Set-up offers a quick or full version each time. After a quick one, the dashboard shows what's still missing.

### Starting, tasks and saving
16. Rick never has to go back to an earlier chat to close something.
20. The lead saves as it goes, and Rick can ask for a save or tidy finish at any time.
21. Everything stays token efficient.
34. Anything that can be scripted, in HQ or in projects, should be.
38. A new chat starts blank by default and gets straight to work.
39. Rick can ask for a status, or pick up any ongoing task, not only the latest.
40. Every chat first reads one very short project summary, and mentions it only if it matters.
41. Each ongoing task has one living task file instead of a chain of handovers.
42. It must be easy to use: Rick shouldn't have to open or edit task files.
46. **No step in HQ may ever depend on finding a particular chat. Every process is tested against this.**
50. Several chats can be open in one project, each on a different task, without breaking 46. Small scripted updates to shared records, and a clash check before saving; no locks.
51. Claude creates a task file when work won't finish in one chat or a multi-step plan is accepted, and says so in one line.
52. Rick can make anything a task himself.
56. Eight general commands agreed: `new project`, `new sub-project`, `new task`, `continue`, `status`, `save`, `audit`, `commands`. Retired: `start`, `handover`, `handover for`, `checkpoint`, the session-end ritual, `task:`.
57. Commands are plain words with flexible wording. Claude asks if it isn't sure what's meant.
58. Prompts can be saved and a new chat pointed to one (`save prompt as <name>`, `prompt <name>`). `commands` lists them.
60. Saved prompts and repeat jobs stay separate for now.
61. Merging them goes on a watch list.

### Audits
43. Major audits have two steps: the work plus a short brief first, findings saved, then the list of accepted items to check nothing is missing. Small audits use only the work plus the brief.
44. HQ makes clear which kind applies.
45. Asking for an audit gives a guide with exactly what to put into the new chat.
47. When an audit finishes, the next project chat opened says so in one line, and the dashboard shows it.
48. Rick never has to report that an audit is done.
49. An audit is major when it finishes a milestone, when other work will be built on it, or when it would be costly to redo. Everything else is small.

**Settled with Rick, 1 Jan, 16:35 and 16:40 (stage 5 chat).**
76. Auditors useful to several projects are saved in the Library, in a new Auditors folder.
77. Asking for an audit tells Rick exactly how to set up the new chat and exactly what to connect to it.
78. Each auditor keeps a private folder, and a new chat with the same folder and message can carry on (draft step 3).
79. Each auditor marks its own file finished; the next project chat says "audit finished" or "1 of 2 finished" (step 5).
80. Rick accepts or dismisses each finding. Accepted ones go into a task's Accepted list. Auditors' files are never edited (step 6).
81. One auditor for a small audit. For a major one, one per subject, plus a second on the same subject only when Rick asks.
82. Gemini can be an auditor, where the project lets it see its files. `rules.md` needs one line changed for this.
83. No scores. Findings are "must fix", "should fix" or "minor".
84. Auditors are red team: oppositional.
85. Inquisitors are an AI HQ tool. They review a project once it's marked complete: efficiency, Claude's mistakes, Rick's mistakes, how effective the process was, how good the outcomes are. The aim is to make later projects tighter and more efficient. Earlier request: B017.

86. Step 4: the guide for each audit holds both messages, one folder above the auditor's own, so the auditor can't see the second early. The accepted-list check goes in a separate file. (Explained; approved with the build, 1 Jan, 16:40.)
87. Claude logs each mistake or redo in one line as it happens. (Same.)
88. Rick can ask for a project review before a project is complete. (Same.)

Also said: auditors must not be influenced by the task file or by each other. **Rick: "the auditor stuff needs more thought".** Geology's auditors needed the raw files in every chat.

### Control
62. (Replaced by 63.)
63. The inbox stays. Anything waiting on Rick appears there and can be cleared in chat or in the inbox.
64. The inbox also shows updates from scheduled tasks.
65. What the lead may do is agreed:

| Can just do it | Must ask first | Never |
|---|---|---|
| Read anything in the project's folders | Delete anything, apart from its own temporary files | Record something as decided without a clear yes |
| Create and edit files in the folders allowed at set-up | Replace a finished file Rick approved | Change an auditor's findings |
| Save progress, tasks and decisions Rick made | Move or rename files in bulk | Say something is done or checked when it isn't |
| Create a task | Drop or cut back anything accepted | Work outside the connected folders |
| Run checks and tests | Create a sub-project | Hide a mistake or a skipped step |
| | Change HQ's shared rules, commands or laws | |
| | Send files to another model or service | |
| | Install anything or spend money | |

66. Claude never makes assumptions unless Rick says otherwise.
67. Claude asks what it can foresee first, then works; new questions stop only the parts that depend on them. "Use your judgement" can be switched on and off; Claude then lists every choice it made.
68. **An assumption is treating something as true, or as what Rick wants, when he hasn't said so and it hasn't been checked.**
69. Only as many questions as necessary: one only Rick can answer, that can't be looked up, and that changes the result. No questions, offers or teasers to keep a chat going.

### Storage (answered 1 Jan, 00:36)
70. The Library folder stays as it exists now (`30-library/`). (Rick, 1 Jan, 10:58.)
71. User guides get their own folder, holding: the quick start guide; the full user guide; a rationale document (why things were made as they are); and an audit document detailing exactly what was changed and updated from the previous version to this one. (Rick, 1 Jan, 11:00. Builds on 55: the HQ guide becomes a quick start and a full guide.)
72. No maps in AI HQ. The only images in it relate to AI operations, and nothing comes from actual projects. (Rick, 1 Jan, 11:03.)
73. Each project keeps one short log in its own folder; a script combines them for the dashboard. (Rick, 1 Jan, stage 2 chat.)
74. AI HQ uses the Strata theme. (Same.)
75. Only the Library parts that still apply are copied: the landscape persona and the ideas list. Old workflows and templates stay in Claude-HQ until the archive stage. (Same. Narrows 70.)
- Anything about how the AI operates goes in HQ. Anything that is a project output goes in the project folder.
- All old handovers and similar records are archived, not lost.
- All of Rick's Obsidian vaults were backed up by 1 Jan, 11:04. He will set up a git push for the Red Maw vault later.

**Settled with Rick, 1 Jan, about 17:20 (stage 6 chat).**
89. Scheduled updates: a daily check, about 6 pm. He was offered a weekly summary and a weekly tidy and didn't choose them.
90. An ongoing project shows tasks finished in the last 30 days.
91. Roll Smith, The Long Ebb and Toolkit aren't listed as planned projects.

---

## B. The plan

### Structure (approved)
| Part | Holds |
|---|---|
| Core rules | One short file every model reads, plus a small set-up file per model |
| Dashboard and inbox | Projects, milestones, open tasks, audits, what's waiting on Rick, scheduled updates |
| Projects | For each: summary, task files, decisions, commands, saved prompts, audits, other models' reports, one-page guide, sub-projects |
| Library | Kept as it is now (decision 70): personas, skills, workflows, rules, templates, ideas. Added: general commands, scripts, shared prompts |
| User guides | Decision 71: quick start, full guide, rationale, change audit. Plus two more in C15 |
| HQ care | HQ's own small project, with the fault list and watch list on the dashboard |
| Archive | Old handovers, logs, closed inbox items, past reports. Not read unless Rick asks |

### Build stages (approved)
| Stage | What happens | Finished when |
|---|---|---|
| 0. Safety | Back up the old HQ and the Red Maw vault | **Done 1 Jan, 11:04:** Rick confirmed all his Obsidian vaults are backed up. Back up again just before stage 4 moves geology |
| 1. Test the unknowns | Small trials (below) | Each has a yes, a no or a workaround |
| 2. Core | New folder beside the old one: rules, commands, scripts, templates, inbox, basic dashboard, first user guides | A practice project passes the lost-chat tests |
| 3. Red Maw campaign | Set up with `new project`, recording the notes made since 28 Dec | Real work done in it over several chats |
| 4. World geology | Move its position, 45 decisions, active specs and unfinished tasks (including the four "next landscape" tools, [[world-geology-D043-landscape-process]]) | A new chat answers questions about geology correctly |
| 5. Gemini and audits | Gemini sets itself up and does one job; one small audit is run | Its report arrives without Rick carrying it across |
| 6. Switch over | Full dashboard, scheduled updates, archive, final checks | Rick says it's ready |

Then the Finance App. The old HQ stays untouched throughout, as the way back.

### Details worked out in chat
Added in the final check on 1 Jan. Most are Claude's working designs that Rick saw and didn't object to, so show him each one when it's built.

**Commands (56, 57, 58)**
| Command | What it does |
|---|---|
| `new project` | Runs set-up |
| `new sub-project` | Adds an ongoing part to the current project |
| `new task` | Makes something a task on the spot |
| `continue` | Lists open tasks, or goes straight to the one named |
| `status` | Short briefing: where things stand, what's next, what's waiting on Rick |
| `save` | Saves everything now and tidies up |
| `audit` | Says major or small and why in one line (Rick can overrule), then prepares the guide |
| `commands` | Lists every command and saved prompt, and links the guides |
| `save prompt as <name>` | Shows a tidied, general version to approve, then keeps it |
| `prompt <name>: <detail>` | Runs it in any chat; can be changed for one run |

Saved prompts useful everywhere go in the Library; project ones stay in the project.

**Set-up (10 to 13, 17, 36, 59).** Claude looks through the connected folders first and doesn't ask what it can find. Quick: name, goal, folders it may write to, lead model. Full adds: ongoing or end point, milestones, commands, auditors, other tools, sub-projects, and which other models may see the files. It shows what it will create, waits for a yes, records relevant existing notes, then gives Rick the text to paste into the Claude project.

**Task file (41).** Goal, plan, what's done, what's next (with any special instructions), and a separate list of everything Rick accepted. Size limit. A script checks nothing accepted has gone missing. Cutting anything accepted needs its own yes.

**Permissions (65).** A yes covers only what was asked. New versions are saved beside an approved file until Rick agrees to replace it. These are written rules, not barriers: blocks that only work in one app are an extra.

**Scripts (34).** Each has short written steps for models that can't run it. The command list in the guides is filled in by script.

**Other models' work (14, 15).** A job note names the files and exact version to use (Gemini worked from v4 while v4 rev 2 was being built). The report gives: what was chosen and why, what was assumed or ruled out, what's uncertain, and the files and versions used.

**Dashboard (35 to 37).** Progress comes from milestones finished, not a typed percentage.

**Audits (43 to 49, C7). The first draft, replaced by decisions 76 to 88.**
1. Claude prepares a guide: which folder each auditor connects, and the exact message to paste.
2. Auditors work in new chats **outside** the project, because project chats read the summary first.
3. Each auditor has a private folder for findings and its own message. If it runs out of room, a new chat with the same folder and message continues its own work only.
4. Major audits: once findings are saved, Rick pastes a second message holding the accepted list. It isn't in the folder, so the auditor can't see it early. Step 2 may add findings, not change earlier ones.
5. Rick then closes the chat. A scripted check notices when all auditors are finished, and the next project chat says so in one line.
6. The lead merges duplicates and shows Rick any disagreement.

### Lost-chat tests (decision 46)
1. A chat is lost halfway through a task: a new one continues from the last save.
2. An old chat is reopened after others moved the task on: it notices and catches up before saving.
3. Two chats end up on the same task: the second to save shows both versions there and then.
4. Rick forgets which chats are open: nothing needs releasing.

### To test first
- Do project instructions and connected folders load reliably in every new chat?
- Does Gemini follow the core rules, and can it run scripts? Which Gemini app did Rick use on 20 Dec? (Asked, not answered.)
- Does `new project` work in a chat with no Claude project?
- Does clearing something in the inbox and in chat stay in step?
- Can a scheduled task write to AI HQ when the Mac is asleep?
- Can the app's copying of sent files into the connected folder be turned off or pointed elsewhere? (Confirmed 1 Jan as the cause of the picture pile-up, B005.)
- Can Claude notice work with no project in a chat where HQ isn't connected?

---

## C. Proposals, all approved by Rick (1 Jan, 11:05)
1. The structure in section B.
2. The build stages in section B, including building AI HQ beside the old folder.
3. Sub-project names use a double dash (`guards--npcs`) so scripts can tell them from the main project.
4. Keep the word "project" and drop "Streams" (B004).
5. HQ care is its own small project, holding the fault list and watch list.
6. Running a plan: the lead works through the steps and stops where approval is needed. Separate agents per step come later, once the basics are reliable (B016).
7. Audits: findings live in AI HQ with a private folder per auditor; all auditors open the same raw files in the project folder. Trial on something small.
8. Token limits: up to 800 words to open a chat, 1,500 more to pick up a task, 150 written for a normal save, measured by a script.
9. Other models can't see a project's files until Rick allows it, asked at set-up.
10. Backups, reworded after decision 72. AI HQ: git only, since it holds no maps. Project work folders are backed up separately from AI HQ. For the Red Maw vault, git can take the notes and smaller files, but GitHub refuses its 27 files over 100 MB, so those need a drive or cloud backup.
11. The files in `Claude outputs/` are sorted with Rick before anything is moved or deleted (lists in the findings). Maps and pictures go to the project folder. Claude reads decision 72 as covering audit figures that show a project's work too: they go to the project folder, and the audit report in AI HQ links to them.
12. The new folder keeps the picture pile-up out of its backup from day one.
13. One master copy: the file in the project folder (or HQ) is the real one. Claude makes an artifact only when Rick asks for one or needs to share it, says which copy is the master, and records the link. Images are shown in chat without saving extra copies where the app allows.
14. Stopping the `Claude outputs/` copies (Rick, 1 Jan: note it in the plan, don't change the current HQ):
    - **Save, don't send:** Claude saves files once, straight into the right project folder, and says where. It sends a file in chat only when Rick asks to see it there. Sending is what seems to trigger the copy; files saved directly didn't create one.
    - **Backup:** ignore new files in `Claude outputs/`, but only after the possible only-copies have a proper home. Files already in the backup stay in it.
    - **Tidy-up script:** lists exact copies of saved files and removes them with Rick's yes.
    - No off switch was found in Anthropic's help pages. Settings has a "Storage folder" option; whether it affects these copies is untested.
15. User guides folder, additions suggested by Claude: "When something goes wrong" (lost chat, clash, wrong save, restoring from backup, going back to the old HQ) and "Connecting a model" (Claude project instructions, Gemini, later ChatGPT). The change document keeps going after the rebuild, one dated entry per version. Each project's one-page guide stays in its project, linked from this folder.

## D. Still open
- Order of the Guards campaign and the PDF tool.
- Whether the Finance App uses Claude Code. Claude projects don't work there. Decide when it's set up.
- Who looks after the settlement and farming notes, if geology doesn't move (see the tracker, stage 3).
- Whether live steering of a running chat (part of B015) is still wanted.
- The exact set-up questions.
- Where the two story notes in Claude-HQ's top folder belong (see findings).

## E. Watch list
- Merge saved prompts with repeat jobs (decision 61).
