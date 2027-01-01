---
type: findings
audit: 2027-01-01-red-maw-dwarf-player-handout
auditor: continuity-checker
model: Claude Opus 5.6 (claude-opus-5-6)
status: finished
---
# Findings: continuity-checker

Keep this layout exactly; a script reads the heading lines. Example:
`### F1 · must fix · Short title`, then Where, Evidence, Why it matters, Smallest fix, Certainty (sure, likely or unsure).
**must fix:** wrong, or breaks something. **should fix:** works, but causes trouble. **minor:** small or local.

## Findings


### F1 · should fix · Unconfirmed suggestions are stated as fact

**Where:** Handout lines 26–34 (caste names) and 42–46 (names of the groups outside the castes).

**Evidence:**
- dwarf.md line 13: "= Claude's suggestion, not shown as confirmed"; dwarf.md line 68: "= Claude's idea, not confirmed"
- dwarf.md line 74: "Traditional name (suggested)", the heading over all seven caste names. dwarf.md line 94: "Traditional name (suggested)", the heading over Wer Ait, Ait Isem, Ait Afella and Ittu Adrar.
- dwarf.md line 102: "The other translations here are (suggested)". That covers "Without a People", "Of the Name" and "Of the Open Sky". The caste translations are not affected: dwarf.md line 84: "The translations are Rick's".
- The handout gives all of these with no mark, for example handout line 44: "Without a People".

**Why it matters:** Once players have the names, they are hard to change. Neither file records that Rick confirmed them.

**Smallest fix:** Rick confirms the eleven names and three translations, and the label comes off in dwarf.md. The handout then needs no change. Otherwise, hold back whatever he doesn't confirm.

**Certainty:** Sure that the source labels them so. Unsure whether Rick has confirmed them somewhere I wasn't given.

### F2 · should fix · Three kinds of dwarf have no naming rule

**Where:** Handout lines 78–159, against the groups in lines 34, 44 and 46.

**Evidence:**
- There are only two naming sections. handout line 78: "Names of mountain dwarves" and handout line 126: "Names of the Ait Isem".
- Farmers fall outside the first by the handout's own words. handout line 34: "They live outside the mountains".
- Wer Ait are neither. handout line 44: "born into a caste, but left the mountains". Their own names appear inside lineages, but nothing says whether they still give their line of mothers.
- Ait Afella are not covered, though the source has the answer. dwarf.md line 183: "don't record lineages".

**Why it matters:** The handout is for naming a character. A player who picks one of these three groups can't tell which format to use. dwarf.md has no explicit rule for naming a farmer or a casteless dwarf either, so part of this gap is in the source.

**Smallest fix:** Add one line: Ait Afella don't record lineages. Rick adds a few words each for Wer Ait and Wer Afella.

**Certainty:** Sure that the rules are missing. The right rule for Wer Ait and Wer Afella is not in the reference.

### F3 · should fix · Closing line on lineage names contradicts the Amastan example

**Where:** Handout line 159, against lines 149–153.

**Evidence:**
- handout line 159: "The name records, in order, every dwarf who left the mountains to make this family."
- handout line 153: "has a father from another lineage. He takes his mother’s lineage, and nothing is added."
- By handout line 128: "use the names of the casteless dwarves in their lineage", that father's lineage has casteless founders of its own. They are Amastan's ancestors who left the mountains, and his name omits them.
- The source agrees with the example. dwarf.md line 194: "Mother's lineage, unchanged", and dwarf.md line 202: "Nothing is added".

**Why it matters:** The summary line is the one a player will remember, and it is false for any family that married into another lineage. It could lead them to add names the rules leave out.

**Smallest fix:** Change "to make this family" to "and founded or joined this lineage".

**Certainty:** Sure.

### F4 · should fix · The Vale line leaves out how few dwarves are left

**Where:** Handout line 19, and line 34 for the farmers.

**Evidence:**
- All the handout says of the Vale is handout line 19: "In the Vale, the gold is nearly gone and one major hold still works."
- dwarf.md line 117: "there are very few mountain dwarves left"
- dwarf.md line 183: "The Vale's farmers integrated with human society long ago." and dwarf.md line 50: "A few remain in the Vale in 400, with no ties to it."
- None of this is in the DM-only list. dwarf.md line 16: "The Great Hold, the fane, the ghouls and the ideas for play are DM only."
- The source disagrees with itself on when the farmers merged, and says so. dwarf.md line 364: "Rick's new note says long ago; Vale History says ~200–400, up to the present."

**Why it matters:** Any dwarf would know this, and it decides where a character can come from. As written, a player could make a Vale farmer-caste dwarf and expect a working caste around them.

**Smallest fix:** Add to line 19: "Few mountain dwarves are left there, and most of the farmers have joined human society." Give no date, no count and no mention of the Great Hold.

**Certainty:** Sure of the omission. Likely that the reader needs it.

### F5 · should fix · Darkvision is unsettled for lineage dwarves, and the handout doesn't say so

**Where:** Handout line 34 (farmers) and line 45 (Ait Isem).

**Evidence:**
- The only mention of darkvision is handout line 34: "have no darkvision". Nothing is said for Ait Isem.
- dwarf.md line 357: "Whether lineage dwarves have darkvision, and why farmers don't." This is listed as still open.

**Why it matters:** By naming only the farmers as lacking it, the handout implies that every other dwarf has it. That answers an open question by accident, on something a player writes on the character sheet.

**Smallest fix:** Add to the Ait Isem row: "Ask the DM about darkvision."

**Certainty:** Sure that the question is open in the source. Likely that players will read the silence as yes.

### F6 · minor · The mark rule is wrong for the last mother, and the later correction is partial

**Where:** Handout lines 80 and 116.

**Evidence:**
- handout line 80: "The word after each woman tells you about her marriage."
- No example has a word after the last woman. handout line 90: "Izza, Tiziri illis Dassine illis Tafat" has three women and two marks.
- handout line 116: "Your own name never shows your mother’s marriage, but your sister’s children’s names will."
- The example just above it shows a different case: Tafat's marriage appears in the name of Nuna, the child of Tafat's own daughter Izza. For a woman, her own children's names show it too.

**Why it matters:** A player building a name from line 80 will look for a mark after their mother. A player with a female character will take the wrong lesson from line 116.

**Smallest fix:** Line 80: "The word after each woman except the last, your mother, tells you about her marriage." Line 116: "but your children's names will if you are a woman, and so will your sister's children's."

**Certainty:** Sure.

### F7 · minor · Nothing says which founder is named first

**Where:** Handout lines 132 and 137–141.

**Evidence:**
- handout line 132: "joins the two founders", with no order given.
- handout line 141: "Entar is the child of Drolldun and Honfar." It doesn't say who is the mother.
- dwarf.md line 191: "mother aked father (mother first: assumed)"

**Why it matters:** A player starting a new lineage has to guess the order. The source's rule is itself only assumed, so it needs Rick's yes before it is printed.

**Smallest fix:** Once confirmed, change line 132 to "joins the two founders, mother first".

**Certainty:** Sure of the gap. The rule itself is marked as assumed.

### F8 · minor · “One major hold” leaves room for smaller living holds

**Where:** Handout line 19.

**Evidence:**
- handout line 19: "one major hold still works"
- The source disagrees with itself. dwarf.md line 117: "one major hold still operating", but dwarf.md line 22: "only the Tail hold still has dwarves", and dwarf.md line 340: "No living outposts".
- dwarf.md line 354 keeps part of this open: "Whether Hammerfist and the northern outpost are dropped, or become the Tail hold."

**Why it matters:** A player could reasonably say their dwarf comes from a minor Vale hold. Two of the source's statements say there is none.

**Smallest fix:** Rick decides. If the Tail hold is the only one, drop "major".

**Certainty:** Sure that the source's wording differs. I am not picking a winner.

### F9 · minor · “Of” in lineage names is not in the rules or the source

**Where:** Handout lines 139, 145, 151 and 157.

**Evidence:**
- handout line 139: "Entar, of Drolldun aked Honfar". All four Ait Isem examples use "of", and no mountain example does.
- The rules in lines 128–135 never mention it.
- The source writes the lineage without it. dwarf.md line 200: "Drolldun aked Honfar". Its only "of" in a name is a mountain dwarf's everyday form, dwarf.md line 175: "Izza, of Tiziri", marked as suggested.

**Why it matters:** The examples show a format that the written rules don't state, so a player can't tell whether the word is part of the name.

**Smallest fix:** Add to line 128: "They give their own name, then 'of' and the lineage." Or remove "of" from the four examples.

**Certainty:** Sure of the mismatch. Unsure whether it was a deliberate choice.

### F10 · minor · Marrying the dead has lost its limit

**Where:** Handout line 60.

**Evidence:**
- handout line 60: "or with one of them dead"
- dwarf.md line 152: "a dwarf who is only physically dead can still be married. The limit is name death, when no one living ever met them (assumed)."

**Why it matters:** As written, any dead dwarf could be married, however long ago they died. The handout explains name death a few lines later but never makes the link.

**Smallest fix:** After "dead", add "but still remembered by someone living who met them", if Rick confirms the limit.

**Certainty:** Sure that the limit was dropped. The limit itself is marked as assumed.

### F11 · minor · A man who marries out loses his guild and trade, and the handout doesn't say so

**Where:** Handout lines 36 and 58.

**Evidence:**
- handout line 58: "A man takes his wife’s caste." and handout line 36: "which never cross castes". A reader can work out the loss of guild from these, but not the loss of trade.
- dwarf.md line 139: "A grown man who marries out of his caste loses his guild and his trade"
- The source labels this two ways. Line 139 has no label, but dwarf.md line 109: "A man who changes caste by marriage loses his guild (assumed)".

**Why it matters:** It affects the background and craft of any male character who married outside his caste.

**Smallest fix:** Add to line 58: "A grown man who marries out loses his guild and trade." Rick should first settle the label in the source.

**Certainty:** Sure of the omission and the two labels. Unsure that it earns a place in a short handout.

## Attacks that failed


- **Names of mountain dwarves, each worked through.** Izza (three versions), Idir, Nuna and Badis all run oldest mother first. Each mark sits after the right woman and matches the marriage described. Tiziri is Izza's great-grandmother, as stated. Nuna's line is Izza's plus "illis Izza". Nuna and Badis share a first mother.
- **Names of the Ait Isem, each worked through.** Entar, Lunja, Amastan and Tamri follow the aked and yerna rules and match the source's example, whichever sex Entar is. Only the "of" is unexplained (F9).
- **Item name.** *Idir Gatewatcher* is a man's name plus a second name, and matches the source.
- **DM-only secrets, stated outright.** The handout has no mention of the Great Hold, its collapse, the fane, the fallen cleric, ghouls, Yeenoghu, the Tail hold by name, or any idea for play.
- **DM-only secrets, hinted.** The closest are line 60 (marrying the dead) and line 68 (hatred of undeath). Both are customs from the source's society section, outside its DM-only list, and neither points to a place, event or person. The Vale line blames the gold alone and hints at no disaster.
- **Rune stories.** "Faded or changed" (line 76) matches the source and gives away neither the lost rune nor the wrong runes. It doesn't claim that outside runes work, which is still open.
- **Caste table.** Order, translations, roles and every pronunciation match the source, as do the pronunciations of the outside groups and the five name words.
- **Family, property, marriage and the three deaths.** The close-family list, cousins, kin by oldest ancestor, ownership by women, caste by marriage, fostering and widowhood all match, apart from F10 and F11.
- **"Bowed" in the woman's row (line 86) against the husband bowing (line 104).** Not a conflict: the word marks her marriage and describes his move, as in the source.
- **Things left out on purpose.** The special mine warriors, separation, separate material wealth, gods and hold history are missing. I count these as the handout being short, not as faults.
- **Versions.** The SHA-256 of both files begins with the version given in the brief, and both save times match.

## Couldn't check


- Whether Rick has confirmed any item marked *(suggested)* or *(assumed)* since 2026-12-30. Neither file says.
- The claude.ai page linked in the handout's properties (line 7). It was outside the files I was given, so I don't know whether it matches this note, or whether players can open it.
- Vale History, the banned and restricted list, and the other notes that dwarf.md links to. I relied on what dwarf.md says about them.
- The real Berber words behind the names. dwarf.md says that most are from memory.

## Anything I saw beyond the files I was given


None. I opened only this file, the handout and dwarf.md. I saw the names of the two connected folders, but listed no other files in the notes folder.
