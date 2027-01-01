---
type: draft
project: hq-care
---
# Red Maw set-up: finished, kept as a record
Created 1 Jan 2027, 15:29. The live versions are in `20-projects/red-maw/`; don't use this one.

## Set-up (run from the Ai HQ folder, add `--yes` after Rick agrees)
```
python3 30-library/scripts/hq.py new-project red-maw --name "Red Maw of Doom campaign" --goal "Turn Red Hand of Doom into Yeenoghu's horde in the Vale (D&D 3.5): convert, test and build in the working vault, then put finished material in the campaign vault and shape its layout." --folders "The Red Hand to Maw Conversion Workshop (working vault, all of it); The Red Maw (campaign vault)" --lead Claude --kind "end point" --milestone "Every horde force decided" --milestone "All new creatures have statistics" --milestone "Campaign vault layout agreed" --milestone "First adventure in the campaign vault" --commands-needed "move to campaign vault, stat block, check notes" --auditors "D&D 3.5 rules checker; continuity checker; expert 3.5 DM (play issues, design, how it works at the table)" --tools "Rick will create them as he goes" --subprojects "none yet" --other-models "Gemini"
```

## Rick's plan for two vaults (his words, 1 Jan)
"I am going to turn that into a working conversion vault, and have a second vault (which I will create shortly) which will be the vault I run the campaign from. My idea would be to do all the conversion, testing, building in the working vault, and once it is ready, i will use claude to put it in the actual campaign vault. This project will also build the structure and layout of the actual campaign vault over time as things are added to it."

## Notes that belong to it
Rick chose: all of `Conversion Notes/`, plus `Mapping/Civilisation/Vale History.md`. Settlement and farming notes stay with world geology. No files move, and labels inside notes don't change without his yes.
Proposed by Claude, not yet agreed: `House Rules/` (3 notes) and `Theme/` too.
Only in the Claude app, not in the vault: Wargame 01 (https://claude.ai/artifact/HbSp6FCgqYiiALm9B5LdyF), Dwarves: player handout (https://claude.ai/artifact/MN1jyJyaxjySNcAXfy3bQT).
Ask Rick: does "Tides of War audit: Phase 1" (https://claude.ai/artifact/SP17CSmweKvHzJvaKZeZkZ) belong here? It tests general mass-battle rules and doesn't mention the campaign.

## Goes in the guide, under "Special to this project"
- Working vault: The Red Hand to Maw Conversion Workshop (until 1 Jan 2027 it was called The Red Maw of Doom, and older notes still say so). Campaign vault: The Red Maw, new and empty on 1 Jan 2027.
- army-conversion is the one to follow for the horde; horde.md is older.
- Use `Conversion Notes/dwarf.md`. The copy in `Claude outputs/` is an older version.
- `Mapping/current-v4r2/` is never edited (geology's standing rule), though the project may write elsewhere in Mapping.

## Commands, draft steps
**move to campaign vault** (`does`: Checks a finished piece with you, then copies it to the campaign vault)
1. Name the piece. List its open points, unconfirmed suggestions and broken links. Stop if any matter, and show Rick.
2. Say where it would go in the campaign vault, and whether players may see it. Wait for his yes.
3. Copy it, leaving out working notes and labels. Never overwrite a file there without his yes.
4. The campaign vault's copy is now the master. With his yes, add one line to the working note saying so.
5. Log it with `hq.py log red-maw`.

**stat block** (`does`: Writes one creature's 3.5 statistics, with sources to check)
1. Take the creature from "Needs creating" in army-conversion, with its CR, rules source and anything Rick decided.
2. Ask only what the notes don't settle and what changes the result.
3. Write the full block, showing the working for hit points, attacks, saves, skills, feats and CR. Mark everything from memory that needs checking in the book.
4. Show Rick. After his yes, save it in the working vault and tick the entry in army-conversion.

**check notes** (`does`: Looks for contradictions between the campaign notes)
1. Ask which notes or topic, unless he said. Otherwise use the notes changed since the last check in the log.
2. List each contradiction: both notes, what each says, which is newer, and which Rick decided.
3. Change nothing. Fix only what he picks, then log the check.
