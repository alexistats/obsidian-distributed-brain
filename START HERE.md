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
| `70_Resources/` | Templates, AI workflow prompts, setup guides |
| `90_Archive/` | Low-signal notes; never delete, just move here |
| `assets/` | All pasted images and attachments |

---

## First thing to do

**Edit `CLAUDE.md`** — fill in every `[EDIT]` marker. That file is what makes the AI agent useful across sessions. Without it, you'll re-explain your setup every time.

In particular:
1. Rename `30_Domain/` to match your context and update both `CLAUDE.md` and this file
2. Define your tag taxonomy
3. Add any domain-specific routing rules to the routing table

---

## Capture flow

1. Dump anything to `00_Inbox/` — tasks, ideas, notes, links, fragments
2. Each evening, the agent reads the inbox, routes everything, and creates a daily digest
3. Weekly, monthly, and yearly summaries are generated automatically from the daily digests
4. Nothing is ever deleted — processed items move to `90_Archive/`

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

## Structure changes

Any time you add, rename, or remove a folder: **update `CLAUDE.md` and `README.md`**.
Both contain the folder map that agents and humans use to navigate.
