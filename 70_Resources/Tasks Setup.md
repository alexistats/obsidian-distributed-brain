# Tasks Setup

Install the **Tasks** community plugin for cross-note task tracking with due dates, recurrence, and priorities.

## Task syntax

Write tasks anywhere in your vault. Add metadata inline:

```
- [ ] Task description 📅 YYYY-MM-DD              ← due date
- [ ] Task description ⏫ 📅 YYYY-MM-DD            ← high priority
- [ ] Task description ⏬ 📅 YYYY-MM-DD            ← low priority
- [ ] Task description 🛫 YYYY-MM-DD ⏳ YYYY-MM-DD 📅 YYYY-MM-DD  ← start / scheduled / due
- [ ] Task description 🔁 every week               ← recurring
- [ ] Task description 🔁 every Monday             ← recurring specific day
```

Mark done by checking the box — Tasks records the completion date automatically.

## Area tags
Use a small, stable set: `#area/personal` `#area/work` `#area/project` `#area/career` `#area/research`

## Task Dashboard
`Task Dashboard.md` has prebuilt queries for: Today, This Week, Overdue, by Area, Habits.

Open it from Favorites (right-click the file → Add to Favorites).

## Dataview alternative (no plugin)
```dataview
TASK FROM "50_Projects" WHERE !completed
```

## Tips
- Keep tasks in context (the relevant project or daily note) — the backlink in query results jumps to the right place
- Don't centralise all tasks in one file; let queries aggregate them
