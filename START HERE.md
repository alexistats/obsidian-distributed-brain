# START HERE

A Git-backed personal knowledge system where AI handles the maintenance you'd never do yourself.

---

## Folder map

| Folder | What it's for |
|---|---|
| `00_Inbox/` | **Everything goes here first.** No sorting at capture time. |
| `10_Log/` | Agent-generated reviews: daily, weekly, monthly, yearly |
| `20_Concepts/` | Durable knowledge — one concept per note, cross-linked |
| `30_Domain/` | **Rename this** to your context (School, Research, Engineering…) |
| `40_Projects/` | One note per project; code stays in external repos |
| `70_Resources/` | Templates, AI workflow prompts, setup guides, agent scripts |
| `90_Archive/` | Processed inbox items and low-signal notes; never delete, just move here |
| `100_Unrouted/` | Notes the agent couldn't place — **review weekly** |
| `assets/` | All pasted images and attachments |

---

## First thing to do

**Edit `CLAUDE.md`** — fill in every `[EDIT]` marker. That file is what makes the AI agent useful across sessions. Without it, you'll re-explain your setup every time.

In particular:
1. Rename `30_Domain/` to match your context and update `CLAUDE.md`, `README.md` and this file
2. Define your tag taxonomy
3. Add any domain-specific routing rules to the routing table (and capture prefixes, if you want them)
4. Point the task-list rules at your task file(s), and set or delete the email address under *Delivery*

---

## Capture flow

1. Dump anything to `00_Inbox/` — tasks, ideas, notes, links, fragments. A permanent file you append to all day (e.g. `Work.md`) works too; the agent empties it each night and ignores it while it's empty
2. Each evening, the agent reads the inbox and any notes you edited elsewhere, routes everything, creates a daily digest, and commits its work
3. Anything it can't place lands in `100_Unrouted/` with a note — review it weekly, and add a routing rule to `CLAUDE.md` when you see a pattern
4. Weekly, monthly, and yearly reviews are generated from the daily digests; missed runs are caught up automatically
5. Nothing is ever deleted — processed items move to `90_Archive/`

---

## Plugins to install

Via **Settings → Community Plugins → Browse:**

- **Obsidian Git** — sync across devices
- **Templater** — note creation from templates
- **Periodic Notes** — daily/weekly/monthly scaffolding
- **Dataview** — dynamic queries
- **Tasks** — cross-note task tracking

---

## Attachments

Set once: **Settings → Files and links → Default location for new attachments → "In the folder specified below"** → `assets`

---

## Protecting hand-written notes

Add `protected: true` to a note's frontmatter and the agent will only ever append a `## Related Concepts` section to it. The `Lecture` template sets this by default.

---

## Structure changes

Any time you add, rename, or remove a folder: **update `CLAUDE.md`, `README.md` and this file**.
All three contain the folder map that agents and humans use to navigate.
