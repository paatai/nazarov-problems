"""Paper audit 2 (version 3): check the required Old/New fixes of AUDIT_paper_2_v3.md.

1. Every Old string occurs exactly once in main.tex, and still exactly once after the earlier fixes are applied.
2. All fixes are applied to a copy in /tmp/a2v3_fixbuild (main.tex itself is only read).
3. The copy is built with four pdflatex passes; the log is scanned for errors, warnings, undefined references
   and over/underfull boxes, and the PDF text for "??" and for the three new citation labels.
Usage: python3 a2v3_fixes_check.py > a2v3_fixes_check.txt
"""
import hashlib
import os
import re
import shutil
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
TEX = os.path.join(HERE, "..", "main.tex")
BUILD = "/tmp/a2v3_fixbuild"

BIB_AL = (r"\bibitem[Al11]{Al11} J.~M.~Aldaz, \emph{The weak type $(1,1)$ bounds for the maximal function associated "
          r"to cubes grow to infinity with the dimension}, Ann. of Math. (2) \textbf{173} (2011), no.~2, 1013--1023.")
BIB_GK = (r"\bibitem[GK98]{GK98} L.~Grafakos and J.~Kinnunen, \emph{Sharp inequalities for maximal functions associated "
          r"with general measures}, Proc. Roy. Soc. Edinburgh Sect.~A \textbf{128} (1998), no.~4, 717--723.")
BIB_ME = (r"\bibitem[Me03]{Me03} A.~D.~Melas, \emph{The best constant for the centered Hardy--Littlewood maximal "
          r"inequality}, Ann. of Math. (2) \textbf{157} (2003), no.~2, 647--688.")

FIXES = [
    ("R1 abstract",
     r"which gives explicit bounds independent of $n$ for $1<p\le1+\lambda$, and for indicators for every $p$.",
     r"which gives explicit bounds independent of $n$ for $1<p<1+\lambda$, and for indicators for every $p$."),
    ("R2 section 1.2",
     r"and when $1<p\le1+\lambda$ in general.",
     r"and when $1<p<1+\lambda$ in general."),
    ("R3 after Theorem G",
     r"Theorem~\ref{thmDF}(c) gives explicit bounds independent of $n$ for every $\lambda>0$, but only for "
     r"$p<1/(1-\gamma_n(\lambda))$, a range that shrinks to $p=1$ as $\lambda\to0$;",
     r"Theorem~\ref{thmDF}(c) gives explicit bounds for every $\lambda\in(0,1]$, but only for "
     r"$p<1/(1-\gamma_n(\lambda))$, and bounds independent of $n$ only for $p<1+\lambda$; both ranges shrink to "
     r"$p=1$ as $\lambda\to0$;"),
    ("R4 Remark 6.8",
     r"Corollary~\ref{cor:Lp}(a) does not depend on $n$, but it applies only for $p<1/(1-\gamma_n(\lambda))$.",
     r"Corollary~\ref{cor:Lp}(a) gives the bound $\frac{\lambda p}{(1+\lambda)(p-1)}$, which does not depend on $n$ "
     r"and exceeds $1$ for $p<1+\lambda$; for fixed $n$ it is non-trivial only for $p<1/(1-\gamma_n(\lambda))$."),
    ("R5 Theorem 6.6",
     r"\int_Uf\le\frac{t\,|U|}{\gamma_n(\lambda)}<\frac{1+\lambda}\lambda\,t\,|U| .",
     r"\int_Uf\le\frac{t\,|U|}{\gamma_n(\lambda)}\le\frac{1+\lambda}\lambda\,t\,|U| ."),
    ("R6 after Proposition 6.9",
     r"gives a set whose interior is homeomorphic to an annulus, and its tiling by squares touching the boundary "
     r"(Trotter's Theorem~2, Section~\ref{sec:trotter})",
     r"gives a set whose interior is homeomorphic to an annulus if $m>r$ and to a disc if $m=r$, and its tiling by "
     r"squares touching the boundary (Trotter's Theorem~2, or Theorem~1 if $m=r$; Section~\ref{sec:trotter})"),
    ("R7 numerical evidence",
     r"The closed forms, the bounds \eqref{eq:kappa}, the thresholds of Remark~\ref{rem:compare} and the consistency "
     r"with Theorem~\ref{thmLam}(b) were checked to $30$ digits (\texttt{consistency.py}, hostile audit).",
     r"The closed forms, the lower bound in \eqref{eq:kappa} and the thresholds of Remark~\ref{rem:compare} were "
     r"checked to $30$ digits, and the consistency with Theorem~\ref{thmLam}(b) on a grid (\texttt{consistency.py}, "
     r"hostile audit); the upper bound in \eqref{eq:kappa} and $\gamma_n(\lambda)>\frac\lambda{1+\lambda}$ were "
     r"checked to $30$ digits on a grid of $n$ and $\lambda$ (\texttt{constants\_and\_ray\_lemma.py}, blind "
     r"reconstruction)."),
    ("R8a credits",
     r"the works citing three much-cited papers on the dimension dependence of maximal inequalities (by Melas, by "
     r"Aldaz, and by Grafakos and Kinnunen)",
     r"the works citing three papers on best constants in maximal inequalities (Melas \cite{Me03}, Aldaz "
     r"\cite{Al11}, and Grafakos and Kinnunen \cite{GK98})"),
    ("R8b bibitem Al11",
     r"\bibitem[BBP94]{BBP} J.~Bergh",
     BIB_AL + "\n\n" + r"\bibitem[BBP94]{BBP} J.~Bergh"),
    ("R8c bibitem GK98",
     r"\bibitem[IJN17]{IJN} P.~Ivanisvili",
     BIB_GK + "\n\n" + r"\bibitem[IJN17]{IJN} P.~Ivanisvili"),
    ("R8d bibitem Me03",
     r"\bibitem[N24]{N24} Curated",
     BIB_ME + "\n\n" + r"\bibitem[N24]{N24} Curated"),
]


def md5(path):
    return hashlib.md5(open(path, "rb").read()).hexdigest()


def main():
    orig = open(TEX, encoding="utf-8").read()
    print("main.tex md5 (read only):", md5(TEX))
    ok = True
    text = orig
    for name, old, new in FIXES:
        c0, c1 = orig.count(old), text.count(old)
        good = c0 == 1 and c1 == 1 and old != new
        ok &= good
        print(f"{name:26s} Old occurs {c0}x in main.tex, {c1}x after earlier fixes: {'OK' if good else 'FAIL'}")
        text = text.replace(old, new, 1)
    for name, old, new in FIXES:
        if text.count(new) != 1:
            ok = False
            print(f"{name}: New occurs {text.count(new)}x in the patched copy: FAIL")

    shutil.rmtree(BUILD, ignore_errors=True)
    os.makedirs(BUILD)
    with open(os.path.join(BUILD, "main.tex"), "w", encoding="utf-8") as f:
        f.write(text)
    print("patched copy md5:", md5(os.path.join(BUILD, "main.tex")))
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
    subprocess.run(["pdftotext", "-layout", "main.pdf", "main.txt"], cwd=BUILD, check=True)
    pdf = open(os.path.join(BUILD, "main.txt"), encoding="utf-8", errors="replace").read()
    pages = subprocess.run(["pdfinfo", "main.pdf"], cwd=BUILD, capture_output=True, text=True).stdout
    print("pages:", re.search(r"Pages:\s+(\d+)", pages).group(1))
    print("'??' in PDF text:", pdf.count("??"))
    ok &= pdf.count("??") == 0
    for lab in ("[Al11]", "[GK98]", "[Me03]"):
        print(f"{lab} occurrences in PDF text (citation + bibliography):", pdf.count(lab))
        ok &= pdf.count(lab) >= 2
    print("main.tex unchanged:", md5(TEX) == hashlib.md5(orig.encode("utf-8")).hexdigest())
    print("RESULT:", "ALL CHECKS PASSED" if ok else "SOME CHECK FAILED")


if __name__ == "__main__":
    main()
