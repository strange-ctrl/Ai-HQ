# Obsidian theme CSS: reference

Checked against docs.obsidian.md on 2027-01-01. Obsidian changes, so look a name up if it isn't here or doesn't work: `https://docs.obsidian.md/Reference/CSS+variables/CSS+variables`. On the Mac, Cmd+Option+I opens the inspector, where the Styles panel shows which variable an element uses.

Contents: files · where things go · variables by area · traps · element names

## Files

A theme is a folder in `.obsidian/themes/` with two files:

- `theme.css`
- `manifest.json`: `name`, `version` (x.y.z), `minAppVersion` and `author` are required; `authorUrl` and `fundingUrl` are optional. The folder name must match `name`. Obsidian reads manifest changes only after a restart.

## Where things go

- `body`: anything the same in both modes (fonts, sizes, spacing, corners)
- `.theme-light`, `.theme-dark`: colours
- `:root`: avoid. A value there can't see variables set on `body`.

## Variables by area

`x…y` means the whole series exists.

**Surfaces:** `--background-primary` (note), `--background-primary-alt`, `--background-secondary` (sidebars), `--background-secondary-alt`, `--background-modifier-hover`, `-active-hover`, `-border`, `-border-hover`, `-border-focus`, `-form-field`, `-error`, `-error-hover`, `-success`, `-message`; neutral scale `--color-base-00…100` (00, 05, 10, 20, 25, 30, 35, 40, 50, 60, 70, 100)

**Text:** `--text-normal`, `--text-muted`, `--text-faint`, `--text-accent`, `--text-accent-hover`, `--text-on-accent`, `--text-on-accent-inverted`, `--text-success`, `--text-warning`, `--text-error`, `--text-selection`, `--text-highlight-bg`, `--caret-color`

**Accent and controls:** `--accent-h`, `--accent-s`, `--accent-l`, `--color-accent`, `--color-accent-1`, `--color-accent-2`, `--interactive-normal`, `--interactive-hover`, `--interactive-accent`, `--interactive-accent-hover`

**Named colours:** `--color-red`, `-orange`, `-yellow`, `-green`, `-cyan`, `-blue`, `-purple`, `-pink`, and each with `-rgb` (for example `219, 149, 139`)

**Type:** `--font-interface-theme`, `--font-text-theme`, `--font-monospace-theme`, `--font-ui-smaller`, `-small`, `-medium`, `-large`, `--bold-weight`, `--bold-color`, `--italic-color`, `--line-height-normal`, `--line-height-tight`, `--p-spacing`, `--heading-spacing`. Leave `--font-text-size` alone; it is the reader's setting.

**Headings:** for h1 to h6: `--h1-color`, `-font`, `-line-height`, `-size`, `-style`, `-variant`, `-weight`; also `--heading-formatting`, and for the note title `--inline-title-size`, `--inline-title-weight`

**Links:** `--link-color`, `--link-color-hover`, `--link-decoration`, `--link-decoration-hover`, `--link-decoration-thickness`, `--link-weight`, `--link-external-color`, `--link-external-color-hover`, `--link-external-decoration`, `--link-external-decoration-hover`, `--link-unresolved-color`, `-opacity`, `-filter`, `-decoration-style`, `-decoration-color`

**Tasks:** `--checkbox-size`, `-radius`, `-color`, `-color-hover`, `-border-color`, `-border-color-hover`, `-marker-color`, `-margin-inline-start`; `--checklist-done-color`, `--checklist-done-decoration`

**Code:** `--code-background`, `--code-size`, `--code-white-space`, `--code-normal`, `-comment`, `-function`, `-important`, `-keyword`, `-operator`, `-property`, `-punctuation`, `-string`, `-tag`, `-value`

**Callouts:** `--callout-border-width`, `-border-opacity`, `-padding`, `-radius`, `-blend-mode`, `-title-color`, `-title-padding`, `-title-size`, `-title-weight`, `-content-padding`, `-content-background`; one colour per type, such as `--callout-info`, `--callout-warning`, `--callout-quote`

**Tables:** `--table-background`, `--table-border-color`, `--table-border-width`, `--table-line-height`, `--table-text-size`, `--table-text-color`, `--table-header-background`, `-background-hover`, `-border-width`, `-border-color`, `-font`, `-size`, `-weight`, `-color`, `--table-row-alt-background`, `--table-row-background-hover`, `--table-row-alt-background-hover`, `--table-column-alt-background`, `--table-selection`

**Properties:** `--metadata-background`, `-border-color`, `-border-radius`, `-border-width`, `-gap`, `-padding`, `-divider-color`, `-divider-width`, `-property-padding`, `-property-radius`, `-property-background`, `-property-background-hover`, `-label-width`, `-label-font-size`, `-label-font-weight`, `-label-text-color`, `-input-height`, `-input-text-color`, `-input-font-size`

**File list:** `--nav-item-size`, `-color`, `-color-hover`, `-color-active`, `-color-selected`, `-background-hover`, `-background-active`, `-background-selected`, `-padding`, `-weight`, `-weight-active`; `--nav-indentation-guide-width`, `--nav-indentation-guide-color`, `--nav-collapse-icon-color`, `--nav-heading-color`

**Tabs:** `--tab-container-background`, `--tab-background-active`, `--tab-text-color`, `-active`, `-focused`, `-focused-active`, `-focused-active-current`; `--tab-font-size`, `--tab-font-weight`, `--tab-divider-color`, `--tab-outline-color`, `--tab-outline-width`, `--tab-curve`, `--tab-radius`, `--tab-radius-active`

**Used by the Strata theme, but not looked up in the docs:** tags (`--tag-color`, `--tag-background`, `--tag-size`, `--tag-radius`, `--tag-padding-x`, `--tag-padding-y`, `--tag-border-width`), quotes (`--blockquote-border-thickness`, `--blockquote-border-color`, `--blockquote-background-color`, `--blockquote-color`, `--blockquote-font-style`), window (`--titlebar-background`, `--titlebar-background-focused`, `--ribbon-background`, `--status-bar-background`, `--status-bar-border-color`, `--divider-color`, `--scrollbar-thumb-bg`, `--scrollbar-active-thumb-bg`), shape (`--radius-s`, `-m`, `-l`, `--file-line-width`), and Bases tables (`--bases-table-*`). Confirm one in the docs or inspector if it seems to do nothing.

## Traps

- **`!important`** stops snippets overriding the theme. Raise specificity slightly instead. One fair use: honouring the Mac's Reduce motion setting.
- **Vertical margins in the editor** make the cursor land on the wrong line. Use padding on `.cm-line` and `.HyperMD-*`.
- **`:has()`** is slow, most of all in Canvas. Use it only when nothing else works, and keep it narrow.
- **Named colours need both forms.** Older plugins and some callout code use the `-rgb` version. Set both, to the same colour.
- **Callout colours:** the docs now accept any CSS colour, where a red-green-blue triplet was once expected. Let callouts follow the named colours instead of setting `--callout-info` and the rest directly.
- **Fixing `--interactive-accent` or `--color-accent`** makes the accent picker in Settings do nothing. Ask in the brief, and tell him.
- **Translucent window** (Mac) lets the desktop show through sidebars, so contrast there can't be promised. Leave sidebars solid unless he asks. If he does, keep them mostly opaque and say contrast depends on his wallpaper.
- **Folder rules by name** stop working when a folder is renamed. Colour by position for a fallback, and list the names in one place.
- **Code colours** come from different highlighters in Reading view and the editor, so small differences are normal.
- **Changing text size or weight on hover** makes lines jump. Change colour or background.

## Element names

Confirm with the inspector before relying on one; these are the parts Obsidian may rename.

| Part | Reading view | Editor |
|---|---|---|
| Note text | `.markdown-rendered` | `.markdown-source-view.mod-cm6` |
| Heading 1 | `.markdown-rendered h1` | `.HyperMD-header-1` |
| Link | `.markdown-rendered a` | `.cm-hmd-internal-link`, `.cm-url` |
| Task | `.task-list-item`, `.is-checked` | `.HyperMD-task-line[data-task]` |
| Quote | `.markdown-rendered blockquote` | `.HyperMD-quote` |
| Inline code | `.markdown-rendered :not(pre) > code` | `.cm-inline-code` |

Shared: `.inline-title` (note title), `.metadata-container` and `.metadata-property[data-property-key="status"]` (properties), `.callout[data-callout="info"]`, `.nav-folder-title[data-path="…"]` and `.nav-file-title` (file list), `.workspace-tab-header` (tab), `.workspace-ribbon`, `.status-bar`.
