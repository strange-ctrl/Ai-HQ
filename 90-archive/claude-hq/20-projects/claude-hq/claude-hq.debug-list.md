---
type: debug-list
project: claude-hq
created: 2026-12-08
updated: 2026-12-20
open_issues: 18
---

# claude-hq debug list

Recurring faults in how Claude-HQ itself works. One `## B###` heading per issue; tick the box when fixed and add ` @done YYYY-MM-DD`.

## B001. Claude's inbox items vanish from "Needs you"
- [ ] Fixed
- **Status:** open · **Found:** 2026-12-08 (world-geology) · **Recurring:** yes, not the first time
- **Example:** [[2026-12-06-world-geology-adaptation-open-choices]] was tagged `from: me`, so it never appeared in Rick's inbox.

> [!bug] Symptom
> A question or approval that Claude raises for Rick is saved with `from: me`. The "Needs you" view in [[inbox.base]] filters out `from: me`, so the item is hidden and Rick never sees it.

> [!info] Root cause: `from: me` means two different things
> - **The blueprint** ([[claude-hq-blueprint]]): `from: me` means *Rick*. These are his quick requests to Claude, hidden from "Needs you" because he wrote them.
> - **`CLAUDE.md` boot step 3:** describes them as "your open requests (`from: me`)". Claude reads that file, so "your" reads as Claude's own.
> - **The inbox template (`30-library/templates/inbox.md`):** the default is `from: me`. Any item Claude builds from the template without changing that line is hidden.

> [!todo] Proposed fix (needs Rick's approval: CLAUDE.md and template)
> - [x] Reword `CLAUDE.md` boot step 3 to say `from: me` = Rick's requests to Claude. Done 2026-12-26 (Rick approved in chat).
> - [x] Change the template default. Done 2026-12-26: it now asks who the item is from (Rick accepted, [[world-geology-D043-landscape-process]]).
> - [ ] Optional: a check at session end that flags any Claude-written item still tagged `from: me`.

> [!note] Workaround applied
> 2026-12-08: the world-geology item was changed to `from: claude` and now shows in "Needs you".

## B002. Chat commands aren't reachable from the boot
- [ ] Fixed
- **Status:** open · **Found:** 2026-12-08 (world-geology) · **Recurring:** likely; every fresh chat is affected
- **Example:** at `start` on 2026-12-08, the commands were found only by searching the vault. `handover:` was later used where `handover for:` was meant.

> [!bug] Symptom
> A fresh chat isn't told where the chat commands (`start`, `continue`, `task:`, `handover for:`, `checkpoint` and so on) are defined, so it can miss them or misread them.

> [!info] Root cause: nothing in the boot leads to the commands
> - **`CLAUDE.md`** never mentions the commands or the project's instructions file.
> - **The commands live only in project files:** [[world-geology.instructions]], [[world-geology.quickstart]], [[world-geology.guide]], [[world-geology-D003-chat-workflow]].
> - **The only link is `world-geology.project.md` (`links:`),** but `CLAUDE.md` says to open the project file only for paths, `load:` or Order opt-ins.
> - **The Claude Project "RMoD Region Geology"** has no custom instructions.
> - **The rollout approved in D003** (the chat workflow as the default in `CLAUDE.md`) was never done.

> [!todo] Proposed fix (needs Rick's approval: CLAUDE.md is a workflow contract)
> - [ ] Do the D003 rollout: put the command list in `CLAUDE.md`, or a boot step that opens `<slug>.instructions.md` above `## Detail`.
> - [ ] Optional: add a one-line pointer to the instructions file in each Claude Project's custom instructions.
> - [ ] Optional: treat a command typed in the wrong form (`handover:` with no file) as its closest match, and say so.

> [!note] Workaround
> Type the command exactly as it appears in [[world-geology.quickstart]]. A chat started with `start` searches for and reads the instructions file.

> [!success] Chosen approach (Rick, 2026-12-08)
> **One Claude Project in the app per Claude-HQ project** (world-geology, finance-app and so on), each created fresh. Its instructions only point into Claude-HQ and copy no rules, so Claude-HQ stays the single source and wins if they disagree. Its folders are attached once, so they don't need adding in every chat.
> - [ ] world-geology: create the app project. Folders: `~/Documents/Claude-HQ`, `~/Documents/Obsidian Vaults/The Red Maw of Doom`, `~/Documents/Repos/vale13-audit-kit`.
> - [ ] world-geology: paste the instructions below.
> - [ ] Archive the old app project "RMoD Region Geology" once the new one works.
> - [ ] Repeat for each other project, using the same instructions with its own slug and folders.
> - [ ] Fill the empty `repo:` field in `world-geology.project.md` (Rick; Claude doesn't edit project files).
>
> Instructions template (swap `<slug>`):
> ```
> This project is <slug> in Claude-HQ (slug: <slug>).
> Boot: read CLAUDE.md in the Claude-HQ folder, then
> 20-projects/<slug>/<slug>.state.md, then the part of
> 20-projects/<slug>/<slug>.instructions.md above "## Detail".
> That file defines the chat commands (start, continue, task:, handover for:,
> checkpoint, session end).
> All rules live in Claude-HQ. If these instructions and Claude-HQ disagree,
> Claude-HQ wins.
> ```
> Notes: a plain `start` works because the slug is set in the instructions; `start <slug>` is only needed outside a project. Campaign projects use `20-projects/ttrpg-campaigns/<slug>/`. Folders are reachable only while the desktop app is open. Projects other than world-geology don't have an `.instructions.md` yet, so the D003 rollout is still needed.

## B003. No prompt for setting up a new project
- [ ] Fixed
- **Status:** open · **Found:** 2026-12-08 (world-geology) · **Type:** missing tool
- **Related:** [[#B002. Chat commands aren't reachable from the boot]]

> [!bug] Gap
> There is no reusable prompt for creating a new project. Each new project is set up by hand, so its pieces can be missed or come out different from the others.

> [!todo] Needed: one prompt to paste into a fresh Claude chat
> It should create the Claude-HQ side of a new project and give Rick what he needs to set up the matching app project.
> - [ ] **Ask first (≤3 questions):** name and slug (checked against the naming and prefix rules), project or campaign, work folders and repo.
> - [ ] **Claude-HQ files**, from `30-library/templates/`: `<slug>.project.md` (with `links:`, `load:`, `repo:` filled in), `<slug>.state.md`, `<slug>.board.md`, `<slug>.instructions.md` (the chat commands, per D003), `<slug>.quickstart.md`, and an empty `decisions/`.
> - [ ] **App project kit:** the folder list to attach and the instructions text (the template in B002) with the slug filled in, ready to paste.
> - [ ] **Bookkeeping:** first log entry and a welcome `fyi` inbox item. The new state file should show in Home's Active projects.
> - [ ] **Where it lives:** saved in `30-library/` (e.g. `workflows/new-project.prompt.md`), linked from `CLAUDE.md` or the home note.

> [!warning] Depends on
> The D003 rollout and B002's fix, so the prompt builds projects in the agreed shape. Changing the workflow contract needs Rick's approval (Law 8).

## B004. "Project" means two things: rename Claude-HQ projects to Streams
- [ ] Fixed
- **Status:** open · **Found:** 2026-12-08 (world-geology) · **Type:** naming clash
- **Related:** [[#B002. Chat commands aren't reachable from the boot]] · [[#B003. No prompt for setting up a new project]]

> [!bug] Problem
> "Project" means both a Claude-HQ unit of work and a Claude Project in the app. Since B002 pairs one with the other, the shared word causes confusion.

> [!success] Working name: **Streams** (Rick, 2026-12-08)
> Rick wants to keep exploring other names before this is final.
> - Also considered: Workstream, Venture, Undertaking, Commission, Charge, Chapter, Threads, Tracks, Lines, Currents, Courses, Runs, Channels, Strands, Paths.
> - Ruled out (they clash): Campaign (TTRPG campaigns), Task (`task:` and scheduled tasks), Quest (campaign content), Runs (scheduled-task runs), Channels (Slack).
> - [ ] Rick confirms the final name.

> [!todo] Rename scope (once the name is final; bulk change, needs approval under Law 3)
> - [ ] Folder: `20-projects/` → `20-streams/`, with campaigns in `20-streams/ttrpg-campaigns/`
> - [ ] Role files: `<slug>.project.md` → `<slug>.stream.md`
> - [ ] Frontmatter: `project:` → `stream:` on every note (inbox, state, board, decisions, logs, handovers, prompts, reports)
> - [ ] Views: `inbox.base` filters, Home's "Active projects", Dataview queries
> - [ ] `CLAUDE.md`, the templates, the scripts (`hq-scan.sh`, `audit-due.sh`, `archive-sweep.sh`), the blueprint and each stream's instructions and quickstart
> - [ ] Wikilinks to renamed files (Obsidian can update these when files are renamed inside it)

> [!warning] Order
> Do this before B003, so the new-setup prompt builds streams from the start. Do it in a claude-hq session. Leave git to the Obsidian Git plugin (Law 10).

## B005. Files saved twice: Claude-HQ and the project folders
- [ ] Fixed
- **Status:** open · **Found:** 2026-12-12 (world-geology) · **Recurring:** yes, across several sessions
- **Example:** 2026-12-12, four v3.1 draft maps sent in chat were also saved to `Claude outputs/` while the real copies went to `Mapping/drafts/v3.1/`. Same pixels; the four were deleted at Rick's request.

> [!bug] Symptom
> Maps and images Claude sends in chat are also saved into `Claude-HQ/Claude outputs/`. Meanwhile the copies that matter are written into the project's own folder (for world-geology, the Red Maw vault). So the same file lives in two places, and the copy in Claude-HQ is easy to mistake for the current one.

> [!info] Likely cause (to confirm)
> - The desktop app appears to save every file sent in chat into a folder under the connected Claude-HQ folder. Claude doesn't write these copies itself.
> - Nothing in `CLAUDE.md` or the archive rules says what may be saved in Claude-HQ and what belongs only in a project's work folders.

> [!example] Duplicates found so far (checked 2026-12-12, pixel by pixel against the Red Maw vault)
> | File in `Claude outputs/` | Copy outside Claude-HQ | Result |
> | --- | --- | --- |
> | `conversion-fit-march-clock.png` | `Conversion Notes/reports/` | same pixels |
> | `conversion-fit-overlay-scales.png` | `Conversion Notes/reports/` | same pixels |
> | `conversion-fit-part2-fens.png` | `Conversion Notes/reports/` | same pixels |
> | `conversion-fit-part3-part5.png` | `Conversion Notes/reports/` | same pixels |
> | `vale13_v4draft2_overview.png` | `Mapping/archive/v4-draft-2026-12-08/` | same pixels |
> | `vale13_v4draft2_s_bend_options.png` | `Mapping/archive/v4-draft-2026-12-08/` | same pixels |
> | `vale13_v4draft2_wetland.png` | `Mapping/archive/v4-draft-2026-12-08/` | same pixels |
> | `vale13_v3r3_mouth_before_after.png` | `Mapping/current-v3r3/maps/` | **differs**: check which is current before removing either |
> | `conversion-towns-on-rivers.png` | none found by name | possibly the only copy: keep until checked |
> | four `vale13_v3.1_draft_*.png` maps | `Mapping/drafts/v3.1/` | same pixels; deleted 2026-12-12 |

> [!todo] Review (needs Rick's approval: deletion, Law 1; new rule, Law 8)
> - [ ] **Rule:** decide what may be saved in Claude-HQ (state, inbox, logs, decisions, reports) and what lives only in project work folders (maps, DEMs, notes, scripts). Add it to `CLAUDE.md` or the archive rules.
> - [ ] **Source:** confirm whether the desktop app's chat-file saving can be pointed elsewhere or switched off. If not, add a session-end step that removes `Claude outputs/` copies that are already saved in a project folder.
> - [ ] **Sweep:** compare every file in Claude-HQ that isn't a note (start with `Claude outputs/`) against all project folders outside Claude-HQ, by name and by content (pixels for images, sha256 otherwise). List duplicates, differences and only-copies.
> - [ ] **Clean-up:** with Rick's approval, delete the confirmed duplicates above. Resolve the two exceptions (the differing mouth map, and the town map with no other copy).


## B006. No clean "continue" without the state file's next steps
- [ ] Fixed
- **Status:** open · **Found:** 2026-12-12 (world-geology) · **Recurring:** n/a (feature request)
- **Example:** 2026-12-12, Rick wanted to reorganise the vault folder before going back to the main thread. `start` and `continue` both load the state file's Now and Next steps, which steer the chat towards those tasks.

> [!bug] Symptom
> Every main-thread command loads the state file's Now (and `start` loads Next steps and Blockers too). So the first reply already points at the last task or follow-ups, even when Rick wants to begin somewhere else.

> [!info] Request
> A command like `continue` that keeps the chat on the main line (it may checkpoint and rewrite Now later) but starts completely clean:
> - Light boot only: `CLAUDE.md`, `LAWS.md`, the instructions and the persona. Rules and context, no task.
> - Don't read Now, Next steps, Blockers, open inbox items or handovers, and don't mention them.
> - Reply in 1 line that it is ready, then wait for Rick's instruction. No suggested next steps or follow-ups.

> [!todo] Proposed fix (needs Rick's approval: workflow contract, Law 8)
> - [ ] Pick the command name (e.g. `fresh` or `clean continue`).
> - [ ] Add it to each project's `.instructions.md` and quickstart, and to the guide.
> - [ ] Decide whether it may still read state frontmatter (status and paths only) or nothing from the state file.

## B007. Audit reports filed in `40-order/reports/`, not the project folder
- [ ] Fixed
- **Status:** open · **Found:** 2026-12-12 (world-geology) · **Recurring:** yes, both science audits so far
- **Example:** [[2026-12-05-science-plausibility-world-geology]] and [[2026-12-12-science-plausibility-world-geology]] were both written to `40-order/reports/`.

> [!bug] Symptom
> Audit reports for a single project land in `40-order/reports/`. Rick wants them in that project's own folder in Claude-HQ (`20-projects/<slug>/reports/`).

> [!info] Root cause: the sources disagree
> - **The report template** (`30-library/templates/report.md`) already files a single-project report under `<project folder>/reports/`. Only `target: all` reports go to `40-order/reports/`.
> - **`CLAUDE.md`'s map** lists `reports/` as a project subfolder ("only once needed").
> - **The science-plausibility charter** ("May" section) and **`30-library/workflows/audit-run.md`** step 3 both say `40-order/reports/`. Claude follows these, so the template's rule is never used.

> [!todo] Proposed fix (needs Rick's approval: charter and workflow contract, Law 8; moving files, Law 3)
> - [ ] Charter and `audit-run.md` step 3: write to `20-projects/<slug>/reports/` (campaigns: `20-projects/ttrpg-campaigns/<slug>/reports/`). Keep `40-order/reports/` only for `target: all`.
> - [ ] Check the other charters, `audit-due.sh` and any views that read `40-order/reports/`, and point them at the new place.
> - [ ] Move the two world-geology reports to `20-projects/world-geology/reports/`. The wikilinks keep working because filenames are unique.

## B008. No command that lists the available commands
- [ ] Fixed
- **Status:** open · **Found:** 2026-12-13 (world-geology) · **Recurring:** n/a (feature request, to explore)
- **Related:** [[#B002. Chat commands aren't reachable from the boot]] · [[#B006. No clean "continue" without the state file's next steps]]

> [!bug] Gap
> There's no way to ask a chat which commands it understands. Rick has to remember them or open the project's quickstart.

> [!info] Request
> Explore a command (e.g. `commands` or `help`) that replies with every available command, what each does and its exact form. The reply should be short and read nothing beyond the file that defines the commands.

> [!todo] To explore (a new command needs Rick's approval: workflow contract, Law 8)
> - [ ] Pick the name, and check it doesn't clash with other commands or app commands such as `/help`.
> - [ ] Decide the source: the project's `.instructions.md` command list (above `## Detail`), its quickstart table, or one shared list in `CLAUDE.md` once B002 is fixed.
> - [ ] Decide the scope: only the current project's commands, or also the Claude-HQ-wide ones (session end, inbox handling).
> - [ ] Add it to each project's `.instructions.md`, quickstart and guide.

## B009. No command for a quick status update on a project
- [ ] Fixed
- **Status:** open · **Found:** 2026-12-15 (world-geology) · **Recurring:** n/a (feature request, to explore)
- **Related:** [[#B008. No command that lists the available commands]] · [[#B006. No clean "continue" without the state file's next steps]] · [[#B002. Chat commands aren't reachable from the boot]]

> [!bug] Gap
> There's no single command that tells Rick where a project stands. `start` and `continue` load the state, but they lead straight into work. The morning check-in ([[morning-check-in]], `hq-scan.sh states`) covers every project, but only from frontmatter.

> [!info] Request
> Explore a command for every project (e.g. `status`) that replies with a short status update for Rick and starts no work:
> - where the project is (phase, progress, what was last done);
> - what's next;
> - what needs him (open inbox items, approvals, blockers);
> - anything stale or out of step. For example, a state file older than the latest log: on 2026-12-13 world-geology's Now was two days behind the log.

> [!todo] To explore (a new command needs Rick's approval: workflow contract, Law 8)
> - [ ] Pick the name, and check it doesn't clash with other commands, app commands or `hq-scan.sh states`.
> - [ ] Decide the sources and read budget (Law 9): state frontmatter and Now, `hq-scan.sh open <slug>`, the board's Doing cards, and the last few log lines. Decide whether to compare the state's `updated` with the newest log's time.
> - [ ] Decide the reply format: a few lines in chat, with no file written and no state change.
> - [ ] Decide the scope: one project, plus an optional `status all` built on `hq-scan.sh states`.
> - [ ] Add it to each project's `.instructions.md`, quickstart and guide (with B008's command list, once that exists).

## B010. Explore a multi-model setup where Claude hands routine work to free cloud models
- [ ] Fixed
- **Status:** open · **Found:** 2026-12-16 (chat, outside a project) · **Type:** feature request, to explore and maybe implement
- **Related:** none yet

> [!info] Idea
> Claude stays the lead and hands bulky, routine jobs to other AI models through an MCP connector. Examples: reading big files, summaries, extraction, first drafts, second opinions, very long documents. The aim is to use fewer Claude tokens and get models that suit particular tasks. Rick's Mac isn't powerful enough for local models, so these would be free cloud models, not Ollama or LM Studio.

> [!example] Proposed shape (from the 2026-12-16 chat)
> - **Connector:** PAL MCP (formerly Zen MCP, `BeehiveInnovations/pal-mcp-server`). It sends work to Gemini, OpenRouter, Groq and others from Claude Code or the desktop app.
> - **Free providers:** Google AI Studio (Gemini, the strongest free option; quota shown per project in AI Studio) · OpenRouter (many free open models on one key; 50 requests a day, or 1,000 after a one-off US$10 credit) · Groq (fast; gpt-oss-120b ~1,000 requests a day) · NVIDIA NIM as a fallback.
> - **Other options to compare:** ollama-handoff, mcp-local-llm, helix-agent, claude-sidekick (most are local-only; check whether they take cloud endpoints).

> [!warning] Risks to weigh
> - **Privacy:** free tiers (Google's especially) may train on what is sent. Decide what may leave the Mac. Work vaults and the finance-app are likely off limits.
> - **Laws:** sending data to an outside service is "anything external" (Law 3). Adding a connector changes how sessions run (Law 8).
> - **Quality:** a weaker model's output must be checked by Claude before it is trusted or filed.
> - **Savings:** results still come back into Claude's context. Savings come only from bulky reads and short replies.
> - **Upkeep:** API keys need storing safely (not in the vault or git). Free limits change often.

> [!todo] To explore (needs Rick's approval: external services, Law 3; workflow contract, Law 8)
> - [ ] Compare PAL MCP with the alternatives: upkeep, setup on macOS, cloud support.
> - [ ] Decide which data may go to outside models, per project.
> - [ ] Decide where the API keys live (e.g. macOS Keychain or an env file outside Claude-HQ).
> - [ ] Pilot: one provider (Gemini) on one low-risk job in one project. Measure tokens saved and quality.
> - [ ] If it works: write the rules (when to hand off, which model for which job) into a `30-library/workflows/` file and link it from `CLAUDE.md`.

## B011. Explore moving more of Claude-HQ into scripts to save tokens
- [ ] Fixed
- **Status:** open · **Found:** 2026-12-16 (chat, outside a project) · **Type:** feature request, to explore
- **Related:** [[#B010. Explore a multi-model setup where Claude hands routine work to free cloud models]] · [[#B003. No prompt for setting up a new project]] · [[#B008. No command that lists the available commands]] · [[#B009. No command for a quick status update on a project]]

> [!info] Idea
> Much of the boot, session end and housekeeping is mechanical: finding files, reading frontmatter, filling templates, ticking boxes. A script does these for almost no tokens, and the same way every time. Claude would run the script and read only its short output, and keep its tokens for judgement and writing. `.claude/scripts/` already has `hq-scan.sh`, `audit-due.sh` and `archive-sweep.sh` to build on.

> [!example] Candidates to assess
> - **Boot:** one script that prints the state frontmatter, Now and the inbox scan results (above `## Detail`), instead of several separate reads.
> - **Session end:** create the log file with its header; close inbox items (`status: closed`, `closed:` date); add ` @done` to board cards.
> - **Checks:** frontmatter against the templates (e.g. Claude items tagged `from: me`, B001); state file older than the newest log (B009); naming and prefix rules.
> - **New commands:** `status` (B009) and `commands` (B008) as script output rather than Claude reading files.
> - **Scaffolding:** a new project's files from the templates (B003).
> - **Duplicates:** compare `Claude outputs/` with the project folders by hash (B005).

> [!warning] Things to weigh
> - Scripts run only where there is a shell: Claude Code, or the desktop app with a connected folder. Each workflow still needs a manual fallback.
> - A script that writes files is a workflow contract and needs the same care as `CLAUDE.md` (Law 8). Deletion and bulk moves stay under Laws 1 and 3.
> - Keep each script's output short, or the savings are lost.

> [!todo] To explore (new scripts that change workflows need Rick's approval, Law 8)
> - [ ] Measure where tokens go in a typical session (boot, work, session end).
> - [ ] Rank the candidates by tokens saved against effort and risk.
> - [ ] Pick one or two to pilot (the boot script is the likely first).
> - [ ] Record each script, its use and its fallback in `CLAUDE.md` or a `30-library/workflows/` file.

## B012. Explore renaming the vault to agent-hq so other models can use it
- [ ] Fixed
- **Status:** open · **Found:** 2026-12-16 (chat, outside a project) · **Type:** naming and portability, to explore
- **Related:** [[#B004. "Project" means two things: rename Claude-HQ projects to Streams]] · [[#B010. Explore a multi-model setup where Claude hands routine work to free cloud models]]

> [!info] Idea
> Rename Claude-HQ to something model-neutral (working name **agent-hq**) and remove references to Claude, so the same vault can run sessions with other models and tools (Gemini CLI, Codex, Qwen Code and so on).

> [!example] Places that name Claude (to confirm with a search)
> - **The vault itself:** folder name, Obsidian vault name, the GitHub repo, and the paths in each app project's instructions (B002).
> - **`CLAUDE.md`:** Claude Code reads this name. Other tools read `AGENTS.md` (Codex and others) or `GEMINI.md`. One option: move the content to `AGENTS.md` and leave `CLAUDE.md` as a one-line `@AGENTS.md` pointer.
> - **`.claude/`:** hooks, agents and settings are Claude Code formats. Decide what to keep there and what moves to a neutral folder.
> - **Wording:** "Claude" in Laws, charters, workflows, templates, personas, scripts and frontmatter (e.g. `from: claude`, `session_by`).
> - **`Claude outputs/`:** made by the desktop app, so it may not be renameable (see B005).

> [!warning] Things to weigh
> - Rule files and hooks differ by tool, so "model-neutral" may mean one shared rule file plus a thin adapter per tool, not zero mentions of Claude.
> - Renaming the folder breaks the connected-folder path in the desktop app and in every app project, and the Obsidian Git setup. Plan these together.
> - It is a bulk rename (Law 3) and changes workflow contracts (Law 8).

> [!todo] To explore (needs Rick's approval: Laws 3 and 8)
> - [ ] Rick picks the name (agent-hq or other) and checks it against the naming rules.
> - [ ] List every Claude-specific file, folder, path and wording.
> - [ ] Decide the rule-file layout per tool (`AGENTS.md` plus adapters, or other).
> - [ ] Do it in one claude-hq session together with B004's rename, so files are renamed once.

## B013. Two copies of the same file drift apart: work vault and repo
- [ ] Fixed
- **Status:** open · **Found:** 2026-12-16 (world-geology, v4 S7) · **Recurring:** likely; any file kept in both places
- **Related:** [[#B005. Files saved twice: Claude-HQ and the project folders]]
- **Example:** S7 edited HANDOVER §3 in `Mapping/audit-kit/HANDOVER.md` (Red Maw vault) only. `~/Documents/Repos/vale13-audit-kit/HANDOVER.md` was identical until then and is now out of date (last repo commit 2026-12-06). See [[world-geology-D020-v4-promoted]].

> [!bug] Symptom
> The audit kit lives in two places: the vault (`Mapping/audit-kit/`) and the git repo (`Repos/vale13-audit-kit/`). An edit to one copy silently leaves the other stale. Nothing flags it.

> [!info] Root cause (as found)
> - **No master copy.** [[world-geology.instructions]] says the kit is "also version-controlled" in the repo, but not which copy is authoritative or that edits must go to both.
> - **Tasks name one path.** The S7 handover listed only the vault copy, and Claude kept to the files a task names, so the repo was out of scope.
> - **No sync step or check.** No session-end step compares the copies.
> - **Drift runs both ways.** Checked 2026-12-16 (`diff -rq`): HANDOVER differs; the repo alone has `mapset/`, `v3fix/`, `v3r3/` and README; the vault alone has `outputs/`. The v4 build code (`Mapping/current-v4/scripts/`) isn't in any repo.

> [!question] Option Rick raised: move the repos into Claude-HQ
> Would remove the cross-folder gap for Claude, but weigh:
> - Claude-HQ is itself a git repo written only by Obsidian Git (Law 10). A repo inside it needs a submodule or a `.gitignore` entry, and Claude couldn't commit to it under Law 10 as written.
> - Code and data (`.npy`, DEMs) in the control vault bloat Obsidian's index and the HQ GitHub repo. Claude-HQ is meant for instructions and state, not code (`CLAUDE.md`: "Code lives in `~/Documents/Repos/`").
> - It doesn't by itself fix the vault/repo double copy: the kit would still be in the Red Maw vault too.

> [!todo] To explore (needs Rick's approval: workflow rules, Law 8; moves, Law 3)
> - [ ] Pick one master per duplicated file set (e.g. repo is master for the audit kit; the vault keeps only what the notes link to, or a pointer).
> - [ ] Or: move the repos into Claude-HQ, with the Law 10 and indexing questions above answered.
> - [ ] Add a rule: an edit to a file with a known twin updates both, or the handover names both paths.
> - [ ] Add a session-end check (`diff -q` on known twins) that flags drift in the log.
> - [ ] Decide whether the v4 build code goes into the repo.
> - [ ] Now: sync HANDOVER (vault → repo) and let Rick commit.

## B014. Explore a nightly scheduled task that runs a missed session-end ritual
- [ ] Fixed
- **Status:** open · **Found:** 2026-12-16 (world-geology) · **Type:** automation, to explore
- **Example:** 2026-12-16, world-geology: the main thread was lost, so a side chat ran the checkpoint. Without that, the state file would have kept saying "next S7" after S7 was done.

> [!info] Idea
> A scheduled task runs late each night. For each project worked on that day whose session-end ritual didn't run, it runs the ritual ([[CLAUDE.md]] "Session end") from that day's records.

> [!example] How it could tell a ritual was missed (to confirm)
> - A daily log `50-logs/YYYY-MM-DD-<slug>.log.md` with chat-start lines today, but no session-end line or `YYYY-MM-DD-HHMM-<slug>.log.md` after the last chat.
> - Or the state file's `updated:` is older than the last log line.
> - Projects with no log today are skipped.

> [!warning] Things to weigh
> - **It wasn't in the chat.** It can only rebuild Now, next steps and blockers from logs, decisions, the board and handovers. Logs would need to be good enough for that, or the ritual should be marked "auto, from logs".
> - **Law 5 (single writer).** Only the project lead rewrites a state file. A scheduled run needs to count as lead, or write a draft for Rick to approve instead.
> - **Unfinished chats.** A chat still open at run time could be cut across. Pick a late hour (e.g. 02:30 Melbourne), or skip projects with a log line in the last few hours.
> - **Reach.** Each run starts in the cloud. It needs the desktop app open and online with Claude-HQ connected, or it can't read or write the vault. If the computer is asleep, the run should fail loudly, not silently.
> - **Inbox and board.** Creating inbox items and closing cards without Rick is riskier than updating state. Limit it to state and log, and leave inbox and board to Rick?
> - **Cost.** One run a night that does nothing when every ritual ran.

> [!todo] To explore (needs Rick's approval: workflow contract, Law 8)
> - [ ] Decide the "missed ritual" test and write it as a script (frontmatter and filenames only, Law 9).
> - [ ] Decide what the auto ritual may write (state and log only, or the full ritual) and how it's marked.
> - [ ] Decide Law 5: treat the scheduled run as lead, or have it write a draft for Rick.
> - [ ] Pick the time and the failure notice (push notification or an `fyi` inbox item).
> - [ ] Trial on world-geology for a week as a dry run (report only), then switch on.

## B015. A monitor chat that runs alongside working chats
- [ ] Fixed
- **Status:** open · **Found:** 2026-12-20 (world-geology) · **Type:** feature request (Rick), to explore and implement
- **Work on together with:** [[#B016. A coordinator agent that runs a multi-step plan]] (Rick, 2026-12-20). One design, one shared progress file.
- **Related:** [[#B009. No command for a quick status update on a project]] · [[#B002. Chat commands aren't reachable from the boot]] · [[#B014. Explore a nightly scheduled task that runs a missed session-end ritual]]
- **Example:** 2026-12-19, world-geology S5c: a build ran for hours. To learn where it was up to, Rick had to message the working chat itself, and the log had no line from the chat until he did.

> [!bug] Gap
> While a chat or its agents work, Rick can only follow or steer them from inside that chat. Nothing sits beside the work to show progress across chats.

> [!info] Request (Rick, 2026-12-20)
> A monitor he switches on when he needs it, in its own chat, next to the work other agents are doing. In order of importance:
> - **Keep track:** what each chat is on, what's done, what's next, what's stuck or waiting on him.
> - **Edit logs:** add or correct log lines.
> - **Tweak work in progress:** pass a change to a chat while it runs.

> [!warning] Things to weigh
> - **Finding out.** A monitor may not be able to see inside another chat. The safe common ground is files in the vault, so it only knows what working chats write down. To check: whether the app lets one chat read or message another.
> - **Working chats must report.** Long jobs need a short progress line at each step (doing, done, next, blocked, time). That also helps after a crash.
> - **Tweaks need a pickup point.** A change only lands when the working chat next looks for one, e.g. a notes file checked between steps. A long single step won't notice until it ends.
> - **Law 5 (single writer).** The monitor doesn't rewrite state files. Log edits need a rule: new lines any time; corrections marked, not silent.
> - **Law 2 and authority.** A working chat has to know a tweak came from Rick, not from another agent.
> - **Cost (Law 9).** Read only progress files and the last log lines, only when Rick asks or on a set interval, and stop when he closes it.

> [!todo] To explore (a new command and workflow need Rick's approval, Law 8)
> - [ ] Check what the app already offers: messages between chats, background task lists, scheduled check-ins.
> - [ ] Pick the on and off commands (e.g. `monitor`, `monitor: <slug>`, `monitor off`) and whether it covers one project or all.
> - [ ] Design the progress file, shared with B016: one per running chat, a few lines, overwritten at each step; decide where it lives and when it's cleared.
> - [ ] Design the tweak file: how Rick's changes are written, picked up, confirmed and closed.
> - [ ] Decide what the monitor may write: log lines and tweak notes only, or more.
> - [ ] Settle it with B009: `status` could be the one-off version of the same view.
> - [ ] Trial read-only on one long world-geology job, then add log edits, then tweaks.

## B016. A coordinator agent that runs a multi-step plan
- [ ] Fixed
- **Status:** open · **Found:** 2026-12-20 (world-geology) · **Type:** feature request (Rick), to explore and implement
- **Work on together with:** [[#B015. A monitor chat that runs alongside working chats]] (Rick, 2026-12-20). One design, one shared progress file.
- **Related:** [[#B009. No command for a quick status update on a project]] · [[#B010. Explore a multi-model setup where Claude hands routine work to free cloud models]] · [[#B006. No clean "continue" without the state file's next steps]]
- **Example:** world-geology S5 runs as a chain of chats (S5a, S5b, S5c, S5d, rebuild, S5e). Rick carries each step over by hand: accept, get a handover, paste it into a new chat.

> [!bug] Gap
> Rick is the coordinator of every multi-step plan. Each step lives in its own chat, so he moves the work along and no single chat holds the whole plan.

> [!info] Request (Rick, 2026-12-20)
> One coordinator oversees a plan from start to finish:
> - it starts a new agent for each step and gives it what it needs;
> - it checks the result against the step's "done when", then starts the next;
> - it is the main agent Rick talks to until every step is done.

> [!warning] Things to weigh
> - **Its own length.** A coordinator that does the work, or reads everything the agents read, becomes as long and costly as one big chat. It should hold the plan, short results and decisions only.
> - **Cost (Law 9).** Each new agent starts cold and reads its files again. Worth it for big steps, wasteful for small ones.
> - **Rick's gates.** It must stop at every ★, at anything irreversible, and at any choice that is his. Agents pass questions up to it; it asks him one at a time.
> - **Laws.** Law 5: it would be the project lead, the only writer of the state file. Law 7: auditors stay separate agents that haven't seen the build, and it passes their findings on unchanged.
> - **Honest results (Law 6).** It shouldn't take an agent's "done" on trust; each step needs a check it can run.
> - **Long jobs and lost chats.** To check: whether agents keep running once the coordinator's reply ends. The plan's progress must be on file, so a new coordinator can pick up after a crash.

> [!todo] To explore (a new command and workflow need Rick's approval, Law 8)
> - [ ] Check what the app offers now: starting agents from a chat, sending them messages, how long they run, choosing a cheaper model per step.
> - [ ] Decide how a plan is written: reuse the spec (stages, ★, "done when") rather than a new format.
> - [ ] Write the step brief and the result an agent returns (e.g. ≤150 words plus links), building on the handover format.
> - [ ] Decide when a step gets its own agent and when the coordinator does it.
> - [ ] Pick the commands (e.g. `coordinate: [[spec]]`, `pause`, `stop`).
> - [ ] Use the progress file designed in B015: the coordinator writes it, the monitor reads it.
> - [ ] Trial on a small plan of 3–4 steps, then compare its tokens and errors with the handover way.

## B017. Split the roles: Inquisitors review whole projects, auditors are project tools
- [ ] Fixed
- **Status:** open · **Found:** 2026-12-20 (world-geology) · **Type:** change to the Order plus a feature request (Rick), to explore and implement
- **Related:** [[#B007. Audit reports filed in `40-order/reports/`, not the project folder]] · [[#B011. Explore moving more of Claude-HQ into scripts to save tokens]] · [[#B016. A coordinator agent that runs a multi-step plan]]
- **Example:** [[science-plausibility.charter]] and [[uniformity.charter]] sit in `40-order/inquisitors/`, but both check one project's product (the height map). Nothing checks how the project itself was run.

> [!bug] Gap
> "Inquisitor" now covers two different jobs. Checking the work is covered; checking how the work was done is not. So the same causes of rework can come back in the next project.

> [!info] Request (Rick, 2026-12-20)
> - **Auditors** are tools inside a project. They check its product: science, naturalness, code quality.
> - **Inquisitors** are top level. They review a whole project once it's complete, perhaps also during it, and report how to do it better next time:
>   - how efficient it was, and whether it could use fewer tokens;
>   - why there were so many revisions;
>   - what caused the mistakes, and how to avoid them;
>   - how well the prompts and the auditors worked.
> - The review is comprehensive. **First run:** world-geology, when the project is done.

> [!warning] Things to weigh
> - **Evidence has to be kept now.** A review at the end can only use what was written down. Logs hold steps and times, not tokens, and may miss failed attempts. Without a few numbers per chat (tokens if the app shows them, rounds, reason for each redo), the token question gets only a rough answer.
> - **Comprehensive against cheap (Law 9).** Reading every chat and file would cost a lot. Start from logs, decisions, handovers and report summaries, then open detail only where rework was heavy.
> - **During or after.** A short check at each ★ could stop a costly habit early; the full review comes at the end.
> - **Independence.** It should be an agent that did none of the work, and it only reports (Law 7).
> - **Findings must land somewhere.** Lessons that stay in a report change nothing. Accepted ones should go into templates, workflows or the laws, with Rick's approval.
> - **What already exists.** The blueprint (§4.6) plans a token-efficiency Inquisitor, and a chief-inquisitor that audits the Order itself. This could absorb or replace both.

> [!todo] To explore (roles, charters and laws need Rick's approval, Law 8; moving files, Law 3)
> - [ ] Agree the two definitions and the names; update blueprint §4.6, `LAWS.md` (Law 7 names Inquisitors) and the templates.
> - [ ] Decide where auditors live (project folder, or the library for reuse) and move the two world-geology charters and rubrics. Do it with B007, which moves their reports. Don't move them mid-project.
> - [ ] Draft the project Inquisitor's charter and rubric: efficiency, causes of rework, prompts and handovers, auditors, decisions made late, tokens.
> - [ ] Decide what each chat must log for it. Not in world-geology: Rick turned down an extra log line there (2026-12-20), so its review works from the existing records.
> - [ ] Decide how accepted lessons reach the next project (e.g. a lessons section in the new-project prompt, B003).
> - [ ] First run on world-geology once its maps are promoted.

## B018. A handover called "ready" had dropped accepted decisions and findings
- [ ] Fixed
- **Status:** open · **Found:** 2026-12-20 (world-geology, S5d chat) · **Type:** debug report, asked for by Rick · **Recurring:** not checked; any handover from a long chat is at risk
- **Related:** [[#B002. Chat commands aren't reachable from the boot]] · [[#B011. Explore moving more of Claude-HQ into scripts to save tokens]] · [[#B016. A coordinator agent that runs a multi-step plan]] · [[#B017. Split the roles: Inquisitors review whole projects, auditors are project tools]]
- **Example:** [[2026-12-20-1515-world-geology-v4r2-s5c2-rebuild.handover]], first version. Repaired the same day: [[world-geology-s5c2-work-order.spec]].

> [!bug] Symptom
> Claude told Rick the handover for the last height-map rebuild was ready. It wasn't. Rick caught it himself, with one question about the wetlands. Without that, the new chat would have started on an incomplete brief.

> [!example] Timeline (Melbourne time)
> | Time | What happened |
> | --- | --- |
> | 14:23–14:30 | Rick accepts every audit finding, including the four big changes, one by one |
> | 15:09 | Rick says near enough is good enough, and asks whether other major issues remain |
> | 15:10 | Claude proposes a shorter fix list. Rick's reply adds the valley above the lake; he never says yes to the cuts |
> | 15:13 | Rick leaves the look of that valley to Claude |
> | 15:16 | Claude writes the cuts into [[world-geology-D032-s5c2-scope-and-stopping-rule]] as "accepted", and says the handover is ready |
> | 15:17 | Rick asks about the wetlands. Claude adds those and checks nothing else |
> | 15:16–15:30 | Rick asks what else is missing. A full check finds the rest |

> [!info] What was wrong (first version against the final work order)
> - **Scope cut without a yes:** river depth and bends (WG-SP-027) and the savanna river and rises (WG-SP-033) were "let go". WG-UN-005, 008, 019 and WG-SP-034 were "only if cheap". Straight valleys went from 28 to 10.
> - **Wetlands:** only the main swamp was left, and only as map drawing. The old-course reedswamp, the three saucers, the marshy plain and the spring strips were gone, though Rick had accepted the swamps at 14:28.
> - **Not enough to build from:** 14 map coordinates against 63 now. No per-finding pass tests against 15 marked ones now; the stage table had only general checks.
> - **Tools nearly lost:** the auditors' test scripts and location lists were only in the chat's temporary workspace. Nothing mentioned them.
> - **Wrong size:** one handover for work that needs six chats.
> - **Errors carried along:** the auditors then found 35 omissions, contradictions and errors in the replacement draft too, including pass tests that didn't fit their own fixes.

> [!info] Root causes
> **Claude's mistakes**
> 1. **Took a reply to one point as a yes to the whole list.** The log at 15:10 even says "not yet confirmed". Six minutes later the decision file said "accepted". This breaks Law 2 (never assume).
> 2. **Wrote from memory, not from a list.** The accepted findings were in two review items and the log. They were never set side by side with the handover.
> 3. **Said "ready" without checking.** Claude checked that the files were saved, not that they were complete, and didn't say so.
> 4. **Patched the symptom.** The wetland question showed that decisions were missing. Claude fixed that one and stopped.
> 5. **Misread "near enough".** Rick was setting how good each fix must be. Claude used it to drop fixes.
>
> **Gaps in how Claude-HQ works**
> 6. **The handover format is for small jobs.** [[world-geology.instructions]] asks for ≤150 words. Nothing covers work that spans several chats.
> 7. **That format wasn't seen.** The chat read the laws, the state and the handover, but not the instructions file (B002). The result was neither short nor complete: about 780 words.
> 8. **No completeness check** exists for handovers, at session end or anywhere else.
> 9. **No step saves working tools** before a chat closes.

> [!question] What isn't certain
> - Claude can't fully see why it left something out. Causes 1, 3 and 4 show in the log and the chat; 2 and 5 are its best explanation.
> - The chat was long, with several rounds of audits. That probably made 2 worse, but wasn't measured.

> [!todo] Proposed fix (needs Rick's approval: workflow contract, Law 8)
> - [ ] **Coverage check before "ready".** List every accepted finding and decision from the review items, decision files and log. Each needs a place, a number or target, a pass test and a chat, or a quoted "no" from Rick. Show him the count, e.g. "21 of 21 covered".
> - [ ] **Cuts need their own yes.** Dropping or weakening anything accepted is a separate question. A reply about something else isn't an answer.
> - [ ] **Two handover types.** One-chat job: the short format, as now. Several chats: a work order (shared rules, tracker, one section per chat), with a short handover pointing to it.
> - [ ] **Save the tools.** Before closing, copy scripts, baselines and lists the next chat needs into the project, then re-run them once from the saved copy.
> - [ ] **Second reader for big handovers.** Someone else compares it with the sources: here the auditors found 35 problems.
> - [ ] **When one gap is found, check everything** before answering.
> - [ ] Optional (B011): a script that lists accepted finding IDs missing from a handover. It helps, but isn't enough: D032 named nearly every ID and was still wrong, because it lacked places and tests and had changed their status.

> [!success] Repaired 2026-12-20
> - The work order covers every accepted finding over six chats, with a tracker. D032 is back to full scope.
> - Test scripts, baselines, locations and zones are saved in `Mapping/drafts/v4r2/scripts/s5d/`. Both test scripts repeated their baselines.
> - **Re-read by both auditors, 16:20 (Rick's yes):** the 35 corrections were nearly all in correctly. They found 15 more text problems, mostly facts sitting in one chat's section but needed in another. All are fixed, and `prep.py` and `tests_science.py` were improved and re-run against the baselines. The auditors haven't read these last edits.
