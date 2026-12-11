#!/usr/bin/env bash
# Tests de finir_la_file.py (dossier temporaire via NUIT_DIR, le vrai dossier n'est pas touche).
PY="C:/Python314/python.exe"
S="$(cd "$(dirname "$0")" && pwd)/finir_la_file.py"
export NUIT_DIR="$(mktemp -d)"
NDIR_PY="$(cygpath -m "$NUIT_DIR" 2>/dev/null || echo "$NUIT_DIR")"
export NUIT_DIR="$NDIR_PY"
ok=0; ko=0
run() { printf '%s' "$1" | "$PY" "$S"; }
stopj() { run "{\"hook_event_name\":\"Stop\",\"session_id\":\"s1\",\"last_assistant_message\":\"$1\"}"; }
flag() { printf '{"depuis":1,"jusqua":%s}' "$1" > "$NUIT_DIR/actif.json"; }
check() { # nom, condition (0 = ok)
  if [ "$2" = 0 ]; then ok=$((ok+1)); echo "PASS $1"; else ko=$((ko+1)); echo "FAIL $1"; fi; }
now=$(date +%s); fut=$((now+36000)); past=$((now-60))

rm -f "$NUIT_DIR"/*
o=$(stopj "voila c'est termine"); [[ "$o" == *'"decision": "block"'* ]]; check "a toujours actif, sans drapeau -> block" $?

rm -f "$NUIT_DIR"/*
o=$(stopj "FIN : file vide"); [ -z "$o" ]; check "b echappatoire FIN : -> silencieux" $?

rm -f "$NUIT_DIR"/*
o=$(stopj "travail fini\nFIN : file vide"); [ -z "$o" ]; check "c FIN : en 2e ligne -> silencieux" $?

rm -f "$NUIT_DIR"/*
o=$(stopj "NUIT : file vide"); [ -z "$o" ]; check "d ancienne echappatoire NUIT : toujours acceptee" $?

rm -f "$NUIT_DIR"/*
n=0; for i in 1 2 3 4; do o=$(stopj "fini"); [[ "$o" == *block* ]] && n=$((n+1)); done
o5=$(stopj "fini"); [ "$n" = 4 ] && [ -z "$o5" ]; check "e 4 blocks puis 5e silencieux" $?

rm -f "$NUIT_DIR"/*
for i in 1 2 3 4; do stopj "fini" >/dev/null; done
run '{"hook_event_name":"UserPromptSubmit","session_id":"s1","prompt":"continue"}' >/dev/null
o=$(stopj "fini"); [[ "$o" == *block* ]]; check "f nouveau prompt remet le compteur a 0" $?

rm -f "$NUIT_DIR"/*
TR="$NUIT_DIR/t.jsonl"
echo '{"type":"assistant","message":{"role":"assistant","content":[{"type":"tool_use","name":"AskUserQuestion","input":{}}]}}' > "$TR"
o=$(run "{\"hook_event_name\":\"Stop\",\"session_id\":\"s2\",\"transcript_path\":\"$TR\"}"); [ -z "$o" ]; check "g pop-up AskUserQuestion en attente -> silencieux" $?

rm -f "$NUIT_DIR"/*
echo '{"type":"assistant","message":{"role":"assistant","content":[{"type":"text","text":"fini"}]}}' > "$TR"
o=$(run "{\"hook_event_name\":\"Stop\",\"session_id\":\"s3\",\"transcript_path\":\"$TR\"}"); [[ "$o" == *block* ]]; check "h transcript sans pop-up -> block" $?

rm -f "$NUIT_DIR"/*
echo '{"type":"assistant","message":{"role":"assistant","content":[{"type":"text","text":"apercu envoye"},{"type":"tool_use","name":"SendUserFile","input":{"files":["a.png"]}}]}}' > "$TR"
o=$(run "{\"hook_event_name\":\"Stop\",\"session_id\":\"s4\",\"transcript_path\":\"$TR\"}"); [[ "$o" == *block* ]]; check "i envoi d'apercu (SendUserFile) n'est pas une fin -> block" $?

rm -rf "$NUIT_DIR"
echo "Passes: $ok / $((ok+ko))"
[ "$ko" = 0 ]
