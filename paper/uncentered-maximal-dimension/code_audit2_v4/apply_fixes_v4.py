"""Audit 2 (version 4): check that every Old string of the required fixes occurs exactly once in main.tex, apply all
fixes to a copy in a fresh /tmp directory, run pdflatex four times there, and scan the log and the text.
main.tex itself is not modified.  Usage: python3 apply_fixes_v4.py"""
import os
import re
import subprocess
import sys
import tempfile

PAPER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

FIXES = [
    ("R1",
     r"Theorem~\ref{thmAll} does not extend to $\lambda<1$.",
     r"The proof of Theorem~\ref{thmAll} does not extend to $\lambda<1$ (Remark~\ref{rem:limits}); for fixed"
     r" $\lambda\in(0,1)$ and $p\ge1+\lambda$ we do not know a bound independent of $n$ (Section~\ref{sec:open})."),
    ("R2",
     r"and there Theorem~\ref{thm:everyp} gives a bound independent of $n$.",
     r"and there Corollary~\ref{cor:everyp} gives a bound independent of $n$."),
    ("R3",
     r"Both inequalities of Proposition~\ref{prop:gain} occur in its proof.",
     r"Both inequalities of Proposition~\ref{prop:gain} follow at once from results it proved: the inequality"
     r" $\kappa_n\Phi(t)\le\int_U(t-f)_+\rho$ in its proof of Theorem~\ref{thm:everyp}, and the bound for"
     r" $\int_U(\rho-\Lambda)_+$ in Lemma~\ref{lem:L2cov}."),
    ("R4",
     r"At the centre it equals $\kappa_n$ to $10$ digits for $n\le40$;",
     r"At the centre it equals $\kappa_n$ to $10$ digits for $n\in\{1,2,3,5,10,20,40\}$;"),
    ("R5",
     r"the values agree with the formula to $6\cdot10^{-4}$ and $6\cdot10^{-5}$ in the stated region",
     r"the values agree with the formula to $6\cdot10^{-4}$ and, for $n=3$ on a grid adapted to the integrand, to"
     r" $6\cdot10^{-5}$ in the stated region (the uniform grid of the same script is accurate only to about $3\cdot10^{-2}$"
     r" for $n=3$)"),
    ("R14",
     r"the ratio in the first inequality of Proposition~\ref{prop:gain} was at least $4.35$.",
     r"the ratio in the first inequality of Proposition~\ref{prop:gain} was at least $4.34$."),
    ("R6",
     r"We claim that $y\in B(c)$ for some $c\in U$ if and only if",
     r"We claim that a point $c$ satisfies $c\in U$ and $y\in B(c)$ if and only if"),
    ("R7",
     r"\item[(iii)] $\psi\ge1$ on $E$;",
     r"\item[(iii)] $\psi\ge1$ a.e.\ on $E$;"),
    ("R8",
     r"to a limit between this number and $\pp^{1/p}-1$.",
     r"to a limit between this number and $(\frac p{p-1})^{1/p}-1$."),
    ("R9",
     r"\emph{Variations on the Boman covering lemma}, preprint (2018), arXiv:1812.01876.",
     r"\emph{Variations on the Boman covering lemma}, J. Math. Anal. Appl. \textbf{467} (2018), no.~1, 585--600;"
     r" DOI 10.1016/j.jmaa.2018.07.027; Corrigendum, ibid. \textbf{475} (2019), no.~1, 641; arXiv:1812.01876."),
    ("R10",
     r"in: Complex Analysis (Joensuu, 1987), Lecture Notes in Math. \textbf{1351} (1988).",
     r"in: Complex Analysis (Joensuu, 1987), Lecture Notes in Math. \textbf{1351} (1988), 52--68;"
     r" DOI 10.1007/BFb0081242."),
    ("R11",
     r"Ann. Fac. Sci. Toulouse Math. (6) \textbf{27} (2018), no.~1; DOI 10.5802/afst.1567",
     r"Ann. Fac. Sci. Toulouse Math. (6) \textbf{27} (2018), no.~1, 1--198; DOI 10.5802/afst.1567"),
    ("R12",
     r"Ark. Mat. \textbf{21} (1983), no.~2, 259--269.",
     r"Ark. Mat. \textbf{21} (1983), 259--269; DOI 10.1007/BF02384314."),
    ("R13",
     r"\emph{On high-dimensional maximal functions associated to convex bodies}",
     r"\emph{On high dimensional maximal functions associated to convex bodies}"),
]


def main():
    src = open(os.path.join(PAPER, "main.tex"), encoding="utf-8").read()
    ok = True
    for tag, old, new in FIXES:
        k = src.count(old)
        print(f"{tag}: Old occurs {k} time(s); New occurs {src.count(new)} time(s) before the fix")
        ok &= k == 1
    if not ok:
        sys.exit("some Old string does not occur exactly once")
    fixed = src
    for tag, old, new in FIXES:
        fixed = fixed.replace(old, new, 1)
    for tag, old, new in FIXES:
        assert fixed.count(new) >= 1, tag
    work = tempfile.mkdtemp(prefix="umd_a2v4_fixed_")
    with open(os.path.join(work, "main.tex"), "w", encoding="utf-8") as fh:
        fh.write(fixed)
    for i in range(4):
        r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"], cwd=work,
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        print(f"pass {i + 1}: exit {r.returncode}")
    log = open(os.path.join(work, "main.log"), encoding="latin-1").read()
    for pat in ["! ", "Warning", "Overfull", "Underfull", "undefined"]:
        print(f"log lines containing {pat!r}: {sum(pat in line for line in log.splitlines())}")
    subprocess.run(["pdftotext", "main.pdf", "main.txt"], cwd=work)
    txt = open(os.path.join(work, "main.txt"), encoding="utf-8").read()
    pages = re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", "main.pdf"], cwd=work, stdout=subprocess.PIPE,
                                                         text=True).stdout).group(1)
    ack = re.search(r"This work was done with [^.]*\.", src).group(0)
    print(f"'??' in text: {txt.count('??')}; pages: {pages}; acknowledgment sentence in tex: {src.count(ack)},"
          f" in text: {txt.count(ack)}")
    print(f"fixed copy: {work}")


if __name__ == "__main__":
    main()
