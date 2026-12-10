#!/usr/bin/env python3
"""Paper audit 1, version 4: confirmation of revision 1 of paper/chemotaxis-bound/main.tex.

1. The audited source (commit d8871b2b) with exactly the nine replacements of revision 1 applied
   (audit 1: R1, R2, R4a, R4b as in check_v4.py; audit 2: R1a, R1b, R3, R4, R5 as quoted in the
   confirmation request) is byte-identical to the working-tree main.tex (commit 0fbbd660).
2. Fresh build in /tmp, four pdflatex passes: errors, warnings, undefined references, '??', bad
   boxes, pages; the pdftotext output equals that of the working-tree main.pdf.

Usage: python3 confirm_rev1.py   (run from any directory; needs git, pdflatex, pdftotext, pdfinfo)
"""
import hashlib
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import check_v4  # noqa: E402

PAPER = os.path.dirname(HERE)
REPO = os.path.dirname(os.path.dirname(PAPER))
TEX = os.path.join(PAPER, "main.tex")
PDF = os.path.join(PAPER, "main.pdf")
OLD_COMMIT = "d8871b2b"
NEW_COMMIT = "0fbbd660"
EXPECTED_TEX_MD5 = "8936145834ab813a69397615a93b3916"
EXPECTED_PDF_MD5 = "52f097e19b33bddb0e163e6c5b09d279"

ours = {fid: (old, new) for fid, old, new in check_v4.R_FIXES + check_v4.VARIANT_A}
REVISION = [
    ("a2 R1a (replaces a1 R3)",
     r"For general data we prove $\|\rho(t)\|_\infty\le C\gamma^{3/4}\|\rho_0\|_1$ for $t\ge2$,",
     r"For $\gamma\ge100$ we prove $\|\rho(t)\|_\infty\le C\gamma^{3/4}\|\rho_0\|_1$ for general data and $t\ge2$,"),
    ("a2 R1b",
     r"for data supported in a disk of radius $\varrho$, using",
     r"for data supported in $\{|x|\le\varrho\}$, using"),
    ("a1 R1", *ours["R1"]),
    ("a1 R2", *ours["R2"]),
    ("a1 R4a", *ours["R4a"]),
    ("a1 R4b", *ours["R4b"]),
    ("a2 R3",
     r"by a simulation of the radial process (Remark~\ref{rem:Lconst}), and repeated",
     r"by a simulation of the radial process (neither simulation is reproduced here), and repeated"),
    ("a2 R4",
     r"The exponent $\frac34$ is an artifact of the decoupling",
     r"The exponent $\frac34$ comes from the decoupling"),
    ("a2 R5",
     r"which did not contain Sections~\ref{sec:kernel} and~\ref{sec:global}, then passed",
     r"which did not contain Sections~\ref{sec:kernel}, \ref{sec:global} and~\ref{sec:nonradial}, then passed"),
]


def md5(data):
    return hashlib.md5(data).hexdigest()


def main():
    ok = True
    new_src = open(TEX, "rb").read()
    h_tex, h_pdf = md5(new_src), md5(open(PDF, "rb").read())
    print(f"main.tex md5 {h_tex} (expected {EXPECTED_TEX_MD5}): {h_tex == EXPECTED_TEX_MD5}")
    print(f"main.pdf md5 {h_pdf} (expected {EXPECTED_PDF_MD5}): {h_pdf == EXPECTED_PDF_MD5}")
    ok &= h_tex == EXPECTED_TEX_MD5 and h_pdf == EXPECTED_PDF_MD5
    committed = subprocess.run(["git", "show", f"{NEW_COMMIT}:paper/chemotaxis-bound/main.tex"], cwd=REPO,
                               capture_output=True, check=True).stdout
    print(f"working-tree main.tex equals commit {NEW_COMMIT}: {committed == new_src}")
    ok &= committed == new_src

    old_src = subprocess.run(["git", "show", f"{OLD_COMMIT}:paper/chemotaxis-bound/main.tex"], cwd=REPO,
                             capture_output=True, check=True, text=True).stdout
    print(f"audited source {OLD_COMMIT}: md5 {md5(old_src.encode())}")
    patched = old_src
    print("Replacements applied to the audited source:")
    for fid, old, new in REVISION:
        n = patched.count(old)
        print(f"  {fid:24s} Old occurs {n} time(s)")
        ok &= n == 1
        patched = patched.replace(old, new)
    same = patched.encode() == new_src
    print(f"audited source + nine replacements == revision 1 (byte for byte): {same}")
    ok &= same

    d = "/tmp/audit1v4_confirm_rev1"
    if os.path.isdir(d):
        shutil.rmtree(d)
    os.makedirs(d)
    shutil.copy(TEX, os.path.join(d, "main.tex"))
    for i in range(4):
        r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"],
                           cwd=d, capture_output=True, text=True)
        if r.returncode != 0:
            print(f"pdflatex pass {i + 1} failed")
            return 1
    log = open(os.path.join(d, "main.log"), encoding="latin-1").read()
    errors = len(re.findall(r"^!", log, re.M))
    warnings = [l for l in log.splitlines() if re.search(r"warning", l, re.I)
                and not l.startswith("Package: infwarerr")]
    undefined = len(re.findall(r"undefined", log, re.I))
    boxes = len(re.findall(r"^(Overfull|Underfull)", log, re.M))
    subprocess.run(["pdftotext", "main.pdf", "built.txt"], cwd=d, check=True)
    subprocess.run(["pdftotext", PDF, os.path.join(d, "worktree.txt")], check=True)
    built = open(os.path.join(d, "built.txt")).read()
    wt = open(os.path.join(d, "worktree.txt")).read()
    qq = built.count("??")
    info = subprocess.run(["pdfinfo", "main.pdf"], cwd=d, capture_output=True, text=True).stdout
    pages = int(re.search(r"Pages:\s*(\d+)", info).group(1))
    author = re.search(r"Author:\s*(.*)", info).group(1).strip()
    print(f"fresh build {d}: errors {errors}, warnings {len(warnings)}, 'undefined' {undefined}, "
          f"bad boxes {boxes}, '??' {qq}, pages {pages}, PDF author '{author}'")
    for l in warnings:
        print("  " + l)
    print(f"pdftotext of the fresh build equals that of the working-tree main.pdf: {built == wt}")
    ok &= errors == 0 and not warnings and undefined == 0 and boxes == 0 and qq == 0 and pages == 37 and built == wt
    print("ALL CHECKS PASSED" if ok else "SOME CHECK FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
