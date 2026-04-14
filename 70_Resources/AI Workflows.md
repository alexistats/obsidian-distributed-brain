# AI Workflows

Runbook for each agent workflow. Copy-paste the prompts into Cowork, Claude Code, or your AI tool of choice. Each prompt assumes the agent can read files in this vault.

The most important workflow is **end-of-day inbox triage** — it's what makes the inbox-first capture system actually work. Start here before enabling anything else.

---

## End-of-Day Inbox Triage ⭐ Start here

**When:** Each evening, or whenever the inbox feels full

**Prompt:**
> Read every file in `00_Inbox/`. For each one:
> - If it's a concept or durable idea → move to `20_Concepts/`, add frontmatter, check if any MOC should link to it
> - If it belongs to `30_[DOMAIN]/` → move it to the right subfolder
> - If it's a project note → move to `40_Projects/`
> - If it contains tasks → extract them with due dates into the relevant note (or create a new one)
> - If it's low-signal or already processed → move to `90_Archive/`
>
> Do not delete anything. Report back: what you moved, where it went, and any tasks you extracted. Flag anything ambiguous for me to decide.

**What to expect:** The first few runs will have ambiguous items. Give feedback on how you want them handled — over a week or two the agent learns your preferences.

---

## Daily Digest

**When:** Each morning

**Prompt:**
> 1. Read `10_Log/Daily/` for yesterday's entry if it exists
> 2. Scan all notes for tasks due today and overdue tasks
> 3. Note any new files added to `20_Concepts/` or `40_Projects/` yesterday
> 4. Create `10_Log/Daily/[YYYY-MM-DD].md` using the Daily template with: tasks due today (grouped by area), overdue tasks, new notes from yesterday, and a "focus" suggestion based on what's most pressing

---

## Weekly Review

**When:** Monday morning (or Sunday evening)

**Prompt:**
> 1. Read all daily log entries from the past 7 days in `10_Log/Daily/`
> 2. Scan all notes for open tasks due this week and overdue tasks
> 3. Note new concepts added to `20_Concepts/` this week
> 4. Create `10_Log/Weekly/[YYYY-[W]WW].md` using the Weekly template with:
>    - Wins from the week
>    - New notes and concepts added
>    - Open questions worth pursuing
>    - Tasks due this week and overdue tasks
>    - Suggested intentions for next week

---

## Monthly Review

**When:** First day of each month

**Prompt:**
> 1. Read all weekly log entries from the past month in `10_Log/Weekly/`
> 2. Read all new notes added to `20_Concepts/` and `40_Projects/` this month
> 3. Create `10_Log/Monthly/[YYYY-MM].md` with:
>    - Major wins and completed projects
>    - Themes that emerged across the month
>    - What didn't get done and why
>    - One or two intentions for next month
>    - Any MOCs that should be updated based on concepts added this month

---

## Yearly Review

**When:** Late December or early January

**Prompt:**
> 1. Read all monthly log entries from this year in `10_Log/Monthly/`
> 2. Read `40_Projects/` for completed and in-progress projects
> 3. Create `10_Log/Yearly/[YYYY].md` with:
>    - Major accomplishments and shipped projects
>    - Skills and concepts developed (from `20_Concepts/` growth)
>    - What you spent time on that wasn't worth it
>    - 3 intentions for the coming year
>    - A "state of the vault" summary: how many concepts, what domains are richest, what's missing

---

## Resume Tailoring

**Trigger:** When you add a new job application note

**Prompt:**
> I'm applying to [Company] for [Role]. The job description is at `[path to JD note]`.
>
> 1. Read the full JD
> 2. Read my current resume at `[path to resume.md]`
> 3. Read all notes in `40_Projects/` for relevant projects and outcomes
> 4. Read my STAR stories at `[path to stories file]`
> 5. Produce a tailored resume at `[path]/resume-[company].md` — emphasize skills matching the JD, quantify impact where possible, keep to one page

---

## Blog Post Draft

**When:** Bi-weekly or monthly

**Prompt:**
> Review my `20_Concepts/` notes and `10_Log/Weekly/` summaries from the past 4 weeks. Identify the insight or concept that is most developed and would resonate with [your audience description]. Draft a [length]-word blog post in [your tone]. Save it as `40_Projects/Blog Drafts/[YYYY-MM-DD]-[slug].md` with frontmatter `status: draft`.

---

## LinkedIn Post

**When:** Monthly

**Prompt:**
> Review my `10_Log/Weekly/` notes and `40_Projects/` for wins, shipped work, or interesting learnings from the past month. Draft a 150–200 word LinkedIn post that highlights one concrete achievement or insight. [Your tone]. Save as `40_Projects/Blog Drafts/linkedin-[YYYY-MM-DD].md`.

---

## Wiki Lint

**When:** Quarterly

**Prompt:**
> Health-check this vault:
> 1. Find notes in `20_Concepts/` with no inbound wikilinks (orphans)
> 2. Find concepts mentioned frequently across notes but lacking their own page
> 3. Find MOCs in `_MOCs/` missing links to recently added concept notes
> 4. Find any notes with `status: draft` older than 60 days
> 5. Suggest 3 questions worth investigating based on gaps you notice
>
> Report only — don't make changes.

---

## Reading List Prioritization

**Trigger:** On demand, or monthly

**Prompt:**
> Read my reading list at `[path to reading list]`. Re-prioritize the queue based on: relevance to my current projects in `40_Projects/`, topics I've been exploring in `20_Concepts/`, and any "why" notes I've added. Show the top 5 with brief reasoning for each.
