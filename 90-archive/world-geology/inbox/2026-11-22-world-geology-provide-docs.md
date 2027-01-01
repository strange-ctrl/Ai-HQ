---
type: inbox
cssclasses:
  - hq-inbox
kind: request
project: world-geology
from: claude
status: closed
done: true
priority: med
created: 2026-11-22
closed: 2026-11-22
---
## Ask
Do the steps in [[#Detail]], then tick `done` at the top.

## Context
[[world-geology.state]] · [[world-geology-D001-pilot-setup]]

## Steps
- [x] A. Add your extra Vale documents to the vault
- [x] B. Download the 3 Claude Project files into the vault
- [x] C. Point the old Claude Project to HQ
> Answer: C done

Outcome: all done. Sources in `Mapping/` (notes, maps, heightmaps, `audit-kit`); persona harvested to [[landscape-consultant]] ([[world-geology-D002-landscape-persona]]), original archived as [[world-geology-landscape-consultant.prompt]]; Claude Project repointed. Inventory in [[world-geology.instructions]]; state in [[world-geology.state]].

## Detail
#### A. Your extra documents
1. Open **Finder**, go to **Documents → Obsidian Vaults → The Red Maw of Doom**.
2. Make a folder named `Vale sources` (right-click → New Folder).
3. Drag your documents into it. Any format is fine (`.md`, `.txt`, `.pdf`, images).

#### B. The 3 Claude Project files
1. On claude.ai, open **Projects → RMoD Landscape Consultant**.
2. In its files panel, download `vale13_heightmap_v1_README.txt`, `vale13_range_heightmap_v2_README.txt` and `vale13_audit_handover.md`.
3. Move them from **Downloads** into the same `Vale sources` folder.

#### C. Wind down the Claude Project (don't delete it yet)
1. In that project, open its **instructions** (Set project instructions / Edit).
2. Select all the text (Cmd+A), delete it, and paste: `This project has moved to Claude-HQ (world-geology). Use Claude Desktop with the Claude-HQ and The Red Maw of Doom folders connected.`
   Why: it becomes a signpost, so the old project isn't used by habit.
3. Save. Write "C done" on the Answer line. We'll decide on archiving it at the 29 Nov review.
