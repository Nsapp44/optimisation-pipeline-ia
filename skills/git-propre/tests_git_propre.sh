#!/usr/bin/env bash
# tests_git_propre.sh : rejoue tous les cas de git_propre.py sur des dépôts jetables.
# Usage (Git Bash) : bash ~/.claude/skills/git-propre/tests_git_propre.sh
# Code de sortie : 0 = tous les cas passent ; 1 = au moins un échec.
PY="${PY:-C:/Python314/python.exe}"
D="$(cd "$(dirname "$0")" && pwd)"; D="$(cygpath -m "$D" 2>/dev/null || echo "$D")"
S="$D/git_propre.py"
T="$(mktemp -d)/git_propre_tests"
mkdir -p "$T" || exit 9
if git -C "$T" rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  echo "dossier temporaire dans un dépôt git : $T"; exit 9
fi
OK=0; KO=0

mk() {
  mkdir -p "$1"; git -C "$1" init -q -b master
  git -C "$1" config user.email t@t; git -C "$1" config user.name t
  git -C "$1" config commit.gpgsign false; git -C "$1" config core.autocrlf false
  echo a > "$1/a.txt"; echo b > "$1/mon fichier.txt"
  git -C "$1" add -A; git -C "$1" commit -qm init
}

# run "<nom>" <code attendu> "<texte attendu ou vide>" "<texte interdit ou vide>" <arguments du script...>
run() {
  local nom="$1" att="$2" avec="$3" sans="$4"; shift 4
  local out code pb=""
  out="$("$PY" "$S" "$@" 2>&1)"; code=$?
  [ "$code" = "$att" ] || pb="code $code au lieu de $att"
  if [ -n "$avec" ] && ! printf '%s\n' "$out" | grep -qF -- "$avec"; then pb="$pb ; manque « $avec »"; fi
  if [ -n "$sans" ] && printf '%s\n' "$out" | grep -qF -- "$sans"; then pb="$pb ; présent à tort « $sans »"; fi
  if [ -z "$pb" ]; then OK=$((OK+1)); echo "OK  $nom"
  else KO=$((KO+1)); echo "KO  $nom : $pb"; printf '%s\n' "$out" | sed 's/^/      /'; fi
}

R="$T/depot avec espace"; mk "$R"
run "1 propre strict" 0 "GIT PROPRE : VERT" "" "$R"
echo x >> "$R/mon fichier.txt"
run "2 fichier modifié passé (nom avec espace)" 1 "1 de mes fichiers non commités" "" "$R" "mon fichier.txt"
run "2b idem chemin absolu" 1 "1 de mes fichiers non commités" "" "$R" "$R/mon fichier.txt"
run "3 autre fichier passé, propre" 0 "Pas à moi, non commités (1)" "" "$R" a.txt
git -C "$R" checkout -q -- .

R4="$T/r4"; mk "$R4"; git -C "$R4" checkout -q -b autre
echo c > "$R4/c.txt"; git -C "$R4" add c.txt; git -C "$R4" commit -qm c
git -C "$R4" checkout -q master
run "4 branche non fusionnée, strict" 1 "1 autre(s) branche(s) non fusionnée(s)" "" "$R4"
run "4b même dépôt, mode fichiers (branche d'un autre)" 0 "Pas à moi, branches non fusionnées" "" "$R4" a.txt
git -C "$R4" checkout -q autre
run "5 branche courante en avance, mode fichiers = info, vert" 0 \
  "branche autre : 1 commit(s) en attente d'OK de l'utilisateur" "ROUGE" "$R4" a.txt
run "5b branche courante en avance, strict = rouge" 1 \
  "branche courante autre : 1 commit(s) hors master" "en attente d'OK" "$R4"
echo x >> "$R4/a.txt"
run "5c avance + mon fichier sale, mode fichiers = rouge pour le fichier seul" 1 \
  "GIT PROPRE : ROUGE (1 de mes fichiers non commités)" "hors master" "$R4" a.txt
git -C "$R4" checkout -q -- .

R6="$T/r6"; mk "$R6"; git -C "$R6" worktree add -q "$T/wt6" -b wtb
run "6 worktree en plus, strict" 1 "1 worktree(s) en plus du principal" "" "$R6"
run "6b worktree en plus, mode fichiers" 0 "Pas à moi, worktrees en plus (1)" "" "$R6" a.txt
mkdir -p "$T/hors depot"
run "7 hors dépôt" 2 "GIT PROPRE : ERREUR" "" "$T/hors depot"
run "8 dossier inexistant" 2 "dossier introuvable" "" "$T/nexiste"
run "9 fichier faute de frappe" 2 "fichier introuvable" "" "$R6" zzz.txt
run "10 sans argument" 2 "usage" ""
mkdir "$R6/neuf"; echo n > "$R6/neuf/n.txt"; echo o > "$R6/autre.txt"
run "11 fichier non suivi dans dossier non suivi" 1 "1 de mes fichiers non commités" "" "$R6" neuf/n.txt
run "12 dossier = worktree lié, mode fichiers" 0 "ICI = worktree de cette session" "" "$T/wt6" a.txt
echo w > "$T/wt6/w.txt"; git -C "$T/wt6" add w.txt; git -C "$T/wt6" commit -qm w
run "12b worktree de chantier en avance, mode fichiers = info, vert" 0 \
  "branche wtb : 1 commit(s) en attente d'OK de l'utilisateur" "ROUGE" "$T/wt6" w.txt

rm -rf "$(dirname "$T")"
echo "TOTAL : $OK/$((OK+KO)) cas passent"
[ "$KO" = 0 ]
