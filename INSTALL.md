# INSTALL.md - guide for a Claude Code agent

You are Claude Code. The user cloned this repository and opened you INSIDE the clone, then asked: "Read INSTALL.md and do it."
Follow the numbered steps below, in order. Talk to the user in the language they use.

Built for Windows with Python 3 and Git Bash; macOS/Linux are not tested, and `outils/seul.py` and `outils/inventaire.ps1` are Windows only. Some scripts target `~/.claude` hard-coded, even when `CLAUDE_CONFIG_DIR` is set (hooks such as `conso_5h`, `journal_messages`, `rangement_fille`, `finir_la_file`, `fini_sans_rapport`, `claude_md_taille`; `outils/seul.py`; `outils/inventaire.ps1`). This procedure has been written for Claude Code to execute; test it on a throwaway profile first (CLAUDE_CONFIG_DIR=<empty dir>).

It has not been tested end to end. If a step does not behave as described, stop, tell the user what you saw, and do not improvise destructive workarounds.

Notation: `REPO` = the current working directory (this clone). `CFG` = the Claude config directory: `$CLAUDE_CONFIG_DIR` if that environment variable is set, otherwise `~/.claude` (Windows: `%USERPROFILE%\.claude`). Wherever this file says `~/.claude`, use `CFG`.

## What this repository installs

- `agents/*.md`: 16 sub-agent definitions (apprentissage, architecte, chasseur-erreurs, chercheur-web, doc-haut-de-gamme, executant, executant-ui, fabricant-skills, lecteur, optimiseur-cout, rangeur, relecteur, securite-web, seo, testeur, vectoriseur-svg).
- `skills/`: 42 skills. Install these folders and no others: accessibility-review, ai-visibility, blender-analyse-lumieres, blender-anim-web, blender-baking, blender-lumiere-fidelite, blender-methode-fidelite, blender-modelisation-bpy, blender-planches-reference, blender-textures-relief, broken-links, codex-gpt, deploy-checklist, design-critique, doc-haut-de-gamme, git-propre, gsap-core, gsap-performance, gsap-plugins, gsap-scrolltrigger, gsap-timeline, ideation, identite-marque, internal-linking, keyword-clustering, kit-composants-marque, maquette-canevas, menage-claude-md, on-page-seo, passation, phase-da-contenu, prompts-chatgpt-images, publier-repo, qt-ui-design, schema-markup, seo-audit, technical-seo, ux-copy, veille-existant, verif-ecran, verif-visuelle-video, web-design-guidelines. Any other folder under `skills/` is not part of the pipeline.
- `hooks/*.py`: 19 small Python scripts (18 hooks plus `suivi_courant.py`, a helper the others import); the settings template registers the hooks, each one optional.
- `docs/global/*.md`: the detail files cited by `CLAUDE.md`, copied to `CFG/docs/`.
- `claude/settings.modele.json`: a settings template that registers the hooks, plus some PROPOSED preferences.
- `claude/CLAUDE.md`: an optional global instruction file (written by the repository author, in French).
- Stays in the clone and is used from there: `outils/` (`seul.py`, `inventaire.ps1`, `cx.sh`) and `docs/*.md` (recipes, method, request template). Do not move or delete the clone after installing.

## What each hook does

- `claude_md_taille` (UserPromptSubmit): warns Claude when the project's `CLAUDE.md` (in the current directory, or `.claude/CLAUDE.md`) is larger than 15 KB, and asks it to run the `menage-claude-md` skill at the end of the current task.
- `suivi_taille` (UserPromptSubmit): warns once per conversation when the project's `SUIVI.md` (or `docs/SUIVI*.md`) is larger than 8 KB.
- `boucle_compact` (UserPromptSubmit): detects compaction loops (two compactions less than 15 minutes apart) and tells Claude to write the handoff notes and continue in a clean conversation (skill `passation`). It never blocks your message.
- `protege_fichiers` (PreToolUse on Write/Edit/NotebookEdit/Bash/PowerShell): denies writing to `.env` files (`.env.example`/`.sample` are allowed) and denies recursive folder deletion commands.
- `garde_creation` (PreToolUse, same tools): refuses to let the main thread write more than about 30 lines of a page or SVG in a mockup folder; agents are not affected.
- `conso_5h` (status line, optional): shows 5-hour / 7-day usage and context percentage in the status bar (only Pro/Max plans send rate-limit data); it also writes `CFG/bureau_conso.json`. No network access.
- `anciennes_a_supprimer` (UserPromptSubmit): reminds Claude to delete the old conversations listed in the "Conversations a supprimer" section of the folder's `SUIVI.md`; silent when the section is empty.
- `rangement_fille` (SessionStart): tidies a handover ("passation") child session, only when a recent witness file written by the parent exists; otherwise silent.
- `memoire_methodes` (PreCompact): adds an instruction so that the exact scripts and commands of the job survive the compaction summary.
- `finir_la_file` (Stop and UserPromptSubmit, always on): while the request queue in `SUIVI.md` still holds work, it stops Claude from ending a turn on an announcement or "I am waiting". Claude may stop only with a `FIN : <reason>` line (queue empty, background agent running, blocking question, real blocker, quota nearly spent); a pending pop-up question also allows a stop. At most 4 retries per session; the counter resets at each user message.
- `journal_messages` (UserPromptSubmit and SessionStart on compact): logs each user message and replays the last 40 after a compaction.
- `rappel_valide` (UserPromptSubmit): when you validate a deliverable, reminds the session to call `rangeur` in the same turn.
- `rappel_visuel` (UserPromptSubmit): on a visual or document request, recalls the creation method and recipes.
- `etat_git` (SessionStart): injects a short git state (branch, worktree, uncommitted files, online or not).
- `fini_sans_rapport` (Stop): blocks a "done" on an interface task that has no comparison proof.
- `git_fin_tour` (Stop): lists files modified by the session and not committed (one non-blocking reminder).
- `garde_worktree` (PreToolUse on Bash/PowerShell and the session/worktree deletion tools): refuses to delete a worktree or branch holding unmerged work; asks before a push, except a plain push to the `sauvegarde` remote.
- `rappel_parallele` (PreToolUse on Agent): non-blocking nudge to launch independent queue items in parallel.
- `suivi_courant`: not a hook; shared helper that finds the current `SUIVI.md`.

Note: `boucle_compact` writes a small state JSON file next to the hook (`CFG/hooks/*_etat.json`); `suivi_taille` writes a flag file in the temp directory.

## Step 0 - Safety rules (read before doing anything)

1. Everything you are about to touch is backed up first: create `CFG/backup-<YYYY-MM-DD_HHMM>/` and copy into it (keeping relative paths) every file you will modify or overwrite: `settings.json`, `CLAUDE.md`, and any conflicting agent/skill/hook/doc. If a file does not exist, there is nothing to back up. Tell the user the backup path.
2. NEVER overwrite an existing file without first showing the user a diff (or the two versions) and getting their explicit agreement. Use the `AskUserQuestion` tool if available, otherwise ask in plain text and wait for the answer.
3. Install nothing except the content of THIS repository. No package installs, no downloads, no network calls, no changes outside `CFG` (and the backup folder).
4. If anything is unclear or fails twice in the same way, stop and report to the user.

## Step 1 - Diagnostic

Collect and report (briefly):

1. OS and shell (Windows/PowerShell, macOS, Linux).
2. Python interpreter. Detect it with `where python` / `where python3` (Windows) or `which python3` / `which python` (macOS/Linux). On Windows ignore the Microsoft Store stub (`...\WindowsApps\python.exe` that only opens the Store): verify with `<candidate> --version` that it really runs. Python 3.8+ is enough (standard library only). Record the ABSOLUTE path (the value of `<python.exe>`) and write that path in the hook commands; never hard-code a path of your own or rely on `PATH` at hook run time.
   If no working Python is found: tell the user the hooks and the status line are optional, skip steps 4 (hooks part) and the hook checks of step 6, and install only agents, skills, docs and (optionally) CLAUDE.md.
3. Claude Code version (`claude --version`).
4. What already exists in `CFG`: list `agents/`, `skills/`, `hooks/`, `docs/`, whether `settings.json` exists (and which top-level keys, which hooks, whether `statusLine` is set, whether `permissions` exist), whether `CLAUDE.md` exists and its size.
5. `<home>` = the user's home directory as an absolute path (on Windows use forward slashes in JSON, e.g. `C:/Users/name`). If `CLAUDE_CONFIG_DIR` is set, the hook commands must point to `CFG/hooks/...`.

## Step 2 - Compare with what exists

For every file in `REPO/agents/*.md`, the 42 skill folders listed above (compare each file inside), `REPO/hooks/*.py` and `REPO/docs/global/*.md` (against `CFG/docs/`), classify against `CFG`:

- ADD: does not exist in `CFG`.
- IDENTICAL: exists with the same content (compare bytes; ignore CRLF vs LF differences only if you say so).
- CONFLICT: same name, different content.

Give the user a short summary (counts and the list of conflicts) before copying anything.

## Step 3 - Copy the files

1. Create `CFG/agents`, `CFG/skills`, `CFG/hooks`, `CFG/docs` if missing.
2. Copy `REPO/agents/*.md` to `CFG/agents/`, each of the 42 `REPO/skills/<name>/` folders listed above (whole folder) to `CFG/skills/<name>/`, `REPO/hooks/*.py` to `CFG/hooks/`, and `REPO/docs/global/*.md` to `CFG/docs/`. Keep the files as they are (LF line endings, do not reformat).
3. ADD and IDENTICAL items: copy / skip silently. For each CONFLICT: show the diff and propose three choices: keep the existing one, replace it (the old one is already in the backup), or install the repository version under another name (agents/skills: change the `name:` too, hooks: add a `_repo` suffix and register that name in step 4). Apply the user's choice per conflict.
4. Do not copy `claude/`, `docs/*.md`, `outils/`, `assets/`, `AGENTS.md`, `NOTICE.md` or the root `CLAUDE.md` into `CFG`: they are used from the clone or are documentation.
5. Fill in the placeholders, **in the copied files under `CFG` only** (never in `REPO`): replace `<depot-pipeline>` with the absolute path of `REPO`, and `<python.exe>` with the Python path of step 1; use forward slashes in both paths (C:/...). Then search the copied files for both strings to check none is left.

## Step 4 - Register the hooks in settings.json

Target file: `CFG/settings.json`.

1. Back it up (step 0) if it exists. If it does not exist, start from `{}`.
2. READ it fully and parse it as JSON. If it does not parse (comments, trailing commas...), stop and ask the user; do not try to rewrite it blindly.
3. Read `REPO/claude/settings.modele.json`.
4. MERGE, never replace:
   - Hooks. Take the entries of `hooks.UserPromptSubmit`, `hooks.SessionStart`, `hooks.PreCompact`, `hooks.PreToolUse` (garde_worktree, rappel_parallele, protege_fichiers and garde_creation, with their matchers) and `hooks.Stop` (fini_sans_rapport, git_fin_tour, finir_la_file) from the template. In each command, replace `<python.exe>` by the absolute Python path found in step 1 and `<…>/.claude` by the real config path. Add them to the user's existing arrays (append a new group object, or append to the group with the same matcher). Do NOT add an entry whose command (same script name) is already registered. Keep every existing hook, group and permission of the user untouched.
   - Only register hooks whose script was actually copied (or kept) in step 3.
   - `statusLine` (conso_5h): ask the user whether they want it. Only if yes AND they do not already have a `statusLine`, add it (with the placeholders replaced). If they already have one, leave theirs and tell them.
   - Proposals. The template also contains `model`, `modelSettings`, `autoCompactWindow`, `subagentPromptCacheTtl`, `enableWorkflows`, `workflowSizeGuideline`, `env` and `permissions.deny`. These are the author's PERSONAL preferences, not requirements. Show them to the user one by one with a one-line explanation (e.g. `permissions.deny` forbids the tools CronCreate, CronDelete, CronList, RemoteTrigger, PushNotification, NotebookEdit, EnterWorktree, ExitWorktree and the sub-agents general-purpose, claude and Plan; `model: sonnet` selects the model of the conversation; `autoCompactWindow: 200000` compacts the context at 200k tokens; `env` disables the 1M context and caps Bash output). Apply ONLY the ones the user accepts, and never overwrite a key the user already has with a different value without showing the diff and getting agreement. For `permissions.deny`, merge into the existing array without duplicates.
5. Write the merged JSON back (2-space indent, UTF-8 without BOM, LF).
6. VALIDATE: read the file again and parse it (e.g. `<python.exe> -c "import json,sys;json.load(open(sys.argv[1],encoding='utf-8'));print('ok')" <path>`). If invalid, restore the backup immediately and report. Do not say you are done before this check passes.

## Step 5 - CLAUDE.md (optional, ask first)

1. Tell the user that `REPO/claude/CLAUDE.md` is the author's own global instruction file (~17.6 KB, in French, with personal workflows). A long global CLAUDE.md costs tokens on every message, so they may prefer to skip it, or to read and trim it first.
2. If `CFG/CLAUDE.md` does not exist and the user agrees: copy it, then replace `<depot-pipeline>` in the copy as in step 3.
3. If it exists: propose to APPEND the repository file at the end of the existing one (with a heading line such as `## Imported from the repository` before it), never replace. Show the size before/after and get agreement. Backup first.
4. If the user declines, skip.

## Step 5b - Extras (optional, ask first)

1. `outils/seul.py` (the lone Opus used for animated pages, video, 3D and brand work): the user runs `claude setup-token` themselves and stores the token in the Windows **user** environment variable `CLAUDE_CODE_OAUTH_TOKEN`. Never ask for the token in the chat, never print it, never write it to a file.
2. `publier-repo` skill: the user creates `CFG/skills/publier-repo/mots-interdits.txt` (next to `scan.sh`), one private word per line. It must never be published or committed.
3. `outils/cx.sh` and the `codex-gpt` skill need Codex and an OpenAI account: see [`docs/CODEX_OPTIONNEL.md`](docs/CODEX_OPTIONNEL.md). Without it, skip.

## Step 6 - Verification

1. For each installed hook, run it with a minimal input and check the exit code is 0, for example:
   - macOS/Linux: `echo '{}' | "<python.exe>" "CFG/hooks/<hook>.py"; echo "exit=$?"`
   - PowerShell: `'{}' | & "<python.exe>" "CFG\hooks\<hook>.py"; "exit=$LASTEXITCODE"`
   Do this for claude_md_taille, suivi_taille, boucle_compact, anciennes_a_supprimer, rangement_fille, memoire_methodes, protege_fichiers, garde_creation, rappel_visuel, rappel_valide and (if installed) conso_5h. Expected: exit code 0 and usually no output (conso_5h prints an empty line, memoire_methodes prints its instruction). Report any non-zero code with its error text.
2. List the installed agents (`CFG/agents/*.md`) and skills (`CFG/skills/*/SKILL.md`) and compare with the lists above.
3. Re-parse `CFG/settings.json` one last time.

## Step 7 - Finish

Tell the user:

1. To RESTART Claude Code (hooks, agents and skills are loaded at startup).
2. What changed: files added/replaced/skipped, settings keys merged, whether CLAUDE.md was touched.
3. Where the backup is: `CFG/backup-<date>/`.
4. How to undo: see "Uninstall" below.

## Manual fallback

If you (the user) prefer to do it by hand, or the agent cannot:

1. Copy `agents/*.md` into `~/.claude/agents/`, the 42 skill folders listed above into `~/.claude/skills/`, `hooks/*.py` into `~/.claude/hooks/`, and `docs/global/*.md` into `~/.claude/docs/`.
2. In the copied files, replace `<depot-pipeline>` with the folder of this clone and `<python.exe>` with the absolute path of your Python; use forward slashes in both paths (C:/...).
3. Open `claude/settings.modele.json` and merge its `hooks` block into your `~/.claude/settings.json` by hand (keep your own hooks; add the entries under `UserPromptSubmit`, `SessionStart`, `PreCompact`, `PreToolUse` and `Stop`). Replace `<python.exe>` with your Python (e.g. `C:/Python312/python.exe`) and `<…>` with your home directory (forward slashes). The other keys (`model`, `modelSettings`, `permissions.deny`, `statusLine`, `env`...) are optional proposals: take only what you want.
4. Check the JSON is valid (any JSON validator, or `python -c "import json;json.load(open('settings.json'))"`).
5. Optionally append `claude/CLAUDE.md` to `~/.claude/CLAUDE.md` (with `<depot-pipeline>` replaced).
6. For `seul.py` and `publier-repo`, see "Step 5b" above.
7. Restart Claude Code.

## Uninstall

1. Quit Claude Code.
2. Restore the backup: copy the contents of `CFG/backup-<date>/` back over `CFG` (this restores your previous `settings.json`, `CLAUDE.md` and any replaced file).
3. Remove what was added: the agent files, skill folders, docs files and hook scripts listed in this repository from `CFG/agents`, `CFG/skills`, `CFG/hooks`, `CFG/docs` (only those you did not have before), and the state files `CFG/hooks/boucle_compact_etat.json`, `CFG/bureau_conso.json`, `CFG/nuit/`, `CFG/journal/`, `CFG/passations/` if present.
4. If you did not back up settings.json for some reason, remove by hand the hook entries pointing to the scripts of this repository, and the `statusLine` if it points to `conso_5h.py`.
5. Restart Claude Code.
