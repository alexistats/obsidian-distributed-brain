# CLAUDE.md — Obsidian Vault Schema

This is the configuration contract between you and any AI agent working in this vault.
Edit every `[EDIT]` marker to reflect your actual setup.

> ⚠️ **Structural changes rule:** Any time you add, rename, or remove a folder, update the folder table below AND the folder tree in `README.md`. Out-of-date maps cause the agent to file things in the wrong place or miss content. This applies to you and to the agent — if the agent proposes a structural change, it must update both files as part of the same operation.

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
| `30_[DOMAIN]/` | [EDIT: rename and describe — e.g. `30_Research/`, `30_Engineering/`] |
| `40_Projects/` | One note per project; code lives in external repos |
| `50_Resources/` | Templates, guides, AI workflow prompts |
| `50_Resources/_Templates/` | Templater templates — read only |
| `90_Archive/` | Low-signal notes — do not modify; never delete |
| `assets/` | All image and file attachments |

---

## Capture and triage flow

**Capture:** Everything goes to `00_Inbox/` first. No categorization at capture time.

**End-of-day triage (agent):** Reads every file in `00_Inbox/` and:
- Moves concepts → `20_Concepts/` and links to relevant MOCs
- Moves domain notes → `30_[DOMAIN]/`
- Moves project notes → `40_Projects/`
- Extracts tasks with due dates into the relevant note
- Moves low-signal items → `90_Archive/`
- Reports what was moved and why; never deletes anything

**Log entries (agent):** `10_Log/` is for agent-generated reviews, not intake. The agent synthesizes from inbox and concepts into structured entries at daily, weekly, monthly, and yearly cadences.

---

## Conventions

### Frontmatter
Every note should include:
```yaml
---
type: concept | project | daily | weekly | monthly | yearly | resource | recipe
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
- `#type/concept` `#type/project` `#type/resource`
- `#status/todo` `#status/draft` `#status/done`
- `#area/personal` `#area/work` `#area/[EDIT]`
- `#priority/high` `#priority/low`

### Links
- Use `[[wikilinks]]` for internal links, never markdown links
- Add "See also" sections in concept notes
- MOCs in `_MOCs/` should link to every note in their topic area

### File naming
- Daily: `YYYY-MM-DD.md` · Weekly: `YYYY-[W]WW.md` · Monthly: `YYYY-MM.md`
- Concepts: plain Title Case
- Projects: plain descriptive title

---

## Resume and career context

[EDIT: Fill this in — it's the most important section for resume tailoring.]

- **Current role:** [title, company, domain]
- **Years of experience:** [X years in Y domain]
- **Primary skills:** [languages, tools, frameworks]
- **Resume location:** [path to resume.md]
- **Projects to draw from:** `40_Projects/` — each note has goals, scope, outcomes
- **STAR stories:** [path to stories file]
- **Target roles:** [describe what you're targeting]

When tailoring a resume:
1. Read the full job description note
2. Read the current resume
3. Read relevant project notes in `40_Projects/`
4. Read STAR stories for impact metrics
5. Produce a tailored version — quantify impact, emphasize relevant skills, one page

---

## Content voice

[EDIT: Describe your writing voice and audience.]

- **Audience:** [e.g. technical practitioners, general readers]
- **Tone:** [e.g. practical and direct, with concrete examples]
- **Typical length:** [e.g. 600–900 words blog / 150–200 words LinkedIn]
- **Draft location:** `40_Projects/Blog Drafts/`

---

## Agent rules

- **Never modify** `90_Archive/` or `50_Resources/_Templates/` — propose changes instead
- **Always add frontmatter** when creating new notes
- **Maintain wikilinks** — when adding a concept, check if existing MOCs should link to it
- **Prefer editing existing pages** over creating new ones for minor updates
- **Never delete** — move to `90_Archive/` instead
- **Structural changes:** if you add, rename, or remove a folder, update the folder table above and the tree in `README.md` in the same operation

---

## Domain-specific notes

[EDIT: Describe what lives in your `30_[DOMAIN]/` folder and any special conventions for it.]
