"""Audit 2 (version 4): confirmation of revision 1.

1. Take main.tex of the audited commit e1dc2e5b (read with `git show`), apply the 18 replacements of revision 1 (audit 2's
   R2-R14, audit 1's R1-R4 and R6, which replaces audit 2's R1; audit 1's R5, R7, R8 coincide with audit 2's R7, R9, R14),
   each Old occurring exactly once, and compare the result byte for byte with the working-tree main.tex.
2. Build the working-tree main.tex with four pdflatex passes in a fresh /tmp directory, scan the log, and compare the text
   of the new PDF with the text of the working-tree main.pdf.
Nothing in the repository is modified.  Usage: python3 confirm_rev1.py"""
import hashlib
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
from apply_fixes_v4 import FIXES as A2  # noqa: E402

A1 = [
    ("a1 R1",
     r"\eps^*_K(n,p,1)\ge\frac1{66A_0^2p^3}." "\n" r"\]",
     r"\eps^*_K(n,p,1)\ge\frac1{66A_0^2p^3}\ \text{\auditonly}." "\n" r"\]"),
    ("a1 R2",
     r"\eps^*_K(n,p,1)\ge\frac1{66A_0^2p^3}," "\n" r"\]",
     r"\eps^*_K(n,p,1)\ge\frac1{66A_0^2p^3}\ \text{\auditonly}," "\n" r"\]"),
    ("a1 R3",
     r"for every $K\in\mathfrak F$ and every $p\ge2$.",
     r"for every $K\in\mathfrak F$ and every $p\ge2$ \auditonly."),
    ("a1 R4",
     r"so they are marked \auditonly; the bound for $\eps^*_K(n,p,1)$ in Corollary~\ref{cor:everyp} follows from the bound"
     r" for $c_K(n,p,1)$ by the elementary inequality written out there.",
     r"so they are marked \auditonly. So are the bound for $\eps^*_K(n,p,1)$ and the statement for classes of bodies in"
     r" Corollary~\ref{cor:everyp}, which the hostile audit checked and which follow from the bound for $c_K(n,p,1)$ and"
     r" from Theorem~\ref{thm:everyp}(b) by the elementary inequalities written out there."),
    ("a1 R6 (replaces a2 R1)",
     r"Theorem~\ref{thmAll} does not extend to $\lambda<1$.",
     r"The proof of Theorem~\ref{thmAll} does not extend to $\lambda<1$ (Remark~\ref{rem:limits}); whether"
     r" $\eps^*_K(n,p,\lambda)$ is bounded below independently of $n$ for fixed $\lambda<1$ and $p\ge1+\lambda$ is open"
     r" (Section~\ref{sec:open})."),
]


def md5(data):
    return hashlib.md5(data).hexdigest()


def main():
    ok = True
    old_src = subprocess.run(["git", "show", "e1dc2e5b:paper/uncentered-maximal-dimension/main.tex"], cwd=PAPER,
                             stdout=subprocess.PIPE, check=True).stdout.decode("utf-8")
    new_src = open(os.path.join(PAPER, "main.tex"), encoding="utf-8").read()
    print(f"audited main.tex md5 {md5(old_src.encode())}; working-tree main.tex md5 {md5(new_src.encode())}")
    fixes = A1 + [(f"a2 {t}", o, n) for t, o, n in A2 if t != "R1"]
    print(f"replacements: {len(fixes)}")
    expect = old_src
    for tag, old, new in fixes:
        k = expect.count(old)
        ok &= k == 1
        print(f"  {tag:24s} Old occurs {k} time(s) in the audited text (before this step); New occurs"
              f" {new_src.count(new)} time(s) in the working-tree main.tex")
        expect = expect.replace(old, new, 1)
    same = expect == new_src
    ok &= same
    print(f"audited text + 18 replacements == working-tree main.tex: {same}")
    if not same:
        import difflib
        for line in difflib.unified_diff(expect.splitlines(), new_src.splitlines(), "expected", "main.tex", n=0,
                                         lineterm=""):
            print("   ", line[:300])

    work = tempfile.mkdtemp(prefix="umd_a2v4_rev1_")
    with open(os.path.join(work, "main.tex"), "w", encoding="utf-8") as fh:
        fh.write(new_src)
    for i in range(4):
        r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"], cwd=work,
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        print(f"pdflatex pass {i + 1}: exit {r.returncode}")
        ok &= r.returncode == 0
    log = open(os.path.join(work, "main.log"), encoding="latin-1").read()
    for name, pat, flags in [("errors", r"^!", re.M), ("warnings", r"Warning", 0), ("undefined", r"undefined", re.I),
                             ("overfull", r"Overfull", 0), ("underfull", r"Underfull", 0)]:
        k = len(re.findall(pat, log, flags))
        ok &= k == 0
        print(f"log {name}: {k}")
    subprocess.run(["pdftotext", "main.pdf", "new.txt"], cwd=work, check=True)
    subprocess.run(["pdftotext", os.path.join(PAPER, "main.pdf"), "wt.txt"], cwd=work, check=True)
    new_txt = open(os.path.join(work, "new.txt"), encoding="utf-8").read()
    wt_txt = open(os.path.join(work, "wt.txt"), encoding="utf-8").read()
    info = subprocess.run(["pdfinfo", "main.pdf"], cwd=work, stdout=subprocess.PIPE, text=True).stdout
    info_wt = subprocess.run(["pdfinfo", os.path.join(PAPER, "main.pdf")], stdout=subprocess.PIPE, text=True).stdout
    pages = re.search(r"Pages:\s+(\d+)", info).group(1)
    pages_wt = re.search(r"Pages:\s+(\d+)", info_wt).group(1)
    print(f"pages: new build {pages}, working-tree main.pdf {pages_wt}; '??' in text: {new_txt.count('??')}")
    print(f"text of new build == text of working-tree main.pdf: {new_txt == wt_txt}")
    ok &= pages == pages_wt == "32" and new_txt.count("??") == 0 and new_txt == wt_txt
    ack = re.search(r"This work was done with [^.]*\.", new_src).group(0)
    print(f"acknowledgment sentence: tex {new_src.count(ack)}, text {new_txt.count(ack)}; Author line:"
          f" {re.search(r'Author:\s+(.*)', info).group(1)}")
    print(f"working-tree main.pdf md5 {md5(open(os.path.join(PAPER, 'main.pdf'), 'rb').read())}; build dir {work}")
    print("ALL OK" if ok else "SOME CHECKS FAILED")

    old, new = (r"for fixed $\lambda<1$ and $p\ge1+\lambda$ is open",
                r"for fixed $\lambda\in(0,1)$ and $p\ge1+\lambda$ is open")
    print(f"follow-up fix C1: Old occurs {new_src.count(old)} time(s), New occurs {new_src.count(new)} time(s)")
    work2 = tempfile.mkdtemp(prefix="umd_a2v4_rev1_c1_")
    with open(os.path.join(work2, "main.tex"), "w", encoding="utf-8") as fh:
        fh.write(new_src.replace(old, new, 1))
    codes = [subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"], cwd=work2,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT).returncode for _ in range(4)]
    log2 = open(os.path.join(work2, "main.log"), encoding="latin-1").read()
    subprocess.run(["pdftotext", "main.pdf", "c1.txt"], cwd=work2, check=True)
    txt2 = open(os.path.join(work2, "c1.txt"), encoding="utf-8").read()
    pages2 = re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", "main.pdf"], cwd=work2, stdout=subprocess.PIPE,
                                                          text=True).stdout).group(1)
    print(f"copy with C1: pdflatex exits {codes}; errors {len(re.findall(r'^!', log2, re.M))}, warnings"
          f" {log2.count('Warning')}, undefined {len(re.findall('undefined', log2, re.I))}, overfull"
          f" {log2.count('Overfull')}, underfull {log2.count('Underfull')}; '??' {txt2.count('??')}; pages {pages2}")


if __name__ == "__main__":
    main()
