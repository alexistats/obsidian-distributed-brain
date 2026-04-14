---
title: "Building a Distributed Brain: Obsidian + AI as a Compounding Knowledge System"
slug: obsidian-ai-distributed-brain
date: YYYY-MM-DD
tags: [productivity, AI, obsidian, knowledge-management]
status: draft
---

# Building a Distributed Brain: Obsidian + AI as a Compounding Knowledge System

Most people's relationship with their notes looks like this: capture something in a hurry, never look at it again, and repeat. The notes pile up. The signal drowns in the noise. And when you actually need something — a concept you half-remember from six months ago, an idea you jotted down at 11pm — it's either unfindable or requires half an hour of archaeology.

I wanted something different. Not a better note-taking app — a knowledge system that actually gets smarter over time. I had most of the structure already; what was missing was the agent layer to maintain it.

Here's what I built: a Git-backed Obsidian vault where an AI agent handles the maintenance I'd never do myself.

---

## The Problem with "Just Take Notes"

The standard advice — take more notes, tag them better, build a second brain — breaks down at the bookkeeping step. Updating cross-references. Keeping summaries current. Noticing when a new paper contradicts something you read eight months ago. Linking a new concept to the three other notes it connects to.

These tasks are tedious precisely because they're important. They're what makes a knowledge base useful rather than just a pile of text. And humans abandon wikis because the maintenance burden grows faster than the value.

The insight I found in Andrej Karpathy's [LLM Wiki pattern](https://github.com/karpathy/llm-wiki) crystallized this: *LLMs don't get bored.* They don't forget to update a cross-reference. They can touch fifteen files in one pass without losing track of the thread.

So what if the AI does the bookkeeping, and you just do the thinking?

---

## The Architecture

The system has three layers.

**Raw sources** are your actual notes — daily logs, paper summaries, project briefs, course notes. The AI reads them but never modifies them. They're your source of truth.

**The wiki** is the synthesized layer — summaries, concept pages, maps of content, cross-links. The AI writes and maintains this layer. You read it.

**The schema** is a file called `CLAUDE.md` at the vault root. It tells the AI how the vault is structured, what conventions to follow, what workflows to run. It's the configuration file that makes every AI session coherent without needing to re-explain your setup.

The folder structure looks like this:

```
vault/
├── CLAUDE.md               ← AI schema: conventions, folder map, workflows
├── 00_Inbox/               ← Quick captures; triage weekly
├── 10_Log/Daily/           ← Daily notes
├── 10_Log/Weekly/          ← AI-generated weekly reviews
├── 20_Concepts/            ← One concept per note; cross-linked
├── 30_Research/Papers/     ← Literature notes
├── 50_Projects/            ← Project briefs
├── 60_Career/              ← Resume, job applications, interview prep
├── 80_Life/                ← Reading list, recipes, house projects
└── assets/                 ← All images and attachments
```

---

## What the AI Actually Does

### Weekly review (automated)

Every Monday morning, a scheduled task reads my daily notes from the past week, scans for overdue tasks, checks the inbox, and generates a structured weekly review note. Wins, open questions, tasks due, things to triage. It takes about 30 seconds and I actually read it — because it's already synthesized, not a raw dump.

### Resume tailoring

This one surprised me with how well it works. When I find a job I want to apply to, I save the description as a note and ask the agent to tailor my resume. It reads the JD, reads my current resume, reads my project notes (where I've been keeping concrete impact metrics), and reads my STAR stories. The tailored draft is 80–90% there. I spend 10 minutes editing instead of 2 hours rewriting from scratch.

The key insight: **the agent gets better at this as you add more to the vault.** More detailed project notes means better resume bullets. More STAR stories means better matching. The system compounds.

### Inbox triage

Left to my own devices, my inbox fills up and I avoid it. The agent reads every item in `00_Inbox/`, categorizes it, moves it to the right folder, extracts any tasks, and tells me what it did. Zero friction, zero guilt.

---

## Syncing Across Devices

The vault is a Git repo. Two computers, a phone, and eventually a tablet — all synced via the Obsidian Git plugin and a private GitHub repo.

- **Desktop (primary):** auto-push every 10 minutes
- **Second computer:** same settings; pull on open
- **Android:** Obsidian Git works natively
- **iOS:** requires Working Copy as a middleman (one-time setup, then seamless)
- **Phone use case:** mostly quick capture to `00_Inbox/`; nothing more

The mental model shift that made this click: the phone isn't for deep work. It's for capturing the thought before it evaporates. The AI handles where it goes.

---

## Resume as Code

One unexpected benefit: treating the resume as a markdown file in a Git repo means it has history, diffs, and CI.

A GitHub Action watches `60_Career/Resume/resume.md`. When it changes, it compiles to PDF via Pandoc + XeLaTeX and commits the result. No manual export. No Overleaf tab that's out of sync. The source of truth is the markdown file; the PDF is an artifact.

---

## The `CLAUDE.md` Schema File

This is the piece most people skip and the one that matters most. Without it, every AI session starts from scratch — you re-explain your folder structure, your conventions, your context. With it, you open a session and the agent already knows how to operate.

Mine includes: folder descriptions, tag taxonomy, task syntax conventions, resume context (current role, target roles, projects to emphasize), writing voice for blog posts, and per-workflow instructions.

It takes an hour to write initially and a few minutes to maintain. The return on that hour is every AI session being productive from the first message.

---

## What I'm Still Building

- **Boox tablet integration:** export handwritten annotations to `00_Inbox/` via phone sync
- **Blog post generation:** automated monthly drafts from accumulated concept notes (this post was drafted that way)
- **Reading list prioritization:** agent re-ranks my reading queue based on what I've been exploring lately

---

## Get the Template

I've open-sourced the full vault template — folder structure, CLAUDE.md, all templates, GitHub Actions workflow, and workflow prompts — at [github.com/YOUR_USERNAME/obsidian-brain-template].

The template is intentionally generic. The `CLAUDE.md` has [EDIT] markers everywhere that matters. The `40_Domain/` folder is a placeholder you rename to whatever your domain is — GradSchool, Engineering, ClientWork, Research.

The Obsidian community has been building toward something like this for a while — the LLM wiki pattern just makes explicit what was always implicit: the bottleneck isn't notes, it's maintenance. Solve the maintenance problem and the notes start to compound.

---

*Template and setup guide: [github.com/YOUR_USERNAME/obsidian-brain-template]*
