# Verschiebt die richtige Option einer Einfachauswahl an einen Platz: python3 optionen-verschieben.py <datei> <id> <platz ab 0>
import re, sys
path, qid, pos = sys.argv[1], sys.argv[2], int(sys.argv[3])
s = open(path, encoding="utf-8").read()
a = s.index(f"        id: {qid}\n")
o = s.index("        options:\n", a) + len("        options:\n")
e = s.index("        explanation:", o)
body = s[o:e]
blocks = re.split(r"(?m)^(?=          - text:)", body)
blocks = [b for b in blocks if b.strip()]
ri = next(i for i, b in enumerate(blocks) if "correct: true" in b)
r = blocks.pop(ri)
blocks.insert(pos, r)
s = s[:o] + "".join(blocks) + s[e:]
open(path, "w", encoding="utf-8").write(s)
