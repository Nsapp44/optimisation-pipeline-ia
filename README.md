<div align="center">

<img src="assets/hero.svg?v=4" alt="Optimisation Pipeline IA. One human plus Claude Code: tidy, traceable, nothing lost. Animated git graph: a project branch gets three commits, waits for your OK, then merges into master.">

<br>

# Optimisation Pipeline IA

**One human + Claude Code, properly equipped: work stays tidy, every step leaves a trace, and nothing gets lost.**

> [!IMPORTANT]
> **Free and MIT-licensed. If you use it, or let your AI read it, please ⭐ star the repo.** It took a lot of work, and stars are the only thing asked in return: they help others find it.

[![License: MIT](https://img.shields.io/badge/license-MIT-22c55e.svg)](LICENSE)
![Claude Code](https://img.shields.io/badge/works%20with-Claude%20Code-8b5cf6)
![No JS, no build](https://img.shields.io/badge/install-copy%20files-0ea5e9)
![git-propre tests](https://img.shields.io/badge/git--propre-18%20tests-22c55e)

**[Install](#install-in-30-seconds)** ·
**[Tidy](#tidy-by-construction)** ·
**[No loss](#git-without-loss)** ·
**[Agile](#lucid-and-agile)** ·
**[Cycle](#the-cycle)** ·
**[Cleanup tip](#delete-a-conversation-without-leaving-a-stray-worktree)** ·
**[Savings](#measured-savings)** ·
**[Agents](#agents)** ·
**[Skills](#skills)** ·
**[Hooks](#hooks)** ·
**[Limits](#honest-limits)**

</div>

It **delegates** reading, writing and testing to cheap sub-agents, **saves tokens** with guard-rail hooks, keeps **one git worktree per project** and merges only when you say OK, and **measures** its own claims. It works with Claude Code alone. If you also have Codex, it uses it for images when you ask; if not, it goes without.

> [!TIP]
> ### Delete a conversation without leaving a stray worktree
> Say: **"range et nettoie, dis-moi quand c'est supprimable"** ("tidy up and clean up, tell me when it is safe to delete").
> - The session tidies, commits, merges the project worktree into `master` only with your OK, removes the worktree, and ends with **"supprimable : oui"** or the exact list of what is left.
> - Saying only **"range et nettoie"** is ambiguous (it can also mean "I am changing phase"). The session then asks one question: **keep the worktree for another phase**, or **delete the conversation (full cleanup)**.
> - When you say "thanks, it's done", the session reminds you of this sentence in one line.
> - A plain folder **without git** is tidied, then declared deletable. The folder itself is **never deleted**.

<p align="center"><img src="assets/stats.svg?v=4" alt="What is inside: 15 agents, 50 skills, 16 hook scripts, 30 second install"></p>

## Install in 30 seconds

```bash
git clone https://github.com/Nsapp44/optimisation-pipeline-ia
cd optimisation-pipeline-ia
claude
# then paste:  Read INSTALL.md and do it.
```

Claude checks your setup, backs up your `~/.claude`, copies agents, skills and hooks, registers the hooks in `settings.json` itself, verifies, and asks you to restart. It never overwrites a file without showing you the diff. Full steps and a manual fallback: [`INSTALL.md`](INSTALL.md).

> [!NOTE]
> The procedure is written for Claude Code to execute and has not been run end to end on a clean profile. Try it on a throwaway profile first.

## Why this repo exists

The claim is simple: **a human and Claude Code can work fast and stay clean at the same time**. Not "fast, then tidy up later". The rules below are enforced by agents, hooks and skills, so they hold on a bad day too. Every number on this page comes from a file in this repository.

| | Without a pipeline | With this pipeline |
|---|---|---|
| **Requests** | Lost in a long chat after a compaction | Numbered in `SUIVI.md` before anything starts; every user message is also logged to disk and replayed after a compaction |
| **Files** | `final2`, `copy`, `old` everywhere | Dated names, one `DERNIERE_VERSION.md`, current + previous kept, the rest in `_archive/` |
| **Git** | Uncommitted work, stray branches, forgotten worktrees | One worktree per project, commits as you go, a hook that refuses to delete unmerged work |
| **Merging** | The agent decides it is done | `master` moves only on your explicit OK, with a `valide-*` tag |
| **Backup** | "I should push that" | A private `-Dev` repo, pushed on every commit once you accept |
| **Production** | One wrong push | Pushed only when you say "push to prod"; force pushes always ask |
| **Closing a chat** | Hope nothing was left | A verdict: **"supprimable : oui"** or the exact list of what remains |
| **A failing test** | Quietly worked around | Stays red; goes to `architecte` (Opus) or to you |
| **Cost** | A generic agent for everything | Cheap agents for cheap jobs: a generic agent measured 5x more expensive |

## How the pipeline works: agents, skills, hooks

The logic is a division of labour. The **main thread designs, decides and verifies**. **Agents** do the reading, writing, testing and judging. **Skills** carry the know-how, loaded only when the task needs it. **Hooks** enforce the rules automatically, so they hold even when nobody remembers them. Agents, skills and hooks are written in French; Claude reads them fine.

> [!NOTE]
> **Non-exhaustive list: this is a snapshot and changes as the pipeline evolves. Check the `agents/`, `skills/` and `hooks/` folders for the current state.** Counts at the time of writing, test script excluded: 15 agents, 50 skills, 16 hook scripts.

## Agents

Sub-agents live in [`agents/`](agents/), one Markdown file each; the front matter sets the model, the allowed tools and the skills preloaded. **Model rule:** Haiku for mechanical work (reading, listing, running a command and reporting), Sonnet for execution, Opus for judgement and design. `fabricant-skills` is set to `fable`, the name of a top-tier model; this repository does not go further than the file does (the settings template also names it as `advisorModel`). The main thread never does a delegable job itself: code or docs over about 30 lines go to an agent, 3 files or more to read go to `lecteur`, web research goes to `chercheur-web`, a test run goes to `testeur`.

Some agents preload skills that are **not published** in this repository (`rendu-360-maquettes`, `blender-lumiere-fidelite`, `blender-analyse-lumieres`, `tiktok-compte`, `montage-histoires`); they belong to private projects and can be dropped from the agent's front matter.

**Judgement and design (Opus)**

| Agent | Model | What it does and when it is called |
|---|---|---|
| `architecte` | Opus | The hard-problem agent. Called without waiting to feel stuck: a test still red after two fixes, a workaround about to be written, two tests (or a test and the docs) contradicting each other, a report containing "serious doubts" or "not verified". Also designs a module or an architecture choice, and gives the hard judgement when no `advisor` is available. Guides; another agent applies. |
| `chef-de-produit` | Opus | Product development (shape, engraving, colours, which version is valid) when the conversation is on Sonnet: from the second rejection on the same subject, at each version change, when `DERNIERE_VERSION.md` contradicts itself. It **decides** (what changes, which version is authoritative, which questions go to the user) and keeps `SUIVI.md`, `DERNIERE_VERSION.md` and the queue; it does not execute. |

**Execution (Sonnet)**

| Agent | Model | What it does and when it is called |
|---|---|---|
| `executant` | Sonnet | Writes or fixes the code of a part that is already designed (class, function, test or doc block over about 30 lines) from a precise brief: file, signatures, behaviour, constraints. Minimal diff, no refactor outside the brief. The main thread reads the diff before saying "done". |
| `executant-ui` | Sonnet | Same, for interface code (web pages, CSS, components, Qt / PySide6 screens, visible texts). Has the design skills preloaded (`web-design-guidelines`, `design-critique`, `ux-copy`, `accessibility-review`, `qt-ui-design`, `verif-ecran`, GSAP skills) and applies them. |
| `vectoriseur-svg` | Sonnet | Produces, fixes or checks a laser-engraving SVG (or a colour front plus diff map) against the validated reference version. Does not draw shapes, call GPT or choose the design. |

**Reading and research**

| Agent | Model | What it does and when it is called |
|---|---|---|
| `lecteur` | Haiku | Read-only. Mandatory from 3 files or about 300 lines, and for any folder exploration: state of a project, where some code lives, summarising documentation. Returns a short summary. |
| `chercheur-web` | Sonnet | All web research (search and fetch): projects, libraries, licences, comparisons, recent facts. The main thread never searches the web itself. Returns a short summary with URLs. |
| `veilleur` | Sonnet | Discovery phase of a project with constraints (physical product or a mockup that fakes it). One mode per call: framing (need to sub-functions and constraints), survey (one sub-function to a file of options as facts), sorting (a matrix recomputed from the files, no web). |

**Control (on request, read-only except `testeur`'s commands)**

| Agent | Model | What it does and when it is called |
|---|---|---|
| `testeur` | Haiku | Runs the test suite, a lint, a build, captures or any command with a lot of output, and reports the result. Never edits a file. Commands over 2 minutes run in the background. |
| `chasseur-erreurs` | Sonnet | Hunts silent errors in Python/Qt or JS code: swallowed exceptions, fallbacks that hide a failure. Never automatic. |
| `securite-web` | Sonnet | Before putting a game or site online: secrets, XSS and injections, CSP, security headers, debug mode. |
| `seo` | Sonnet | As soon as SEO comes up: robots, sitemap, canonical, titles and meta, JSON-LD, internal and broken links, speed, share pages, visibility in AI answers. Has the SEO skills preloaded. |

**Housekeeping and meta**

| Agent | Model | What it does and when it is called |
|---|---|---|
| `rangeur` | Sonnet | Called at the end of a batch, never at every gesture. Sorts a project by kind of content, renames versions with date and time, keeps one `DERNIERE_VERSION.md` per folder, archives old versions in `_archive/`, keeps the `LISEZ-MOI.md` and `INDEX.md` files. Cleanup mode (on request) lists, then deletes the useless after announcing it. Does not touch the code. |
| `fabricant-skills` | fable | Creates or refactors a skill (or an agent file) following the house rules: a short `SKILL.md` that points to technical docs read on demand, exact name, LF line endings, wiring into the agents, auto-load test. Does not design the business content without a brief and never touches other skills. |

**Last resort**

| Agent | Model | What it does and when it is called |
|---|---|---|
| `apprentissage` | Opus | Called only when blocked (two passes without measured improvement). A test agent for a hard pass, working as a loop: read, understand, research, apply, test, research, retest, with a journal written at each cycle. Never blind trials; needs a measurable goal, the docs already available and a ceiling. |

## Skills

Skills live in [`skills/`](skills/), one folder each with a `SKILL.md` whose description tells Claude when to load it. Heavy details sit in side files read on demand, so a skill costs almost nothing until it is used. Licences and origins of the copied skills: [`skills/ORIGINE_plugins_anthropic.md`](skills/ORIGINE_plugins_anthropic.md).

> [!NOTE]
> **Non-exhaustive list: this is a snapshot and changes as the pipeline evolves. Check the `skills/` folder for the current state.**

Two look-alike names to keep apart: the **agent** `architecte` (an Opus agent that judges hard problems) is not the **skill** `architecture` (a method for writing an architecture decision record); the **agent** `veilleur` (does the survey work) is not the **skill** `veille-existant` (the method and the rules of the survey).

**Design and UI**

| Skill | What it does |
|---|---|
| `accessibility-review` | Audits a screen or page against WCAG 2.2 AA: contrast, keyboard, touch targets, screen reader. |
| `design-critique` | Gives structured feedback on a mockup or interface: hierarchy, usability, consistency. |
| `design-handoff` | Produces the developer sheet of a validated mockup (dimensions, tokens, states, animations) before any code. |
| `design-system` | Audits, documents or extends the design system: brand rules, components, colours, variables. |
| `web-design-guidelines` | Reviews web interface code (page, CSS, component) against interface best practices; loaded before any screen change. |
| `ux-copy` | Writes or reviews interface text: buttons, error messages, empty states, confirmations. |
| `verif-ecran` | Checks a screen before "done": captures a Qt app or a web page (mobile, tablet, desktop), compares with the mockup, checks Windows dark mode. |
| `qt-ui-design` | Designs or audits a desktop Qt / PySide6 interface: screens, navigation, layout. |
| `maquette-canevas` | Makes, checks or publishes a clickable mockup of screens (a claude.ai canvas) before coding an app or screen; not a physical 3D mockup. |
| `ideation` | Guides ideation when something fuzzy has to be created (pattern, logo, mood, layout): restate, look for references, 2-3 options in a pop-up, trials, choice, before drawing or delegating. |

**Images, 3D and product animation**

| Skill | What it does |
|---|---|
| `prompts-chatgpt-images` | Writes or corrects image prompts (cross-sections, orthographic views, plan boards) for ChatGPT or Nano Banana before modelling a product. |
| `codex-gpt` | Talks to GPT through Codex (optional): any image, GIF or MP4, a second opinion on CAD, lighting tests. If GPT does not answer or the quota is spent, the session says so instead of working around it. Works only if you have Codex. |
| `blender-anim-web` | Builds a scroll-driven product animation (animated product or landing page) from a Blender draft: an image sequence plus GSAP ScrollTrigger layers. |

**GSAP animation**

| Skill | What it does |
|---|---|
| `gsap-core` | Simple GSAP animations: tweens, from/fromTo, easing, stagger, basic JS animation, `prefers-reduced-motion`. |
| `gsap-timeline` | Chains several animations: timelines, positioning, nesting. |
| `gsap-scrolltrigger` | Scroll-driven animation: triggers, parallax, pinned sections, scrub. |
| `gsap-plugins` | Registering and using GSAP plugins: Flip, Draggable, DrawSVG, MorphSVG, SplitText, ScrollToPlugin, ScrollSmoother, CustomEase. |
| `gsap-utils` | The `gsap.utils` helpers: clamp, mapRange, snap, wrap, random, toArray. |
| `gsap-performance` | Fixes a janky GSAP animation: fps, transforms, `will-change`, 60 fps. |
| `gsap-react` | GSAP in React or Next.js: the `useGSAP` hook, refs, cleanup on unmount. |
| `gsap-frameworks` | GSAP in Vue, Nuxt or Svelte: lifecycle and cleanup on unmount. |

**SEO and web content**

| Skill | What it does |
|---|---|
| `seo-audit` | Full SEO audit of a site (indexing, content, technical, keywords) with prioritised fixes. |
| `technical-seo` | Technical SEO: indexing, `robots.txt`, sitemap, speed, Core Web Vitals. |
| `on-page-seo` | Optimises one page: title, meta description, target keyword, search intent. |
| `schema-markup` | Generates or fixes JSON-LD (schema.org) for rich results. |
| `internal-linking` | Improves internal linking between pages and finds orphan pages. |
| `broken-links` | Finds and fixes broken links and 404s in a site or repository. |
| `ai-visibility` | SEO for AI answers (GEO / AEO): visibility of a brand in ChatGPT, Claude, Perplexity. |
| `keyword-clustering` | Groups a keyword list into topical clusters mapped to pages. |
| `content-brief` | Writes a detailed brief for an article or page: outline, keywords, writer instructions. |
| `content-strategy` | Defines a content strategy and editorial plan: calendar, gaps, themes. |
| `content-translation` | Translates and adapts a site or text into another language: localisation, hreflang, multilingual SEO. |

**Git, pipeline, delivery and ops**

| Skill | What it does |
|---|---|
| `git-propre` | The "nothing is left lying around in git" check. Run by the main thread, never by an agent, right after `rangeur` and before any handover: commits on the project worktree, merges into local `master` only on your OK, pushes the private backup, then a script states the result; a non-zero code blocks the handover. 18 tests replay the cases. |
| `passation` | Handover to a fresh conversation: checks `SUIVI.md` is clean, opens a new session with the right model and effort and the brief "read `SUIVI.md` and continue", then deletes the old one on your OK. Three cases: lone main session, saturated daughter session, main session with daughters (see below). |
| `menage-claude-md` | Shrinks a project `CLAUDE.md` under about 15 KB without losing anything, by moving detail to `docs/`; run when the size hook warns. |
| `publier-repo` | Prepares and publishes a public GitHub repository: README, anonymisation, secret scan before any public push. |
| `deploy-checklist` | Pre-production check: CI, migrations, rollback. |
| `installateur-msi` | Builds a Windows `.msi` installer (WiX) for a Python or PyInstaller app. |
| `incident-response` | Handles a production incident: triage, communication, post-mortem. |
| `standup` | Writes a progress update (yesterday, today, blockers) from recent activity. |

**Engineering**

| Skill | What it does |
|---|---|
| `architecture` | Writes an architecture decision record (ADR) with trade-offs, or evaluates a design. |
| `system-design` | Designs a system or service before coding: API, data model, split into parts. |
| `code-review` | Reviews changes before merge or release: security, performance, correctness. |
| `debug` | Diagnoses and fixes a bug from an error message or abnormal behaviour. |
| `tech-debt` | Spots, classifies and prioritises technical debt. |
| `testing-strategy` | Defines a test strategy and plan: unit, integration, E2E, coverage. |
| `documentation` | Writes or updates technical documentation: README, `docs/`, install guide, runbook. |

**Research and product**

| Skill | What it does |
|---|---|
| `user-research` | Prepares a user study: interview guide, usability test, questionnaire. |
| `research-synthesis` | Turns interviews, surveys, tickets and reviews into themes and priorities. |
| `veille-existant` | Wide survey of what already exists, per sub-function, before proposing or designing anything for a project with constraints (parts, licences, buy or build): a table of options, a recomputable matrix, the decision in a pop-up. The `veilleur` agent does the legwork. |

## Hooks

Hooks live in [`hooks/`](hooks/) and are registered in [`claude/settings.modele.json`](claude/settings.modele.json). They are plain Python scripts that read the event as JSON on stdin; they cost no tokens when they have nothing to say, and each one is optional. `hooks/tests_finir_la_file.sh` is a test script, not a hook.

> [!NOTE]
> **Non-exhaustive list: this is a snapshot and changes as the pipeline evolves. Check the `hooks/` folder and the settings template for the current state.**

**Four hooks can block:** `garde_worktree` (denies deleting a worktree or branch that holds unmerged work, and asks before a push to prod or a force push), `protege_fichiers` (denies `.env` writes, asks before recursive deletes), `finir_la_file` and `fini_sans_rapport` (both at the Stop event, they refuse to let a turn end). All the others only remind, inject context or log, and never block.

| Hook | Event | What it does |
|---|---|---|
| `anciennes_a_supprimer` | UserPromptSubmit | Reminds you to delete the old conversations listed in the "conversations to delete" section of `SUIVI.md`. Silent when the list is empty. |
| `boucle_compact` | UserPromptSubmit | Detects a compaction loop (2 or more compactions in 15 minutes) and asks Claude to propose a clean handover instead. Never blocks. |
| `claude_md_taille` | UserPromptSubmit | Tells Claude when the project `CLAUDE.md` is over about 15 KB (the cleanup then follows `menage-claude-md`). |
| `conso_5h` | statusLine | Not an event hook: the status line. Writes the 5-hour and 7-day usage to a JSON file and prints a short line in the status bar. No network, no tokens. |
| `etat_git` | SessionStart | Injects a short git state: branch, worktree, uncommitted files, whether the branch is online. Empty outside a repository. |
| `finir_la_file` | UserPromptSubmit + Stop | Always on. At Stop, **blocks** a turn that ends on an announcement while the queue still holds work; Claude may stop only with a `FIN : <reason>` line or a pending question. 4 retries max per session; the counter resets at each user message. |
| `fini_sans_rapport` | Stop | **Blocks** a "done" on an interface task that has no comparison proof (a recent report or diff image, or a validated version in `DERNIERE_VERSION.md`). It reads `hooks/chantiers_ui.txt`, a list of code folders paired with their `DERNIERE_VERSION.md`; that file is **not part of this repository**, so create your own (or set `CHANTIERS_UI_TXT`) for the hook to have any effect. Escape hatch: say "vérification non faite". |
| `garde_worktree` | PreToolUse (Bash, PowerShell, session and worktree tools) | **Blocks** deleting a worktree or branch that still holds unmerged work, and the session delete or archive tools in that case; pushes to prod and force pushes are refused or asked. Pushing the private backup is free. |
| `git_fin_tour` | Stop | At the end of a turn, lists the files this session modified and did not commit. One non-blocking reminder. |
| `journal_messages` | UserPromptSubmit + SessionStart (compact) | Logs every user message verbatim to disk (zero tokens) and replays the last 40 after a compaction, so no request is lost. |
| `memoire_methodes` | PreCompact | Adds an instruction to the compaction summary so that the project's reference scripts and exact commands, and the path of `SUIVI.md`, survive. |
| `protege_fichiers` | PreToolUse (Write, Edit, Bash, PowerShell) | **Blocks** writes to `.env` files (`.env.example` and `.env.sample` are allowed) and asks before a recursive delete. |
| `rangement_fille` | SessionStart | Housekeeping for a session opened by a handover: acts only if a recent (under 15 minutes), unused handover marker exists. Otherwise silent. |
| `rappel_parallele` | PreToolUse (Agent) | Reminder only: when `SUIVI.md` has two or more pending queue items, nudges to launch the independent ones in parallel, or to write "sequential: same file X". |
| `rappel_valide` | UserPromptSubmit | When your message looks like an OK on a deliverable, reminds the session to call `rangeur` in the same turn. |
| `suivi_taille` | UserPromptSubmit | Warns once per conversation when `SUIVI.md` is over 8 KB. |

## Tidy by construction

<p align="center"><img src="assets/tidy.svg?v=5" alt="Tidy by construction. Left: versions are a sliding pair, the current and the previous one stay in the folder and older ones move to the archive folder. Right: SUIVI.md is rewritten clean instead of stacked."></p>

Tidiness is a job given to an agent, not a good intention.

- **`rangeur` agent.** Records validated work and tidies the project: it moves, never deletes (a separate cleanup mode deletes, with an inventory and a short report). Folders are organised by *kind* of content, nothing is left loose at the root.
- **`DERNIERE_VERSION.md`** in each folder names the validated version and the current one. A colour, a file or a version is read from there, never from memory.
- **Sliding pair.** Current + previous are kept as a safety net (V1.1/V1.2, then V1.2/V1.3...). The rest goes to `_archive/`, never by date alone, and nothing is archived while `DERNIERE_VERSION.md` is silent.
- **Dated file names:** `<object>_YYYY-MM-DD_HHMM.<ext>`, so the latest one is never ambiguous.
- **A `LISEZ-MOI.md` per folder** (goal, validated colours, decisions and their *why*, key files, next step) and an `INDEX.md` at the root, one line per item.
- **`SUIVI.md` is rewritten, not appended.** Target ~5 KB: decisions in force, what failed and why, exact next step. A hook warns above 8 KB. The finished part moves to `docs/`.
- **Archives lose nothing.** The measured rule from [`docs/SUIVI_ALLEGEMENT.md`](docs/SUIVI_ALLEGEMENT.md): move without rewriting, keep exact values and ordered lists, keep an index of the archives. A lightened file once lost the order of a list; that is why the rule exists.

## Git without loss

Nothing is left uncommitted, nothing is merged behind your back, nothing leaves the machine without a reason.

| Layer | What it does |
|---|---|
| **One worktree per project** | Persistent. The next session resumes the same worktree; forks and agents all report to it. Commits happen as you go. |
| **Merge on your OK** | Local `master` moves only on your explicit OK: a `validated: ...` commit plus a `valide-YYYY-MM-DD-<subject>` tag. Two projects on one repo: files in common are checked first, conflict means `merge --abort` and a question. |
| **Private backup** | `<Project>-Dev`, proposed at the start of a project, visibility checked private before every push, then pushed on each commit. |
| **Prod** | Never without "push to prod". |
| **`garde_worktree` hook** | Pushing to the backup is free; pushing to prod, force pushes, and deleting a worktree or branch with unmerged work are refused or asked. |
| **`git_fin_tour` hook** | At the end of every turn, lists the files this session changed and did not commit. |
| **`etat_git` hook** | At session start, injects branch, worktree, uncommitted files, online or not. |
| **`git-propre` skill** | Reports **green** or **red** at the end of a task: uncommitted files, unmerged branches, leftover worktrees. 18 tests replay every case. |
| **Closing a conversation** | "range et nettoie" ends with **"supprimable : oui"** or the list of what remains. |
| **Titles** | Conversations are named `Project : what`, so you can find the one you want. |

## Lucid and agile

- **A numbered queue.** Each request is added to `SUIVI.md` *before* it is handled. A burst of five messages loses none of them, and the first line of the answer says what was understood.
- **Finish the queue, day and night.** The `finir_la_file` hook keeps Claude working through the queue instead of ending a turn on "I will wait". It may stop only with a `FIN : <reason>` line (queue empty, agent running in the background, blocking question, real blocker, quota nearly spent), and gives up after 4 retries per session.
- **A recap block** ("Où on en est", see [below](#where-am-i-recap-block)): done, running, to do, waiting for you. Never twice the same in a row.
- **Handover instead of a giant chat.** The `passation` skill commits, then opens a fresh session in the same worktree with "read `SUIVI.md` and continue at the exact next step". The cost lives in long conversations re-read at every message, so the context is kept light. When the main session has daughter sessions, it warns each one first; the new main session detaches and files itself, then re-creates each daughter under itself (the app has no tool to re-parent a session), the old daughter sends its state to its replacement ("received, taken over"), and only then does the old mother delete the old daughter. The old mother is deleted last.
- **The right model for the job.** Haiku reads and tests, Sonnet writes, Opus is called on hard points. The main thread designs, decides and verifies.
- **Hard points go up, not around.** `architecte` (Opus) is called when a test stays red after two fixes, when two docs contradict, or when a visual keeps being rejected. An `advisor` is consulted before locking an approach and before declaring "done".
- **No workaround.** A test that demands an exception, or two tests that contradict each other, stay red. They go to `architecte` or to you.

## Mockup to code, without drift

A validated mockup is **the reference**, not a suggestion.

- **No code before a mockup you validated** for a new screen or app. The code must *look like* it: sizes, spacing, colours, texts, order, states.
- **Validated, then ported.** Your OK triggers `rangeur` in the same turn (version line + commit). The code is written from the validated **file**, never from a summary.
- **Every page of the inventory** gets a real capture at 1440 and 375 px, compared with the mockup, before it is ticked.
- **Adjustments go to the mockup first**, then to the code. The mockup stays the reference.

Details in [the gate](#from-mockup-to-merge) below.

## Safe to publish

- **Public push = clean scan first.** A push to a *public* repository requires a clean `scan.sh` beforehand; a private backup gets a lighter review. The full security scan runs before any production release and on any finished deliverable, from the main thread, never from an agent.
- **Secrets stay out.** The `protege_fichiers` hook refuses `.env` writes and asks before recursive deletes.
- **Nothing private is published.** This repository went through the same rule before you saw it.

## The cycle

<p align="center"><img src="assets/cycle.svg?v=4" alt="The cycle, as a loop with a moving dot: request, queue, agents, verify, commit, private backup, your OK, master. Without your OK the work continues on the worktree. The prod remote is pushed only on an explicit order."></p>

## A day without losing anything

<p align="center"><img src="assets/day.svg?v=4" alt="Timeline of a working day in seven steps: start with a git state report, ask and number the request, work with agents and commit as you go, check for uncommitted files, validate with your OK and a tag, hand over to a fresh session in the same worktree, close with a verdict on whether the conversation can be deleted."></p>

## From mockup to merge

How a piece of work travels, from the idea to your `master`. Nothing reaches `master` without your explicit OK.

```mermaid
flowchart LR
    A[Request] --> B[Queue in SUIVI.md]
    B --> C{UI work?}
    C -- yes --> D[Mockup<br/>validated by you]
    D --> E[Code from the<br/>validated file]
    C -- no --> E
    E --> F[Commits on the<br/>project worktree]
    F --> G[rangeur + git-propre<br/>check]
    G --> H{Your OK?}
    H -- no --> F
    H -- yes --> I[Merge into<br/>local master + tag]
    I --> J[Private backup push<br/>Project-Dev]
    I -. only on 'push to prod' .-> K[prod remote]
```

| Step | Rule |
|---|---|
| **Queue** | Every request is numbered in `SUIVI.md` before it is handled. A burst of messages loses nothing. |
| **Mockup first** | For a new screen or app, no code before a mockup you validated. The code must *look like* it. |
| **Worktree per project** | One persistent worktree per project (not per conversation). The next session resumes the same worktree. Commits happen as you go, nothing is left uncommitted. |
| **Merge on your OK only** | `master` (local) is touched only after your explicit OK, followed by a `validated: ...` commit and a `valide-YYYY-MM-DD-<subject>` tag. No OK: work continues on the worktree. |
| **Private backup** | A private GitHub repo `<Project>-Dev` is **proposed by pop-up** at the start of a project (you can say "stay local") and pushed at each commit once you accept. Visibility is checked private before each push. |
| **`prod` remote** | Pushed **only** when you say "push to prod". Never anything else. |

<details>
<summary><b>The "validated, then ported" gate</b></summary>

Born from a site that was coded far from its mockup:

1. Your OK triggers `rangeur` **in the same turn**: a line in `DERNIERE_VERSION.md` (exact file, your sentence, date) and a local commit. A visual decision without your quote is forbidden, even by an agent.
2. The code is written from the validated **file**, never from a summary.
3. "Keep the back end of X" means keep routes, data and API. The front end is **rebuilt** from the mockup, never the old template patched page by page.
4. Every page of the inventory gets a real capture at 1440 and 375 px, compared with the mockup, before it is ticked.
5. The production build is tested **served over http** with its interactions, not only from source.
6. Versions are kept as a **sliding pair** (current + previous); older ones go to `_archive/`.

</details>

## The `git-propre` skill

At the end of every task, and before any handover, the main thread runs `git-propre` right after `rangeur`. A script then **reports** (it changes nothing) exactly what is left behind. A non-zero exit code blocks the handover.

| Mode | When | What counts |
|---|---|---|
| **Strict** | The folder is entirely yours | Anything uncommitted, any branch not merged, any worktree left over |
| **Files** | A shared folder, other sessions work in it | Only the files **this session** wrote. Branch ahead of `master` is information ("waiting for your OK"). Everything else is listed as "not mine", never red |

- Own commits only: files added one by one, never `git add -A` in a shared folder.
- Merge only with your OK, with a shared-files check against the other project branches first (overlap = a pop-up). Conflict: `merge --abort`, pop-up, branch kept.
- No `worktree remove` or `branch -d` without a validated merge; never `-D`, never `--force`.
- **18 tests** replay every case on throwaway repositories: [`tests_git_propre.sh`](skills/git-propre/tests_git_propre.sh).

```bash
bash skills/git-propre/tests_git_propre.sh
```

Files: [`SKILL.md`](skills/git-propre/SKILL.md), [`git_propre.py`](skills/git-propre/git_propre.py).

## Where am I? (recap block)

At the end of each task, and when you write and something changed, the session prints a short block, **never twice the same in a row**:

```
Où on en est
✅ add the export button
🔄 fix the login redirect
⬜ write the changelog
❓ keep the old logo? (waiting for you)
```

It keeps the open items plus the last two done ones; anything you have already seen and answered is dropped. Between two micro-tasks: silence.

## How delegation works

<p align="center"><img src="assets/flow.svg?v=4" alt="Delegation flow. The Claude main thread designs and decides, then sends one deliverable each to lecteur (reads, Haiku), testeur (tests, Haiku), executant (writes code, Sonnet) and architecte (hard problems, Opus). Everything goes through one verification, then done with proof."></p>

The main thread never does the heavy reading or writing itself. It designs, hands out bounded tasks, and verifies once at the end. Rules that came out of the measurements:

- **One deliverable per agent.** An agent never waits more than 5 minutes (the agent prompt cache lasts 5 minutes).
- **No workaround to turn a test green.** A contradiction stays red and goes to `architecte` or to you.
- **Independent requests run in parallel** (up to 3 agents by default); a reminder hook nudges when the queue holds two or more independent items.
- **One shared rules file:** [`AGENTS.md`](AGENTS.md), imported by `CLAUDE.md` (same rules for any agent you plug in).

## Measured savings

Real FastAPI codebase, hard task (LRU eviction, retention, paginated replay), 7 tests already failing before the change.

<p align="center"><img src="assets/savings.svg?v=4" alt="Bar chart of Claude spend: Sonnet alone 2.01 dollars with 19 failing tests, Sonnet with agents 2.57 with 14, Opus alone 4.04 with 21, Opus with agents 3.44 with 9."></p>

| Lever | Measured | Source |
|---|---|---|
| Read with Grep and line ranges instead of the whole 4,000-line file | **233 k vs 625 k** tokens, 4.4x less in equivalent cost | [`mesures.md`](results/mesures.md) |
| `lecteur` / `chercheur-web` instead of a generic agent | The generic agent measured **5x** more expensive | [`mesures.md`](results/mesures.md) |
| Sonnet instead of Opus, same test score on two tasks | About **45-50 %** cheaper | [`config-stable.md`](results/config-stable.md) |
| Medium instead of high effort | Same result, about 50 % less reasoning | [`config-stable.md`](results/config-stable.md) |
| Long pauses | The main-thread cache lasts 1 h: 23 % of it was lost to pauses over 14 days on the author's machine | [`config-stable.md`](results/config-stable.md) |
| Plugins and MCP you do not use | A fixed base of ~78 k tokens is re-read at every message | [`contexte_cache.md`](docs/global/contexte_cache.md) |

An agent is not free: it recreates ~20-30 k of cache at start-up, so it pays off only if it saves the main thread more than ~30 k. Calibration: Pro plan, Opus-equivalent tokens (input 1, cache created 2, cache read 0.1, output 5, Sonnet 0.6, Haiku 0.2). More benches, the second task and the raw logs are in [`results/`](results/); a PDF summary is in [`Rapport_tests_pipeline.pdf`](Rapport_tests_pipeline.pdf).

<details>
<summary><b>Second task, bounded benches and the hard investigation</b></summary>

**ENH-006 (medium: per-session limiter + batch)**

| Setup | Claude cost | Failing tests |
|---|---|---|
| Sonnet alone | 0.64 $ | 8 |
| Sonnet + agents | 0.89 $ | 8 |

- **T8, T9, T10**: saturated (same score everywhere), only cost separates them. On T10, agents cost about 1.85x Sonnet alone ([`mesures_t10`](results/mesures_t10_2026-10-16.md)).
- 7 existing tests contradicted the plan on purpose, so a few extra red tests are not necessarily faults.

</details>

## Runs without you

- **Sessions that create their own sessions.** The `passation` skill checks that `SUIVI.md` is clean, **commits locally first**, opens a fresh session in the **same project worktree** with "read `SUIVI.md` and continue at the exact next step", then offers to delete the old one. Needs the desktop app's session tools ([`skills/passation`](skills/passation/SKILL.md)). Three cases are handled: (1) a lone main session, (2) a saturated daughter session, replaced by its mother under the same worktree ([`fille-saturee.md`](skills/passation/references/fille-saturee.md)), (3) a main session that still has daughters ([`mere-avec-filles.md`](skills/passation/references/mere-avec-filles.md)): the main session warns each daughter and waits for "ready"; the new main session detaches itself, files itself, then **re-creates every daughter under itself** (the app offers no way to re-parent a session); each old daughter sends its state to its replacement ("received, taken over"); only then does the old mother delete the old daughters, and the old mother is deleted last. This order is only partially tested in real use (the old-daughter deletion path is verified; the daughter-to-daughter transfer is not yet).
- **`SUIVI.md` = current state only.** Rewritten, never appended: decisions, what failed, exact next step.
- **Blocked? Keep going.** The question goes in "Questions en attente", the safest reversible option is taken, and everything is asked in one pop-up when you are back.
- **Guard rails.** Hooks cap `SUIVI.md` and `CLAUDE.md` size, break compaction loops, protect `.env` files and recursive deletes, and refuse to lose work left in an unmerged worktree. Pushing stays on your explicit order.

Rules in full: [`claude/CLAUDE.md`](claude/CLAUDE.md).

## Honest limits

> [!WARNING]
> - **n = 1 or 2 per setup.** Run-to-run variance was not measured; a few failing tests of difference can be noise.
> - **One codebase** (a single FastAPI backend, two tasks). Benches T8-T10 are saturated: they say something about cost only.
> - **The "3x productivity" claim is NOT proven.** What is proven: reading with Grep and line ranges costs 4.4x less (233 k vs 625 k tokens), and Sonnet instead of Opus is about 45-50 % cheaper at the same test score.
> - Quota figures are noisy and account-dependent.
> - Token figures come from one author's machine and plan; yours will differ.
> - `passation` relies on the desktop app's session tools. Elsewhere, use the manual steps.
> - Model names, sandbox flags and the shell wording in `cx.sh` are specific to one Windows machine and one account at one point in time.
> - The git workflow (worktrees, `<Project>-Dev` backup, tags) is tuned to one person's habits; read [`claude/CLAUDE.md`](claude/CLAUDE.md) and trim what you do not want.

## Repository map

```
INSTALL.md   Install procedure for Claude Code to execute (+ manual fallback)
AGENTS.md    Shared rules (Claude Code and Codex); CLAUDE.md imports it
agents/      Sub-agent definitions          skills/   Skills (SKILL.md each)
hooks/       Python hooks and status line   claude/   Global rules + settings template
codex/       cx.sh wrapper (optional)       results/  Measurements and reports
docs/        Delegation, cache, routines, mockups      assets/  README visuals (SVG)
```

## License and thanks

MIT, see [`LICENSE`](LICENSE). Ideas and inspiration from [obra/superpowers](https://github.com/obra/superpowers) and [greensock/gsap-skills](https://github.com/greensock/gsap-skills) (MIT). No text copied.
