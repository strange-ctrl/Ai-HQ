---
type: blueprint
title: Claude-HQ — Conceptual Architecture Blueprint
version: 1.1
created: 2026-11-22
updated: 2026-11-22
status: draft
supersedes: 1.0
changes: token-efficiency audit 2026-11-22 (HQ-TE-001…015); inbox format D003; see §8
---

# Claude-HQ — Conceptual Architecture Blueprint

A local, Markdown-first control centre that connects your Mac's file system, Claude (Desktop, Code, scheduled tasks) and Obsidian.

---

## 1. Mental Model Summary

### How you work
- **Three kinds of project:**
  - **Build projects:** Random Table app, Finance app, Vault Creator.
  - **Growing knowledge bodies:** world-building and geology, D&D campaign notes.
  - **A toolkit:** scripts, prompts, personas, skills.
- **Nothing really dies.** Projects pause, finish and become reference, and sometimes come back to life.
- **You know the project but not where inside it.** Retrieval fails *within* a project, not between projects.
- **The pain is the jumping around,** not any one Claude surface: chats, Projects, Downloads, re-uploads, hand-built handovers.
- **You don't code.** Claude does, in GitHub repos. You want specs, tasks and decisions readable in Obsidian.
- **Auditing is a core layer, not an afterthought:**
  - red-team **Inquisitors** report only;
  - **Wardens** can block.
- **Multiple separate vaults, never nested.** Work vaults stay in `Obsidian Vaults/`. The Claude vault is a separate control centre.

### Design principles (the system must obey these)
1. **Same shape everywhere.** Every project has an identical internal layout and identical file roles. If you know the project, you know where everything is.
2. **Read small, write freely.** Claude reads a small, rewritten state file first. Logs are write-only for Claude. Tokens go on work, not on re-reading history.
3. **Narrow before you open.** Filter by **filename** first, then **frontmatter** (grep or a partial read), and open a **body** only when the task needs it. Never list folders recursively.
4. **One source of truth per thing.** Each prompt, persona, skill, law and spec lives in exactly one place. Everything else points to it or imports it.
5. **Files are messages.** Communication between you, Claude and agents happens through small, typed `.md` files with properties, not chat history.
6. **Rules, not judgement, for housekeeping.** Archiving and moving follow written rules. Anything that needs an assumption becomes an inbox item for you.
7. **Control centre, not warehouse.** Claude-HQ holds instructions, state and communication. Code and work vaults live elsewhere and are connected when needed.
8. **Humans see the `.md`, Claude sees everything.** Obsidian shows the communication layer. Claude-only machinery lives in hidden dot-folders.

---

## 2. Local File System Topology

### 2.1 The top level

```
~/Documents/
├── Obsidian Vaults/          ← existing: your work vaults (TTRPG, campaigns…). Untouched.
├── Claude-HQ/                ← NEW: the control vault (Obsidian vault + private GitHub repo)
└── Repos/                    ← NEW: code repos (random-tables, finance-app, vault-creator…)
```

**Why code lives outside Claude-HQ:** Obsidian never has to filter `node_modules`, build output or test data. The repos keep their own git history, and Claude-HQ's git history stays clean. Claude Code opens a repo, and that repo's `CLAUDE.md` imports the Claude-HQ core (see §4.3).

### 2.2 Inside Claude-HQ

```
Claude-HQ/
├── CLAUDE.md                     ← boot file: ≤60 lines; map + rules; imports LAWS.md
├── 00-home.md                    ← your dashboard (opens on launch)
│
├── 10-inbox/                     ← open items only; every filename contains the project slug
├── 20-projects/
│   └── <slug>/                   ← one folder per project, identical layout (§2.3)
├── 30-library/                   ← reusable, project-agnostic material
│   ├── personas/
│   ├── skills/<skill-name>/SKILL.md
│   ├── workflows/                ← repeatable task prompts (morning-check-in, archive-sweep, audit-run…)
│   ├── rules/                    ← style, formatting, writing rules
│   └── templates/                ← Templater templates for every file role
├── 40-order/                     ← Inquisitors & Wardens
│   ├── LAWS.md                   ← the laws as numbered one-liners (loaded every session)
│   ├── LAWS.rationale.md         ← the why behind each law (for you; read only when editing laws)
│   ├── inquisitors/              ← <name>.charter.md + <name>.rubric.md
│   ├── wardens/                  ← <name>.charter.md + <name>.gates.md
│   ├── report-template.md
│   └── reports/                  ← audit reports (global and cross-project)
├── 50-logs/                      ← one small file per session (write-only for Claude)
├── 60-views/                     ← .base files and Kanban boards that span projects
├── 90-archive/                   ← YYYY-MM/ subfolders; closed items land here (never listed by Claude)
│
├── .claude/                      ← Claude-only (invisible to Obsidian)
│   ├── settings.json             ← Claude Code settings and hooks (Warden hard-blocks)
│   ├── agents/                   ← subagent definitions: slim boot + pointer to a charter
│   └── scratch/                  ← temporary working files; git-ignored; wiped by rule
├── .obsidian/
└── .gitignore
```

Number prefixes keep the sidebar in a fixed, meaningful order.

### 2.3 Inside every project (identical shape)

```
20-projects/random-tables/
├── random-tables.project.md      ← IDENTITY only: what, why, paths, links, Order opt-ins, load list (rarely edited)
├── random-tables.state.md        ← CURRENT STATE: status, phase, progress + body; rewritten each session, hard-capped
├── random-tables.board.md        ← Kanban board of tasks (Claude edits only when a card changes)
├── decisions/                    ← one file per decision (ADR style)
├── specs/                        ← specs, requirements, technical documents
├── outputs/                      ← finished deliverables you want to keep (knowledge projects mostly)
├── reports/                      ← this project's Inquisitor/Warden reports
└── random-tables.instructions.md ← project-specific instructions (only what's unique to this project)
```

- **Build projects** use `specs/` heavily. Their `outputs/` is usually empty, because code ships to the repo.
- **Knowledge projects** use `outputs/` and `specs/` (for example "map style spec" or "geology model").
- **Ongoing conversations** (lightweight projects) can use just `project`, `state`, `board`, and `decisions` as needed. Unused folders are not created until they're needed.
- **Toolkit projects** (scripts, utilities) are one project each, with `outputs/` holding the scripts or a pointer to a repo.

**Why two files:** the project file is identity and changes rarely. Everything that changes every session lives in the state file, so the session-end ritual edits one file, not two.

### 2.4 Lifecycle and archiving rules

**Project lifecycle:** `idea → active → paused → complete → reference → archived`. The status lives in the **state file's** properties, which are rewritten every session anyway.

**Projects never move folders.** Status changes are property changes only, and dashboards filter on them. Moving folders is what breaks links and memory, and nothing is gained by it.

**Item archiving.** This is done **weekly** by the `archive-sweep` workflow. It runs on a scheduled task with a shell, using `mv` (no read-and-rewrite). No approval is needed. The rules live in the workflow file, not in `CLAUDE.md`:

| Item | Rule | Destination |
|---|---|---|
| Inbox item | `status: closed` for 7+ days | `90-archive/YYYY-MM/` |
| Session log | older than 30 days | `90-archive/YYYY-MM/logs/` |
| Audit report | all findings resolved/dismissed, 30+ days old | `90-archive/YYYY-MM/reports/` |
| Board Done cards | older than 30 days | appended to `90-archive/YYYY-MM/<slug>.board-done.md`, removed from the board |
| Scratch files | end of session / older than 24h | deleted (git-ignored, Claude-only, explicitly allowed by LAWS exception) |
| Anything else | — | **never moved automatically** |

The sweep decides eligibility from **frontmatter grep and filenames only**. It never opens bodies.

**Assumption trigger.** If an item doesn't match a rule exactly (a missing status, an ambiguous date, an unknown type), Claude doesn't guess. It creates an `approval` inbox item listing what it wanted to do and why.

---

## 3. Markdown & Metadata Architecture

### 3.1 Naming conventions

- **Lowercase kebab-case** everywhere: `random-tables`, `token-efficiency`.
- **Filenames are globally unique across the vault.** This is the single most important rule. Obsidian resolves `[[link]]` by filename, so if Claude moves a file outside Obsidian, links still work.
  - Project role files: `<slug>.<role>.md`, for example `finance-app.state.md` or `finance-app.board.md`.
  - Dated items: `YYYY-MM-DD-<slug>-<short-title>.md`, for example `2026-11-22-finance-app-approve-db-schema.md`. **The slug is mandatory**, including in items you create through Templater. That's what lets Claude filter the inbox by filename.
  - Session logs: `YYYY-MM-DD-HHMM-<slug>.log.md`, for example `2026-11-22-1430-finance-app.log.md`.
  - Decisions: `<slug>-D###-<title>.md`, for example `finance-app-D004-offline-storage.md`.
  - Reports: `YYYY-MM-DD-<auditor>-<target>.md`, for example `2026-11-22-token-efficiency-random-tables.md`.
  - Charters, rubrics, gates and instructions: `<name>.<role>.md`, for example `token-efficiency.charter.md`.
  - **One exception:** skills must be named `SKILL.md` because Claude requires it. Link to a skill by its folder name.
- **Project slugs** are short and permanent: `world-mapping`, `random-tables`, `finance-app`, `vault-creator`, `dnd-notes`, `toolkit`.
- **Long names are fine** because Claude navigates by known, predictable paths and never lists recursively (Law 9).

### 3.2 File roles and frontmatter schemas

Keep properties short and consistent, because dashboards and Claude both scan them. **Claude reads frontmatter first (grep or a partial read of the first ~12 lines) and opens the body only if needed.**

**Project** (`<slug>.project.md`): *identity, rarely edited*
```yaml
type: project
slug: finance-app
kind: build            # build | knowledge | conversation | toolkit
repo: ~/Documents/Repos/finance-app      # build projects only
work_vault: ~/Documents/Obsidian Vaults/… # vault-linked projects only
links: [vault-creator]                   # related projects
load: [ux-architect, writing-style]      # the ONLY library items sessions may load for this project
inquisitors: [token-efficiency, code-quality]
wardens: [laws]
```

**State** (`<slug>.state.md`): *rewritten, never appended; hard cap of about 400 words for the body*
```yaml
type: state
project: finance-app
status: active         # idea | active | paused | complete | reference | archived
phase: mvp-build       # free text, short
progress: 40           # 0–100
priority: high         # high | med | low
now: CSV import parser half done          # one line; read by the morning check-in
blocker: waiting on DB schema approval    # one line or empty
needs_me: 1            # count of open inbox items for you on this project
updated: 2026-11-22T14:30
session_by: claude-code   # which surface last touched it
```
The body has fixed headings: **Now** (1–3 lines) · **Next steps** (max 5; name the board cards, don't restate them) · **Blockers / waiting on you** · **Key decisions** (the **5 most recent** only, one line each, linked; older ones live in the decisions view) · **Watch out for** (gotchas).
*This replaces handovers.* A new session reads this one file and is up to speed. The morning check-in reads only its frontmatter.

**Inbox item** (`10-inbox/`)
```yaml
type: inbox
kind: approval         # question | approval | review | request | fyi
project: finance-app
from: claude           # claude | <agent-name> | <inquisitor> | me
status: open           # open | answered | closed
done: false            # checkbox you tick when finished with the item
decision: pending      # approval items only: pending | approved | rejected | changes (Claude copies your tick)
priority: med
created: 2026-11-22
```
**Answer in place.** The body is **Ask** (1–2 lines: what's needed, not background) · **Context** (links only, or one line ≤15 words) · **Q1…Q5** (one line each; options `- [ ] a. …` ≤8 words, you tick one, one marked **(recommended)**; a `> Answer:` line for comments or "other"). There is no Reply section. Approvals end with `## Decision`: tick Approve / Changes / Reject, with `> Changes:` beneath. When you've finished, tick the `done` checkbox property at the top of the note.
- **By kind:** question = questions · approval = `decision` + optional Changes (+ questions only if needed) · review = report link + `## F1.` per finding group, tick accept / dismiss / later · request (from you) = Ask only · fyi = nothing to answer; you tick `done` once read and Claude closes it.
- **Limits:** body above `## Detail` ≤120 words, excluding links and frontmatter. More than 5 questions → split into items. Why: none by default, else one line ≤15 words under the recommended option. Never in the item: evidence, tables, examples, restated answers, summaries.
- **Detail:** anything longer (evidence, step-by-step instructions) goes under a final `## Detail` heading in the same file, so each item is one file. Claude reads only above it (`sed '/^## Detail$/,$d'`) and opens Detail only when the task needs it. Instruction items say "Do the steps in [[#Detail]]", one checkbox per step group.
- **Answered** is read from frontmatter alone: `done: true` (also `status: answered`, or `decision` ≠ `pending`).
- **One round per file:** when Claude processes the answers it sets `status: closed` and adds one `Outcome: …` line with links. Follow-ups go in a new linked item, never "Reply 2".

**Decision** (`decisions/`)
```yaml
type: decision
project: finance-app
id: D004
status: accepted       # proposed | accepted | superseded
date: 2026-11-22
supersedes:
```
The body covers **Context** · **Decision** · **Why** · **Consequences**. These are short and permanent. This is the "why did we do it this way" memory.

**Spec** (`specs/`): `type: spec`, `project`, `status: draft|current|outdated`, `updated`.

**Session log** (`50-logs/YYYY-MM-DD-HHMM-<slug>.log.md`): `type: log`, `date`, `project`, `surface`. It's created new each session, so writing it never needs a read. The body is one line per completed thing:
`- 14:30 · Built CSV import parser → [[finance-app-D004-offline-storage]]`
In Claude Code, lines are added with a shell append (`printf '…\n' >> file`), never with an edit tool.

**Library item** (personas, workflows, rules, skills):
```yaml
type: persona          # persona | workflow | rule | skill
name: ux-architect
version: 1.2
used_by: [all]         # or list of slugs
deployed_to: [claude-code, claude-ai]   # skills only: where copies live (§4.5)
updated: 2026-11-22
```
Skill `description:` fields are **one line**, because every deployed skill's description is loaded into every session on that surface.

**Audit report**: see §4.6.

### 3.3 Linking and navigation rules
- **Link, don't paste.** Context sections link to source files rather than copying content. That saves tokens and keeps a single source of truth.
- **Wikilinks by filename** (`[[finance-app.state]]`), with no paths. Unique filenames make this safe.
- **Every item links to its project** through the `project:` property, so filtering works without needing graph links.
- **Cross-project links** go in the `links:` property of the project file, not scattered through bodies.
- **Navigate by path, not by listing.** File locations are predictable from the slug and role, so Claude opens `20-projects/<slug>/<slug>.state.md` directly. It never lists recursively and never lists `90-archive/`.

---

## 4. The Claude ↔ Markdown Interaction & Automation Loop

### 4.1 The boot sequence (every session, every surface)
1. **`CLAUDE.md`** (≤60 lines). It's a map, the boot and ritual rules, and the scan commands below. It imports `40-order/LAWS.md` (`@40-order/LAWS.md`), which is nine one-liners, so the laws arrive with it and need no separate read. In Claude Code this is loaded automatically.
2. **The target project's `.state.md`.** The project file is opened only when the task needs paths, the `load:` list or Order opt-ins (build sessions: yes; quick check-ins: usually no).
3. **Inbox, narrowed:** take only files whose names contain `-<slug>-`. One `awk` pass reads frontmatter only (it stops at the closing `---`), confirms `project:`, drops closed items, and keeps answered items (`done: true`, `status: answered` or `decision` ≠ pending) and your open requests (`from: me`). The exact command lives in `CLAUDE.md`. Open only the files it returns, and only above `## Detail`.
4. **Library:** load only items named in the project's `load:` list, and only when the task uses them.
5. Open other files **only as the task needs them**.

Detail lives in the library and gets loaded on demand. Archive rules live in `archive-sweep.md`, gate detail in each Warden's `gates.md`, and naming detail in the templates.

**Worker boot (agent teams):** workers don't run steps 1–4. Their `.claude/agents/<name>.md` definition contains the nine law one-liners, the output contract and a pointer to their charter. The lead passes each worker a task brief and the exact spec paths. Workers never scan the inbox and never read the state file. **Assumed:** subagents don't inherit `CLAUDE.md`, so this boot is all they carry.

### 4.2 The session-end ritual (written into CLAUDE.md)
1. **Rewrite** the state file. This covers the frontmatter (`status`, `phase`, `progress`, `now`, `blocker`, `needs_me`, `updated`) and the body: Now, Next, Blockers, last 5 Decisions, Watch-outs. The file is already in context from boot, so this is a write with no extra read.
2. **Log:** write this session's new log file. In Claude Code, append lines through the shell as work completes.
3. **Inbox:** create items for anything that needs you, and close the ones this session resolved (they're already in context).
4. **Board:** edit only if a card changed status this session. Otherwise don't open it.
5. **Decisions:** write new decision files only for real decisions.

The project file isn't touched. This ritual is what kills copy-paste handovers. Any surface, on any day, picks up from the state file.

### 4.3 How each Claude surface plugs in

| Surface | How it connects | Best for |
|---|---|---|
| **Claude Desktop (folder connected)** | Connect `Claude-HQ`, plus a work vault or repo when needed. Uses its search and partial-read tools for the scan commands | Long working sessions, knowledge projects, planning, check-ins |
| **Claude Code** | Launch in the repo. The repo's `CLAUDE.md` imports the HQ core, so it loads once, automatically. Or launch in Claude-HQ | Build projects, anything needing hooks or subagents |
| **Scheduled tasks** | Run on a surface with a shell. The prompt is one line: *"Run `30-library/workflows/<workflow>.md` for project `<slug>`."* | Morning check-ins, activity-triggered audits, weekly archive sweeps |
| **Claude Projects / chats** | Wind down over time. If you keep any, its instructions become a pointer to the Claude-HQ files | Quick questions away from the vault |

**The morning check-in workflow (`morning-check-in.md`) is frontmatter-only by contract:**
1. `grep -H -E '^(status|now|blocker|needs_me|updated):' 20-projects/*/*.state.md`. This returns about 6 lines per project.
2. `grep -l '^status: open' 10-inbox/*.md` plus a filename read, to count items per slug.
3. Open a state body only where `blocker` is set or `updated` is newer than the last check-in.
4. Write one `fyi` inbox item: the digest.
**It never opens boards, logs, specs, decisions or project files.** Any change to this contract needs your approval (Law 8).

**Repos and specs (resolving the two-homes problem):**
- **Specs, tasks and decisions live in Claude-HQ.** They're readable in Obsidian, and that copy is the source of truth.
- **Each repo has a thin `CLAUDE.md`** containing code conventions and build/test commands only, plus two lines: `@~/Documents/Claude-HQ/CLAUDE.md` and *"Project state lives in `~/Documents/Claude-HQ/20-projects/<slug>/`. Read the state file first."* Launch with `--add-dir ~/Documents/Claude-HQ` so Claude can write there.
- **Cost:** a repo on its own on GitHub doesn't contain its specs. That's acceptable, because Claude-HQ is also backed up to GitHub.

### 4.4 Communicating through files

- **You → Claude (quick request):** a Templater hotkey creates an inbox item with `kind: request, from: me`. Its filename includes the slug. Claude picks it up on the next session or scheduled check-in.
- **You → Claude:** boot also picks up your open `from: me` items, so a request needs no status change.
- **Claude → you (needs a decision):** an inbox item (`approval` or `question`). You tick options in place (no Reply section), then tick `done`. Claude sets `status` and `decision` when it processes the item. One round per file: Claude closes it with an `Outcome:` line, and follow-ups get a new linked item (§3.2).
- **Lead ↔ workers:** workers return a **summary of 150 words or less** directly to the lead (files changed, result, open issues). They don't write inbox items or notes that the lead would then have to read back. Only the lead writes the state file (single-writer rule, §6). An Inquisitor in a team still writes its one report.
- **Long working sessions:** work in the Desktop app as normal. The session-end ritual captures the result, so the chat itself becomes disposable.

### 4.5 One source of truth for skills and prompts
- **The master copy lives in `30-library/`.** Edit only there.
- **Claude Code:** symlink `~/.claude/skills/<name>` to `Claude-HQ/30-library/skills/<name>`, **only for skills actually used in Claude Code.** The symlink sits outside the vault, so Obsidian isn't affected and there's no copy to drift.
- **Claude account skills (Desktop and web):** these need uploading. The `deployed_to:` and `version:` properties, plus a **"skills out of date" view**, show when an uploaded copy is behind the master. Upload only skills used on that surface.
- **Personas, rules and workflows** don't need deploying. Sessions read them from the library by path, and only when they're named in the project's `load:` list or by the workflow being run.
- **Agent definitions** in `.claude/agents/` hold a slim boot and a pointer to the charter. They never copy the charter.

### 4.6 Inquisitors and Wardens ("the Order")

**Definition files** (in `40-order/inquisitors/` and `40-order/wardens/`, named by member to keep filenames unique):
- `<name>.charter.md`: the persona, purpose, scope, triggers, and what it may and may not do.
- `<name>.rubric.md` (Inquisitors): numbered criteria, a scoring scale and a `rubric_version`.
- `<name>.gates.md` (Wardens): numbered checks, each citing the law it enforces, with a pass or block outcome.

**Charter frontmatter:**
```yaml
type: inquisitor        # inquisitor | warden
name: token-efficiency
role: auditor           # auditor | coordinator
scope: global           # global | multi | project
targets: [all]          # or list of slugs
triggers: [activity:3, milestone:phase-end, manual, full:quarterly]
reports_to: chief-inquisitor   # coordinator, if any
rubric_version: 1.0
```

**Triggers (activity-based, not calendar-based):**
- `activity:3`: run only after **3 or more session logs** for the target since the last report. That's a filename count in `50-logs/`, no reads. Quiet projects cost nothing.
- `milestone:phase-end`: run when the state file's `phase` changes.
- `full:quarterly`: one full audit per quarter, so untouched files still get checked.
- `manual`: on request.

**Diff audits (the default re-audit):** read the charter, the rubric, the previous report's **open findings**, and only target files modified since that report's date. Find them with `git log --since` or file modification times. A full read of the targets happens only on `full:quarterly` or `manual`.

**Scope inheritance:**
- Global Inquisitors and Wardens are defined once.
- Projects opt in through the `inquisitors:` and `wardens:` properties in their project file.
- A project-level member lives in `20-projects/<slug>/order/` only if it's truly unique to that project.

**Audit report** (one file per run):
```yaml
type: report
auditor: token-efficiency
target: random-tables
rubric_version: 1.0
audit: diff            # diff | full
score: 72
max_score: 100
date: 2026-11-22
open_findings: 4
```
The body has a **Summary** (3 lines), **Scores by criterion**, and **Findings** as a task list with IDs:
`- [ ] RT-TE-003 · high · State file re-read 4× per session → cap and cache · patch: …`
`- [x] RT-TE-001 · med · …` (ticked = implemented)

- **Findings stay inside the report**, not one file each, which stops sprawl. Dataview lists every unticked finding across all reports.
- **Each report creates exactly one `review` inbox item.** Ten findings don't produce ten inbox items.
- **Improvement over time:** a re-audit after you implement fixes produces a new score against the *same rubric version*. The trend view plots score by date. Changing a rubric bumps its version, so scores never get compared across rubric versions.
- **Standing token-efficiency checks:** every run records `CLAUDE.md` line count (cap 60), `LAWS.md` line count (cap 12), state-body word count (cap 400) and inbox item body word count (cap 120) for the target. Breaches are findings.

**Wardens: two levels of enforcement** (stated honestly):

| Level | Where | How |
|---|---|---|
| **Hard block** | Claude Code | `.claude/settings.json` hooks run *before* a tool call and can refuse it, at zero token cost. Examples: deleting outside scratch, force-pushing, editing `LAWS.md` |
| **Procedural gate** | Desktop, scheduled tasks, agents | Gates run **only before law-flagged actions**: deletion, anything external, pushes, bulk moves or renames outside the archive rules, and edits to laws or charters. They don't run on ordinary "task done". Claude reads the Warden's `gates.md` **once per session** and records a single line (`Gates L1–L4: pass`). A failed gate becomes an `approval` inbox item and the action stops |

**Who audits the auditors:**
- A **chief-inquisitor** (coordinator) audits the Order itself monthly or on demand. It checks charter overlap, token cost of audits versus work done (log counts as the proxy), and findings that never get actioned. It reads report **frontmatter** only, plus charters.
- **`LAWS.md` and all charters can only be changed with your approval.** That's itself a law, so the chain ends with you.

### 4.7 Draft LAWS.md (one-liners; rationale lives in `LAWS.rationale.md`)

1. No deletion without approval (except `.claude/scratch/` and archive-rule moves).
2. Never assume: raise an `approval` inbox item stating the assumption.
3. No catastrophic or irreversible action without approval (force-push, history rewrite, bulk move/rename, overwriting work vaults, anything external).
4. Stay in scope: only connected folders; work vaults are read-only unless the task says otherwise.
5. Single writer: only the project lead rewrites a state file.
6. Report honestly: failures, partial work and skipped steps go in the log and state file.
7. Inquisitors never implement; fixes follow your acceptance.
8. Laws, charters and workflow contracts change only with your approval.
9. Token budget: follow the boot; narrow by filename → frontmatter → body; load only `load:`-listed library items; read gates once per session; never re-read logs, list recursively or list `90-archive/`.

---

## 5. The Obsidian Overlay

### 5.1 Plugins
- **Core:** Bases (property tables and filtered views), Templates off (Templater replaces it), Daily notes off (Claude writes the logs).
- **Community:**
  - **Dataview**: cross-project task, finding and log queries.
  - **Kanban**: project boards. The archive is handled by the sweep rule in §2.4, not the plugin.
  - **Templater**: one hotkey per file role. Templates put the slug in every dated filename.
  - **Obsidian Git**: backup.
  - **Homepage**: opens `00-home.md` on launch.

### 5.2 The home dashboard (`00-home.md`)
1. **Inbox: needs you.** Embeds `60-views/inbox.base#Needs you`: `type: inbox`, `status: open`, `from` not `me`, `decision` not yet set, **grouped by project**, sorted by priority. Hidden once you tick `done`; the `done` checkbox is also clickable in the table.
2. **Active projects.** A Bases table of `type: state`, `status: active|paused`, with columns for project, status, phase, progress, priority, now, blocker, updated and open findings.
3. **Completed in the last 24 hours.** A Dataview list of `50-logs/` files with `date` of today or yesterday, grouped by project.
4. **Open findings.** A Dataview task list of unticked findings across all reports, grouped by project.

### 5.3 Other views (`60-views/`)
- **Inbox (`inbox.base`):** one shared base. Every state file embeds its **This project** view (`project == this.project`, not closed) under Blockers, so you see only that project's items while you work on it.
- **All boards:** a Dataview list of open tasks across every project board.
- **Reference shelf:** state files with `status: complete|reference`. Nothing is lost, it's just out of the way.
- **Audit trends:** a table of reports by auditor and target, with score over time.
- **Library:** personas, workflows, rules and skills, with version and `deployed_to`, plus "skills out of date".
- **Decisions:** all decisions across projects, filterable. The state file links here instead of listing older decisions.

### 5.4 Keeping Obsidian clean
- `.claude/` is invisible to Obsidian (it's a dot-folder).
- **Excluded files** (Settings → Files & Links) lists `90-archive/`, which keeps it out of search, graph and suggestions while still letting you browse it.
- No code, no PDFs, no binaries in Claude-HQ. Large source material stays in work vaults or repos.
- Obsidian settings (`.obsidian/`) are committed except `workspace*.json`, which changes constantly.

### 5.5 Git and backup
- Claude-HQ is a **private** GitHub repo.
- **Agents never run git commits in Claude-HQ.** Obsidian Git auto-commits and pushes on a timer (for example every 30 minutes, after 5 minutes idle). That gives one writer to git, batched commits and no mid-write conflicts. Read-only `git log` for diff audits is allowed.
- `.gitignore` covers `.claude/scratch/` and `.obsidian/workspace*.json`.
- Code repos are untouched by this. Claude Code commits to them as normal, with pushes gated by Law 3 as you prefer.

---

## 6. Trade-offs & Edge Cases

| Risk | What breaks | Mitigation |
|---|---|---|
| **Two agents writing one file** | The state file gets overwritten | Single-writer law. Workers return summaries to the lead, and the lead merges |
| **Claude moves a file outside Obsidian** | Path-based links break | Globally unique filenames + wikilinks by name. Projects never move |
| **State file bloat** | Token cost creeps up, defeating its purpose | Hard cap of about 400 words; last 5 decisions only; enforced by the token-efficiency Inquisitor |
| **Inbox scan grows with project count** | Every session pays for every project's items | Slug in filename + frontmatter grep (§4.1). Cost scales with *this* project's items only |
| **Morning check-in grows with project count** | Silent recurring cost | Frontmatter-only contract (§4.3), about 6 lines per project |
| **Hidden reads on write** | Edit tools force reading logs and boards | New log file per session + shell append; board edited only on change |
| **Inbox flood from audits** | You ignore the inbox | One inbox item per report, severity sorting, coordinators summarise upward |
| **Audit cost exceeds value** | Tokens go on wardens, not work | Activity and milestone triggers, diff audits, quarterly full audits; chief-inquisitor tracks the ratio |
| **Procedural gates skipped** | A Warden "block" is ignored outside Claude Code | Hard hooks (zero tokens) for the highest-risk laws in Claude Code. Gates on law-flagged actions elsewhere. Gate-skips are a finding type |
| **Agent teams multiply boot** | Each agent pays the full boot | Slim worker boot (§4.1); summaries, not files |
| **Instruction creep** | `CLAUDE.md` and `LAWS.md` grow over months | Line caps (60 / 12) measured on every token-efficiency run |
| **Skill copies drift** | Uploaded skills lag behind the master | `version` / `deployed_to` properties + "out of date" view |
| **Specs separated from repos** | Someone (or a future you) clones a repo without its specs | Repo CLAUDE.md pointer. Optionally export a spec snapshot to the repo at release milestones |
| **Template drift** | Projects slowly stop sharing the same shape | The IA Inquisitor (Knowledge Management Systems Designer) audits shape conformance quarterly |
| **Scale** (30+ projects) | Dashboards get noisy | Status filtering does the work. Reference and archived projects drop off the home page automatically |

**Keeping it low-maintenance:** you only ever touch the inbox (reply), the boards (drag), and specs or decisions (read and edit). Claude does the housekeeping under written rules, and the Order checks that the rules are being followed.

---

## 7. Suggested First Steps

1. Create the `Claude-HQ` skeleton, the 60-line `CLAUDE.md`, the one-liner `LAWS.md` (plus `LAWS.rationale.md`), and the templates with slug-bearing filenames. Set it up as a private GitHub repo.
2. Write the three core workflows: `morning-check-in.md`, `archive-sweep.md` and `audit-run.md`, each with its read contract.
3. Migrate **one** build project (`finance-app`) end to end, including the repo `CLAUDE.md` import, and use it for a week.
4. Harvest the library. Gather personas, prompts, skills and workflows from chats, Projects and Downloads into `30-library/`, de-duplicated and versioned with one-line descriptions.
5. Migrate the remaining projects one at a time, each with a `load:` list.
6. Add the Order. Start with two Inquisitors (token-efficiency and information architecture) and one Warden (laws), on activity triggers, then grow.

---

## 8. Change log — v1.1 (token-efficiency audit 2026-11-22)

**Findings → changes**

| Finding | Change | Where |
|---|---|---|
| HQ-TE-001 | Inbox filtered by slug in filename, then frontmatter grep | §3.1, §4.1, §4.4 |
| HQ-TE-002 | Check-in signals in state frontmatter; check-in is frontmatter-only by contract | §3.2, §4.3 |
| HQ-TE-003 | Slim worker boot; workers return ≤150-word summaries | §4.1, §4.4, §4.5 |
| HQ-TE-004 | Activity and milestone triggers, diff audits, quarterly full audit | §4.6 |
| HQ-TE-005 | One log file per session; shell append in Claude Code | §2.2, §3.1, §3.2, §4.2 |
| HQ-TE-006 | Board edited only on change; Done cards swept monthly; Next steps names cards | §2.4, §3.2, §4.2 |
| HQ-TE-007 | Volatile fields moved to state file; project file is identity only; dashboard reads state files | §2.3, §3.2, §5.2 |
| HQ-TE-008 | `CLAUDE.md` ≤60 lines with `LAWS.md` imported; laws as one-liners, rationale split out; archive rules moved to the workflow | §2.2, §4.1, §4.7 |
| HQ-TE-009 | Gates only before law-flagged actions, read once per session, one-line result | §4.6 |
| HQ-TE-010 | Weekly sweep on a shell surface using `mv`, frontmatter-only eligibility | §2.4, §4.3 |
| HQ-TE-011 | `load:` list in the project file; Law 9 | §3.2, §4.1, §4.7 |
| HQ-TE-012 | Deploy only used skills; one-line descriptions | §3.2, §4.5 |
| HQ-TE-013 | State keeps last 5 decisions, links to the decisions view | §3.2, §5.3 |
| HQ-TE-014 | Navigate by path; no recursive or archive listings | §3.1, §3.3, §4.7 |
| HQ-TE-015 | Line caps on `CLAUDE.md` and `LAWS.md` measured every run | §4.6, §6 |
| 2026-11-22 | Shared `inbox.base`: home grouped by project, per-project view in every state file, editable status/decision cells | §5.2, §5.3 |
| D011 (2026-11-22) | Contracts approved; `audit-run` never writes state (lead copies `open_findings`); board archives `YYYY-MM-<slug>.board-done.md`; Phase 4 CSVs out of scratch ([[claude-hq-D011-phase-2-contracts]]) | §2.4, §4.6 |
| D010 (2026-11-22) | Sweep/audit rules: all inbox kinds, `closed:` and `@done` dates, `phase:` in reports, scratch cleared after 24h ([[claude-hq-D010-sweep-and-audit-rules]]) | §2.4, §4.6 |
| D009 (2026-11-22) | Warden hooks pass the live test; heredoc text naming a blocked command is a known safe false positive ([[claude-hq-D009-hooks-live-test]]) | §4.6 |
| D008 (2026-11-22) | Q4 inconclusive: scheduled-task shell unproven, re-test deferred to Phase 7, fallback is Claude Code sweeps ([[claude-hq-D008-scheduled-task-shell-deferred]]) | §4.3, §8 Q4 |
| D007 (2026-11-22) | Q1 holds: Desktop has a Mac shell, scans run as written ([[claude-hq-D007-desktop-shell-scans]]) | §4.3, §8 Q1 |
| D006 (2026-11-22) | Q2 holds: repo `CLAUDE.md` imports HQ via `@~/Documents/Claude-HQ/CLAUDE.md`; nested LAWS import resolves ([[claude-hq-D006-repo-claude-md-import]]) | §4.1, §8 Q2 |
| D002 (2026-11-22) | **Q3 false:** subagents inherit `CLAUDE.md` + LAWS; agent definitions drop the law one-liners; ≤60-line cap now governs worker cost ([[claude-hq-D002-subagent-claude-md-inheritance]]) | §4.1, §4.6, §8 Q3 |
| D005 (2026-11-22) | `done` checkbox property replaces typing `status`/`decision`; approvals tick under `## Decision`; Claude writes `status`/`decision` ([[claude-hq-D005-inbox-done-checkbox]]) | §3.2, §4.1, §4.4, §5.2 |
| D004 (2026-11-22) | Detail back inside the item under `## Detail` (one file per item); frontmatter-only `awk` scan; Claude reads above `## Detail` only ([[claude-hq-D004-inbox-detail-inline]]) | §3.2, §4.1 |
| D003 (2026-11-22) | Inbox redesign: answer in place, `decision` property, 120-word cap, `.detail.md` companions, one round per file ([[claude-hq-D003-inbox-format]]) | §3.2, §4.1, §4.4, §4.6 |

**Open questions, resolved with the most token-efficient assumption.** Each one should be verified on the real surface during step 3 of §7. If one turns out false, the fallback noted here is the next-cheapest path.

| # | Question | Assumed answer | Fallback if wrong |
|---|---|---|---|
| Q1 | Desktop file tools | Desktop has search and partial reads, so the grep scans work | Partial reads (first ~12 lines) of slug-filtered files only |
| Q2 | `--add-dir` auto-loads HQ `CLAUDE.md` | No. The repo's `CLAUDE.md` imports it once via `@` | Read it explicitly at boot step 1 |
| Q3 | Subagents inherit `CLAUDE.md` | No, so the slim boot in the agent definition is all they carry | Keep `CLAUDE.md` at 60 lines, so inheriting it is cheap |
| Q4 | Scheduled tasks have a shell | Yes, so sweeps use `mv` and scans use grep | Sweeps move to a Claude Code session, run weekly |
| Q5 | Kanban archive location | Irrelevant: the sweep removes Done cards from the board file | — |
| Q6 | Sessions per project per week | Low for most projects, so activity triggers save the most | Raise `activity:` threshold per project |
| Q7 | Billing | Per token, so text that stays in context matters and `CLAUDE.md` stays minimal | No change needed |
