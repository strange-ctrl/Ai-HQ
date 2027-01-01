---
type: spec
project: claude-hq
status: draft
updated: 2026-11-22
---

# HQ theme spec

A quiet, native-feeling macOS theme for Claude-HQ, with paired day and night palettes. Files: `.obsidian/themes/HQ/theme.css` (522 lines), `manifest.json` (v1.0.0, minAppVersion 1.9.0 for Bases), `contrast-check.py`. Preview: [[claude-hq-theme-preview]].

## Switch it on
1. Settings → Appearance → Themes → **HQ**. If it isn't listed, restart Obsidian.
2. Base color scheme → **Adapt to system**, so it follows macOS Light and Dark automatically.
3. Font size → **16**. Readable line length → **on**.
4. Optional: Translucent window → on. Sidebars let the desktop show through, and the note stays solid.

## Change the accent
In `theme.css`, section 1, edit `--hq-accent: #0A62C9;`. The dark-mode shades are mixed from it automatically. Ask Claude to run `contrast-check.py` afterwards, because a lighter accent can fail AA in light mode. Note: the theme replaces Obsidian's own accent picker, and blue callouts keep the palette blue.

## Palette and contrast (WCAG AA: 4.5:1 text, 3:1 UI)
| Role | Light | Ratio | Dark | Ratio |
| --- | --- | ---: | --- | ---: |
| Note background | `#FFFFFF` | | `#1F2023` | |
| Sidebar / headers / lanes | `#F4F4F6` | | `#18191B` | |
| Code / answer field / zebra | `#F7F7F8` | | `#232428` | |
| Body text | `#1D1D1F` | 16.8 | `#E4E4E7` | 12.8 |
| Muted text | `#55555C` | 7.4 | `#A8A8B0` | 6.9 |
| Faint text (worst surface) | `#6E6E76` | 4.6 | `#8E8E97` | 4.8 |
| Accent text, links | `#0A62C9` | 5.8 | `#78A9E1` | 6.6 |
| White on accent fill | `#0A62C9` | 5.8 | `#2775CF` | 4.6 |
| Accent fill vs page (ticks, focus) | | 5.8 | | 3.5 |
| Control borders (checkbox, inputs) | `#86868F` | 3.3–3.6 | `#73737C` | 3.3–3.8 |
| (recommended) on ticked row | | 4.9 | | 6.1 |
| Status colours (red…pink), incl. callout tints | | 4.8–6.4 | | 5.5–9.3 |
| Hairline dividers (decorative) | `#E2E2E7` | 1.3 | `#323338` | 1.3 |

All 82 checked pairs pass. Hairline dividers are decorative separators, which WCAG 1.4.11 exempts. Anything you click or read meets 3:1 or 4.5:1. One failure was found and fixed during the build: **(recommended)** on a ticked row was 4.38:1 in light mode. The extra tint is now dropped there, giving 4.88:1.

## Type and sizes
- Text and UI: `-apple-system, BlinkMacSystemFont, "SF Pro Text"`. Code: `"SF Mono", Menlo`. No web fonts.
- Body 16px, line height 1.6, line width 36rem (about 70 characters). Headings: H1 1.75em, H2 1.35em, H3 1.15em, H4 1em muted.
- Checkboxes 20px with a hover halo. Focus ring 2px accent. Radii 4, 7 and 10px.
- Antialiased text for Retina. Animations switch off under macOS **Reduce motion**.

## Vault-specific behaviour
- **Inbox:** a ticked option is a chosen answer, so it gets an accent-tinted row and **no strike-through**. Bold text inside options, such as **(recommended)**, shows in the accent colour. Every blockquote (`> Answer:`, `> Changes:`) looks like an input field.
- **Properties:** compact rows. `status`, `decision` and `priority` get an accent edge and a bold label.
- **File explorer:** top-level numbered folders are bold section headers with dividers. `90-archive` is dimmed. Indent guides are on.
- **Tables:** Markdown and Dataview tables get zebra rows, a firm header and tabular numbers. Bases uses fine row dividers instead of zebra rows, because its rows are virtualised.
- **Kanban:** grey lanes with white (or lifted dark) cards, hairline borders, and an accent border on focus.
- **Note-type colours:** dormant classes `hq-inbox`, `hq-state`, `hq-board`, `hq-spec`, `hq-report`, `hq-decision` and `hq-log` draw a short coloured bar above the title. They take effect only if the templates add `cssclasses`, which is pending approval in [[2026-11-22-claude-hq-approve-theme-note-type-colours]].

## Limits
- Sticky table headers stick only where Obsidian doesn't wrap the table in its own scroll box. Elsewhere the header is still visually distinct.
- In translucent mode, sidebar text contrast depends on your wallpaper.
- Checked in Chrome with a mock of Obsidian's markup, not inside Obsidian itself. Use the preview note to confirm.
