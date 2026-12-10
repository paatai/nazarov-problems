#!/usr/bin/env python3
"""Paper audit 1 (version 2), confirmation round: check revision 1 of version 2 against both audits' fixes.

Inputs: ../main.tex (revision 1), the version-2 text (argument 1; default /tmp/a1v2r1_v2.tex, extracted from commit
dc6bb2cf and checked here by its md5), the Old/New pairs of ../AUDIT_paper_1_v2.md (sections 8 and 9 only, i.e. before
the confirmation round) and of ../AUDIT_paper_2_v2.md.
For every pair it reports how often the Old and the New text occur in revision 1:
  Old 0, New 1  -> applied verbatim;   Old 1, New 0 -> not applied;   anything else -> changed in another way.
It also lists the lines that differ from version 2, and builds a copy of revision 1 in /tmp with four passes
(page count and every warning, undefined reference, overfull or underfull box and error in the log).
Output: confirm_r1_audit1.txt.

Run: python3 confirm_r1_audit1.py [path-to-version-2-text]
"""
import hashlib
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = os.path.dirname(HERE)
V2 = sys.argv[1] if len(sys.argv) > 1 else "/tmp/a1v2r1_v2.tex"
OUT = []


def say(s=""):
    print(s, flush=True)
    OUT.append(s)


def md5(path):
    return hashlib.md5(open(path, "rb").read()).hexdigest()


r1_path = os.path.join(PAPER, "main.tex")
r1, v2 = open(r1_path).read(), open(V2).read()
say(f"revision 1 main.tex md5 {md5(r1_path)}, {r1.count(chr(10))} lines")
say(f"version 2 main.tex md5 {md5(V2)} (expected d78577e08b2bade4102091f9a07f11a4), {v2.count(chr(10))} lines")
a, b = v2.split("\n"), r1.split("\n")
changed = [i + 1 for i, (x, y) in enumerate(zip(a, b)) if x != y]
say(f"lines changed from version 2: {len(changed)}: {changed}" + ("" if len(a) == len(b) else "  LINE COUNT DIFFERS"))


def status(old, new):
    co, cn = r1.count(old), r1.count(new)
    s = ("applied verbatim" if (co, cn) == (0, 1) else "not applied" if (co, cn) == (1, 0)
         else "changed in another way")
    return co, cn, s


md1 = open(os.path.join(PAPER, "AUDIT_paper_1_v2.md")).read().split("## Confirmation round")[0]
blocks = re.findall(r"\*\*(Old|New)([^*\n]*)\*\*\n```latex\n(.*?)\n```", md1, flags=re.S)
say("\naudit 1 pairs (label: Old count, New count -> status)")
for (k1, l1, o), (k2, l2, n) in zip(blocks[0::2], blocks[1::2]):
    assert (k1, k2) == ("Old", "New")
    co, cn, s = status(o, n)
    lab = l1.strip().lstrip(",").strip()
    say(f"  {lab if 'optional' in lab else 'required ' + lab}: Old {co}, New {cn} -> {s}: {o[:50]!r}")

md2 = open(os.path.join(PAPER, "AUDIT_paper_2_v2.md")).read()
pairs2 = re.findall(r"-\s+Old:\s+`([^`]*)`\s*\n\s*-\s+New:\s+`([^`]*)`", md2)
say(f"\naudit 2 pairs ({len(pairs2)}, in the order of that report: C1-C5 of its section 2, then R1-R2, then O1-O5)")
for i, (o, n) in enumerate(pairs2, 1):
    co, cn, s = status(o, n)
    say(f"  pair {i:2d}: Old {co}, New {cn} -> {s}: {o[:60]!r}")

d = "/tmp/a1v2r1-confirm-build"
shutil.rmtree(d, ignore_errors=True)
os.makedirs(d)
shutil.copy(r1_path, os.path.join(d, "main.tex"))
for _ in range(4):
    r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"], cwd=d,
                       capture_output=True)
log = open(os.path.join(d, "main.log"), errors="replace").read()
warn = [l for l in log.splitlines()
        if re.search(r"Warning|Overfull|Underfull|undefined|Error|Missing character", l) and "rerunfilecheck" not in l]
m = re.search(r"Output written on main\.pdf \((\d+) pages", log)
say(f"\nfresh build of revision 1 (four passes): exit {r.returncode}; {m.group(1) if m else None} pages; "
    f"warnings/errors in the log: {len(warn)}")
for l in warn[:20]:
    say("   " + l)
open(os.path.join(HERE, "confirm_r1_audit1.txt"), "w").write("\n".join(OUT) + "\n")
