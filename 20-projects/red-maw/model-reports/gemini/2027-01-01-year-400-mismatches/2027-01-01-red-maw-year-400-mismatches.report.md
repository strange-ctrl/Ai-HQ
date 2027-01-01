---
type: model-report
job: 2027-01-01-red-maw-year-400-mismatches
model: Gemini
status: finished
---
# Report: Year 400 mismatches

## Result

No note contains a hard contradiction of Vale History's dates for the drought (397–400), the Tail hold (N4) being alive, or the Great Hold (N1) collapse (~310). The table below lists every clear naming mismatch and every possible timing, scale, or wording mismatch across all three notes.

| Note | Heading | Exact words | What Vale History says | Clear or possible |
| --- | --- | --- | --- | --- |
| `fallen-cleric.md.txt` | In short | `"In 400 he leads the horde that is herding the Vale's people into Brindol to be eaten."` | Vale History doesn't name Brindol (it calls the central city "the port city" at (205, 165)). At the start of year 400, the Vale is hanging on against the drought and caravans are still arriving; no horde is herding people yet. | Possible (timing depends on whether "In 400" means the start of the story or the campaign during 400); clear on name ("Brindol" vs "the port city") |
| `fallen-cleric.md.txt` | His story › The three gnolls | `"They tasted his flesh and blood, and became the first flinds since the old war."` | Flinds were destroyed in the civil war around ~−1300, not in the great war around ~110. | Possible (ambiguous which war "the old war" means) |
| `fallen-cleric.md.txt` | Timeline | `"\| 399–400 \| The three invasion routes are staged \|"` | In 398–399 the savanna goes strangely quiet because gnolls left for the fane, and nobody in the Vale knows why. In 399–400 grain caravans keep coming up through the southern gorge until the story starts. | Possible (staging outside or on the rim fits; staging inside the Vale or across the gorge road clashes with unseen gnolls and open caravans) |
| `fallen-cleric.md.txt` | Who he is in 400 › In the war | `"He isn't present for the Battle of Brindol."` | Calls the city "the port city" (205, 165), not Brindol. | Clear (name only; matches `Brindol` as working/original adventure name) |
| `fallen-cleric.md.txt` | What he has made › The curse | `"The drought began with the blessings he gave after he was taken."` | Ordinary climate continues until ~397; the supernatural drought runs 397–400. (The next sentence in `fallen-cleric.md.txt` clarifies the curse lay hidden until 397.) | Possible (wording only; resolved by the following sentence) |
| `horde.md.txt` | What the horde is | `"It enters the Vale on three fronts: southern, north-western and north-eastern *(Rick)*."` | Doesn't name invasion fronts. In 398–399 the savanna is empty/quiet because gnolls left for the fane (N1, north-east), and in 399–400 caravans still come up through the southern gorge until year 400. | Possible (depends on when the horde actually marches after the story starts) |
| `horde.md.txt` | Force by force / At Brindol | `"In charge at Brindol *(Rick)*"` and heading `At Brindol` | Calls the main city "the port city" (205, 165), not Brindol. | Clear (name only) |
| `army-conversion.md.txt` | Progress | `"The entire horde herds people into Brindol, in the middle of the Vale. No single force has that job."` | Calls the main city "the port city" (205, 165), not Brindol. At the start of year 400, people cluster near the main river and in 21 refugee camps due to drought rather than a horde attack. | Clear on name ("Brindol" vs "the port city"); possible on timing (if read as already underway in 400 rather than after the story begins) |
| `army-conversion.md.txt` | Force 12: unarmed fighters | `"The unarmed fighters are 30 fallen monks of Zuoken at CR 4 (human monk 4), from one of the small monasteries in the hills."` | Humans keep to the Vale floor: homes below ~1,400 m, vines/coffee/terraces up to ~1,900 m; nobody settles higher. | Possible (fits if the monastery sits in low hills below ~1,400 m; mismatches if higher) |
| `army-conversion.md.txt` | Force 19: dragons | `"Skull Gorge Bridge"`, `"The ruins of Rhest"`, `"The Battle of Brindol"` (column: *Appears in the original at*) | Original *Red Hand of Doom* names aren't in Vale History (corresponding places are the fortress town at the gorge (174, 79), Lake City / Swamp city, and the port city). | Possible (explicitly labelled as original adventure locations, not yet mapped to Vale names) |

## What I chose, and why

- Treated **year 400** as the start of the story (when drought caravans are still arriving and the horde hasn't entered yet), per the job instructions.
- Checked all dates, population counts, holds/towns alive or empty, and horde movement timing in all three notes against `Vale History.md.txt`.
- Flagged `"Brindol"` as a clear naming mismatch everywhere it appears as a Vale place name, because Vale History uses `"the port city"`.

## Assumed or ruled out

- Ruled out mismatches between `horde.md.txt` and `army-conversion.md.txt` as Vale History mismatches: `horde.md.txt` explicitly states at the top that `army-conversion.md.txt` supersedes it where forces, numbers, or CRs differ.
- Ruled out Force 19's original *Red Hand of Doom* dragon/location names as factual contradictions, though they are listed in the table as unmapped names.
- Ruled out the dwarven collapse in `fallen-cleric.md.txt`, `horde.md.txt`, and `army-conversion.md.txt` as a mismatch: Vale History confirms N1 (Great Hold) was emptied ~310 by a mine collapse where trapped dwarves starved.
- Ruled out `fallen-cleric.md.txt`'s "born ~346 / mid-fifties in 400" as a mismatch: 400 − 346 = 54.
- Ruled out `fallen-cleric.md.txt`'s Western city description ("hot springs", "shrine built there", "hidden chapel") as a mismatch: Vale History places the Western city near hot springs and says it is only "Partly subdued".

## Uncertain

- **Horde size vs Vale population:** Vale History puts the surviving Vale population in 400 at ~100,100 (down from 122,100 in 397), with 11,100 in the port city. `horde.md.txt` puts the horde at 20,482 (plus 30 fane ghouls) and `army-conversion.md.txt` at 20,467 without undead (plus 483 scavengers). Vale History doesn't state a horde size, so this isn't a direct contradiction, but it means the horde is ~1/5 of the entire surviving Vale population and nearly double the port city's population.
- **430 dwarven ghouls from N1:** Vale History states dwarves peaked at ~30,000 and N1 collapsed ~310, with ~800 dwarves left alive in 400 (all in N4, Tail hold). It gives no casualty count for the N1 collapse, so 430 trapped dwarves is neither confirmed nor contradicted.
- **Ghostlord's phylactery (Force 21):** `army-conversion.md.txt` says the master assassin steals the Ghostlord's phylactery "before the adventure begins", and Force 17 (undead) is set aside. Vale History has no mention of the Ghostlord.
- **Missing towns/holds in the three notes:** None of the three notes mention the Tail hold (N4, still alive in 400), Pass town, Junction town, Pass hold, Central hold, or the abandoned town of 1,700 at (192, 114).

## Anything else useful to the lead

- **Internal cross-note mismatch (not Vale History):** `horde.md.txt` still lists 204 flind sergeants (996 open), 11 dire rhinos, and 22+7 flyers, while `army-conversion.md.txt` lists 1,205 flind sergeants (matching the 2026-12-28 update box in `fallen-cleric.md.txt`), a fiendish siege beast in design, and 21+8 flyers. `horde.md.txt`'s top note already defers to `army-conversion.md.txt`.
- **Tail hold (N4) & fallen monks:** `army-conversion.md.txt` notes Rick may explore the fallen monks of Zuoken as an alternative to *Red Hand of Doom*'s dwarven mission. Worth checking because Vale History specifically keeps **Tail hold (N4)** alive with ~800 dwarves left in year 400.

## Files and exact versions used

- `copies/fallen-cleric.md.txt` — exact copy of `/Users/rsproal/Documents/Obsidian Vaults/The Red Hand to Maw Conversion Workshop/Conversion Notes/fallen-cleric.md` (version `efb6fe0477`, saved `2026-12-28 21:58`)
- `copies/horde.md.txt` — exact copy of `/Users/rsproal/Documents/Obsidian Vaults/The Red Hand to Maw Conversion Workshop/Conversion Notes/horde.md` (version `dcd073c843`, saved `2026-12-29 05:11`)
- `copies/army-conversion.md.txt` — exact copy of `/Users/rsproal/Documents/Obsidian Vaults/The Red Hand to Maw Conversion Workshop/Conversion Notes/army-conversion.md` (version `4c35d504a0`, saved `2026-12-29 05:23`)
- `copies/Vale History.md.txt` — exact copy of `/Users/rsproal/Documents/Obsidian Vaults/The Red Hand to Maw Conversion Workshop/Mapping/Civilisation/Vale History.md` (version `ac1ce95222`, saved `2026-12-28 19:36`)
