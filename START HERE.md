
A Git-backed personal knowledge system where AI handles the maintenance you'd never do yourself.

---

## Structure

| Folder          | What it's for                                               |
| --------------- | ----------------------------------------------------------- |
| `00_Inbox/`     | **Everything goes here first.** No sorting at capture time. |
| `10_Log/`       | Agent-generated reviews: daily, weekly, monthly, yearly     |
| `20_Concepts/`  | Durable knowledge — one concept per note, cross-linked      |
| `30_[DOMAIN]/`  | Rename to your context (Research, Engineering, School…)     |
| `40_Projects/`  | One note per project; code lives in external repos          |
| `50_Resources/` | Templates, AI workflow prompts, setup guides                |
| `90_Archive/`   | Low-signal notes; never delete, just move here              |
| `assets/`       | All pasted images and file attachments                      |

---

## Capture flow

**Capture → Inbox. Agent → Organizes.**

1. Any note, thought, or task goes to `00_Inbox/` — use Quick Capture template (mobile-friendly)
2. At end of day, the agent reads the inbox, files everything to the right folder, and extracts tasks
3. The agent generates a daily digest in `10_Log/Daily/` from what it processed
4. Weekly / monthly / yearly reviews are also agent-generated from accumulated notes

You never have to decide "where does this go?" at capture time. That's the agent's job.

---

## Core plugins

Install via **Settings → Community Plugins → Browse:**

- **Obsidian Git** — sync to GitHub between devices
- **Templater** — consistent note creation
- **Periodic Notes** — scaffolding for daily/weekly/monthly notes
- **Dataview** — dynamic queries
- **Tasks** — cross-note task tracking
- **Kanban** — visual boards *(optional)*
- **Zotero Integration** — paper imports *(optional)*

---

## AI setup

1. Edit `CLAUDE.md` at the vault root — fill in every `[EDIT]` marker
2. See `50_Resources/AI Workflows.md` for copy-paste prompts for every workflow
3. Start with end-of-day inbox triage; add other workflows as you need them

---

## Attachments

All pasted images go to `assets/`.
Set this once: **Settings → Files and links → Default location for new attachment