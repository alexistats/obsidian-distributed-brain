# AI Workflows

Copy-paste prompts for each agent workflow. Use with Cowork, Claude Code, or any AI tool that can read files in this vault. Each prompt assumes the agent has read `CLAUDE.md` first.

Start with **end-of-day inbox triage** — it's the foundation everything else builds on.

---

## End-of-Day Inbox Triage ⭐ Start here

**When:** Each evening, or whenever the inbox has accumulated notes. Best run as a scheduled task.

**Prompt:**
> Read `CLAUDE.md` first, then run the **Daily agent — full workflow** exactly as written there, steps 1–10. In short:
>
> 1. Check for missed runs (newest daily digest older than yesterday)
> 2. Read every non-empty file in `00_Inbox/`; skip empty ones
> 3. Find files changed outside the inbox since the last run with the `BASE` commands in `CLAUDE.md`, and read only their diffs from `BASE`
> 4. Route everything with the routing table; send anything ambiguous to `100_Unrouted/` with a note
> 5. Update task lists (append and reorder only) and write `10_Log/Daily/[YYYY-MM-DD].md`
> 6. Archive the inbox with `70_Resources/scripts/archive_inbox.py` — never by hand, never with stub text
> 7. Commit only the files you touched, under the agent author
> 8. Backfill any missing weekly / monthly reviews
> 9. Report: what you routed and where, ambiguous items, backfills, script warnings

---

## Weekly Review

**When:** End of week (e.g. Sunday evening)

**Prompt:**
> Read `CLAUDE.md` first, then run the **Weekly agent — full workflow**: read the past week's daily digests, write `10_Log/Weekly/[YYYY-[W]WW].md` in the weekly format, create an email draft if *Delivery* is configured, and commit the review.

---

## Monthly Review

**When:** First day of each month

**Prompt:**
> Read `CLAUDE.md` first, then run the **Monthly agent — full workflow** for the month that just ended: read its weekly reviews (daily digests for any week without one), write `10_Log/Monthly/[YYYY-MM].md`, create an email draft if *Delivery* is configured, and commit the review.

---

## Yearly Review

**When:** Start of a new year

**Prompt:**
> Read `CLAUDE.md` first, then run the **Yearly agent — full workflow** for the year that just ended. Write with a reflective tone — this is a document worth re-reading years from now.

---

## Unrouted Review

**When:** Weekly, by you (or with the agent's help)

**Prompt:**
> Read `CLAUDE.md` and every note in `100_Unrouted/`. For each, propose where it belongs and whether a new row in the routing table (or a new capture prefix) would let the agent route that kind of content on its own next time. Don't move anything until I confirm.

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
