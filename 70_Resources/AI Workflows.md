# AI Workflows

Copy-paste prompts for each agent workflow. Use with Cowork, Claude Code, or any AI tool that can read files in this vault. Each prompt assumes the agent has read `CLAUDE.md` first.

Start with **end-of-day inbox triage** — it's the foundation everything else builds on.

---

## End-of-Day Inbox Triage ⭐ Start here

**When:** Each evening, or whenever the inbox has accumulated notes

**Prompt:**
> Read `CLAUDE.md` first. Then:
>
> 1. Read every file in `00_Inbox/` in full
> 2. Run `git log --since="24 hours ago" --diff-filter=AM --name-only --format="" | sort -u` to find files changed outside the inbox today. Exclude: `10_Log/`, `90_Archive/`, `assets/`, `70_Resources/`, `.git/`, `CLAUDE.md`. For each remaining file, read only the diff: `git diff HEAD~1 -- "<filepath>"`
> 3. Route all content using the routing table in `CLAUDE.md` — create or update destination files, add frontmatter, add wikilinks
> 4. Extract any tasks with due dates into the relevant notes
> 5. Create `10_Log/Daily/[YYYY-MM-DD].md` using the daily digest format in `CLAUDE.md`
> 6. Move each processed inbox file to `90_Archive/[YYYY-MM-DD]-inbox-[slug].md`
> 7. Report: what you moved, where it went, any ambiguous items and how you handled them

---

## Weekly Review

**When:** End of week (e.g. Sunday evening)

**Prompt:**
> Read `CLAUDE.md` first. Then:
>
> 1. Read all daily digest files from `10_Log/Daily/` for the past 7 days
> 2. Create `10_Log/Weekly/[YYYY-[W]WW].md` using the weekly format in `CLAUDE.md`
> 3. Fill in: highlights, concepts developed, [your domain sections], what didn't happen, intentions for next week

---

## Monthly Review

**When:** First day of each month

**Prompt:**
> Read `CLAUDE.md` first. Then:
>
> 1. Read all weekly review files from `10_Log/Weekly/` for the past month
> 2. Create `10_Log/Monthly/[YYYY-MM].md` using the monthly format in `CLAUDE.md` — summarize for the month that just ended
> 3. Fill in: major wins, themes, [your domain sections], what didn't happen, intentions for next month

---

## Yearly Review

**When:** Start of a new year

**Prompt:**
> Read `CLAUDE.md` first. Then:
>
> 1. Read all monthly review files from `10_Log/Monthly/` for the past year
> 2. Create `10_Log/Yearly/[YYYY].md` using the yearly format in `CLAUDE.md` — summarize the year that just ended
> 3. Write with a reflective tone — this is a document worth re-reading years from now

---

## Content Draft

**When:** On demand

**Prompt:**
> Read `CLAUDE.md` for my writing voice and audience. Review my `20_Concepts/` notes and recent `10_Log/Weekly/` summaries. Identify the most developed insight from the past [N weeks]. Draft a [length]-word [blog post / LinkedIn post / newsletter section] in my voice. Save to `40_Projects/Drafts/[YYYY-MM-DD]-[slug].md` with frontmatter `status: draft`.

---

## Wiki Lint

**When:** Quarterly

**Prompt:**
> Read `CLAUDE.md` first. Then health-check this vault:
>
> 1. Find notes in `20_Concepts/` with no inbound wikilinks (orphans)
> 2. Find concepts mentioned frequently in notes but lacking their own page
> 3. Find MOCs in `_MOCs/` missing links to recently added concept notes
> 4. Find notes with `status: draft` older than 60 days
> 5. Suggest 3 questions worth investigating based on gaps you notice
>
> Report only — do not make changes.

---

## On-Demand Q&A

**Prompt:**
> Read `CLAUDE.md` and the relevant notes in `20_Concepts/` and `30_Domain/`. Answer: [your question]. Cite the specific notes you used. If the answer would benefit from being saved as a new concept note, ask first.
