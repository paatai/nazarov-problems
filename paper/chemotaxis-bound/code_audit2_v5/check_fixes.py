#!/usr/bin/env python3
"""Paper audit 2 (v5): check that every required fix has an Old string occurring
exactly once in main.tex, apply all fixes to a copy in a fresh temporary
directory, build it with four pdflatex passes and report problems.

Usage: python3 check_fixes.py [path/to/main.tex]
"""
import os
import re
import subprocess
import sys
import tempfile

FIXES = [
    ("R1a",
     r"\le4.19\,e^{-\gamma/8}$. Moreover",
     r"\le4.2\,e^{-\gamma/8}$. Moreover"),
    ("R1b",
     r"the claim follows from $4.19/32+1/64\le0.15$.",
     r"the claim follows from $4.2/32+1/64\le0.15$."),
    ("R2",
     r"As $\alpha\to0$ the bound grows like $2.954\sqrt\pi\,(4b/a)\log(1/\alpha)$.",
     r"As $\alpha\to0$ the terms of~\eqref{eq:circle} without $\vartheta(\alpha)$ grow like"
     r" $2.954\sqrt\pi\,(4b/a)\log(1/\alpha)$; the term with $\vartheta(\alpha)$ grows like"
     r" $2.954\sqrt\pi\,\P_a(\tau_b<V)J_a(V)\,\alpha^{-1/2}$, with a coefficient exponentially"
     r" small in $\gamma$ for $V\le2$ (Lemma~\ref{lem:upcross})."),
    ("R3",
     r"It found Lemmas~\ref{lem:upcross} and~\ref{lem:nextlevel}, the shells,"
     r" Proposition~\ref{prop:twoclock} and Corollary~\ref{cor:M} valid,",
     r"It found Lemma~\ref{lem:nextlevel}, Proposition~\ref{prop:twoclock},"
     r" Corollary~\ref{cor:M} and the write-up's forms of Lemma~\ref{lem:upcross}"
     r" (with the rate $e^{-3\gamma/32}$) and of the shells valid,"),
    ("R4",
     r"changes only the bounds $V/(b^2\alpha_0)<24\gamma$ and"
     r" $\vartheta(\alpha_0)\le1+14.2\gamma^{1/2}$ of its proof into",
     r"changes only the bound $17.3+3.55r_0\le17.3+10.1\gamma^{1/2}$ in part~(i) of its proof"
     r" into $17.3+3.55r_0\le17.3+14.2\gamma^{1/2}$ and the bounds"
     r" $V/(b^2\alpha_0)<24\gamma$ and $\vartheta(\alpha_0)\le1+14.2\gamma^{1/2}$ in part~(iii)"
     r" into"),
    ("R5",
     r"the factor $\gamma^{1/2}$ of Theorem~\ref{thm:L} comes from this bound alone.",
     r"the factor $\gamma^{1/2}$ in front of $\log\gamma$ in Theorem~\ref{thm:L} comes from this"
     r" bound alone (the other parts of the proof give $O(\gamma^{1/2})$)."),
    ("R6a",
     r"For $1<T<2$ the argument does not extend directly: at the time $T$, the hits with"
     r" $\tau_a\in[T-1,\frac12)$ are covered",
     r"For $1<T\le\frac32$ the argument does not extend directly: at the time $T$, the hits"
     r" with $\tau_a\in[T-1,\frac12)$ (for $T=\frac32$, those with $\tau_a$ close to $\frac12$)"
     r" are covered"),
    ("R6b",
     r"bounded away from $0$. For $t\ge T\in(1,2)$ the best bound we know is",
     r"bounded away from $0$. For $\frac32<T<2$ there are no such hits, and the argument"
     r" appears to extend with constants depending on $T$; no check has seen this, and we do"
     r" not claim it. For $t\ge T\in(1,2)$ the best bound we have proved is"),
    ("R6c",
     r"for $t\ge T\in(1,2)$ the best upper bound we know is",
     r"for $t\ge T\in(1,2)$ the best upper bound we have proved is"),
    ("R6d",
     r"For $1<T<2$ the obstruction is the one described in Remark~\ref{rem:Lnew}(d).",
     r"For $1<T<2$ see Remark~\ref{rem:Lnew}(d)."),
]


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "..", "main.tex")
    text = open(src, encoding="utf-8").read()
    ok = True
    for fid, old, new in FIXES:
        n = text.count(old)
        print(f"{fid}: Old occurs {n} time(s) in main.tex")
        ok &= n == 1
    fixed = text
    for fid, old, new in FIXES:
        n = fixed.count(old)
        if n != 1:
            print(f"{fid}: Old occurs {n} time(s) after the earlier fixes")
            ok = False
        fixed = fixed.replace(old, new, 1)
    if not ok:
        print("FAIL: some Old string is not unique")
        sys.exit(1)

    work = tempfile.mkdtemp(prefix="audit2v5_fixed_")
    with open(os.path.join(work, "main.tex"), "w", encoding="utf-8") as f:
        f.write(fixed)
    for i in range(4):
        r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"],
                           cwd=work, capture_output=True, text=True)
        print(f"pass {i + 1}: pdflatex exit code {r.returncode}")
    log = open(os.path.join(work, "main.log"), encoding="latin-1").read()
    errors = len(re.findall(r"^! ", log, re.M))
    warnings = len(re.findall(r"Warning", log))
    boxes = len(re.findall(r"^(Overfull|Underfull) ", log, re.M))
    undef = len(re.findall(r"undefined", log, re.I))
    subprocess.run(["pdftotext", "main.pdf", "main.txt"], cwd=work)
    qq = open(os.path.join(work, "main.txt"), encoding="utf-8", errors="replace").read().count("??")
    pages = subprocess.run(["pdfinfo", "main.pdf"], cwd=work, capture_output=True,
                           text=True).stdout
    pages = re.search(r"Pages:\s+(\d+)", pages).group(1)
    print(f"build dir {work}: errors={errors} warnings={warnings} over/underfull={boxes} "
          f"undefined={undef} '??'={qq} pages={pages}")
    clean = errors == warnings == boxes == undef == qq == 0
    print("PASS: all Old strings unique; fixed copy builds cleanly" if clean else "FAIL: build problems")
    sys.exit(0 if clean else 1)


if __name__ == "__main__":
    main()
