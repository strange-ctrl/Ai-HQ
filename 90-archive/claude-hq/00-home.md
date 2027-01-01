---
type: home
---

# Claude-HQ

## 1. Inbox: needs you
Grouped by project. When you've finished an item, tick its `done` box (top of the note, or in this table) and it leaves this list.
![[inbox.base#Needs you]]

## 2. Active projects
State files are found by property, not folder, so campaigns in `ttrpg-campaigns/` show up too.
```base
filters:
  and:
    - type == "state"
    - or:
        - status == "active"
        - status == "paused"
views:
  - type: table
    name: Active projects
    order:
      - project
      - status
      - phase
      - progress
      - priority
      - now
      - blocker
      - needs_me
      - open_findings
      - updated
    sort:
      - property: status
        direction: ASC
      - property: project
        direction: ASC
```
`open_findings` is the number of unresolved audit findings for the project. Each project's lead copies it from the latest audit review item at session end; blank means no audit yet.

## 3. Completed in the last 24 hours
```dataview
LIST rows.file.link
FROM "50-logs"
WHERE type = "log" AND date >= date(today) - dur(1 day)
GROUP BY project
SORT key ASC
```

## 4. Open findings
```dataview
TASK
FROM "40-order/reports" OR "20-projects"
WHERE type = "report" AND !completed
GROUP BY target
```
