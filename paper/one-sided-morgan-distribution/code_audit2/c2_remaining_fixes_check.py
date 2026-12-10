"""Audit 2, confirmation round, check C2: the Old/New pairs still required after Revision 1.

Checks that every Old string occurs exactly once in main.tex and that no New string occurs yet, then builds a patched
copy (four pdflatex passes in a temporary directory) with the build helper of f_required_fixes_check.py.
Usage: python3 c2_remaining_fixes_check.py [path/to/main.tex]
"""
import importlib.util
import os
import sys

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("f", os.path.join(here, "f_required_fixes_check.py"))
f = importlib.util.module_from_spec(spec)
spec.loader.exec_module(f)

REMAINING = [
    ("R1a",
     r"For $q<2$ and $|x|\ge1$ the quadrature of \texttt{r2\_extremal} along the horizontal line through the saddle point has not converged:",
     r"For $q=1.25$ and $|x|\ge1$, and for $q=1.5$ and $|x|\ge1.5$, the quadrature of \texttt{r2\_extremal} along the horizontal line through the saddle point has not converged:"),
    ("R1b",
     r"Theorem~\ref{thm:sharp} (not converged for $q<2$, $|x|\ge1$);",
     r"Theorem~\ref{thm:sharp} (not converged for $q=1.25$, $|x|\ge1$ and for $q=1.5$, $|x|\ge1.5$);"),
    ("R2",
     r"\S1.6 of Demange's memoir \cite{Dem} (pp.~24--27),",
     r"pp.~24--27 of \S1.6 of Demange's memoir \cite{Dem},"),
]


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "..", "main.tex")
    with open(path, encoding="utf-8") as fh:
        src = fh.read()
    ok = True
    for name, old, new in REMAINING:
        n = src.count(old)
        line = src[:src.find(old)].count("\n") + 1 if n else None
        print(f"{name:4s} occurrences of Old = {n}, of New = {src.count(new)}  line {line}")
        ok &= n == 1 and src.count(new) == 0
    print("all Old strings unique and no New string present yet:", ok)
    f.build(src, "unpatched copy")
    patched = src
    for name, old, new in REMAINING:
        patched = patched.replace(old, new, 1)
    f.build(patched, "copy with R1a, R1b, R2")


if __name__ == "__main__":
    main()
