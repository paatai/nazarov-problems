#!/usr/bin/env python3
"""Paper auditor 1, version 4: check the Old/New strings of the required fixes.

For each fix, the Old string must occur exactly once in main.tex and the New
string must not occur. The fixes are then applied, in order, to a copy of
main.tex in a fresh /tmp directory (each Old must still occur exactly once at
that point), and the patched copy is built with four pdflatex passes on one
core. main.tex itself is only read.

Usage: python3 check_old_strings.py [--no-build]
"""
import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile

PAPER = "/workspace/paper/reflectionless-products"
TEX = os.path.join(PAPER, "main.tex")
EXPECTED_MD5 = "8c73eafba40cc524fc78d8e013a06af6"

FIXES = [
    ("R1", "minor",
     r"$k$-reflectionless, $W\equiv0$ on $(0,\infty)$ but $W(0-)=-\infty$.",
     r"$k$-reflectionless, $W\equiv2/\beta$ on $(0,\infty)$ (Lemma~\ref{lem:powerfield}(a),(c)) but $W(0-)=-\infty$."),
    ("R2", "minor",
     r"(\onepass\ Proposition~\ref{prop:selfsimedge}), which are singular near $0$.",
     r"(\onepass\ Proposition~\ref{prop:selfsimedge}), which can be singular near $0$, like the measures $\nu_{\lambda,\kappa}$ of Theorem~\ref{thm:L}(ii)."),
    ("R3", "minor",
     r"the only measures with \eqref{eq:H1} and $m_1|_{\supp\nu}\ll\nu$ whose support",
     r"the only $k$-reflectionless measures with \eqref{eq:H1} and $m_1|_{\supp\nu}\ll\nu$ whose support"),
    ("R4", "minor",
     r"are new as far as we can tell; so is Theorem~\ref{thm:U} for measures, whose point is that atoms and singular parts are excluded rather than assumed away.",
     r"are new as far as we can tell. Theorem~\ref{thm:U} is known in substance: it follows from the case of functions \cite[Theorem~3]{BKK} together with Lemmas~\ref{lem:weyl} and~\ref{lem:edge}; what is new, as far as we can tell, is its proof by the theorem of Choquet and Deny, which works directly with measures."),
    ("R5", "minor",
     r"asserts that a nonnegative function $u$ in the class $\mathcal L_\alpha$ of that paper that vanishes outside the half-space $\R^n_+$ and solves",
     r"asserts that a function $u$ in the class $\mathcal L_\alpha$ of that paper that is positive in the half-space $\R^n_+$, vanishes outside it and solves"),
    ("R6", "minor",
     r"W.~Chen, C.~Li, L.~Zhang and T.~Cheng, \emph{A {L}iouville theorem for $\alpha$-harmonic functions in $\R^n_+$}, Discrete Contin. Dyn. Syst. \textbf{36} (2016), no.~3, 1721--1736, \href{https://doi.org/10.3934/dcds.2016.36.1721}{doi:10.3934/dcds.2016.36.1721}; arXiv:1409.4106.",
     r"W.~Chen, C.~Li, L.~Zhang and T.~Cheng, \emph{A {L}iouville theorem for $\alpha$-harmonic functions in $\R^n_+$}, arXiv:1409.4106; published, with the authors in the order L.~Zhang, C.~Li, W.~Chen and T.~Cheng, in Discrete Contin. Dyn. Syst. \textbf{36} (2016), no.~3, 1721--1736, \href{https://doi.org/10.3934/dcds.2016.36.1721}{doi:10.3934/dcds.2016.36.1721}."),
    ("R7", "minor",
     r"For three- and four-atom sets, positive solutions of \eqref{eq:system} are found also when the second atom lies below the two-atom threshold $p_*$, for instance for $\{0,0.5,0.9\}\cup[1,\infty)$ and all three values of $\beta$.",
     r"Positive solutions of \eqref{eq:system} are found for the three-atom sets $\{0,0.5,0.9\}$ and $\{0,0.7,0.95\}$ and the four-atom set $\{0,0.8,0.97,0.995\}$, followed by $[1,\infty)$, for all three values of $\beta$; in $\{0,0.5,0.9\}$ the second atom lies below the two-atom threshold $p_*$."),
    ("R8", "minor",
     r"and to $3.5\cdot10^{-6}$ for all the computed cases.",
     r"and to $1.7\cdot10^{-5}$ for all the computed cases, the largest deviations occurring at $d=0.9$."),
    ("R9", "minor",
     r"and a direct quadrature of $W_\nu(t)-W_\nu(1)$ for the resulting measures, which is",
     r"and a direct quadrature of $W_\nu(t)-W_\nu(1)$ for the measures with the two three-atom sets and for one two-atom measure, which is"),
]


def main():
    build = "--no-build" not in sys.argv
    with open(TEX, "rb") as f:
        raw = f.read()
    md5 = hashlib.md5(raw).hexdigest()
    print(f"main.tex md5 {md5} ({'expected' if md5 == EXPECTED_MD5 else 'UNEXPECTED'})")
    src = raw.decode("utf-8")
    ok = md5 == EXPECTED_MD5
    for fid, grade, old, new in FIXES:
        n_old, n_new = src.count(old), src.count(new)
        line = src[:src.find(old)].count("\n") + 1 if n_old else None
        good = n_old == 1 and n_new == 0
        ok &= good
        print(f"{fid} ({grade}): Old occurs {n_old}x (line {line}), New occurs {n_new}x -> {'OK' if good else 'FAIL'}")
    patched = src
    for fid, _, old, new in FIXES:
        if patched.count(old) != 1:
            print(f"{fid}: Old not unique after earlier fixes -> FAIL")
            ok = False
            continue
        patched = patched.replace(old, new)
    if build:
        work = tempfile.mkdtemp(prefix="audit1_v4_patched_")
        with open(os.path.join(work, "main.tex"), "w", encoding="utf-8") as f:
            f.write(patched)
        for p in range(4):
            r = subprocess.run(["taskset", "-c", "1", "timeout", "300", "pdflatex",
                                "-interaction=nonstopmode", "-halt-on-error", "main.tex"],
                               cwd=work, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        log = open(os.path.join(work, "main.log"), encoding="latin-1").read()
        errors = len(re.findall(r"^!", log, re.M))
        warnings = len(re.findall(r"Warning", log))
        undefined = len(re.findall(r"undefined", log))
        overfull = len(re.findall(r"^Overfull", log, re.M))
        underfull = len(re.findall(r"^Underfull", log, re.M))
        pages = re.findall(r"Output written on main.pdf \((\d+) pages", log)
        print(f"patched build in {work}: rc={r.returncode} errors={errors} warnings={warnings} "
              f"undefined={undefined} overfull={overfull} underfull={underfull} pages={pages}")
        ok &= r.returncode == 0 and errors == warnings == undefined == overfull == underfull == 0
    print("ALL OK" if ok else "SOME CHECK FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
