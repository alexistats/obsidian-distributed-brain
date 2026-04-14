# Obsidian Brain Template

A Git-backed Obsidian vault template for building a **personal knowledge system with AI assistance**. Based on the [LLM Wiki pattern](https://github.com/karpathy/llm-wiki) — instead of querying raw notes at question time, an AI agent incrementally builds and maintains a persistent, cross-linked wiki that compounds over time.

> You capture and think. The agent handles the bookkeeping.

---

## What this gives you

- **Structured vault** with numbered folders, consistent templates, and a `CLAUDE.md` schema file that AI agents understand
- **Inbox-first capture** — everything goes to `00_Inbox/`; an end-of-day agent sorts it
- **Periodic reviews** — agent generates daily, weekly, monthly, and yearly summaries in `10_Log/`
- **Resume workflow** — paste a job description, the agent tailors your resume from your project notes; GitHub Actions compiles the PDF
- **Dataview dashboards** for tasks, readings, open questions
- **Blog / LinkedIn post drafts** generated from your accumulated concept notes

---

## Prerequisites

- [Obsidian](https://obsidian.md) (free)
- [Git](https://git-scm.com) + a GitHub account (free private repos)
- An AI assistant that can work with files: [Cowork](https://claude.ai), [Claude Code](https://claude.ai/claude-code), or similar

---

## Quick Start

### 1. Clone or download this repo

```bash
git clone https://github.com/YOUR_USERNAME/obsidian-brain.git
cd obsidian-brain
```

Or click **Use this template** on GitHub to create your own private copy.

### 2. Open as an Obsidian vault

Obsidian → **Open folder as vault** → select the cloned directory.

### 3. Install Obsidian plugins

**Settings → Community Plugins → Browse**, install each:

| Plugin | Purpose |
|---|---|
| **Obsidian Git** | Auto-sync between devices via GitHub |
| **Templater** | Fast note creation from templates |
| **Periodic Notes** | Daily / weekly / monthly scaffolding |
| **Dataview** | Dynamic queries over your notes |
| **Tasks** | Cross-note task tracking with due dates |
| **Kanban** | Visual boards for projects or job search |
| **Zotero Integration** | Import papers from Zotero *(optional)* |

### 4. Configure Obsidian Git

**Settings → Community Plugins → Obsidian Git:**
- Auto pull on startup: **ON**
- Auto commit & push interval: **10–15 min**
- Commit message: `chore(sync): {{date}}`

### 5. Set attachments folder

**Settings → Files and links → Default location for new attachments → "In the folder specified below"** → type `assets`

### 6. Configure Templater

**Settings → Templater → Template folder location** → `50_Resources/_Templates`

### 7. Configure Periodic Notes

- Daily notes folder: `10_Log/Daily` · Template: `50_Resources/_Templates/Daily`
- Weekly notes folder: `10_Log/Weekly` · Template: `50_Resources/_Templates/Weekly`

### 8. Edit `CLAUDE.md`

Fill in every `[EDIT]` marker — your domain folder name, resume context, writing voice. This is the single most important file: it makes every AI session coherent without re-explaining your setup.

---

## Folder Structure

```
vault/
├── CLAUDE.md                  ← AI schema: conventions, folder map, workflows
├── START HERE.md              ← Human orientation
│
├── 00_Inbox/                  ← ALL capture goes here first
├── 10_Log/
│   ├── Daily/                 ← Agent-generated daily digests
│   ├── Weekly/                ← Agent-generated weekly reviews
│   ├── Monthly/               ← Agent-generated monthly reviews
│   └── Yearly/                ← Agent-generated yearly reviews
├── 20_Concepts/               ← Durable knowledge; one concept per note
│   └── _MOCs/                 ← Maps of Content (topic index notes)
├── 30_[DOMAIN]/               ← Rename to your context (see below)
├── 40_Projects/               ← One note per project; code stays in external repos
├── 50_Resources/
│   └── _Templates/            ← Templater templates
└── 90_Archive/                ← Low-signal notes; do not delete, just move here
    assets/                    ← All attachments (images, PDFs)
```

### The `30_[DOMAIN]/` folder

This is the only folder you must rename. It holds content specific to your context. Examples:

| Context                | Rename to         | What goes inside                         |
| ---------------------- | ----------------- | ---------------------------------------- |
| Graduate school        | `30_GradSchool/`  | Courses, lectures, assignments           |
| Engineering team       | `30_Engineering/` | Team processes, architecture notes, ADRs |
| Research               | `30_Research/`    | Papers, literature notes, experiments    |
| Freelance / consulting | `30_ClientWork/`  | One subfolder per client                 |
| Personal learning      | `30_Learning/`    | Topics you're studying                   |

Add sub-folders freely. Just keep `CLAUDE.md` and this README updated when you do (see below).

---

## Keeping Structure in Sync

> **Any time you add, rename, or remove a folder: update `CLAUDE.md` and this README.**

Both files contain the folder map that AI agents and humans use to navigate. Out-of-date maps cause the agent to file things in the wrong place or miss content entirely.

Checklist when changing structure:
- [ ] Update the folder table in `CLAUDE.md`
- [ ] Update the folder tree in this `README.md`
- [ ] If the folder has an agent workflow (e.g. papers go to `30_Research/Papers/`), update `50_Resources/AI Workflows.md`

---

## Capture Flow

**Everything goes to `00_Inbox/` first.** No decisions at capture time.

An end-of-day agent triage sorts it:
- Concepts → `20_Concepts/`
- Domain-specific notes → `30_[DOMAIN]/`
- Project notes → `40_Projects/`
- Tasks → extracted with due dates into the relevant note
- Low-signal → `90_Archive/`

The agent tells you what it moved and why. Nothing is deleted.

The `10_Log/` folder is for **agent-generated reviews**, not intake — a running record of what happened, synthesized from your inbox and concepts.

---

## Multi-Device Sync

| Device | Setup |
|---|---|
| **Desktop (primary)** | Obsidian Git — auto-push every 10 min |
| **Second computer** | Clone repo, open as vault, same Git settings |
| **Android** | Obsidian Git works natively — same settings as desktop |
| **iOS** | Install [Working Copy](https://workingcopyapp.com) → connect to GitHub → in Obsidian Git settings select Working Copy as provider |

Always pull before writing on a new device to avoid conflicts.

---

## AI Workflows (overview)

All prompts live in `50_Resources/AI Workflows.md`.

| Workflow | Trigger | What it does |
|---|---|---|
| **End-of-day triage** | Daily, end of day | Sorts `00_Inbox/`, extracts tasks, files notes |
| **Daily digest** | Each morning | Reads today's tasks + yesterday's new notes → creates `10_Log/Daily/` entry |
| **Weekly review** | Monday morning | Summarizes week, open questions, tasks → `10_Log/Weekly/` |
| **Monthly review** | First of month | Wins, themes, intentions → `10_Log/Monthly/` |
| **Resume tailoring** | On demand | Reads JD + your projects → tailored resume draft |
| **Blog / LinkedIn draft** | Bi-weekly / monthly | Synthesizes recent concepts into a post draft |
| **Wiki lint** | Quarterly | Finds orphans, gaps, stale pages |

---

## Resume Auto-Compile (GitHub Actions)

`.github/workflows/resume.yml` compiles `40_Projects/../resume.md` (or wherever you store it) to PDF on every push via Pandoc + XeLaTeX. Nothing to install loca