# AGENTS.md - shared working rules for Codex and Claude Code

Install: copy this file to the root of your project (or to `~/.codex/AGENTS.md` for all Codex sessions).
- Codex reads `AGENTS.md` natively.
- Claude Code reads `CLAUDE.md`: copy the one-line `CLAUDE.md` of this repo next to it (it only contains `@AGENTS.md`).
- Keep it short: it is re-read on every session. Details go in `docs/`.
- Optional global Claude settings (model, effort, agents): see `docs/` and `agents/`.

## Working rules
1. Before writing: read the project README/AGENTS.md and the files next to the ones you change; follow their conventions
   (names, imports, style). Do not reinvent a utility that already exists.
2. Change only what is asked. Minimal diff: no renaming, no refactor, no reformatting outside the request.
3. Never say "done" without executed proof. Run the code and the tests (use the direct command: the venv's python +
   pytest, not a wrapper). If nothing can be run, say so.
4. Check integration: callers in other modules, imports, edge cases, empty and error states.
5. Re-read the request at the end and tick each requirement one by one in your final answer. A missed requirement means
   the task is not finished.
6. No workaround: if making a test pass needs an exception or special case, or two tests (or a test and the doc)
   contradict each other, do NOT code around it. Leave the test red, report the contradiction, ask for a decision.
7. Final answer, short: what is done, proof (commands + results), what is NOT verified, what remains.
8. An answer without any modified file is a failure (for implementation tasks).
9. Keep a state file (`SUIVI.md` / `STATE.md`) rewritten, not appended, after each step: current state, what did not
   work, exact next step.
10. Finish the queue: while the state file lists requests still to do, do not end a turn on an announcement or "I am waiting"; keep going, or stop with one `FIN : <reason>` line (queue empty, agent running, blocking question, real blocker).

## Scheduled routines

- A routine run is a real local session, started in the project folder where the routine was created: create it from that project's conversation. The scheduling tool has no setting for folder or permissions, and runs are listed under the app's scheduled tasks (archive them like any session).
- Never create a routine in auto-permission mode without the user's explicit agreement. Keep routines read-and-report only; use the OS scheduler for anything that acts.

## UI mockups and end of subject
- The mid model never draws (drawing, logo, mockup, render, animation, layout). Follow the recipe for the type of
  creation (`docs/recettes_validees.md`): document -> `doc-haut-de-gamme`; application or site -> `architecte` designs,
  `executant-ui` codes, `architecte` checks; animated page, video, 3D, brand -> a lone Opus (`outils/seul.py`).
- First mockup or major redesign of a screen: strongest model at medium effort (never max). No code before a validated
  mockup.
- Light change on a validated mockup: the mid model does it, then the hard role (`architecte`) reviews the captures.
  The report always shows: before/after captures side by side, one line per change, the reviewer's verdict (2-3 lines),
  remaining gaps. Without these, it is not "done".
- End of subject (state file clean) and the next request is of another nature: before starting, say "new conversation
  advised, model/effort: X" and wait for the user's choice. A detail to fix on the current subject is finished in the
  same conversation. A linked subject that needs earlier context is still a new conversation: the state file carries it.
- Handover point inside a long job (added 2026-10-26): a finished batch is a clean handover point if the state file is rewritten clean (decisions in force, list of validated items, the why of oral decisions, next step) AND a non-regression script is green (rebuild + checks + comparison with validated references). Then say "clean handover point, new conversation advised" and let the user choose; red script or incomplete state file = stay. If the user says he is away, do not ask to change conversation. Code details are not in the state file: re-read them on demand.
- Changing model or effort mid-conversation rebuilds the whole cache (about 2x the context): do it at a subject
  boundary while the context is small.

## Agent roles
- Light (Haiku): search, list, count, read many files, run a command and report its output.
- Mid (Sonnet): write already-designed code, targeted fixes, tests.
- Hard (Opus): `architecte` (design, hard bugs, contradictions), `relecteur` (second look on a big job),
  `doc-haut-de-gamme` (client documents). Use sparingly.
- The main thread designs, decides and verifies; it does not do bulk reading, writing or testing itself
  (3+ files or ~300 lines to read, code > ~30 lines, long test runs -> delegate).
- An agent that hits the same error 2-3 times stops and reports what it tried; it never loops.
- Call the hard role when: a test still fails after 2 fixes; you are about to write a workaround; two tests contradict;
  your report would contain "serious doubts" / "not verified"; no progress after 2 checkpoints.

## Optional Codex
Codex is an OPTION. No step of this pipeline may depend on it.
- **Claude-only mode (default)**: everything runs with Claude Code and its sub-agents (`agents/`). Images and other Codex-only recipes are skipped or done by Claude; say so in the report.
- **With Codex** (skill `codex-gpt`): any image to produce or retouch goes to GPT; one read-only second opinion as a last resort on a bug that resisted Sonnet then `architecte`. Code, review or visual work by Codex only when the user asks.
- **Check if Codex is connected** (any failure = Claude-only mode, never an error):
  1. `command -v codex` (Windows: `Get-Command codex`) finds the executable;
  2. `codex login status` says you are logged in;
  3. `bash <depot-pipeline>/outils/cx.sh lecteur "reply OK" .` (`<depot-pipeline>` = the folder of this repository) answers (a quota or login error = not usable now).
- Codex missing, logged out or out of quota: tell the user in one line, then continue in Claude-only mode. Never silently switch a Codex-only job (images) to something else without saying so.
- Details: `docs/CODEX_OPTIONNEL.md`.
