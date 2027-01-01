---
type: inbox
kind: approval
project: claude-hq
from: claude
status: closed
closed: 2026-11-22
priority: high
created: 2026-11-22
---

## Ask
Approve or edit the slug list below. Answer the Questions first, because several of them could merge, split or rename rows.

## Proposed projects
Source: 116 conversations (2026-10-22 to 2026-11-22), 7 Claude projects, 16 exported artefacts, 29 downloaded artefact files, 5 routines and 6 vault folder names. The export doesn't link conversations to Claude projects, so I clustered on titles, attachment filenames and dates.

| slug | kind | status | name I'd recognise | evidence |
|---|---|---|---|---|
| `random-tables` | build | active | Random Table app (TTRPG Random Table Manager / "Roll Smith") | 8 convs, 11-14 to 11-15. "Section 1 table design", "Learning web dev with Claude", "Dark mode option comparison". Artefacts: *Random Table Manager – UI design* (26 versions), *– Layout options* (32 versions), *Feature List*, *Roll Smith: Market Research*. Files: SPEC.md, HANDOVER-UI.md |
| `finance-app` | build | paused (guess) | Finance app (Household Finance / budgeting app) | 6 convs, 11-11 to 11-12. "Personal finance app build", "Mac personal finance app pivot", "Household budget app planning". Artefacts: *Household Finance App — Build Runbook*, *— Project Plan*, *House Deposit Budgeting App — Feature Spec* |
| `vault-creator` | ? (Q3) | paused (guess) | Vault Creator (OSE rules → Obsidian vault) | 9 convs, 10-29 to 11-06. "Obsidian rules reference", "Obsidian vault update for OSE", "OSE vault linking analysis". Claude projects *OSE Obsidian Set-up* and *OSE Advanced Obsidian Set-up*. Vault folders: OSE Rules Reference, Obsidian-WWN-Markdown-main |
| `world-geology` | knowledge | active | World-building & geology (the Vale) | 18 convs, 10-25 to 11-21. "Gorge elevation map revision", "Valley to savanna delta concept", "Height map from images". Claude project *RMoD Landscape Consultant*. Artefacts: *The Vale: Geography Report*, *Vale to coast — landscape map* |
| `dnd-notes` | knowledge | active | D&D / TTRPG campaign notes (Guards!, Red Maw of Doom) | 4 convs, 10-22 to 11-15. "Music for Guards campaign", "D&D 3.5 campaign adaptation", "Dickensian broadsheet article draft". Artefacts: *Guards! Session 27 Prep*, *The Wickering Lantern — Midday Edition*. Vault folders: Guards!, The Red Maw of Doom |
| `toolkit` | toolkit | paused (guess) | Toolkit (prompt engineer/auditor pipeline, scripts, personas) | 25 convs, 11-06 to 11-08. "Prompt quality audit", "Automating prompt engineering workflow", "Thesaurus prompt audit". Claude projects *Prompt Engineer*, *Prompt Auditor*, *Prompt Instruction Writer*. Artefacts: *Automated Prompt Builder — Build Workflow*, *Prompt Engineer & Prompt Auditor: User Guide* |
| `claude-hq` | ? (Q10) | active | Claude-HQ | 5 convs, 11-21 to 11-22. "Obsidian Claude project system", "Token efficiency fixes", "Phase 0 setup procedure". Files: claude-hq-blueprint.md, handover notes |
| `long-ebb` | knowledge | tentative (Q7) | The Long Ebb (Claude's own weekly world-building) | 1 conv on 11-10, "Claude world-building project setup" (Canon.md, Chronicle.md, The Long Ebb.md). Routine *The Long Ebb — weekly worldbuilding* |

## Library material found
For Phase 4. These go to `30-library/`, not to projects.
- **Persona/instructions:** Prompt Engineer. Lives in its Claude project and prompt-engineer-instructions-v2.md (in "Prompt quality audit").
- **Persona/instructions:** Prompt Auditor. Lives in its Claude project and prompt-auditor-instructions-v2.md.
- **Persona/instructions:** Prompt Instruction Writer. Lives in its Claude project.
- **Persona/system prompt:** Landscape Consultant. Lives in the *RMoD Landscape Consultant* project and landscape-consultant-revised.md.
- **Persona/system prompt:** Novel thesaurus. Lives in thesaurus-prompt-revised.txt and in "Thesaurus …" conversations (11-07 to 11-08).
- **Prompts:** Vault vs Book Verification Prompt.md and Vault Linking Pass Prompt.md. Both are docs in the *OSE Advanced Obsidian Set-up* project.
- **Scripts:** audit.py, autolink.py, build_notes.py, callouts.py, fileclasses2.py. Attached in "Obsidian rules reference".
- **Scripts:** elev.py, elev6.py, maps.py. Attached in Vale map conversations.
- **Theme:** OSE-Reference-theme.zip (Obsidian theme). Attached in "Obsidian OSE theme".
- **Guide:** *Prompt Engineer & Prompt Auditor: User Guide* (artefact page). Also *Claude prompting guide.md* in the starter project.
- **Routines:** *The Long Ebb — weekly worldbuilding*, plus 4 one-off Gmail cleanup routines from 10-29.

## Not a project
36 conversations (12 of them untitled) are one-offs or life admin, such as meal plans, TV fixes, pay questions, gift ideas and Gmail/Drive cleanup. Two artefacts (*Google Drive Cleanup Plan*, *Rick's Christmas List 2026*) also go here. The per-conversation list is in `.claude/scratch/conversation-clusters.csv`.

## Questions
1. **Campaign notes: one project or two?** Guards! and The Red Maw of Doom are separate campaigns. Options: (a) one `dnd-notes` covering both. (b) Rename to `ttrpg-notes`, because Guards!, OSE and WWN aren't all D&D. (c) Split, but the slug rule forbids campaign names, so I'd need generic names from you.

2. **Vale geology: separate or part of a campaign?** The Vale work runs alongside "Red Hand of Doom vale", the *RMoD* consultant and the Red Maw of Doom vault. Options: (a) keep `world-geology` separate. (b) Fold it into the campaign notes project. (c) Keep it separate but call it `world-building`.

3. **Vault Creator kind and scope.** Options: (a) build, meaning the scripts are or should be a GitHub repo. (b) knowledge, meaning the vault itself is the output. Also, does it cover the WWN vault (Obsidian-WWN-Markdown-main), or only OSE?

4. **Random Table app.** Is there a GitHub repo, which would confirm it's a build? Also confirm the slug: (a) `random-tables` (survives a rename). (b) `roll-smith` (current app name).

5. **Finance app scope.** I read the *House Deposit Budgeting App* spec and the *Household Finance App* plan as one project, because of the "pivot" conversation. Is that right? Where does "Loan pre-approval marketplace app" (11-11) go: (a) into `finance-app`, (b) its own project, or (c) not a project? And is the status (d) active or (e) paused?
   
6. **Automated Prompt Builder.** It has a product plan plus "Commercial viability of prompt tool". Options: (a) part of `toolkit`. (b) its own build project, `prompt-builder`.

7. **The Long Ebb.** This is the world-building space you gave Claude, and it has a weekly routine. Options: (a) a project, `long-ebb`. (b) Leave it out of Claude-HQ. (c) Merge it into `world-geology`.
   
8. **Horse racing betting engine** (2 convs on 11-10). Options: (a) not a project. (b) a `conversation` project, such as `betting-engine`.
   
9. **"Ai Operations" vault folder.** I didn't open it. Options: (a) related to `claude-hq` or `toolkit`. (b) a separate project, in which case tell me what it is. (c) work material, so ignore it.

10. **Claude-HQ kind.** It's a git repo of Markdown files. Options: (a) toolkit. (b) knowledge. (c) build. Also, does "Obsidian, GitHub, and Claude" (11-08) belong to it?
   
Answer: Claude-HQ would be a project. Not sure what you mean by the rest of the question. 
   
4. **Life admin.** This covers "Gmail inbox cleanup" (30 msgs + routines), the Drive cleanup plan and "Christmas list gift ideas" (32 msgs). Options: (a) not a project (my default). (b) one `life-admin` conversation project.
   
Answer: not a project.

## Checks
- **Prefix rule (script):** pass. No slug equals another slug plus a hyphen, and this still holds with the alternatives `ttrpg-notes`, `prompt-builder` and `roll-smith` added.
- **Uniqueness (script):** pass, 0 duplicates among 8 slugs.
- **Reserved words (script):** pass. None of inbox, archive, library, order, logs or views is used, and all slugs meet the format rule (1–3 words, lowercase, no versions or dates).

## Reply

1. **Campaign notes: one project or two?** Guards! and The Red Maw of Doom are separate campaigns. Options: (a) one `dnd-notes` covering both. (b) Rename to `ttrpg-notes`, because Guards!, OSE and WWN aren't all D&D. (c) Split, but the slug rule forbids campaign names, so I'd need generic names from you.

Answer: c, but put the campaigns in a dnd-campaigns folder. 

2. **Vale geology: separate or part of a campaign?** The Vale work runs alongside "Red Hand of Doom vale", the *RMoD* consultant and the Red Maw of Doom vault. Options: (a) keep `world-geology` separate. (b) Fold it into the campaign notes project. (c) Keep it separate but call it `world-building`.
   
Answer; a, keep it seperate. 
   
3. **Vault Creator kind and scope.** Options: (a) build, meaning the scripts are or should be a GitHub repo. (b) knowledge, meaning the vault itself is the output. Also, does it cover the WWN vault (Obsidian-WWN-Markdown-main), or only OSE?
   
Answer: b, it covers the WWN vault, and seperately the OSE vault. 
   
4. **Random Table app.** Is there a GitHub repo, which would confirm it's a build? Also confirm the slug: (a) `random-tables` (survives a rename). (b) `roll-smith` (current app name).
   
Answer: There is no github repo yet to confirm it is a build. It is a build. b, roll-smith
   
5. **Finance app scope.** I read the *House Deposit Budgeting App* spec and the *Household Finance App* plan as one project, because of the "pivot" conversation. Is that right? Where does "Loan pre-approval marketplace app" (11-11) go: (a) into `finance-app`, (b) its own project, or (c) not a project? And is the status (d) active or (e) paused?
   
Answer: yes that is correct. loan pre-approval marketplace app is really just an idea, so maybe there needs to be somewhere to log ideas in the claude vault. These are simply ideas that I may have played around with but have not gone anywhere. I may come back to them. 
   
6. **Automated Prompt Builder.** It has a product plan plus "Commercial viability of prompt tool". Options: (a) part of `toolkit`. (b) its own build project, `prompt-builder`.
   
Answer: a, will be turned into skills at some point. 
   
7. **The Long Ebb.** This is the world-building space you gave Claude, and it has a weekly routine. Options: (a) a project, `long-ebb`. (b) Leave it out of Claude-HQ. (c) Merge it into `world-geology`.
   
answer: a.
   
8. **Horse racing betting engine** (2 convs on 11-10). Options: (a) not a project. (b) a `conversation` project, such as `betting-engine`.
   
Answer: this is just an idea. 
   
9. **"Ai Operations" vault folder.** I didn't open it. Options: (a) related to `claude-hq` or `toolkit`. (b) a separate project, in which case tell me what it is. (c) work material, so ignore it.

Answer: Its on old vault, i need to delete it. Ignore it. 
   
3. **Claude-HQ kind.** It's a git repo of Markdown files. Options: (a) toolkit. (b) knowledge. (c) build. Also, does "Obsidian, GitHub, and Claude" (11-08) belong to it?
   
Answer: Claude-HQ would be a project. Not sure what you mean by the rest of the question. 
   
4. **Life admin.** This covers "Gmail inbox cleanup" (30 msgs + routines), the Drive cleanup plan and "Christmas list gift ideas" (32 msgs). Options: (a) not a project (my default). (b) one `life-admin` conversation project.
   
Answer: not a project.
---

## Claude response (2026-11-22)
I've applied your answers. **Settled:** `world-geology` stays separate, the Prompt Builder goes into `toolkit`, `long-ebb` is a project, and life admin and Ai Operations are left out. I've left Ai Operations alone, because sources are read-only for me.

**About old Q10, second part:** I checked "Obsidian, GitHub, and Claude" (11-08). It's a single general question ("how can these work together?"), so it moves to Not a project. No answer needed from you.

### Revised slug list
| slug | kind | status | name I'd recognise | change |
|---|---|---|---|---|
| `roll-smith` | build | active | Random Table app / Roll Smith | renamed from `random-tables`. No repo yet |
| `finance-app` | build | **R2** | Finance app | scope confirmed (one project, after the pivot) |
| `vault-creator` | knowledge | paused (guess) | Vault Creator (WWN + OSE vaults) | kind set. Split? See **R3** |
| `world-geology` | knowledge | active | World-building & geology (the Vale) | confirmed |
| *(campaign 1)* | knowledge | active | Guards! campaign | split from `dnd-notes`. Slug: see **R1** |
| *(campaign 2)* | knowledge | active | Red Maw of Doom campaign | split from `dnd-notes`. Slug: see **R1** |
| `toolkit` | toolkit | paused (guess) | Toolkit, incl. Automated Prompt Builder (future skills) | Prompt Builder merged in |
| `claude-hq` | **R5** | active | Claude-HQ | confirmed as a project |
| `long-ebb` | knowledge | active | The Long Ebb | confirmed |

**Ideas (not projects):** Loan pre-approval marketplace app (11-11), Horse racing betting engine (11-10). Where they go: see **R4**.

### Remaining questions
- **R1. Campaign slugs and the `dnd-campaigns` folder.** You'd like a split with a `dnd-campaigns` folder, but the slug rule bans campaign names that might change. Options: (a) `dnd-guards` + `dnd-red-maw`. (b) `guards` + `red-maw`. (c) Generic names you give me. Then, what is `dnd-campaigns`? (d) A plain grouping folder, `20-projects/dnd-campaigns/<slug>/`, with no slug of its own. (e) A slug of its own, in which case child slugs can't start `dnd-campaigns-` (prefix rule).
- **R2. Finance app status:** (a) active or (b) paused? The last conversation was 11-12.
- **R3. Vault Creator:** your answer said it covers the WWN vault "and separately" the OSE vault. Options: (a) one project, `vault-creator`, with both vaults inside. (b) Two projects, `wwn-vault` + `ose-vault`.
- **R4. Ideas log.** Options: (a) one running note, e.g. `ideas.md` in `30-library/`, one line per idea with date and source conversation. (b) A lightweight `ideas` project (kind: conversation), so each idea can grow into its own folder later. (c) Somewhere else you choose. Note: `ideas` isn't reserved and passes all the slug checks.
- **R5. Claude-HQ kind.** "Kind" is just the type label in the table. Options: (a) toolkit, since it's the system you work through. (b) knowledge, since it's growing Markdown notes. (c) build, since it's a git repo, though it holds no app code.

### Checks (revised)
- **Prefix rule (script):** pass for all 12 combinations of the R1/R3/R4 options. One caveat: under R1(e), child slugs must not begin `dnd-campaigns-`.
- **Uniqueness (script):** pass in every combination.
- **Reserved words (script):** pass. None used, and every slug meets the format rule.

## Reply 2

in regards to r1, what do you think?

r2, active

r3, one vault creator

r4 correct

r5, its a build




---

## Claude response 2 (2026-11-22)

### R1: my recommendation
Use `dnd-guards` and `dnd-red-maw`, and make `dnd-campaigns` a plain grouping folder (`20-projects/dnd-campaigns/<slug>/`) with no slug of its own.
- **Why these names:** a campaign's name is its identity and rarely changes, so a short form of it passes the "stays true over time" test. Generic names like `campaign-1` would tell you nothing a year from now.
- **Why the `dnd-` start:** it keeps both campaigns together in file lists and searches, even outside their folder, such as in inbox and log filenames.
- **Why no slug for the folder:** it can't break the prefix rule, and a third campaign later just becomes `dnd-<name>`.
- **One check:** if Guards! isn't actually run in D&D, `dnd-` would be wrong for it. Tell me, and I'll swap both to `ttrpg-`.

**R4:** I've read "correct" as option (a), one running `ideas.md` note in `30-library/`. Say if you meant (b).

### Final slug list
| slug            | kind      | status         | name I'd recognise                               |
| --------------- | --------- | -------------- | ------------------------------------------------ |
| `roll-smith`    | build     | active         | Random Table app / Roll Smith                    |
| `finance-app`   | build     | active         | Finance app (household budgeting)                |
| `vault-creator` | knowledge | paused (guess) | Vault Creator (WWN + OSE vaults)                 |
| `world-geology` | knowledge | active         | World-building & geology (the Vale)              |
| `guards-wwn`    | knowledge | active         | Guards! campaign (in `ttrpg-campaigns/`)         |
| `red-maw-dnd`   | knowledge | active         | Red Maw of Doom campaign (in `ttrpg-campaigns/`) |
| `toolkit`       | toolkit   | paused (guess) | Toolkit, incl. Automated Prompt Builder          |
| `claude-hq`     | build     | active         | Claude-HQ                                        |
| `long-ebb`      | knowledge | active         | The Long Ebb                                     |

**Ideas log** (`30-library/ideas.md`, created later, not in this task): Loan pre-approval marketplace app (11-11), Horse racing betting engine (11-10).

### Checks (final list, script)
- **Prefix rule:** pass.
- **Uniqueness:** pass, 9 slugs, 0 duplicates.
- **Reserved words:** pass. None used, and every slug meets the format rule.

Reply **"approved"** to lock this list, or give any edits.

**Update after your chat reply (16:24):** the folder is `ttrpg-campaigns/`, Guards! is `guards-wwn`, and Red Maw of Doom is `red-maw-dnd`. **Convention for new campaigns:** `<name>-<system>`, e.g. `<name>-ose`, all inside `20-projects/ttrpg-campaigns/`. The table above now shows these slugs. Checks re-run: prefix, uniqueness and reserved words all pass.

## Reply 3

approved

## Change after approval (2026-11-22 16:32)
You changed the campaign convention to `<name>-<system>`. Renamed `wwn-guards` → `guards-wwn` and `dnd-red-maw` → `red-maw-dnd` in the final list above. Checks re-run: prefix, uniqueness and reserved words all pass.
