<div align="center">

<img src="assets/hero.svg?v=2" alt="Optimisation Pipeline IA. One human plus Claude Code: tidy, traceable, nothing lost. A Claude main thread hands work to read, write, test and think agents. A generic agent costs 5 times more than lecteur, reading costs 4.4 times less, Claude spend 0.53 dollars instead of 2.01.">

<br>

# Optimisation Pipeline IA

**One human + Claude Code, properly equipped: work stays tidy, every step leaves a trace, and nothing gets lost.**

> [!IMPORTANT]
> **Free and MIT-licensed. If you use it, or let your AI read it, please ⭐ star the repo.** It took a lot of work, and stars are the only thing asked in return: they help others find it.

[![License: MIT](https://img.shields.io/badge/license-MIT-22c55e.svg)](LICENSE)
![Claude Code](https://img.shields.io/badge/works%20with-Claude%20Code-8b5cf6)
![Codex optional](https://img.shields.io/badge/Codex-optional-fb923c)
![No JS, no build](https://img.shields.io/badge/install-copy%20files-0ea5e9)
![git-propre tests](https://img.shields.io/badge/git--propre-18%20tests-22c55e)

**[Install](#install-in-30-seconds)** ·
**[Tidy](#tidy-by-construction)** ·
**[No loss](#git-without-loss)** ·
**[Agile](#lucid-and-agile)** ·
**[Cycle](#the-cycle)** ·
**[Cleanup tip](#delete-a-conversation-without-leaving-a-stray-worktree)** ·
**[Claude vs Claude + Codex](#claude-alone-or-with-codex)** ·
**[Savings](#measured-savings)** ·
**[Contents](#whats-inside)** ·
**[Limits](#honest-limits)**

</div>

It **delegates** reading, writing and testing to cheap sub-agents, **saves tokens** with guard-rail hooks, keeps **one git worktree per project** and merges only when you say OK, and **measures** its own claims. It works with Claude Code alone. If you also have Codex, it uses it for images and modelling when you ask; if not, it goes without.

> [!TIP]
> ### Delete a conversation without leaving a stray worktree
> Say: **"range et nettoie, dis-moi quand c'est supprimable"** ("tidy up and clean up, tell me when it is safe to delete").
> - The session tidies, commits, merges the project worktree into `master` only with your OK, removes the worktree, and ends with **"supprimable : oui"** or the exact list of what is left.
> - Saying only **"range et nettoie"** is ambiguous (it can also mean "I am changing phase"). The session then asks one question: **keep the worktree for another phase**, or **delete the conversation (full cleanup)**.
> - When you say "thanks, it's done", the session reminds you of this sentence in one line.
> - A plain folder **without git** is tidied, then declared deletable. The folder itself is **never deleted**.

<p align="center"><img src="assets/stats.svg?v=2" alt="What is inside: 15 agents, 50 skills, 15 hook scripts, 30 second install"></p>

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
> The hooks added most recently (`etat_git`, `rappel_valide`, `fini_sans_rapport`, `git_fin_tour`, `garde_worktree`, `rappel_parallele`) are copied into `hooks/` but are **not yet in `claude/settings.modele.json`**: register them by hand (events in the [hooks table](#hooks-hooks)).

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
| **Cost** | A generic agent for everything | Cheap agents for cheap jobs: 0.53 $ vs 2.01 $ on one measured task |

## Tidy by construction

<p align="center"><img src="assets/tidy.svg?v=2" alt="Tidy by construction. Left: versions are a sliding pair, the current and the previous one stay in the folder and older ones move to the archive folder. Right: SUIVI.md is rewritten clean instead of stacked."></p>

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
- **A recap block** ("Où on en est", see [below](#where-am-i-recap-block)): done, running, to do, waiting for you. Never twice the same in a row.
- **Handover instead of a giant chat.** The `passation` skill commits, then opens a fresh session in the same worktree with "read `SUIVI.md` and continue at the exact next step". The cost lives in long conversations re-read at every message, so the context is kept light.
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

<p align="center"><img src="assets/cycle.svg?v=2" alt="The cycle, as a loop with a moving dot: request, queue, agents, verify, commit, private backup, your OK, master. Without your OK the work continues on the worktree. The prod remote is pushed only on an explicit order."></p>

## A day without losing anything

<p align="center"><img src="assets/day.svg?v=2" alt="Timeline of a working day in seven steps: start with a git state report, ask and number the request, work with agents and commit as you go, check for uncommitted files, validate with your OK and a tag, hand over to a fresh session in the same worktree, close with a verdict on whether the conversation can be deleted."></p>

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

## Claude alone or with Codex

Codex is **optional**. Nothing breaks without it. Details: [`docs/CODEX_OPTIONNEL.md`](docs/CODEX_OPTIONNEL.md) (French).

| | Claude Code only | Claude + Codex |
|---|---|---|
| **Setup** | The install above, nothing else | Same, plus a logged-in `codex` CLI and the wrapper [`codex/cx.sh`](codex/cx.sh) |
| **Code** | `executant` (Sonnet) writes, `testeur` (Haiku) checks | Codex implements bounded, test-controlled code, then **one** Claude verification |
| **Images** | Not generated: Claude tells you and moves on | Generated by Codex when you ask for it |
| **3D / modelling** | `architecte` (Opus) writes the scripts | Handed to Codex when you ask for it |
| **Measured cost** | Sonnet alone: 2.01 $ on the hard task | 0.53 $ Claude spend, failing tests back at the baseline of 7 |
| **If Codex is missing, logged out or out of quota** | Not applicable | The step is skipped and you are told. No silent workaround |
| **Caveat** | The steady default | Codex alone was unreliable. The good result needs the verification step |

OpenAI quota is billed separately and is not counted in the Claude figures above.

## How delegation works

<p align="center"><img src="assets/flow.svg?v=2" alt="Delegation flow. The Claude main thread designs and decides, then sends one deliverable each to lecteur (reads, Haiku), testeur (tests, Haiku), executant (writes code, Sonnet) and architecte (hard problems, Opus), plus an optional dashed Codex branch. Everything goes through one verification, then done with proof."></p>

The main thread never does the heavy reading or writing itself. It designs, hands out bounded tasks, and verifies once at the end. Rules that came out of the measurements:

- **One deliverable per agent.** An agent never waits more than 5 minutes (the agent prompt cache lasts 5 minutes).
- **No workaround to turn a test green.** A contradiction stays red and goes to `architecte` or to you.
- **A Codex result is never accepted as is.**
- **Independent requests run in parallel** (up to 3 agents by default); a reminder hook nudges when the queue holds two or more independent items.
- **One shared rules file:** [`AGENTS.md`](AGENTS.md), imported by `CLAUDE.md`, so Claude Code and Codex follow the same rules. At most 3 Codex calls in parallel.

## Measured savings

Real FastAPI codebase, hard task (LRU eviction, retention, paginated replay), 7 tests already failing before the change.

<p align="center"><img src="assets/savings.svg?v=2" alt="Bar chart of Claude spend: Sonnet alone 2.01 dollars with 19 failing tests, Sonnet with agents 2.57 with 14, Opus alone 4.04 with 21, Opus with agents 3.44 with 9, Codex alone 0 with 14, Codex plus one Claude check 0.53 with 7, equal to the baseline."></p>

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
| Codex alone | 0 $ | 29 (its new tests pollute shared state) |
| Codex + 1 Claude verification | 0.41 $ | 8 |

- **T8, T9, T10**: saturated (same score everywhere), only cost separates them. On T10, agents cost about 1.85x Sonnet alone ([`mesures_t10`](results/mesures_t10_2026-10-16.md)).
- **Hard multi-file bug investigation**: Claude alone about 3/5, Codex analysis then Claude verification up to 5/5 ([`mesures_hard_bug.md`](results/mesures_hard_bug.md)). The only net quality gain from Codex we measured.
- 7 existing tests contradicted the plan on purpose, so a few extra red tests are not necessarily faults.

</details>

## Runs without you

- **Sessions that create their own sessions.** The `passation` skill checks that `SUIVI.md` is clean, **commits locally first**, opens a fresh session in the **same project worktree** with "read `SUIVI.md` and continue at the exact next step", then offers to delete the old one. Needs the desktop app's session tools ([`skills/passation`](skills/passation/SKILL.md)).
- **`SUIVI.md` = current state only.** Rewritten, never appended: decisions, what failed, exact next step.
- **Blocked? Keep going.** The question goes in "Questions en attente", the safest reversible option is taken, and everything is asked in one pop-up when you are back.
- **Guard rails.** Hooks cap `SUIVI.md` and `CLAUDE.md` size, break compaction loops, protect `.env` files and recursive deletes, and refuse to lose work left in an unmerged worktree. Pushing stays on your explicit order.

Rules in full: [`claude/CLAUDE.md`](claude/CLAUDE.md).

## What's inside

Agents, skills and hooks are written in French; Claude reads them fine.

### Agents (`agents/`)

| Agent | Job | Model |
|---|---|---|
| `lecteur` | Read-only: 3+ files or ~300 lines, folder exploration | Haiku |
| `testeur` | Runs tests, lint, builds, captures; reports; never edits | Haiku |
| `chercheur-web` | All web research | Sonnet |
| `executant` | Writes code already designed, minimal diff | Sonnet |
| `executant-ui` | Writes web / Qt interface code, design skills preloaded | Sonnet |
| `chasseur-erreurs`, `securite-web`, `seo` | On request: silent errors, secrets and XSS, technical SEO (read-only) | Sonnet |
| `architecte` | The hard-problem agent: stuck test, tempting workaround, contradictions | Opus |
| `rangeur` | Records validated work: version line, local commit, tag, tidy-up mode | Sonnet |

The folder also holds helpers for product work, skill authoring and research ([`agents/`](agents/)).

### Skills (`skills/`)

<details>
<summary><b>Skills, grouped</b></summary>

| Group | Examples |
|---|---|
| Session and git | `passation`, **`git-propre`**, `menage-claude-md`, `publier-repo` |
| Codex (optional) | `codex-gpt`, `prompts-chatgpt-images` |
| Design and UX | `web-design-guidelines`, `design-critique`, `design-system`, `design-handoff`, `ux-copy`, `accessibility-review`, `qt-ui-design`, `verif-ecran` |
| Motion | `gsap-core`, `gsap-timeline`, `gsap-scrolltrigger`, `gsap-performance`, `gsap-react`, `gsap-plugins`, `blender-anim-web` |
| Engineering | `architecture`, `system-design`, `code-review`, `debug`, `testing-strategy`, `tech-debt`, `deploy-checklist`, `incident-response`, `documentation` |
| SEO and content | `seo-audit`, `on-page-seo`, `technical-seo`, `schema-markup`, `keyword-clustering`, `content-brief`, `content-strategy` |
| Research | `research-synthesis`, `user-research`, `ideation`, `veille-existant` |

Licences and origins of the copied skills: [`skills/ORIGINE_plugins_anthropic.md`](skills/ORIGINE_plugins_anthropic.md).

</details>

### Hooks (`hooks/`)

| Hook | Event | Job |
|---|---|---|
| `boucle_compact` | UserPromptSubmit | Detects a compaction loop, asks for a clean handover |
| `journal_messages` | UserPromptSubmit + SessionStart(compact) | Logs every user message verbatim to disk (zero tokens) and replays the last 40 after a compaction, so no request is lost |
| `claude_md_taille` | UserPromptSubmit | Warns when a project `CLAUDE.md` is too big |
| `suivi_taille` | UserPromptSubmit | Warns once per conversation when `SUIVI.md` is too big |
| `protege_fichiers` | PreToolUse | Refuses `.env` writes, asks before recursive deletes |
| `conso_5h` | Status line | Writes 5-hour / 7-day usage to a JSON file |
| `anciennes_a_supprimer`, `memoire_methodes`, `rangement_fille` | UserPromptSubmit, PreCompact, SessionStart | Reminders and handover housekeeping (silent when there is nothing to do) |
| **`etat_git`** | SessionStart | Injects a short git state: branch, worktree, uncommitted files, whether it is online |
| **`rappel_valide`** | UserPromptSubmit | When you validate a deliverable, reminds the session to call `rangeur` in the same turn |
| **`fini_sans_rapport`** | Stop | Blocks a "done" on an interface task that has no comparison proof (report or diff image) |
| **`git_fin_tour`** | Stop | Lists the files this session modified and did not commit (one non-blocking reminder) |
| **`garde_worktree`** | PreToolUse | Refuses to delete a worktree or branch that still holds unmerged work |
| **`rappel_parallele`** | PreToolUse (Agent) | Non-blocking: nudges to launch independent queue items in parallel |

## Honest limits

> [!WARNING]
> - **n = 1 or 2 per setup.** Run-to-run variance was not measured; a few failing tests of difference can be noise.
> - **One codebase** (a single FastAPI backend, two tasks). Benches T8-T10 are saturated: they say something about cost only.
> - **The "3x productivity" claim is NOT proven.** What is proven: Claude cost divided by about 4 (0.53 $ vs 2.01 $) at equal test quality on one task.
> - **Codex alone is unreliable** (state pollution; on one run it wrote nothing). Quota figures are noisy and account-dependent.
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
