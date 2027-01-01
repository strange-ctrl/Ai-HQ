---
type: decision
project: claude-hq
id: D001
status: accepted
date: 2026-11-22
supersedes:
---

## Context
Claude-HQ needs one permanent slug per project, because filenames, inbox filtering and dashboards all depend on it. The list was proposed from 116 conversations, 7 Claude projects and the exported artefacts, then approved by Rick on 2026-11-22. Approval item: [[2026-11-22-claude-hq-approve-project-slugs]].

## Decision
| slug | kind | status | location |
|---|---|---|---|
| `claude-hq` | build | active | `20-projects/claude-hq/` |
| `roll-smith` | build | active | `20-projects/roll-smith/` |
| `finance-app` | build | active | `20-projects/finance-app/` |
| `vault-creator` | knowledge | paused (guess) | `20-projects/vault-creator/` |
| `world-geology` | knowledge | active | `20-projects/world-geology/` |
| `toolkit` | toolkit | paused (guess) | `20-projects/toolkit/` |
| `long-ebb` | knowledge | active | `20-projects/long-ebb/` |
| `guards-wwn` | knowledge | active | `20-projects/ttrpg-campaigns/guards-wwn/` |
| `red-maw-dnd` | knowledge | active | `20-projects/ttrpg-campaigns/red-maw-dnd/` |

- **Campaign nesting:** campaigns live in `20-projects/ttrpg-campaigns/<slug>/`. `ttrpg-campaigns` is a grouping folder with no slug.
- **Campaign convention:** `<name>-<system>`, e.g. `guards-wwn`, `red-maw-dnd`, `<name>-ose`.
- **Prefix rule:** no slug may equal another slug plus a hyphen.
- Two ideas that aren't projects go in [[ideas]].

## Why
The slugs are short, permanent and recognisable. Nesting the campaigns keeps the sidebar tidy as campaigns multiply. The `<name>-<system>` order sorts campaigns by name. The prefix rule stops the `*-<slug>-*` filename filter from matching another project's files.

## Consequences
- Every path rule and scan must look in both `20-projects/*/` and `20-projects/ttrpg-campaigns/*/` (done in `CLAUDE.md`).
- The blueprint's example slugs (`random-tables`, `dnd-notes`, `world-mapping`) are superseded by this list.
- The `vault-creator` and `toolkit` statuses are guesses and need confirming.
