---
type: output
project: claude-hq
title: Claude-HQ roadmap
updated: 2026-11-22T21:35
current_phase: phase-3
---

# Claude-HQ roadmap

> [!tip] You are here: **Phase 3, the pilot week** (day 1 of 7)
> Use `finance-app` (Claude Code) and `world-geology` (Claude Desktop) normally until **Sat 29 Nov**, then run the pilot review.
> **Overall:** 3 of 9 phases done <progress value="3" max="9"></progress>

## The plan at a glance

```mermaid
flowchart LR
    P0["0 · Setup"]:::done --> P1["1 · Skeleton & tests"]:::done --> P2["2 · Scripts & workflows"]:::done --> P3["3 · Pilot week<br/>finance-app + world-geology"]:::now
    P3 --> P4["4 · Harvest library"]:::todo --> P5["5 · Migrate projects"]:::todo --> P6["6 · The Order"]:::todo --> P7["7 · Scheduled tasks"]:::todo --> P8["8 · 30-day review"]:::todo
    P3 -.-> L1["Homepage redesign"]:::later
    P5 -.-> L2["User guide"]:::later
    classDef done fill:#9fd8a8,stroke:#2e7d4f,color:#10331f
    classDef now fill:#ffd27a,stroke:#b07800,color:#3a2800,stroke-width:3px
    classDef todo fill:#d9dde3,stroke:#7a8494,color:#1f2630
    classDef later fill:#ffffff,stroke:#7a8494,color:#1f2630,stroke-dasharray:4 3
```

🟩 done · 🟨 you are here · ⬜ to do · dashed boxes = agreed for later

## Timeline

Dates after the pilot are **estimates**. They move when the reviews say so.

```mermaid
gantt
    dateFormat YYYY-MM-DD
    axisFormat %d %b
    todayMarker on
    section Done
    0 · Setup                     :done, p0, 2026-11-22, 1d
    1 · Skeleton & tests          :done, p1, 2026-11-22, 1d
    2 · Scripts & workflows       :done, p2, 2026-11-22, 1d
    section Now
    3 · Pilot week                :active, p3, 2026-11-22, 7d
    Pilot review                  :milestone, m1, 2026-11-29, 0d
    section Next (estimates)
    4 · Harvest library           :p4, 2026-11-30, 4d
    Homepage redesign             :h1, 2026-11-30, 3d
    5 · Migrate 6 projects        :p5, after p4, 14d
    User guide                    :g1, after p5, 3d
    6 · The Order                 :p6, after p5, 5d
    7 · Scheduled tasks           :p7, after p6, 3d
    8 · 30-day review             :milestone, m2, 2027-01-22, 0d
```

## Phase by phase

| # | Phase | Status | What it gives you | Key records |
|---|---|---|---|---|
| 0 | Setup | ✅ Done | Vault, plugins, GitHub backup, Claude Code, project slugs | [[claude-hq-D001-project-slugs]] |
| 1 | Skeleton & tests | ✅ Done | `CLAUDE.md`, laws, templates, 9 projects, safety hooks, inbox format, HQ theme | [[claude-hq-D003-inbox-format]] · [[claude-hq-D006-repo-claude-md-import]] · [[claude-hq-D009-hooks-live-test]] |
| 2 | Scripts & workflows | ✅ Done | `hq-scan`, archive sweep, audit check; morning check-in, sweep and audit workflows | [[claude-hq-D010-sweep-and-audit-rules]] · [[claude-hq-D011-phase-2-contracts]] |
| 3 | Pilot week | 🟨 **Now**, until 29 Nov | Real use of `finance-app` and `world-geology`; pilot notes in the logs | [[world-geology-D001-pilot-setup]] |
| 4 | Harvest library | ⬜ Next | Personas, prompts, scripts and skills gathered into `30-library/`; ideas log | |
| 5 | Migrate projects | ⬜ | `roll-smith` → `guards-wwn` → `red-maw-dnd` → `vault-creator` → `long-ebb` → `toolkit`, one per session | |
| 6 | The Order | ⬜ | Token-efficiency and IA inquisitors, laws warden, first audit score | |
| 7 | Scheduled tasks | ⬜ | Morning check-in, weekly sweep, audit check; re-test Q4 | [[claude-hq-D008-scheduled-task-shell-deferred]] |
| 8 | 30-day review | ⬜ | Tune thresholds, cut what you don't read | |
| — | Homepage redesign | Later | Dashboard built around a week of real data | |
| — | User guide | Later | How to use Claude-HQ day to day | |

## Projects

```mermaid
pie showData
    title 9 projects by Claude-HQ stage
    "Running in Claude-HQ (claude-hq)" : 1
    "Pilot (finance-app, world-geology)" : 2
    "Waiting to migrate (Phase 5)" : 6
```

## This week (pilot)

- [ ] Use `finance-app` with `hq-finance`, and end with the session-end ritual
- [ ] Use `world-geology` in Claude Desktop, and end with the session-end ritual
- [ ] Add the extra Vale documents and wind down the "RMoD Landscape Consultant" Claude Project
- [ ] Say "pilot note: …" whenever something is annoying or slow
- [ ] Sat 29 Nov: run the pilot review in Claude Code in Claude-HQ

## Keeping this page current

Update it when a phase closes: tick the phase in the table, move the 🟨 and `:::now` to the next phase, mark its timeline bar `done`, and update `updated:`, `current_phase:` and the progress bar.
