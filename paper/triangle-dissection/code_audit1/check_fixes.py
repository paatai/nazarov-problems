"""Paper auditor 1: the required fixes as (label, Old, New). Checks that every Old occurs exactly once in main.tex,
applies all fixes to a copy in a fresh /tmp directory, runs pdflatex four times there and reports errors, warnings,
undefined references and bad boxes.  main.tex itself is not modified.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
TEX = os.path.join(HERE, "..", "main.tex")

FIXES = [
    ("R1", r"Every case was refuted by CaDiCaL with an LRAT proof \cite{LRAT} checked by lrat-check from the drat-trim distribution (DRAT proofs checked by drat-trim for $\Fu(7,7)$).",
     r"Every case except the case $a=14$ of $\Fb(7,21)$ was refuted by CaDiCaL with an LRAT proof \cite{LRAT} checked by lrat-check from the drat-trim distribution ($\Fu(7,7)$ was not split; its DRAT proofs were checked by drat-trim)."),
    ("R2a", r"If there is no family of pairwise disjoint copies $g(P)\subseteq W$, $g\in G$, covering",
     r"If there is no family of copies $g(P)\subseteq W$, $g\in G$, with pairwise disjoint interiors, covering"),
    ("R2b", r"If there is no family of pairwise disjoint copies $g(P)\subseteq\Delta_{r+K-1}$, $g\in G$, covering",
     r"If there is no family of copies $g(P)\subseteq\Delta_{r+K-1}$, $g\in G$, with pairwise disjoint interiors, covering"),
    ("R2c", r"are pairwise disjoint and cover $\Delta_r$",
     r"have pairwise disjoint interiors and cover $\Delta_r$"),
    ("R2d", r"a copy meeting a cell of index at most $r-1$",
     r"a copy containing a cell of index at most $r-1$"),
    ("R3", r"We also show that no grid-aligned heptiamond tiles an equilateral triangle of side at most $42$, and that $22$ of the $24$ heptiamonds tile no equilateral triangle at all; this is known in substance.",
     r"We also show that no heptiamond has a grid-aligned tiling of an equilateral triangle of side at most $42$, and that $22$ of the $24$ heptiamonds have no grid-aligned tiling of any equilateral triangle; this is known in substance."),
    ("R4a", r"The list also contains $11$: $(x,y)=(-25,18)$ gives $158400=11\cdot120^2$ \newinpaper.",
     r"Squarefree part $11$ also occurs, as do $17$ and $19$ \cite{MO22}: for example $(x,y)=(-25,18)$ gives $158400=11\cdot120^2$ \newinpaper."),
    ("R4b", "\\bibitem[Naz]{Naz}",
     "\\bibitem[MO22]{MO22} MathOverflow question 435679 (squarefree parts of $xy(x+2y)(y+2x)$), with an answer by J.~Rouse (2022).\n\n\\bibitem[Naz]{Naz}"),
    ("R5", r"recall that $n>3$ is a \emph{tiling number}",
     r"recall that a squarefree integer $n>3$ is a \emph{tiling number}"),
    ("R6", r"The checker in \texttt{code/} has the one-line assertion specified by the audit \newinpaper; all calibration records list exactly $n$ isometries, so their verdicts stand (\S\ref{sec:code}).",
     r"The write-up's checker \texttt{check\_exact.py} in \texttt{code/} has the one-line assertion specified by the audit \newinpaper. The blind reconstruction's checker \texttt{check.py} has the same omission and is unchanged. All calibration records of both passes list exactly $n$ isometries, so their verdicts stand (\S\ref{sec:code})."),
    ("R7a", r"Theorems~\ref{thmA}(a)--(c) and~\ref{thmB} and Lemmas~\ref{lem:model} and~\ref{lem:colour} are therefore verified by both passes.",
     r"Theorems~\ref{thmA}(a)--(c) and~\ref{thmB} and Lemma~\ref{lem:colour} are therefore verified by both passes; Lemma~\ref{lem:model} was checked by the hostile audit, and the blind reconstruction proved the corresponding statement for its own encoding."),
    ("R7b", r"checked Lemmas~\ref{lem:colour}, \ref{lem:corner} and~\ref{lem:char};",
     r"checked Lemmas~\ref{lem:colour}, \ref{lem:corner}(ii) and~\ref{lem:char};"),
    ("R8", r"that violates Lemma~\ref{lem:char}; every model",
     r"that violates Lemma~\ref{lem:char} (for tiles, likewise for the characters $\det$ and $\det\cdot\chi_c$); every model"),
    ("R9", r"\texttt{certify.sh} and \texttt{recertify.sh} do this and compare md5 sums with Table~\ref{tab:main}.",
     r"\texttt{certify.sh} does this and records the md5 sums of Table~\ref{tab:main}, and \texttt{recertify.sh} does it again and compares the md5 sums with these."),
    ("R10", r"The proofs of the two runs have identical sizes, byte for byte.",
     r"The proofs of the two runs have the same sizes in bytes; their contents were not compared."),
    ("R11", r"are unsatisfiable for the same $22$ heptiamonds;",
     r"are unsatisfiable for the same $22$ heptiamonds (solver only, without certificates; a cross-check of the first route);"),
]


def main():
    src = open(TEX).read()
    ok = True
    for lab, old, new in FIXES:
        c = src.count(old)
        print("%-4s Old occurs %d time(s) in main.tex %s" % (lab, c, "OK" if c == 1 else "PROBLEM"))
        ok &= (c == 1)
    if not ok:
        sys.exit(1)
    out = src
    for lab, old, new in FIXES:
        out = out.replace(old, new, 1)
    W = tempfile.mkdtemp(prefix="tri-audit1-fixed-")
    open(os.path.join(W, "main.tex"), "w").write(out)
    for i in range(4):
        r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"], cwd=W,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print("pass %d exit %d" % (i + 1, r.returncode))
    log = open(os.path.join(W, "main.log"), errors="replace").read()
    print("errors:", len(re.findall(r"^!", log, re.M)))
    print("LaTeX/package warnings:", len(re.findall(r"(LaTeX|Package \w+) Warning", log)))
    print("undefined:", len(re.findall(r"undefined", log)))
    print("overfull/underfull:", len(re.findall(r"(Overfull|Underfull)", log)))
    pages = re.search(r"Output written on main.pdf \((\d+) pages", log)
    print("pages:", pages.group(1) if pages else "?")
    txt = subprocess.run(["pdftotext", os.path.join(W, "main.pdf"), "-"], capture_output=True, text=True).stdout
    print("'??' in text:", txt.count("??"))
    print("build dir:", W)


if __name__ == "__main__":
    main()
