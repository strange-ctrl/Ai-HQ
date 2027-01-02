---
type: task
project: hq-dev
title: Write the obsidian-toolkit-review skill
status: open
updated: "2027-01-02 17:20"
---
# Write the obsidian-toolkit-review skill

## Goal
A skill that studies an Obsidian vault, its purpose and how it is used, then recommends plugins, CSS snippets and other changes that would help Rick use it.

## Plan
- [x] 1. Draft the skill in 20-projects/hq-dev/skills/obsidian-toolkit-review/
- [ ] 2. Try it on a real vault and fix what goes wrong
- [ ] 3. Show Rick; move to 30-library/skills after his yes

## Done
- 02 Jan, 17:20 · Drafted SKILL.md, references/judging.md, scripts/scan_vault.py and scripts/plugin_lookup.py. Both scripts tested on the Ai HQ vault and a made-up faulty vault; added --skip because archived notes swamped the counts. The full review (questions, recommendations, findings note) has not been tried yet.

## Next
Get Rick's comments on the draft in 20-projects/hq-dev/skills/obsidian-toolkit-review/. Then follow its SKILL.md start to finish on a vault he picks, and fix what goes wrong.

## Accepted
- A1. Name: obsidian-toolkit-review
- A2. Recommends only; Rick installs and sets up everything himself
- A3. Covers community plugins, CSS snippets, built-in features and settings, templates and properties, and removing things
- A4. Looks at the vault first (settings, structure, sample notes), then asks Rick what it can't tell
- A5. Answers in chat, with the option to record the findings in that vault

## Cut with Rick's yes
