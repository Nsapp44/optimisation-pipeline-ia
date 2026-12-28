<div align="center">

<img src="assets/hero.svg?v=5" alt="Optimisation Pipeline IA. One human plus Claude Code: tidy, traceable, nothing lost. Animated git graph: a project branch gets three commits, waits for your OK, then merges into master.">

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
**[Who does what](#who-does-what-by-type-of-creation)** ·
**[Agents](#agents)** ·
**[Skills](#skills)** ·
**[Hooks](#hooks)** ·
**[Limits](#honest-limits)**

</div>

It **delegates** reading, writing and testing to cheap sub-agents, **saves tokens** with guard-rail hooks, keeps **one git worktree per project** and merges only when you say OK. It works with Claude Code alone. If you also have Codex, images go to GPT through it; if not, it goes without.

> [!TIP]
> ### Delete a conversation without leaving a stray worktree
> Say: **"range et nettoie, dis-moi quand c'est supprimable"** ("tidy up and clean up, tell me when it is safe to delete").
> - The session tidies, commits, merges the project worktree into `master` only with your OK, removes the worktree, and ends with **"supprimable : oui"** or the exact list of what is left.
> - Saying only **"range et nettoie"** is ambiguous (it can also mean "I am changing phase"). The session then asks one question: **keep the worktree for another phase**, or **delete the conversation (full cleanup)**.
> - When you say "thanks, it's done", the session reminds you of this sentence in one line.
> - A plain folder **without git** is tidied, then declared deletable. The folder itself is **never deleted**.

<p align="center"><img src="assets/stats.svg?v=5" alt="What is inside: 16 agents, 42 skills, 19 hook scripts, 30 second install"></p>

## Install in 30 seconds

```bash
git clone https://github.com/Nsapp44/optimisation-pipeline-ia
cd optimisation-pipeline-ia
claude
# then paste:  Read INSTALL.md and do it.
```

Claude checks your setup, backs up your `~/.claude`, copies agents, skills, hooks and docs, registers the hooks in `settings.json` itself, verifies, and asks you to restart. It never overwrites a file without showing you the diff. Full steps and a manual fallback: [`INSTALL.md`](INSTALL.md).

> [!NOTE]
> Built for Windows, with Python 3 and Git Bash. The procedure is written for Claude Code to execute and has not been run end to end on a clean profile. Try it on a throwaway profile first.
>
> Keep the clone where it is: the installed files point back to it. Two extras need a manual step, both covered in [`INSTALL.md`](INSTALL.md): a `claude setup-token` token in `CLAUDE_CODE_OAUTH_TOKEN` for [`outils/seul.py`](outils/seul.py), and your own `mots-interdits.txt` (one private word per line, never published) next to `scan.sh` for the `publier-repo` skill.

## Why this repo exists

The claim is simple: **a human and Claude Code can work fast and stay clean at the same time**. Not "fast, then tidy up later". The rules below are enforced by agents, hooks and skills, so they hold on a bad day too.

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
| **Cost** | A generic agent for everything | Named agents, each on the cheapest model that can do its job; generic agents are denied |

## How the pipeline works: agents, skills, hooks

The logic is a division of labour. The **main thread** (Sonnet, medium effort) **asks, decides and verifies**; it never draws. **Agents** do the reading, writing, testing and judging. **Skills** carry the know-how, loaded only when the task needs it. **Hooks** enforce the rules automatically, so they hold even when nobody remembers them. Agents, skills and hooks are written in French; Claude reads them fine.

> [!NOTE]
> **This is a snapshot and changes as the pipeline evolves.** Counts at the time of writing: 16 agents, 42 skills, 19 hook scripts.

## Who does what, by type of creation

Some creations go to the agents, others to a **lone Opus**: a fresh Claude with no house instructions or agents, started by [`outils/seul.py`](outils/seul.py) with a short request and your exact words ([template](docs/demande_type_opus_seul.md)). Your feedback goes back word for word into the same session.

| Creation | Who makes it | Skills |
|---|---|---|
| Client document | `doc-haut-de-gamme` | the agent's own |
| Application, website | `architecte` designs, `executant-ui` codes, `architecte` checks | the agents' own |
| Animated page | lone Opus | 6 to choose from (GSAP, brand) |
| Video, brand | lone Opus | none |
| 3D object | lone Opus | 5 to choose from (Blender) |

The recipes are detailed in [`docs/recettes_validees.md`](docs/recettes_validees.md) and the method, from interview to delivery, in [`docs/methode_bureau_etude.md`](docs/methode_bureau_etude.md) (both in French).

## Agents

Sub-agents live in [`agents/`](agents/), one Markdown file each; the front matter sets the model, the allowed tools and the skills preloaded. **Model rule:** Haiku for mechanical work (reading, listing, running a command and reporting), Sonnet for execution, Opus for design and judgement. Generic agents (`general-purpose`, `claude`, `Plan`) are denied.

**Design and judgement (Opus)**

| Agent | What it does and when it is called |
|---|---|
| `architecte` | Designs, and unblocks: a test still red after two fixes, a workaround about to be written, a test and a doc contradicting each other, a visual rejected twice. Guides; another agent applies. |
| `doc-haut-de-gamme` | Makes client documents (presentation, brochure, catalogue), one phase per call, with your validation between phases. |
| `relecteur` | Read-only second look at a big job: before the approach is locked, before "done", or when the same error comes back. |
| `apprentissage` | For a blocked or iterative task: looks for a method by trial and measurement, then writes it down. |
| `optimiseur-cout` | Measures "same quality, cheaper" with A/B trials, one lever at a time. |
| `fabricant-skills` | The only one allowed to write a skill or an agent file. |

**Execution and control (Sonnet)**

| Agent | What it does and when it is called |
|---|---|
| `executant` | Writes the code of a part that is already designed. Minimal diff; the main thread reads it before saying "done". |
| `executant-ui` | Same for interfaces (web or Qt), with the screen, brand and animation skills. |
| `vectoriseur-svg` | Produces and checks laser-engraving SVG files against the validated version. |
| `chercheur-web` | All web research, with URLs and licences. |
| `chasseur-erreurs` | Hunts silent errors at the end of a coding job. |
| `securite-web` | Checks secrets, injections and security headers, together with the previous one. |
| `seo` | Audits the SEO of a site. |
| `rangeur` | Tidies, records validated versions, and recalls what exists and what was rejected. |

**Mechanical work (Haiku)**

| Agent | What it does and when it is called |
|---|---|
| `lecteur` | Reads and summarises, from 3 files or about 300 lines. |
| `testeur` | Runs tests, builds and captures; never edits a file. |

## Skills

Skills live in [`skills/`](skills/), one folder each with a `SKILL.md` whose description tells Claude when to load it. Heavy details sit in side files read on demand, so a skill costs almost nothing until it is used. Origins and licences of the copied skills: [`NOTICE.md`](NOTICE.md).

**Creation and brand**

| Skill | What it does |
|---|---|
| `ideation` | Runs before any proposal when the shape of something is not decided yet. |
| `identite-marque` | Brand rules for every visible element of a site or app; avoids the generic "made by AI" look. |
| `kit-composants-marque` | Produces a brand's own component kit: buttons, fields, cards, navigation. |
| `maquette-canevas` | Makes, checks and publishes a clickable screen mockup before coding. |
| `phase-da-contenu` | Art direction phase before any new social media content. |
| `doc-haut-de-gamme` | Rules for high-end client documents. |
| `prompts-chatgpt-images` | Writes image prompts (sections, orthographic views, plan boards) before modelling. |
| `codex-gpt` | Talks to GPT through Codex (optional): any image, a second opinion, a last-resort help on a bug. |

**Screens**

| Skill | What it does |
|---|---|
| `verif-ecran` | Captures a Qt app or a web page before "done" and compares it with the mockup. |
| `qt-ui-design` | Designs or audits a desktop Qt / PySide6 interface. |
| `web-design-guidelines` | Reviews web interface code against best practices. |
| `design-critique` | Structured feedback on a mockup or interface. |
| `ux-copy` | Writes or reviews interface text. |
| `accessibility-review` | WCAG 2.2 AA audit. |

**Web animation**

| Skill | What it does |
|---|---|
| `gsap-core` | Tweens, easing, stagger, reduced motion. |
| `gsap-timeline` | Chained animations. |
| `gsap-scrolltrigger` | Scroll-driven animation, pinning, scrub. |
| `gsap-plugins` | Flip, Draggable, SplitText, MorphSVG and other plugins. |
| `gsap-performance` | Fixes janky animation. |
| `blender-anim-web` | Scroll-driven product animation from a Blender draft. |

**3D with Blender**

| Skill | What it does |
|---|---|
| `blender-methode-fidelite` | Order of steps to rebuild a concept image faithfully in 3D. |
| `blender-modelisation-bpy` | Geometry: camera matching, volumes, measured overlap. |
| `blender-lumiere-fidelite` | Lighting a clay render to match the concept. |
| `blender-analyse-lumieres` | Finds where each light of a concept comes from before placing lamps. |
| `blender-textures-relief` | Materials, textures, fake relief and UVs. |
| `blender-baking` | When and how to bake. |
| `blender-planches-reference` | Reference boards before modelling. |

**Video**

| Skill | What it does |
|---|---|
| `verif-visuelle-video` | Measures and eye checks on a video after each render or edit. |

**SEO**

| Skill | What it does |
|---|---|
| `seo-audit` | Full SEO audit with prioritised fixes. |
| `technical-seo` | Indexing, `robots.txt`, sitemap, speed. |
| `on-page-seo` | One page: title, meta, keyword, intent. |
| `schema-markup` | JSON-LD for rich results. |
| `internal-linking` | Internal links and orphan pages. |
| `broken-links` | Broken links and 404s. |
| `ai-visibility` | Visibility in AI answers. |
| `keyword-clustering` | Groups keywords into topics mapped to pages. |

**Organisation and delivery**

| Skill | What it does |
|---|---|
| `passation` | Handover to a fresh conversation. |
| `git-propre` | The "nothing is left lying around in git" check. |
| `publier-repo` | Publishes a public repository: README, anonymisation, secret scan. |
| `menage-claude-md` | Shrinks a project `CLAUDE.md` without losing anything. |
| `veille-existant` | Wide survey of what already exists before designing anything. |
| `deploy-checklist` | Pre-production check. |

## Hooks

Hooks live in [`hooks/`](hooks/) and are registered in [`claude/settings.modele.json`](claude/settings.modele.json). They are plain Python scripts that read the event as JSON on stdin; they cost no tokens when they have nothing to say, and each one is optional.

**Five hooks can block:** `garde_worktree` (denies deleting a worktree or branch that holds unmerged work, asks before a push that is not a plain push to the private backup), `protege_fichiers` (denies `.env` writes and recursive deletes), `garde_creation` (stops the main thread from drawing a mockup itself), `finir_la_file` and `fini_sans_rapport` (both at the Stop event, they refuse to let a turn end). The others only remind, inject context or log.

| Hook | Event | What it does |
|---|---|---|
| `anciennes_a_supprimer` | UserPromptSubmit | Reminds you to delete the old conversations listed in `SUIVI.md`. |
| `boucle_compact` | UserPromptSubmit | Detects a compaction loop (two compactions within 15 minutes) and asks for a clean handover. |
| `claude_md_taille` | UserPromptSubmit | Warns when a `CLAUDE.md` gets too big. |
| `conso_5h` | statusLine | The status line: 5-hour and 7-day usage, no network, no tokens. |
| `etat_git` | SessionStart | Injects a short git state. |
| `finir_la_file` | UserPromptSubmit + Stop | **Blocks** a turn that ends on an announcement while the queue still holds work; Claude may stop with a `FIN : <reason>` line or a pending question. 4 retries max. |
| `fini_sans_rapport` | Stop | **Blocks** a "done" on an interface task with no comparison proof. Detects an interface project on its own: from the current folder up to 3 parents, it looks for a `DERNIERE_VERSION.md` or a `maquette*` entry (a `DERNIERE_VERSION.md` alone also needs a visual clue). Optional `hooks/chantiers_ui.txt` (code folder and its `DERNIERE_VERSION.md`), not part of this repository. |
| `garde_creation` | PreToolUse (Write, Edit, Bash, PowerShell) | **Blocks** the main thread from writing more than about 30 lines of a page or SVG in a mockup folder. Agents are not affected. |
| `garde_worktree` | PreToolUse (Bash, PowerShell, session and worktree tools) | **Blocks** losing unmerged work; asks before pushing anywhere but the private backup, or forcing. |
| `git_fin_tour` | Stop | Lists files this session changed and did not commit. |
| `journal_messages` | UserPromptSubmit + SessionStart (compact) | Logs your messages to disk and replays the last ones after a compaction. |
| `memoire_methodes` | PreCompact | Keeps the reference scripts and the path of `SUIVI.md` in the compaction summary. |
| `protege_fichiers` | PreToolUse (Write, Edit, Bash, PowerShell) | **Blocks** writes to `.env` files (examples allowed) and recursive deletes. |
| `rangement_fille` | SessionStart | Housekeeping for a session opened by a handover. |
| `rappel_parallele` | PreToolUse (Agent) | Nudges to launch independent queue items in parallel. |
| `rappel_valide` | UserPromptSubmit | When a message looks like an OK, reminds to call `rangeur`. |
| `rappel_visuel` | UserPromptSubmit | On a visual or document request, recalls the creation method and recipes. |
| `suivi_courant` | (helper) | Not a hook: finds the current `SUIVI.md` for the other hooks. |
| `suivi_taille` | UserPromptSubmit | Warns once when `SUIVI.md` is over 8 KB. |

## Tidy by construction

<p align="center"><img src="assets/tidy.svg?v=5" alt="Tidy by construction. Left: versions are a sliding pair, the current and the previous one stay in the folder and older ones move to the archive folder. Right: SUIVI.md is rewritten clean instead of stacked."></p>

Tidiness is a job given to an agent, not a good intention.

- **`rangeur` agent.** Records validated work and tidies the project: it moves, never deletes (a separate cleanup mode deletes, with an inventory and a short report). Folders are organised by *kind* of content, nothing is left loose at the root.
- **`DERNIERE_VERSION.md`** in each folder names the validated version and the current one. A colour, a file or a version is read from there, never from memory.
- **Sliding pair.** Current + previous are kept as a safety net (V1.1/V1.2, then V1.2/V1.3...). The rest goes to `_archive/`, never by date alone, and nothing is archived while `DERNIERE_VERSION.md` is silent.
- **Dated file names:** `<object>_YYYY-MM-DD_HHMM.<ext>`, so the latest one is never ambiguous.
- **A `LISEZ-MOI.md` per folder** (goal, validated colours, decisions and their *why*, key files, next step) and an `INDEX.md` at the root, one line per item.
- **`SUIVI.md` is rewritten, not appended.** Target ~5 KB: decisions in force, what failed and why, exact next step. A hook warns above 8 KB. The finished part moves to `docs/`.
- **Archives lose nothing.** Move without rewriting, keep exact values and ordered lists, keep an index of the archives. A lightened file once lost the order of a list; that is why the rule exists.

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
- **Handover instead of a giant chat.** The `passation` skill commits, then opens a fresh session in the same worktree with "read `SUIVI.md` and continue at the exact next step". The cost lives in long conversations re-read at every message, so the context is kept light (automatic compaction at 200,000 tokens). When the main session has daughter sessions, it warns each one first; the new main session detaches and files itself, then re-creates each daughter under itself (the app has no tool to re-parent a session), the old daughter sends its state to its replacement ("received, taken over"), and only then does the old mother delete the old daughter. The old mother is deleted last.
- **The right model for the job.** The conversation runs on Sonnet (medium effort). Haiku reads and tests, Sonnet writes, Opus designs and judges.
- **Hard points go up, not around.** `architecte` (Opus) is called when a test stays red after two fixes, when two docs contradict, or when a visual keeps being rejected. On a big job, `relecteur` (Opus, read-only) reviews before the approach is locked and again before "done".
- **No workaround.** A test that demands an exception, or two tests that contradict each other, stay red. They go to `architecte` or to you.

## Mockup to code, without drift

A validated mockup is **the reference**, not a suggestion.

- **Questions first.** The need is written down before anything is proposed ([method](docs/methode_bureau_etude.md), in French).
- **No code before a mockup you validated** for a new screen or app. The code must *look like* it: sizes, spacing, colours, texts, order, states.
- **Validated, then ported.** Your OK triggers `rangeur` in the same turn (version line + commit). The code is written from the validated **file**, never from a summary.
- **Every page of the inventory** gets a real capture at 1440 and 375 px, compared with the mockup, before it is ticked.
- **Adjustments go to the mockup first**, then to the code. The mockup stays the reference.

Details in [the gate](#from-mockup-to-merge) below.

## Safe to publish

- **Public push = clean scan first.** A push to a *public* repository requires a clean `scan.sh` beforehand; a private backup gets a lighter review. A full security scan is for big jobs (architecture, authentication, payment, or every few months), from the main thread; otherwise the changes are scanned before a production release or a delivery.
- **Two reviews at the end of a coding job.** `chasseur-erreurs` (silent errors) and `securite-web` run together on the touched files.
- **Secrets stay out.** The `protege_fichiers` hook refuses `.env` writes and recursive deletes.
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

The main thread never does the heavy reading or writing itself. It designs, hands out bounded tasks, and verifies once at the end. The rules:

- **One deliverable per agent.** An agent never sits waiting more than 5 minutes: long commands run in the background.
- **No workaround to turn a test green.** A contradiction stays red and goes to `architecte` or to you.
- **Independent requests run in parallel** (up to 3 agents by default); a reminder hook nudges when the queue holds two or more independent items.
- **One shared rules file:** [`AGENTS.md`](AGENTS.md), imported by `CLAUDE.md` (same rules for any agent you plug in).

## Runs without you

- **Sessions that create their own sessions.** The `passation` skill checks that `SUIVI.md` is clean, **commits locally first**, opens a fresh session in the **same project worktree** with "read `SUIVI.md` and continue at the exact next step", then offers to delete the old one. Needs the desktop app's session tools ([`skills/passation`](skills/passation/SKILL.md)). Three cases are handled: (1) a lone main session, (2) a saturated daughter session, replaced by its mother under the same worktree ([`fille-saturee.md`](skills/passation/references/fille-saturee.md)), (3) a main session that still has daughters ([`mere-avec-filles.md`](skills/passation/references/mere-avec-filles.md)): the main session warns each daughter and waits for "ready"; the new main session detaches itself, files itself, then **re-creates every daughter under itself** (the app offers no way to re-parent a session); each old daughter sends its state to its replacement ("received, taken over"); only then does the old mother delete the old daughters, and the old mother is deleted last. This order is only partially tested in real use (the old-daughter deletion path is verified; the daughter-to-daughter transfer is not yet).
- **`SUIVI.md` = current state only.** Rewritten, never appended: decisions, what failed, exact next step.
- **Blocked? Keep going.** The question goes in "Questions en attente", the safest reversible option is taken, and everything is asked in one pop-up when you are back.
- **Guard rails.** Hooks cap `SUIVI.md` and `CLAUDE.md` size, break compaction loops, protect `.env` files and recursive deletes, and refuse to lose work left in an unmerged worktree. Pushing stays on your explicit order.

Rules in full: [`claude/CLAUDE.md`](claude/CLAUDE.md).

## Honest limits

> [!WARNING]
> - **The creation recipes rest on very few trials** per type of creation, judged by one person. Treat them as a starting point.
> - **No productivity or cost claim** is made for your setup: model prices, quotas and habits differ.
> - Built on Windows. `outils/seul.py` and `outils/inventaire.ps1` are Windows only; macOS and Linux are not tested.
> - `passation` relies on the desktop app's session tools. Elsewhere, use the manual steps.
> - Model names, sandbox flags and the shell wording in [`outils/cx.sh`](outils/cx.sh) reflect one machine and one account at one point in time.
> - Project names and paths were removed, so some examples are generic. Some skills mention personal scripts or skills that are not provided.
> - The git workflow (worktrees, `<Project>-Dev` backup, tags) is tuned to one person's habits; read [`claude/CLAUDE.md`](claude/CLAUDE.md) and trim what you do not want.

## Repository map

```
INSTALL.md   Install procedure for Claude Code to execute (+ manual fallback)
AGENTS.md    Shared rules (Claude Code and Codex); CLAUDE.md imports it
NOTICE.md    Origin and licence of the skills taken from other projects
agents/      Sub-agent definitions          skills/   Skills (SKILL.md each)
hooks/       Python hooks and status line   claude/   Global rules + settings template
outils/      seul.py, inventaire.ps1, cx.sh (Codex, optional)
docs/        Recipes, method, request template; docs/global/ details cited by CLAUDE.md
assets/      README visuals (SVG)
```

## License and thanks

MIT, see [`LICENSE`](LICENSE). Some skills are copied from other projects ([greensock/gsap-skills](https://github.com/greensock/gsap-skills), [searchfit/searchfit-seo](https://github.com/searchfit/searchfit-seo), [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins), [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills), among others) and keep their own licences: see [`NOTICE.md`](NOTICE.md). Ideas and inspiration also from [obra/superpowers](https://github.com/obra/superpowers).

Personal project, not affiliated with Anthropic.
