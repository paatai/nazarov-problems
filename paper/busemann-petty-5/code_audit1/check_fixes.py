#!/usr/bin/env python3
"""Paper audit 1: check the required fixes of ../AUDIT_paper_1.md.

Parses every **Old ...** / **New ...** pair of ```latex blocks, checks that each old text occurs exactly once in
../main.tex and prints the line on which it starts, applies all pairs in order to a scratch copy in
/tmp/bp5-audit1-fixbuild (main.tex itself is not touched), rebuilds the copy with pdflatex (4 passes) and reports
warnings, undefined references and the page count.  Output: check_fixes.txt.
"""
import os
import re
import shutil
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = os.path.dirname(HERE)
OUT = []


def say(s=""):
    print(s, flush=True)
    OUT.append(s)


md = open(os.path.join(PAPER, "AUDIT_paper_1.md")).read()
tex = open(os.path.join(PAPER, "main.tex")).read()
blocks = re.findall(r"\*\*(Old|New)[^*\n]*\*\*\n```latex\n(.*?)\n```", md, flags=re.S)
assert len(blocks) % 2 == 0, len(blocks)
pairs = []
for (k1, b1), (k2, b2) in zip(blocks[0::2], blocks[1::2]):
    assert (k1, k2) == ("Old", "New"), (k1, k2)
    pairs.append((b1, b2))
say(f"{len(pairs)} old/new pairs found in AUDIT_paper_1.md")
ok = True
for i, (old, new) in enumerate(pairs, 1):
    c = tex.count(old)
    line = tex[:tex.find(old)].count("\n") + 1 if c else None
    say(f"  pair {i:2d}: occurs {c} time(s), line {line}{'' if c == 1 else '   <-- NOT UNIQUE OR MISSING'}: "
        f"{old[:60]!r}")
    ok &= c == 1
fixed = tex
for i, (old, new) in enumerate(pairs, 1):
    assert fixed.count(old) == 1, (i, old)
    fixed = fixed.replace(old, new)
d = "/tmp/bp5-audit1-fixbuild"
shutil.rmtree(d, ignore_errors=True)
os.makedirs(d)
open(os.path.join(d, "main.tex"), "w").write(fixed)
for _ in range(4):
    r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"], cwd=d,
                       capture_output=True)
log = open(os.path.join(d, "main.log"), errors="replace").read()
warn = [l for l in log.splitlines() if re.search(r"Warning|Overfull|Underfull|undefined|Error", l)
        and "rerunfilecheck" not in l]
info = subprocess.run(["pdfinfo", os.path.join(d, "main.pdf")], capture_output=True, text=True).stdout
pages = [l for l in info.splitlines() if l.startswith("Pages")]
say(f"all old texts unique: {ok}")
say(f"fixed copy built: exit {r.returncode}; {pages[0] if pages else 'no pdf'}; warnings/errors in log: {len(warn)}")
for l in warn[:20]:
    say("   " + l)
open(os.path.join(HERE, "check_fixes.txt"), "w").write("\n".join(OUT) + "\n")
