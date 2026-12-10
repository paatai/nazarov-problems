#!/usr/bin/env python3
"""Paper audit 1, version 2: check the required fixes of AUDIT_paper_1_v2.md.

1. Checks the md5 of main.tex.
2. Checks that every Old string occurs exactly once in main.tex, and still exactly once
   when the fixes are applied in order.
3. Builds the unchanged main.tex and a patched copy, each with four pdflatex passes in
   its own fresh directory under /tmp (nothing is written into the repository), and
   scans the logs for errors, warnings, undefined references and over/underfull boxes,
   and the pdftotext output for "??".
4. Prints the lines of text that differ between the two PDFs.

Usage: python3 check_fixes.py [path/to/main.tex] > check_fixes_output.txt
"""
import difflib
import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
MAIN = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "main.tex")
EXPECTED_MD5 = "1747e5d02915d454606c7013f72b28a9"

FIXES = [
    (
        "R1",
        r"the maxima are $0.85$ and $0.96$",
        r"the maxima are $0.85$ and $0.95$",
    ),
    (
        "R2",
        r"they are $1.99$ and $1.16$",
        r"they are $1.99$ and $1.15$",
    ),
    (
        "R3",
        r"that is real and non-zero at $z^*$; so does the proof of Theorem~\ref{thm:H}.",
        r"that is real and non-zero at $z^*$; so does the proof of Theorem~\ref{thm:H},"
        r" which uses in addition that $m$ is Lipschitz near $z^*$ (Lemma~\ref{lem:coeff}).",
    ),
]


def build(tex, label):
    d = tempfile.mkdtemp(prefix="audit1v2_%s_" % label)
    with open(os.path.join(d, "main.tex"), "w") as f:
        f.write(tex)
    codes = []
    for _ in range(4):
        r = subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"],
            cwd=d, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        codes.append(r.returncode)
    log = open(os.path.join(d, "main.log"), errors="replace").read()
    subprocess.run(["pdftotext", "-layout", "main.pdf", "main.txt"], cwd=d, check=True)
    txt = open(os.path.join(d, "main.txt"), errors="replace").read()
    info = subprocess.run(["pdfinfo", "main.pdf"], cwd=d, capture_output=True, text=True).stdout
    pages = re.search(r"^Pages:\s+(\d+)", info, re.M).group(1)
    res = {
        "dir": d,
        "exit codes": codes,
        "pages": pages,
        "errors (lines starting with !)": len(re.findall(r"^!", log, re.M)),
        "warnings": len(re.findall(r"Warning", log)),
        "undefined": len(re.findall(r"undefined", log, re.I)),
        "overfull": log.count("Overfull"),
        "underfull": log.count("Underfull"),
        "'??' in text": txt.count("??"),
        "rerun requests": len(re.findall(r"Rerun to get|may have changed", log)),
    }
    return res, txt


def main():
    raw = open(MAIN, "rb").read()
    md5 = hashlib.md5(raw).hexdigest()
    print("main.tex md5:", md5, "(expected %s: %s)" % (EXPECTED_MD5, md5 == EXPECTED_MD5))
    tex = raw.decode("utf-8")
    ok = True
    for lab, old, new in FIXES:
        n = tex.count(old)
        line = tex[: tex.find(old)].count("\n") + 1 if n else None
        print("%s: Old occurs %d time(s) in main.tex (line %s); New occurs %d time(s)"
              % (lab, n, line, tex.count(new)))
        ok &= n == 1 and old != new
    patched = tex
    for lab, old, new in FIXES:
        n = patched.count(old)
        ok &= n == 1
        patched = patched.replace(old, new)
        print("%s: applied in order, Old occurred %d time(s), New now occurs %d time(s)"
              % (lab, n, patched.count(new)))
    print("all Old strings unique and applicable:", ok)
    for label, src in (("original", tex), ("patched", patched)):
        res, txt = build(src, label)
        print("\nbuild of %s copy:" % label)
        for k, v in res.items():
            print("  %s: %s" % (k, v))
        if label == "original":
            txt0 = txt
        else:
            txt1 = txt
    print("\nlines of pdftotext output that differ (original -> patched):")
    for l in difflib.unified_diff(txt0.splitlines(), txt1.splitlines(), lineterm="", n=0):
        if not l.startswith(("---", "+++", "@@")):
            print("  " + l.strip())
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
