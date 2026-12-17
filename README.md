# Obsidian Distributed Brain

A Git-backed Obsidian vault template for building a **personal knowledge system with AI assistance**. Based on the [LLM Wiki pattern](https://github.com/karpathy/llm-wiki) by Andrej Karpathy — instead of querying raw notes at question time, an AI agent incrementally builds and maintains a persistent, cross-linked wiki that compounds over time.

> You capture and think. The agent handles the bookkeeping.

---

## What this gives you

- **Inbox-first capture** — dump everything to `00_Inbox/`; an end-of-day agent sorts it automatically
- **Compounding knowledge** — the agent creates and updates concept notes, links ideas across your vault, and keeps MOCs current
- **Periodic reviews** — daily, weekly, monthly, and yearly summaries generated automatically from your notes
- **Git-based sync** — works across desktop, laptop, and phone via GitHub and the Obsidian Git plugin
- **Dataview and Tasks dashboards** — dynamic queries over your notes without leaving Obsidian

---

## Prerequisites

- [Obsidian](https://obsidian.md) (free)
- [Git](https://git-scm.com) + a GitHub account (free private repos)
- An AI assistant that can work with files: [Cowork](https://claude.ai), [Claude Code](https://claude.ai/claude-code), or similar

---

## Quick Start

### 1. Clone or use this template

```bash
git clone https://github.com/YOUR_USERNAME/obsidian-distributed-brain.git
cd obsidian-distributed-brain
```

Or click **Use this template** on GitHub to create your own private copy.

### 2. Open as an Obsidian vault

Obsidian → **Open folder as vault** → select the cloned directory.

### 3. Install plugins

**Settings → Community Plugins → Browse**, install each:

| Plugin | Purpose |
|---|---|
| **Obsidian Git** | Auto-sync between devices via GitHub |
| **Templater** | Fast note creation from templates |
| **Periodic Notes** | Daily / weekly / monthly scaffolding |
| **Dataview** | Dynamic queries over your notes |
| **Tasks** | Cross-note task tracking with due dates |
| **Kanban** | Visual boards *(optional)* |

### 4. Configure Obsidian Git

**Settings → Obsidian Git:**
- Auto pull on startup: **ON**
- Auto commit & push interval: **10–15 min**
- Commit message: `chore(sync): {{date}}`

### 5. Set attachments folder

**Settings → Files and links → Default location for new attachments → "In the folder specified below"** → type `assets`

### 6. Configure Templater

**Settings → Templater → Template folder location** → `70_Resources/_Templates`

### 7. Configure Periodic Notes

- Daily notes folder: `10_Log/Daily` · Template: `70_Resources/_Templates/Daily`
- Weekly notes folder: `10_Log/Weekly` · Template: `70_Resources/_Templates/Weekly`

### 8. Customize `CLAUDE.md`

Open `CLAUDE.md` at the vault root and fill in every `[EDIT]` marker:
- Rename `30_Domain/` to match your context
- Define your tag taxonomy
- Add domain-specific routing rules
- Describe your writing voice (for content generation)
- Point the task-list rules at your task file(s)
- Set an email address under *Delivery* for review drafts, or delete that section

This is the single most important step — it makes every AI session coherent without needing to re-explain your setup.

---

## Folder Structure

```
vault/
├── CLAUDE.md                  ← AI schema: conventions, routing rules, log formats
├── START HERE.md              ← Human orientation
├── Task Dashboard.md          ← Tasks plugin queries (today, this week, overdue…)
│
├── 00_Inbox/                  ← Everything goes here first
├── 10_Log/
│   ├── Daily/                 ← Agent-generated daily digests (YYYY-MM-DD.md)
│   ├── Weekly/                ← Agent-generated weekly reviews (YYYY-[W]WW.md)
│   ├── Monthly/               ← Agent-generated monthly reviews (YYYY-MM.md)
│   └── Yearly/                ← Agent-generated yearly reviews (YYYY.md)
├── 20_Concepts/               ← Durable knowledge; one concept per note
│   └── _MOCs/                 ← Maps of Content (topic index notes)
├── 30_Domain/                 ← Rename to your context (see below)
├── 40_Projects/               ← One note per project; code stays in external repos
├── 70_Resources/
│   ├── _Templates/            ← Templater templates
│   └── scripts/               ← Agent helper scripts (archive_inbox.py)
├── 90_Archive/                ← Processed inbox items; never delete, only move here
├── 100_Unrouted/              ← Notes the agent couldn't place; you review weekly
└── assets/                    ← All attachments (images, PDFs)
```

### Rename `30_Domain/`

This is the only folder you must rename. It holds content specific to your context:

| Your context | Rename to | What goes inside |
|---|---|---|
| Academic / grad school | `30_School/` | Courses, lectures, assignments |
| Engineering team | `30_Engineering/` | Architecture notes, ADRs, team processes |
| Research | `30_Research/` | Papers, literature notes, experiments |
| Freelance / consulting | `30_ClientWork/` | One subfolder per client |
| Personal development | `30_Learning/` | Topics you're studying |
| Health & fitness | `30_Health/` | Workouts, habits, notes |

Add sub-folders freely. Just keep `CLAUDE.md` and `README.md` updated when you do.

---

## How Capture Works

**Everything goes to `00_Inbox/` first.** No decisions at capture time.

Each evening, the daily agent reads the inbox and automatically:
- Routes concepts to `20_Concepts/`
- Routes domain notes to `30_Domain/`
- Routes project notes to `40_Projects/`
- Extracts tasks with due dates (it only appends and reorders — never removes or rewords)
- Files anything ambiguous in `100_Unrouted/` with a note, instead of guessing
- Generates a daily digest in `10_Log/Daily/`
- Archives processed inbox files with `70_Resources/scripts/archive_inbox.py` — nothing is deleted
- Commits its own changes under a separate author, so they're easy to tell apart from yours

The agent also catches notes taken directly in other folders (e.g. a lecture note you wrote on the go) via git diff, so you never have to copy things to the inbox retroactively. It diffs from its last successful run, so a night the computer was off is picked up the next evening, and missing weekly or monthly reviews are backfilled.

Notes you write by hand can be marked `protected: true`; the agent will only append related links to them.

---

## Keeping Structure in Sync

> **Any time you add, rename, or remove a folder: update `CLAUDE.md`, this `README.md` and `START HERE.md`.**

All three contain the folder map that AI agents and humans use to navigate. Stale maps cause misfiled notes. The agent is instructed to do the same if it proposes a structural change.

---

## Multi-Device Sync

| Device | Setup |
|---|---|
| **Desktop** | Obsidian Git — auto-push every 10–15 min |
| **Second computer** | Clone repo, open as vault, same Git settings |
| **Android** | Obsidian Git works natively |
| **iOS** | Install [Working Copy](https://workingcopyapp.com) → connect to GitHub → select as provider in Obsidian Git settings |

Always pull before writing on a new device to avoid conflicts.

---

## AI Workflows

All prompts live in `70_Resources/AI Workflows.md`. Summary:

| Workflow | When | What it does |
|---|---|---|
| **End-of-day triage** | Nightly | Sorts inbox, extracts tasks, files notes, generates daily digest |
| **Weekly review** | Sunday evening | Synthesizes 7 daily digests → weekly note |
| **Monthly review** | 1st of month | Synthesizes weekly notes → monthly note |
| **Yearly review** | January 1st | Synthesizes monthly notes → yearly note |
| **Unrouted review** | Weekly | Proposes destinations and new routing rules for `100_Unrouted/` |
| **Content draft** | On demand | Generates blog post or short-form content from concept notes |
| **Wiki lint** | Quarterly | Finds orphans, gaps, stale pages |

Run the end-of-day triage as a scheduled task in your agent of choice. If it runs in a sandbox that sees the vault through a shared mount (e.g. Claude desktop / Cowork on Windows), read the *Troubleshooting* section at the end of `CLAUDE.md` first — that setup can return stale file contents.

---

## Document Compilation (GitHub Actions)

`.github/workflows/compile-doc.yml` compiles any markdown file to PDF via Pandoc + XeLaTeX on push. Configure the trigger path in the workflow file to match whichever document you want auto-compiled (resume, report, spec, etc.).

---

## Credits

Built on the [LLM Wiki pattern](https://github.com/karpathy/llm-wiki) by Andrej Karpathy. Inspired by Vannevar Bush's Memex (1945) and the Zettelkasten method.
