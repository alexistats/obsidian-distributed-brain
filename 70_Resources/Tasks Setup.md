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
`Task Dashboard.md` (vault root) has prebuilt queries for: Today, Next 7 Days, Overdue, Projects, by Area, Habits.

Open it from Favorites (right-click the file → Add to Favorites).

## Dataview alternative (no plugin)
```dataview
TASK FROM "40_Projects" WHERE !completed
```

## Tips
- Give each area's tasks **one home** — the file named in `CLAUDE.md` → *Agent-maintained task lists*, grouped under `## [Project]` headings. The agent files new tasks there; if the same task also lived in a project note, the two copies would drift apart
- Let queries aggregate across areas — the backlink in query results jumps to the right file
- The agent only appends and reorders tasks; checking them off and rewording them is up to you
