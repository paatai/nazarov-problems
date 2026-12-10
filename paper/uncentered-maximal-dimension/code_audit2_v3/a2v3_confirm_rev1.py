"""Paper audit 2 (version 3): confirmation of revision 1.

1. Applies to the audited source (commit a3b57fd2) the twelve replacements listed in STATUS.md
   ('Version 3, revision 1'): this audit's R1-R3, R5-R8d exactly, audit 1's wording of Remark 6.8 (in place of R4),
   and audit 1's 'coverage exceeds 1/2' sentence. Each Old must occur exactly once when it is applied.
2. Compares the result byte for byte with the working-tree main.tex (only read).
3. Builds the working-tree main.tex with four pdflatex passes in a fresh directory, scans the log, counts pages,
   and compares the pdftotext output of the fresh PDF with that of the working-tree main.pdf.
Usage: python3 a2v3_confirm_rev1.py > a2v3_confirm_rev1.txt
"""
import hashlib
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from a2v3_fixes_check import FIXES  # noqa: E402

PAPER = os.path.normpath(os.path.join(HERE, ".."))
REPO = os.path.normpath(os.path.join(PAPER, "..", ".."))
BUILD = "/tmp/a2v3_confirm_rev1"

R4_AUDIT1 = (
    "R4 Remark 6.8 (audit 1 wording)",
    r"Corollary~\ref{cor:Lp}(a) does not depend on $n$, but it applies only for $p<1/(1-\gamma_n(\lambda))$.",
    r"Corollary~\ref{cor:Lp}(a) gives the bound $\frac{\lambda p}{(1+\lambda)(p-1)}$ in every dimension, which exceeds "
    r"$1$ only for $p<1+\lambda$; the bound $\gamma_n(\lambda)\pp$ exceeds $1$ only for $p<1/(1-\gamma_n(\lambda))$.",
)
COVERAGE_AUDIT1 = (
    "audit 1 coverage sentence",
    r"the average is not optimal, but its coverage does not depend on $n$.",
    r"the average is not optimal, but its coverage exceeds $\frac12$ in every dimension.",
)


def md5b(b):
    return hashlib.md5(b).hexdigest()


def main():
    audited = subprocess.run(["git", "show", "a3b57fd2:paper/uncentered-maximal-dimension/main.tex"],
                             cwd=REPO, capture_output=True, check=True).stdout
    print("audited source a3b57fd2 md5:", md5b(audited))
    text = audited.decode("utf-8")
    fixes = [f if not f[0].startswith("R4") else R4_AUDIT1 for f in FIXES] + [COVERAGE_AUDIT1]
    ok = True
    for name, old, new in fixes:
        c = text.count(old)
        ok &= c == 1
        print(f"{name:34s} Old occurs {c}x before it is applied: {'OK' if c == 1 else 'FAIL'}")
        text = text.replace(old, new, 1)
    print("number of replacements:", len(fixes))
    expected = text.encode("utf-8")
    current = open(os.path.join(PAPER, "main.tex"), "rb").read()
    same = expected == current
    ok &= same
    print("working-tree main.tex md5:", md5b(current), " expected (audited + 12 replacements):", md5b(expected))
    print("working-tree main.tex equals audited source + the 12 replacements:", same)

    shutil.rmtree(BUILD, ignore_errors=True)
    os.makedirs(BUILD)
    shutil.copy(os.path.join(PAPER, "main.tex"), BUILD)
    for i in range(4):
        r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"],
                           cwd=BUILD, capture_output=True, text=True, errors="replace")
        print(f"pdflatex pass {i + 1}: exit {r.returncode}")
        ok &= r.returncode == 0
    log = open(os.path.join(BUILD, "main.log"), encoding="latin-1").read()
    checks = {
        "errors (lines starting with '!')": len(re.findall(r"^!", log, re.M)),
        "warnings": len(re.findall(r"Warning", log)),
        "undefined": len(re.findall(r"undefined", log, re.I)),
        "overfull boxes": len(re.findall(r"Overfull", log)),
        "underfull boxes": len(re.findall(r"Underfull", log)),
    }
    for k, v in checks.items():
        print(f"log {k}: {v}")
        ok &= v == 0
    info = subprocess.run(["pdfinfo", "main.pdf"], cwd=BUILD, capture_output=True, text=True).stdout
    pages = int(re.search(r"Pages:\s+(\d+)", info).group(1))
    print("pages of the fresh build:", pages)
    ok &= pages == 26
    subprocess.run(["pdftotext", "-layout", "main.pdf", "fresh.txt"], cwd=BUILD, check=True)
    subprocess.run(["pdftotext", "-layout", os.path.join(PAPER, "main.pdf"), "stored.txt"], cwd=BUILD, check=True)
    fresh = open(os.path.join(BUILD, "fresh.txt"), encoding="utf-8", errors="replace").read()
    stored = open(os.path.join(BUILD, "stored.txt"), encoding="utf-8", errors="replace").read()
    print("'??' in the fresh PDF text:", fresh.count("??"))
    ok &= fresh.count("??") == 0
    print("working-tree main.pdf md5:", md5b(open(os.path.join(PAPER, "main.pdf"), "rb").read()))
    print("text of the fresh PDF equals text of the working-tree main.pdf:", fresh == stored)
    ok &= fresh == stored
    for lab in ("[Al11]", "[GK98]", "[Me03]"):
        print(f"{lab} occurrences in the fresh PDF text:", fresh.count(lab))
        ok &= fresh.count(lab) == 2
    print("RESULT:", "ALL CHECKS PASSED" if ok else "SOME CHECK FAILED")


if __name__ == "__main__":
    main()
