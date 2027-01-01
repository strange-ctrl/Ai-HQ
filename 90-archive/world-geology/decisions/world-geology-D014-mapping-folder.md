---
type: decision
cssclasses:
  - hq-decision
project: world-geology
id: D014
status: accepted
date: 2026-12-12
supersedes:
---

## Context
`Vale Sources/` had the current v3 rev 3 files loose at its top level, next to the v3.1 draft, the audit kit and one flat archive that mixed four versions.

## Decision
1. **Renamed to `Mapping/`** (Rick, 2026-12-12) and sorted by status and version: `current-v3r3/maps/` and `current-v3r3/dem/`, `drafts/v3.1/`, `audit-kit/` (was `vale13_audit_kit/`, unchanged inside), and `archive/v7/`, `v2/`, `v3r2/`, `v4-draft-2026-12-08/`.
2. File names are unchanged, so wikilinks still resolve. All 122 files were checked by md5 before and after. Nothing was deleted.
3. Path references were updated everywhere in Claude-HQ except `90-archive/`, and in the vault notes, scripts and conversion reports.

## Consequences
- [[world-geology.instructions]] and [[Landscape Notes]] describe the new layout. Where v3.1 goes once approved is still open.
