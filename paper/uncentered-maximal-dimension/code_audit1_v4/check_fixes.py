#!/usr/bin/env python3
"""Check the required fixes of AUDIT_paper_1_v4.md.

1. Every Old string occurs exactly once in main.tex (and still exactly once
   when the fixes are applied in order); no New string occurs before.
2. Apply all fixes to a copy in a fresh /tmp directory, run pdflatex four
   times, and check the log: no errors, no warnings, no undefined references,
   no overfull or underfull boxes, and no "??" in the text of the PDF.
3. Check that the daggers appear in the built PDF where intended.

main.tex is only read; nothing in the repository is modified.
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
MAIN = os.path.join(HERE, "..", "main.tex")
EXPECTED_MD5 = "0282c9e2fd1a67803bc5fb89f45503fd"

FIXES = [
    (
        "R1 Theorem E(b): dagger on the eps* bound",
        r"\eps^*_K(n,p,1)\ge\frac1{66A_0^2p^3}." "\n" r"\]",
        r"\eps^*_K(n,p,1)\ge\frac1{66A_0^2p^3}\ \text{\auditonly}." "\n" r"\]",
    ),
    (
        "R2 Corollary 7.7: dagger on the eps* bound",
        r"\eps^*_K(n,p,1)\ge\frac1{66A_0^2p^3}," "\n" r"\]",
        r"\eps^*_K(n,p,1)\ge\frac1{66A_0^2p^3}\ \text{\auditonly}," "\n" r"\]",
    ),
    (
        "R3 Corollary 7.7: dagger on the statement for classes",
        r"for every $K\in\mathfrak F$ and every $p\ge2$.",
        r"for every $K\in\mathfrak F$ and every $p\ge2$ \auditonly.",
    ),
    (
        "R4 credits, fourth pass: explain the two new daggers",
        r"so they are marked \auditonly; the bound for $\eps^*_K(n,p,1)$ in Corollary~\ref{cor:everyp} follows from the bound for $c_K(n,p,1)$ by the elementary inequality written out there.",
        r"so they are marked \auditonly. So are the bound for $\eps^*_K(n,p,1)$ and the statement for classes of bodies in Corollary~\ref{cor:everyp}, which the hostile audit checked and which follow from the bound for $c_K(n,p,1)$ and from Theorem~\ref{thm:everyp}(b) by the elementary inequalities written out there.",
    ),
    (
        "R5 Proposition 7.10(iii): almost everywhere",
        r"\item[(iii)] $\psi\ge1$ on $E$;",
        r"\item[(iii)] $\psi\ge1$ a.e.\ on $E$;",
    ),
    (
        "R6 after Theorem H: the proof, not the statement, fails to extend",
        r"Theorem~\ref{thmAll} does not extend to $\lambda<1$.",
        r"The proof of Theorem~\ref{thmAll} does not extend to $\lambda<1$ (Remark~\ref{rem:limits}); whether $\eps^*_K(n,p,\lambda)$ is bounded below independently of $n$ for fixed $\lambda<1$ and $p\ge1+\lambda$ is open (Section~\ref{sec:open}).",
    ),
    (
        "R7 bibliography [Al18]: published version",
        r"\emph{Variations on the Boman covering lemma}, preprint (2018), arXiv:1812.01876.",
        r"\emph{Variations on the Boman covering lemma}, J. Math. Anal. Appl. \textbf{467} (2018), no.~1, 585--600; arXiv:1812.01876.",
    ),
    (
        "R8 chain_2d numerics: the printed minimum ratio is 4.346",
        r"the ratio in the first inequality of Proposition~\ref{prop:gain} was at least $4.35$.",
        r"the ratio in the first inequality of Proposition~\ref{prop:gain} was at least $4.34$.",
    ),
]


def main():
    ok = True
    src = open(MAIN, encoding="utf-8").read()
    md5 = hashlib.md5(src.encode("utf-8")).hexdigest()
    print(f"main.tex md5 {md5} ({'matches' if md5 == EXPECTED_MD5 else 'DOES NOT MATCH'} the audited version)")
    ok &= md5 == EXPECTED_MD5

    for name, old, new in FIXES:
        n_old, n_new = src.count(old), src.count(new)
        flag = n_old == 1 and n_new == 0
        ok &= flag
        print(f"[{'OK' if flag else 'FAIL'}] {name}: Old occurs {n_old} time(s), New occurs {n_new} time(s)")

    fixed = src
    for name, old, new in FIXES:
        if fixed.count(old) != 1:
            print(f"[FAIL] {name}: Old not unique when applied in order")
            ok = False
            continue
        fixed = fixed.replace(old, new)

    build = tempfile.mkdtemp(prefix="umd-audit1-v4-fixes-")
    with open(os.path.join(build, "main.tex"), "w", encoding="utf-8") as fh:
        fh.write(fixed)
    print(f"fixed copy written to {build}/main.tex")

    diff = difflib.unified_diff(src.splitlines(), fixed.splitlines(), "main.tex", "main.tex (fixed)", n=0, lineterm="")
    changed = [l for l in diff if l.startswith(("+", "-")) and not l.startswith(("+++", "---"))]
    print(f"diff: {sum(l.startswith('-') for l in changed)} line(s) removed, {sum(l.startswith('+') for l in changed)} added")

    for i in range(1, 5):
        r = subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"],
            cwd=build, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, errors="replace",
        )
        print(f"pdflatex pass {i}: exit {r.returncode}")
        ok &= r.returncode == 0

    log = open(os.path.join(build, "main.log"), encoding="latin-1").read()
    checks = {
        "errors (lines starting with '!')": len(re.findall(r"^!", log, re.M)),
        "warnings": len(re.findall(r"Warning", log)),
        "undefined references/citations": len(re.findall(r"undefined", log, re.I)),
        "overfull boxes": log.count("Overfull"),
        "underfull boxes": log.count("Underfull"),
    }
    for k, v in checks.items():
        print(f"[{'OK' if v == 0 else 'FAIL'}] {k}: {v}")
        ok &= v == 0

    subprocess.run(["pdftotext", "-layout", "main.pdf", "main.txt"], cwd=build, check=True)
    txt = open(os.path.join(build, "main.txt"), encoding="utf-8", errors="replace").read()
    pages = txt.count("\f")
    print(f"pages: {pages}")
    qq = txt.count("??")
    print(f"[{'OK' if qq == 0 else 'FAIL'}] '??' in PDF text: {qq}")
    ok &= qq == 0

    flat = re.sub(r"\s+", " ", txt)
    # pdftotext -layout puts the numerator and the denominator of a displayed
    # fraction on the lines above and below, so (†) follows "ε∗K (n, p, 1) ≥".
    n66 = len(re.findall(r"ε∗K \(n, p, 1\) ≥ +\(†\)[.,]\n[^\n]*66A20 p3", txt))
    print(f"[{'OK' if n66 == 2 else 'CHECK'}] eps* bound followed by (†): {n66} occurrence(s) (expected 2: Theorem E(b), Corollary 7.7)")
    ok &= n66 == 2
    ncls = len(re.findall(r"every p ?≥ ?2 \(†\)", flat))
    print(f"[{'OK' if ncls == 1 else 'CHECK'}] class statement followed by (†): {ncls} occurrence(s) (expected 1)")
    ok &= ncls == 1

    print("ALL OK" if ok else "SOME CHECKS FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
