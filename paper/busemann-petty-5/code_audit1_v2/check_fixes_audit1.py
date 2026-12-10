#!/usr/bin/env python3
"""Paper audit 1 (version 2): check the fixes of ../AUDIT_paper_1_v2.md.

Parses every **Old ...** / **New ...** pair of ```latex blocks; a pair is optional if its Old label contains
"optional". For each pair it checks that the old text occurs exactly once in ../main.tex and that it starts on the
line given in the label "(l. N)". It then applies
  (1) the required pairs,
  (2) the required pairs and each optional pair singly, and
  (3) the required and all optional pairs,
in order to scratch copies in /tmp (main.tex itself is not touched), builds each copy with four passes and reports
the page count and every warning, undefined reference, overfull or underfull box and error in the log.
Output: check_fixes_audit1.txt.

Run: python3 check_fixes_audit1.py
"""
import hashlib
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


def build(text, d):
    shutil.rmtree(d, ignore_errors=True)
    os.makedirs(d)
    open(os.path.join(d, "main.tex"), "w").write(text)
    for _ in range(4):
        r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"], cwd=d,
                           capture_output=True)
    log = open(os.path.join(d, "main.log"), errors="replace").read()
    warn = [l for l in log.splitlines()
            if re.search(r"Warning|Overfull|Underfull|undefined|Error|Missing character", l)
            and "rerunfilecheck" not in l]
    m = re.search(r"Output written on main\.pdf \((\d+) pages", log)
    return r.returncode, (int(m.group(1)) if m else None), warn


def apply(text, pairs):
    for i, (label, old, new) in enumerate(pairs, 1):
        assert text.count(old) == 1, (label, old[:60])
        text = text.replace(old, new)
    return text


md = open(os.path.join(PAPER, "AUDIT_paper_1_v2.md")).read()
tex_path = os.path.join(PAPER, "main.tex")
tex = open(tex_path).read()
say(f"main.tex md5 {hashlib.md5(open(tex_path, 'rb').read()).hexdigest()}, {tex.count(chr(10))} lines")
blocks = re.findall(r"\*\*(Old|New)([^*\n]*)\*\*\n```latex\n(.*?)\n```", md, flags=re.S)
assert len(blocks) % 2 == 0, len(blocks)
pairs = []
for (k1, l1, b1), (k2, l2, b2) in zip(blocks[0::2], blocks[1::2]):
    assert (k1, k2) == ("Old", "New"), (k1, k2)
    assert ("optional" in l1) == ("optional" in l2), (l1, l2)
    pairs.append(("optional" in l1, l1.strip(), b1, b2))
req = [(l, o, n) for opt, l, o, n in pairs if not opt]
opt = [(l, o, n) for opt_, l, o, n in pairs if opt_]
say(f"{len(pairs)} old/new pairs in AUDIT_paper_1_v2.md: {len(req)} required, {len(opt)} optional")
ok = True
for kind, group in (("required", req), ("optional", opt)):
    for i, (label, old, new) in enumerate(group, 1):
        c = tex.count(old)
        line = tex[:tex.find(old)].count("\n") + 1 if c else None
        m = re.search(r"l\. (\d+)", label)
        stated = int(m.group(1)) if m else None
        good = c == 1 and stated == line
        ok &= good
        say(f"  {kind} {i}: occurs {c} time(s), starts on line {line}, label says l. {stated}"
            f"{'' if good else '   <-- PROBLEM'}: {old[:56]!r}")
say(f"all old texts unique and on the stated lines: {ok}")

runs = [("the required fixes", req, "required")]
runs += [(f"the required fixes and optional {i} only", req + [o], f"opt{i}") for i, o in enumerate(opt, 1)]
runs += [("the required and all optional fixes", req + opt, "all")]
for name, group, tag in runs:
    fixed = apply(tex, group)
    rc, pages, warn = build(fixed, "/tmp/a1v2-fixbuild-" + tag)
    say(f"copy with {name} ({len(group)} pairs): build exit {rc}; {pages} pages; "
        f"warnings/errors in the log: {len(warn)}; '??' in the source: {fixed.count('??')}")
    for l in warn[:20]:
        say("   " + l)
open(os.path.join(HERE, "check_fixes_audit1.txt"), "w").write("\n".join(OUT) + "\n")
