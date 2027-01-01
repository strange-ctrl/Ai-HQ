# Checks a script can't finish alone

`scripts/check_theme.py` reads colour pairs from the variables. It can't see colours set by other rules, and it can't judge design. Do these as well.

## 1. Rendered page

Build a preview of the finished theme with `scripts/preview.py`. The page measures the contrast of every piece of text it shows and prints the result under each window. All of them need to pass, in light and dark.

If you have a browser on the command line, get pictures and results without opening anything:

```bash
google-chrome --headless --no-sandbox --virtual-time-budget=4000 \
  --window-size=1500,2600 --screenshot=dark.png "file:///full/path/mockups.html?mode=dark"
google-chrome --headless --no-sandbox --virtual-time-budget=4000 \
  --dump-dom "file:///full/path/mockups.html?mode=light" | grep -o 'data-result="[^"]*"'
```

Look at the pictures. Check for clipped text, uneven spacing, headings that don't rank clearly, and anything that shouts. With no browser, say the picture wasn't checked and ask Rick to look.

## 2. Contrast to meet

WCAG 2.2 level AA:

- text: 4.5 to 1. Apply it to muted and faint text too, because Obsidian uses them for real information.
- checkbox edges, input edges and focus rings: 3 to 1 against what's behind them

Decorative lines are exempt.

## 3. Keyboard focus

There is a visible ring on buttons, inputs, links and list items, and nothing removes it without a replacement. Removing it from the whole note editor is fine, since the cursor shows the place.

## 4. Never colour alone

For each thing that carries meaning, name the second cue:

| Meaning | Second cue |
|---|---|
| Link | underline |
| Link to a note that doesn't exist | dotted or dashed underline |
| Finished task | the tick, or a strike-through |
| Selected file | background shape or weight |
| Heading level | size or weight |
| Callout type | its icon and title |
| Coloured folders | the folder name |

If a meaning has only colour, add a cue.

## 5. Comfort

- "Reduce motion" on the Mac switches off any transitions the theme adds.
- Hovering never moves text.
- Long reading lines stay near 60 to 75 characters.

## 6. In Obsidian itself

Only Rick, or a screenshot from him, can confirm this. Ask about a long note in Reading view and in the editor, a table, tasks, a callout, the file list, search, settings, the graph, and the plugins found in step 1. Until then, say "checked in preview, not yet in Obsidian".
