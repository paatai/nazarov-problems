"""Apply the Old -> New pairs of AUDIT_paper_1_v2.md to a copy of main.tex.

Usage: python3 apply_fixes.py AUDIT.md main.tex out.tex
Each Old string must occur exactly once in main.tex.
"""
import re
import sys

audit, src, out = sys.argv[1:4]
text = open(audit, encoding="utf-8").read()
olds = re.findall(r"^- Old: `(.*)`$", text, flags=re.M)
news = re.findall(r"^- New: `(.*)`$", text, flags=re.M)
assert len(olds) == len(news), (len(olds), len(news))
tex = open(src, encoding="utf-8").read()
for i, (o, n) in enumerate(zip(olds, news), 1):
    c = tex.count(o)
    print(f"fix {i}: old occurs {c} time(s); old {len(o)} chars, new {len(n)} chars")
    assert c == 1
    tex = tex.replace(o, n)
open(out, "w", encoding="utf-8").write(tex)
print(f"applied {len(olds)} fixes -> {out}")
