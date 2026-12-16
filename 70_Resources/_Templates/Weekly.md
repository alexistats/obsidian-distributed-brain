---
type: weekly-review
date: <% tp.date.now("YYYY-[W]WW") %>
---
# Weekly Review — <% tp.date.now("YYYY-[W]WW") %>

## Wins

## New notes added
```dataview
LIST file.link WHERE file.cday >= date(today) - dur(7 days) SORT file.cday desc
```

## Papers read
```dataview
TABLE year, authors
FROM "30_Research/Papers"
WHERE status = "digested" AND file.mtime >= date(today) - dur(7 days)
SORT file.mtime desc
```

## Open questions to chase
```dataview
LIST FROM "20_Concepts" WHERE contains(file.content, "Open questions")
```

## Refiled / cleaned up

## Tasks — this week
```tasks
not done
due before in 7 days
hide backlink
group by due
sort by due
```

## Tasks — overdue
```tasks
not done
due before today
hide backlink
sort by due
```
