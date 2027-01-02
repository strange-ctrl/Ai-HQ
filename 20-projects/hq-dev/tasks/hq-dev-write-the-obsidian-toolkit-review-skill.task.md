---
type: task
project: hq-dev
title: Write the obsidian-toolkit-review skill
status: finished
updated: "2027-01-02 18:05"
---
# Write the obsidian-toolkit-review skill

## Goal
A skill that studies an Obsidian vault, its purpose and how it is used, then recommends plugins, CSS snippets and other changes that would help Rick use it.

## Plan
- [x] 1. Draft the skill in 20-projects/hq-dev/skills/obsidian-toolkit-review/
- [x] 2. Try it on a real vault and fix what goes wrong
- [x] 3. Show Rick; move to 30-library/skills after his yes

## Done
- 02 Jan, 17:20 · Drafted SKILL.md, references/judging.md, scripts/scan_vault.py and scripts/plugin_lookup.py. Both scripts tested on the Ai HQ vault and a made-up faulty vault; added --skip because archived notes swamped the counts. The full review (questions, recommendations, findings note) has not been tried yet.
- 02 Jan, 17:47 · Trial on the Red Maw Workshop vault, steps 1 to 5: scanned, asked Rick four questions, gave recommendations in chat. Skill changed after it: scan now shows status values, folder sizes and very large files; SKILL.md now says to search Obsidian's changelog for new built-in features.
- 02 Jan, 18:00 · Rick approved the skill, 2 Jan. Moved to 30-library/skills/obsidian-toolkit-review/; files match the draft and both scripts run there. Not tried: step 6, saving the findings note in a vault.
- 02 Jan, 18:05 · Step 6 now tried too: at Rick's request, saved the findings in the Workshop vault as 6 Reference/Toolkit review 2027-01-02.md, all seven recommendations marked undecided.

## Next
Nothing.

## Accepted
- A1. Name: obsidian-toolkit-review
- A2. Recommends only; Rick installs and sets up everything himself
- A3. Covers community plugins, CSS snippets, built-in features and settings, templates and properties, and removing things
- A4. Looks at the vault first (settings, structure, sample notes), then asks Rick what it can't tell
- A5. Answers in chat, with the option to record the findings in that vault

## Cut with Rick's yes
