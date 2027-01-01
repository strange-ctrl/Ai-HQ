---
type: spec
project: claude-hq
status: draft
decision: pending
priority: med
updated: 2026-11-22
tags:
  - theme
---

# Heading 1: HQ theme preview

Open this note in both **Light** and **Dark** (Settings → Appearance → Base color scheme), in reading view and in live preview. The `status`, `decision` and `priority` rows above should stand out in Properties. `decision` is here only for the demo.

## Heading 2: Text, links and tags

Body text is 16px with a line height of 1.6, and lines stop at about seventy characters so your eyes don't have to travel far. Here is a link to [[claude-hq.state]], a [[missing-note-example|link to a note that doesn't exist]], an external link to [Obsidian docs](https://docs.obsidian.md), a tag #theme, a ==highlight==, *italic*, **bold** and `inline code`.

### Heading 3: Smaller section

#### Heading 4: Quiet label

A short paragraph under a level-four heading.

---

## Q1. Sample inbox question: which accent colour should HQ use?
- [x] a. Calm blue (current) **(recommended)**
Why: matches macOS and reads well in both modes.
- [ ] b. Graphite grey
- [ ] c. Green
> Answer: blue is fine

## Q2. Sample approval change field
- [ ] approve
- [ ] reject
> Changes:

## Task list
- [ ] Open inbox items
- [x] Theme installed
- [ ] Check the board in dark mode
    - [ ] Nested task with an indent guide

## Table (Markdown)

| Project      | Status  | Progress | Open items |
| ------------ | ------- | -------: | ---------: |
| claude-hq    | active  |       80 |          4 |
| finance-app  | active  |       15 |          1 |
| toolkit      | paused  |      100 |          0 |
| world-geology| active  |        5 |         12 |

## Table (Dataview)

```dataview
TABLE status, progress, now
FROM "20-projects"
WHERE type = "state"
SORT progress DESC
```

## Table (Bases)

![[inbox.base#This project]]

## Callouts

> [!note] Note
> The default callout.

> [!info] Info
> For background.

> [!tip] Tip
> A helpful idea.

> [!success] Success
> Something finished.

> [!question] Question
> Something to ask.

> [!warning] Warning
> Take care here.

> [!danger] Danger
> Something could break.

> [!bug] Bug
> A known problem.

> [!example] Example
> Something to copy.

> [!quote] Quote
> A cited passage.

## Code block

```bash
# All-project scan, frontmatter only
grep -H -E '^(status|now|blocker|needs_me|updated):' 20-projects/*/*.state.md
```

## Kanban

Open [[claude-hq.board]] to check lanes and cards in both modes.
