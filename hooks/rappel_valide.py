#!/usr/bin/env python
# Hook UserPromptSubmit : rappelle d'appeler `rangeur` quand l'utilisateur valide un livrable.
# Ne plante jamais : toute erreur -> sortie vide, code 0.
import json
import re
import sys
import unicodedata

RAPPEL = (
    "RAPPEL VALIDATION (hook) : si ce message est un OK de l'utilisateur sur un livrable, "
    "appelle l'agent rangeur DANS CE TOUR (ligne DERNIERE_VERSION.md avec sa phrase, "
    "commit « validé : … » sur master, fusion du worktree, "
    "tag valide-AAAA-MM-JJ-<sujet>, jamais de push). "
    "Pas un OK sur un livrable = ignorer."
)

RAPPEL_FAIBLE = (
    "OK possible (hook) : vérifier qu'il porte sur un livrable avant rangeur. "
    "Si oui : rangeur dans ce tour (voir règle validé → porté) ; sinon ignorer."
)

OK_RE = re.compile(
    r"\b(?:valide|je valide|c'est valide|c'est bon|ok pour|parfait|nickel|go|ca me va|top"
    r"|on garde|garde ca|j'adore)\b"
)
OK_FAIBLE_RE = re.compile(r"\b(?:fonce|super|c'est ca|vas-y)(?!\w)")
NEG_RE = re.compile(r"\b(?:pas|non|jamais|plus)\s+(?:\w+\s+)?$")


def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return s.replace("’", "'")


def _cherche(rx, t):
    for m in rx.finditer(t):
        if NEG_RE.search(t[max(0, m.start() - 20):m.start()]):
            continue
        return True
    return False


def is_ok(prompt):
    """Retourne 'fort', 'faible' ou None."""
    t = norm(prompt)
    if _cherche(OK_RE, t):
        return "fort"
    if _cherche(OK_FAIBLE_RE, t):
        return "faible"
    return None


def main():
    try:
        data = json.loads(sys.stdin.buffer.read().decode("utf-8", "replace"))
        prompt = data.get("prompt", "")
        if not isinstance(prompt, str):
            return
        p = prompt.strip()
        if not p or p.startswith("<") or len(p) > 600:
            return
        k = is_ok(p)
        if k:
            print(json.dumps({"hookSpecificOutput": {
                "hookEventName": "UserPromptSubmit",
                "additionalContext": RAPPEL if k == "fort" else RAPPEL_FAIBLE}}))
    except Exception:
        pass


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
    sys.exit(0)
