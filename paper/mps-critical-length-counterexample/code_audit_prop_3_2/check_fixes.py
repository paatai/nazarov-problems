# Curated by Paata Ivanisvili
"""Applies the replacements of report.md to a temporary copy of main.tex (main.tex itself is only read),
checks that every old string occurs exactly once, compiles the copy twice and removes it."""
import glob
import hashlib
import os
import re
import subprocess

FIX = {}
FIX["F1 after Question 5.3"] = (
    r"""Without a condition on the residues it is no, even if all gaps are close to $1$, by Proposition~\ref{prop:gaps}.""",
    r"""Without a condition on the residues it is no for every $Q>1$, even if all gaps are close to $1$, by Proposition~\ref{prop:gaps}(a) with $\delta\le Q-1$. The case $Q=1$ is not covered: then $\sum_{j<N}(\lambda_{j+1}-\lambda_j-1)\le1$, and the residues go around the circle at most once, which is not so in our examples.""")
FIX["F2 proof of (a), start and distance of the blocks"] = (
    r"""with $P_k=L_k+r-b_k$, and only for $k_0\le k\le K$, where $2^{k_0}\ge r$. The $k$-th block has""",
    r"""with $P_k=L_k+r-b_k$ and $R_{k_0}=0$, and only for $k_0\le k\le K$, where $k_0\ge1$ and $2^{k_0}\ge r$. As before, the gap between consecutive blocks is $1$. The $k$-th block has""")
FIX["F3 proof of (a), 'the rest of the proof'"] = (
    r"""The rest of the proof of Lemma~\ref{lem:block}(b), with $L+r$ in place of $L+1$, gives $h=u+v$ with""",
    r"""We have $\frac{L+r}P\le\frac65$ and $\sum_{m\le(L+r)/2}\frac1{2m-1}\le1+\frac12\log(L+r)\le2\log(L+r)$. The rest of the proof of Lemma~\ref{lem:block}(b), with $L+r$ in place of $L+1$, gives $h=u+v$ with""")
FIX["F4 last sentence of Section 3.6"] = (
    r"""So \eqref{eq:mps} fails with every constant for sequences whose gaps are as close to $1$ as we like, although it is true if all gaps are equal to $1$.""",
    r"""So for every $\delta>0$ there is no $c>0$ such that \eqref{eq:mps} holds for all finite sequences with all gaps in $[1,1+\delta]$, although \eqref{eq:mps} is true if all gaps are equal to $1$.""")
FIX["F5 abstract"] = (
    r"""With $N$ frequencies the quotient can be made as small as $C(\log\log N)^{-1/4}$.""",
    r"""With $N$ frequencies and gaps in $[1,2)$ the quotient can be made as small as $C(\log\log N)^{-1/4}$ with an absolute constant $C$.""")
FIX["F6 the coefficients 0"] = (
    r"""by $r-1$ additional frequencies, which get the coefficient $0$.""",
    r"""by $r-1$ additional frequencies, which get the coefficient $0$. (They do not occur in $h$ and change only the ranks. At the end one can replace these coefficients by small numbers different from $0$, because both sides of \eqref{eq:mps} depend continuously on the coefficients.)""")

if __name__ == "__main__":
    src = open("main.tex", encoding="utf-8").read()
    before = hashlib.sha256(src.encode()).hexdigest()
    new = src
    for name, (old, rep) in FIX.items():
        assert src.count(old) == 1, (name, src.count(old))
        new = new.replace(old, rep)
    assert new.startswith("% Curated by Paata Ivanisvili")
    open("tmpfix.tex", "w", encoding="utf-8").write(new)
    for _ in range(2):
        p = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "tmpfix.tex"], capture_output=True, text=True)
    log = open("tmpfix.log", errors="replace").read()
    print("exit code", p.returncode, "| undefined:", len(re.findall("undefined", log)), "| overfull boxes:", re.findall(r"Overfull[^\n]*", log),
          "|", re.findall(r"Output written[^\n]*", log))
    for f in glob.glob("tmpfix.*"):
        os.remove(f)
    assert hashlib.sha256(open("main.tex", encoding="utf-8").read().encode()).hexdigest() == before
    print("replacements applied once each:", len(FIX), "| main.tex unchanged")
