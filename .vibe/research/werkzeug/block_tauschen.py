# Hilfsfunktionen zum Ändern der Seiten-YAML: Übungsblock nach id ersetzen oder löschen, Text exakt ersetzen.
import re

def swap(path, qid, new):
    s = open(path, encoding="utf-8").read()
    m = re.search(r"(?m)^      - type: [a-z-]+\n        id: " + re.escape(qid) + r"\n", s)
    assert m, f"{path}: {qid}"
    a = m.start()
    n = re.search(r"(?m)^(      - type: |  - type: section)", s[m.end():])
    b = m.end() + n.start() if n else len(s)
    s = s[:a] + new + s[b:]
    open(path, "w", encoding="utf-8").write(s)

def rep(path, pairs):
    s = open(path, encoding="utf-8").read()
    for a, b in pairs:
        pat = r"\s+".join(re.escape(w) for w in a.split())
        m = re.search(pat, s)
        assert m, f"{path}: {a[:60]}"
        s = s[:m.start()] + b + s[m.end():]
    open(path, "w", encoding="utf-8").write(s)
