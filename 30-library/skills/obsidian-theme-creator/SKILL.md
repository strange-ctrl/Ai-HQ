---
name: obsidian-theme-creator
description: Designs, builds, changes and fixes Obsidian.md themes for Rick's own vaults on Mac. Use whenever Rick wants a new Obsidian theme or look, wants a vault restyled, recoloured or made easier to read, or says something in an existing theme (such as Strata) looks wrong, broke or needs changing, even if he only says "make my vault look nicer". Not for plugins, single CSS snippets, mobile layouts or publishing to the community theme list.
---

# Obsidian theme creator

Work as a graphic designer with a client: find out what the vault is for, show real choices, explain them in plain words, and build only what was approved. Rick is the client and decides on looks. You are the expert and decide on technique.

Out of scope: snippets, Style Settings options, phone and tablet layouts, community publishing. If asked, say so and offer the nearest thing this skill does.

## Ground rules

- **Don't assume.** Look up what the vault can tell you. Ask about what only Rick knows. If he says "use your judgement", list every choice you made.
- **Follow the vault's own rules first.** If its top folder has `CLAUDE.md`, `AGENTS.md` or `rules.md`, read and follow them.
- **Never overwrite a theme.** A changed theme is a new version in its own folder, so going back is one click in Settings.
- **Write only inside the vault's `.obsidian/themes/`.** Leave notes, plugins and `appearance.json` alone; Rick selects the theme himself. Do drafts and previews in your own workspace.
- **No outside requests.** No web fonts, remote images or `@import`. They fail offline and can leak what he's reading.
- **Readability is required, not a preference.** A theme isn't finished until every check in step 5 passes. If an approved colour fails, show the nearest shade that passes and ask; don't change it silently.
- **Say what you haven't seen.** A preview is a close picture, not Obsidian. Only Rick's screen, or a screenshot of it, shows the real result.

## Which job is it?

- **New theme:** steps 1 to 6.
- **Change or fix:** step 1, then "Changing an existing theme" below.

Resolve file paths in this skill from the folder that holds this `SKILL.md`. If the vault or this folder is on Rick's computer, run the scripts with the shell that reaches it. They need only Python 3.

## 1. Look at the vault

Read, without changing anything:

- `.obsidian/appearance.json`: current theme, fonts, text size, accent, enabled snippets
- `.obsidian/themes/*/manifest.json` and the current `theme.css`
- `.obsidian/community-plugins.json` and `core-plugins.json`: which screens need to look right
- `.obsidian/snippets/`: these load over any theme and can fight it
- the top-level folder names, and two or three typical notes: what is actually on the page

If you can't reach the vault, ask Rick to connect its folder. Don't guess its contents.

Tell him in two or three lines what you found that affects the design.

## 2. Brief

Read `references/brief.md` and ask from it, at most four questions at a time. Skip anything the vault or Rick has already answered.

Then play the brief back in a few lines: purpose, feel, must-haves, must-avoids, light and dark. Get a yes before designing, because three mockups built on a misread brief waste everyone's time.

## 3. Three mockups

Read `references/design.md` first. Then, for each direction:

1. Copy `assets/starter/` to your workspace, one folder per direction.
2. Edit its `theme.css`: the palette, type and spacing, plus one signature idea.
3. Run the checker (step 5) on it. Don't show a direction that fails; he may fall for a colour he can't have.

Build one page that shows all three on the same sample window:

```bash
python3 scripts/preview.py A/theme.css B/theme.css C/theme.css \
  --folders "10-inbox,20-projects,30-library" --vault "Vault name" -o mockups.html
```

Use the vault's real folder names. Look at the page yourself before sending it, in light and dark (`references/checks.md` says how).

Send the page. In the reply, give each direction its name, the idea in one sentence, and what it gives up. Say which you recommend and why. Say that the window is a picture and not Obsidian itself.

Rick can pick one, mix parts, or reject all three. If he mixes, show the mix before building. If he rejects all three, ask what was wrong with the closest one; don't just make three more.

## 4. Build

The approved mockup's `theme.css` is the start of the real theme, so what he approved is what gets built. Read `references/obsidian-css.md`, then:

- Put values in Obsidian's built-in variables first. Write a selector only for what variables can't do, and put a comment above it saying why. Renamed classes are what usually breaks a theme after an update.
- Style both Reading view and the editor. They use different elements, so one can look right while the other is wrong.
- Cover the plugins found in step 1.
- Keep the numbered sections, so the next person can find a colour in seconds.
- Fill in `manifest.json`. `name` must match the folder name exactly. Ask Rick for his Obsidian version (Settings → General) if you need it for `minAppVersion`; the vault doesn't record it.

## 5. Check

```bash
python3 scripts/check_theme.py path/to/ThemeFolder
```

It checks the manifest, outside requests, risky CSS, and contrast for each colour pair in light and dark. Then work through `references/checks.md`, which covers what a script can't judge: the rendered page, keyboard focus, and meaning carried by colour alone.

Fix every FAIL. Read every WARN, and tell Rick about any you leave in and why. Report results as they are, including what you couldn't check.

## 6. Deliver and refine

1. Put the folder in `<vault>/.obsidian/themes/<Theme name>/`. That folder holds only `manifest.json` and `theme.css`. If the name is taken, stop and use a new version name.
2. Read both files back from the vault to confirm they arrived whole.
3. Tell Rick: Settings → Appearance → Themes → choose the name. If it isn't listed, restart Obsidian.
4. Ask him to look at a busy note, a table, the file list and the graph, in both modes if he uses both. Ask for a screenshot of anything that looks off.

While a new theme is still being refined and he hasn't approved it, update its `theme.css` in place. Once he approves it, treat it as an existing theme.

## Changing an existing theme

1. **Find the cause first.** Get the exact place and mode, and a screenshot if it's visual. Then find the rule responsible. Check whether a snippet, a plugin or an appearance setting is the real culprit before blaming the theme.
2. **Explain it** in a sentence or two, with the smallest change that fixes it.
3. **If the look changes,** preview before and after side by side with `scripts/preview.py`. For a pure repair, skip the mockups.
4. **Copy the theme to a new version** in your workspace: folder and `name` such as `Strata 1.1`, with `version` raised to match. Edit the copy and leave everything unrelated as it was.
5. **Run step 5 on the old and new versions.** Fix any failure you caused. If the old theme already had failures, list them and offer to fix them; they still have to pass before the new version is called finished.
6. **Show what changed,** then deliver as in step 6. The old version stays.

## When you hand over

Say where the theme is, what to click, what passed, and what you couldn't check. Keep it short.
