# CLAUDE.md — Vault Schema

This is the configuration contract between you and any AI agent working in this vault.
Read it at the start of every session before taking any action.

> ⚠️ **Structural changes rule:** Any time you add, rename, or remove a folder — update the folder table below AND the folder tree in `README.md`. Stale maps cause the agent to file things in the wrong place. This rule applies to the agent too: any structural change must update both files in the same operation.

---

## Vault structure

| Folder | Purpose |
|---|---|
| `00_Inbox/` | All capture goes here first — no sorting at capture time |
| `10_Log/Daily/` | Agent-generated daily digests, `YYYY-MM-DD.md` |
| `10_Log/Weekly/` | Agent-generated weekly reviews, `YYYY-[W]WW.md` |
| `10_Log/Monthly/` | Agent-generated monthly reviews, `YYYY-MM.md` |
| `10_Log/Yearly/` | Agent-generated yearly reviews, `YYYY.md` |
| `20_Concepts/` | One durable concept per note; cross-linked |
| `20_Concepts/_MOCs/` | Maps of Content — topic index notes |
| `30_Domain/` | [EDIT: rename and describe your domain — see README for examples] |
| `40_Projects/` | One note per project; code lives in external repos |
| `70_Resources/` | Templates, guides, AI workflow prompts |
| `70_Resources/_Templates/` | Templater templates — read only |
| `90_Archive/` | Low-signal notes — never modify or delete; move here instead |
| `assets/` | All image and file attachments |

---

## Capture and triage flow

**Capture:** Everything goes to `00_Inbox/` first. No categorization at capture time.

**End-of-day triage (agent):** Reads every file in `00_Inbox/` in full, plus reads the git diff of any files changed outside the inbox in the past 24 hours:

```bash
git log --since="24 hours ago" --diff-filter=AM --name-only --format="" | sort -u
```

Exclude from diff processing: `10_Log/`, `90_Archive/`, `assets/`, `70_Resources/`, `.git/`, `CLAUDE.md`

For each changed file outside the inbox, read only the delta — not the full file:
```bash
git diff HEAD~1 -- "<filepath>"
```

After processing, the agent:
- Routes content to the right folders (see routing table below)
- Extracts tasks with due dates
- Moves processed inbox files to `90_Archive/YYYY-MM-DD-inbox-[slug].md`
- Creates the daily digest in `10_Log/Daily/`
- Reports what was moved and why; never deletes anything

---

## Agent routing logic

| Content type | Routes to | Also update |
|---|---|---|
| Durable concept or learning | `20_Concepts/[Topic].md` — create if needed | Relevant MOC in `_MOCs/` |
| Domain-specific note | `30_Domain/` subfolder | `20_Concepts/` if concept is durable |
| Project idea or decision | `40_Projects/[Name].md` — create if needed | — |
| Task / TODO | `[EDIT: path to your todo file]` | With due date if mentioned |
| Low-signal / already processed | `90_Archive/YYYY-MM-DD-[slug].md` | — |

[EDIT: Add rows for any content types specific to your domain — e.g. recipes, papers, client notes, job applications.]

---

## Conventions

### Frontmatter
Every note should include:
```yaml
---
type: concept | project | daily | weekly | monthly | yearly | resource
status: draft | active | done | archived
tags: [area/X, type/Y]
created: YYYY-MM-DD
---
```

### Task syntax (Tasks plugin)
```
- [ ] Task description 📅 YYYY-MM-DD         ← due date
- [ ] Task description ⏫ 📅 YYYY-MM-DD      ← high priority
- [ ] Task description 🔁 every week          ← recurring
```

### Tag taxonomy
Keep tags small and stable. Suggested starting set — expand as needed:
- `#type/concept` `#type/project` `#type/resource`
- `#status/todo` `#status/draft` `#status/done`
- `#area/[EDIT]` — define your own area tags

### Links
- Use `[[wikilinks]]` for all internal links
- Add "See also" sections in concept notes
- MOCs in `_MOCs/` should link to every note in their topic area

### File naming
- Daily: `YYYY-MM-DD.md` · Weekly: `YYYY-[W]WW.md` · Monthly: `YYYY-MM.md`
- Concepts and projects: plain descriptive Title Case

---

## Periodic log formats

### Daily digest
```markdown
---
type: daily
date: YYYY-MM-DD
sources_processed: N
---
# Daily Digest — YYYY-MM-DD

## What happened today
[2–4 sentence narrative summary]

## Concepts updated or created
- [[Concept]] — one line on what changed

## [EDIT: add domain-specific sections here, e.g. Work, School, Research]

## Tasks added
- [ ] task 📅 YYYY-MM-DD

## Inbox cleared
N items processed, archived to 90_Archive/.
```

### Weekly review
```markdown
---
type: weekly
week: YYYY-[W]WW
dates: YYYY-MM-DD to YYYY-MM-DD
---
# Week in Review — YYYY-[W]WW

## Highlights
## Concepts developed
## [EDIT: domain sections]
## What didn't happen (and why)
## Intentions for next week
- [ ] priority 1
- [ ] priority 2
- [ ] priority 3
```

### Monthly review
```markdown
---
type: monthly
month: YYYY-MM
---
# Month in Review — YYYY-MM

## Major wins
## Themes
## [EDIT: domain sections]
## What didn't happen (and why)
## Intentions for next month
```

### Yearly review
```markdown
---
type: yearly
year: YYYY
---
# Year in Review — YYYY

## Major accomplishments
## Skills and knowledge gained
## What didn't work
## Three intentions for next year
## State of the vault
```

---

## Content voice

[EDIT: Describe your writing voice and intended audience for any generated content.]

- **Audience:** [e.g. technical practitioners, general readers, team members]
- **Tone:** [e.g. practical and direct, conversational, formal]
- **Draft location:** `40_Projects/Drafts/`

---

## Agent rules

- **Never modify** `90_Archive/` or `70_Resources/_Templates/` — propose changes instead
- **Never delete** — move to `90_Archive/` instead
- **Always add frontmatter** when creating new notes
- **Maintain wikilinks** — when adding a concept, check if existing MOCs should link to it
- **Structural changes:** update the folder table above and the tree in `README.md` in the same operation

---

## Domain-specific context

[EDIT: Describe what lives in `30_Domain/`, any special routing rules, and any key context the agent needs to do useful work — e.g. your current focus areas, key projects, output formats, or people involved.]
