#!/usr/bin/env python3
"""Paper audit 2 (v5), confirmation of revision 1.

1. Applies the replacements of revision 1 (written out by hand from the diff, as
   Old/New pairs) to main.tex of the audited commit 9fdb8d34, checking that each
   Old occurs exactly once, and checks that the result equals the working-tree
   main.tex byte for byte (so nothing else changed).
2. Builds the working-tree main.tex with four pdflatex passes in a fresh
   temporary directory, reports errors, warnings, boxes, undefined references,
   '??' and pages, and compares the pdftotext output with that of the
   working-tree main.pdf.

Usage (from the repository root or anywhere): python3 confirm_rev1.py
"""
import hashlib
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = os.path.normpath(os.path.join(HERE, ".."))
OLD_COMMIT = "9fdb8d34"
NEW_TEX_MD5 = "1d55f291fdb99cb70bc380b6dd5a0094"
NEW_PDF_MD5 = "d7cd60c55d85926e103819275b279c96"

PAIRS = [
    ("1.7 alpha range",
     r"is $O(1+\log^+(1/\alpha))$ (Lemma~\ref{lem:circle})",
     r"is $O(1+\log^+(1/\alpha))$ for $\alpha\ge\gamma^{-3}$ (Lemma~\ref{lem:circle})"),
    ("1.10 audit scope (a2 R3)",
     r"It found Lemmas~\ref{lem:upcross} and~\ref{lem:nextlevel}, the shells,"
     r" Proposition~\ref{prop:twoclock} and Corollary~\ref{cor:M} valid,",
     r"It found Lemma~\ref{lem:nextlevel}, Proposition~\ref{prop:twoclock},"
     r" Corollary~\ref{cor:M} and the write-up's forms of Lemma~\ref{lem:upcross}"
     r" (with the rate $e^{-3\gamma/32}$) and of the shells valid,"),
    ("legend (*) range",
     r"These are Proposition~\ref{prop:twoclock}, Theorem~\ref{thm:L} and Corollary~\ref{cor:M}.",
     r"These are Proposition~\ref{prop:twoclock} for $|x|<2(2\gamma)^{1/2}$ (its extension to"
     r" $|x|\le4\gamma^{1/2}$ is marked~\newinpaper{} after its proof), Theorem~\ref{thm:L} and"
     r" Corollary~\ref{cor:M}."),
    ("Lemma 9.9 4.2 (a2 R1a)",
     r"\le4.19\,e^{-\gamma/8}$. Moreover",
     r"\le4.2\,e^{-\gamma/8}$. Moreover"),
    ("Lemma 9.9 4.2 (a2 R1b)",
     r"the claim follows from $4.19/32+1/64\le0.15$.",
     r"the claim follows from $4.2/32+1/64\le0.15$."),
    ("Remark 9.12(a) growth (a2 R2)",
     r"As $\alpha\to0$ the bound grows like $2.954\sqrt\pi\,(4b/a)\log(1/\alpha)$.",
     r"As $\alpha\to0$, the term of~\eqref{eq:circle} with $\operatorname{arcsinh}$ grows like"
     r" $2.954\sqrt\pi\,(4b/a)\log(1/\alpha)\,\|h\|$; the term with"
     r" $\vartheta(\alpha)\P_a(\tau_b<V)$ grows like $\alpha^{-1/2}$, but its factor"
     r" $\P_a(\tau_b<V)$ is exponentially small in $\gamma$ by Lemma~\ref{lem:upcross}."),
    ("double-dagger paragraph (a2 R4)",
     r"changes only the bounds $V/(b^2\alpha_0)<24\gamma$ and"
     r" $\vartheta(\alpha_0)\le1+14.2\gamma^{1/2}$ of its proof into $V/(b^2\alpha_0)\le48\gamma$ and",
     r"changes only the three bounds of its proof that use $|x|<2(2\gamma)^{1/2}$, namely"
     r" $3.55r_0\le10.1\gamma^{1/2}$ in part~(i), $V/(b^2\alpha_0)<24\gamma$ and"
     r" $\vartheta(\alpha_0)\le1+14.2\gamma^{1/2}$, into $3.55r_0\le14.2\gamma^{1/2}$,"
     r" $V/(b^2\alpha_0)\le48\gamma$ and"),
    ("Remark 9.14(a) uses (a2 R5)",
     r"uses Lemma~\ref{lem:densitya} only in part~(iii) of the proof of"
     r" Proposition~\ref{prop:twoclock}, at the levels of the level--shell pairs, and only in the"
     r" form $A(\gamma)\le C\gamma^{1/2}$ with an absolute constant $C$; the factor"
     r" $\gamma^{1/2}$ of Theorem~\ref{thm:L} comes from this bound alone.",
     r"uses Lemma~\ref{lem:densitya} in part~(iii) of the proof of"
     r" Proposition~\ref{prop:twoclock}, at the levels of the level--shell pairs, and, for the far"
     r" starts, in Steps~5(b)--(d) of the proof of Theorem~\ref{thm:Lold}; it uses it only in the"
     r" form $A(\gamma)\le C\gamma^{1/2}$ with an absolute constant $C$, and the factor"
     r" $\gamma^{1/2}$ in front of $\log\gamma$ in Theorem~\ref{thm:L} comes from this bound in"
     r" part~(iii) alone."),
    ("Remark 9.14(a) 'in part (iii)'",
     r"are reached there from starts $r_0\ge2a>1$",
     r"are reached in part~(iii) from starts $r_0\ge2a>1$"),
    ("Remark 9.14(d) T<=3/2 (a2 R6a)",
     r"For $1<T<2$ the argument does not extend directly: at the time $T$, the hits with"
     r" $\tau_a\in[T-1,\frac12)$ are covered",
     r"For $1<T\le\frac32$ the argument does not extend directly: at the time $T$, the hits with"
     r" $\tau_a\in[T-1,\frac12)$ (for $T=\frac32$, those with $\tau_a$ close to $\frac12$) are"
     r" covered"),
    ("Remark 9.14(d) 3/2<T<2 (a2 R6b)",
     r"bounded away from $0$. For $t\ge T\in(1,2)$ the best bound we know is",
     r"bounded away from $0$. For $\frac32<T<2$ there are no such hits, since $\tau_a<\frac12$"
     r" gives $T-\tau_a-1>T-\frac32$, and we expect the argument to give a bound"
     r" $C(T)\gamma^{1/2}\log\gamma$; no check has seen this, and we do not claim it. For"
     r" $t\ge T\in(1,2)$ the best bound proved here is"),
    ("12.1 proved here (a2 R6c)",
     r"for $t\ge T\in(1,2)$ the best upper bound we know is",
     r"for $t\ge T\in(1,2)$ the best upper bound proved here is"),
    ("12.5 obstruction (a2 R6d)",
     r"For $1<T<2$ the obstruction is the one described in Remark~\ref{rem:Lnew}(d).",
     r"For $1<T\le\frac32$ the obstruction is the one described in Remark~\ref{rem:Lnew}(d)."),
]


def md5(path):
    return hashlib.md5(open(path, "rb").read()).hexdigest()


def main():
    ok = True
    new_tex = os.path.join(PAPER, "main.tex")
    new_pdf = os.path.join(PAPER, "main.pdf")
    print(f"main.tex md5 {md5(new_tex)} (expected {NEW_TEX_MD5})")
    print(f"main.pdf md5 {md5(new_pdf)} (expected {NEW_PDF_MD5})")
    ok &= md5(new_tex) == NEW_TEX_MD5 and md5(new_pdf) == NEW_PDF_MD5

    root = subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=PAPER,
                          capture_output=True, text=True).stdout.strip()
    rel = os.path.relpath(new_tex, root)
    old = subprocess.run(["git", "show", f"{OLD_COMMIT}:{rel}"], cwd=root,
                         capture_output=True, text=True).stdout
    new = open(new_tex, encoding="utf-8").read()
    text = old
    for name, o, n in PAIRS:
        c_old, c_cur = old.count(o), text.count(o)
        print(f"{name}: Old occurs {c_old}x in {OLD_COMMIT}, {c_cur}x before applying")
        ok &= c_old == 1 and c_cur == 1
        text = text.replace(o, n, 1)
    same = text == new
    print(f"{len(PAIRS)} replacements applied to {OLD_COMMIT}: result "
          f"{'IDENTICAL to' if same else 'DIFFERS from'} the working-tree main.tex")
    ok &= same

    work = tempfile.mkdtemp(prefix="audit2v5_rev1_")
    with open(os.path.join(work, "main.tex"), "w", encoding="utf-8") as f:
        f.write(new)
    for i in range(4):
        r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"],
                           cwd=work, capture_output=True, text=True)
        print(f"pass {i + 1}: exit code {r.returncode}")
        ok &= r.returncode == 0
    log = open(os.path.join(work, "main.log"), encoding="latin-1").read()
    errors = len(re.findall(r"^! ", log, re.M))
    warnings = len(re.findall(r"Warning", log))
    boxes = len(re.findall(r"^(Overfull|Underfull) ", log, re.M))
    undef = len(re.findall(r"undefined", log, re.I))
    subprocess.run(["pdftotext", "main.pdf", "fresh.txt"], cwd=work)
    subprocess.run(["pdftotext", new_pdf, os.path.join(work, "tree.txt")])
    fresh = open(os.path.join(work, "fresh.txt"), encoding="utf-8", errors="replace").read()
    tree = open(os.path.join(work, "tree.txt"), encoding="utf-8", errors="replace").read()
    info = subprocess.run(["pdfinfo", "main.pdf"], cwd=work, capture_output=True, text=True).stdout
    pages = re.search(r"Pages:\s+(\d+)", info).group(1)
    author = re.search(r"Author:\s+(.*)", info).group(1).strip()
    print(f"fresh build in {work}: errors={errors} warnings={warnings} over/underfull={boxes} "
          f"undefined={undef} '??'={fresh.count('??')} pages={pages} author='{author}'")
    print(f"pdftotext of fresh build {'IDENTICAL to' if fresh == tree else 'DIFFERS from'} "
          f"that of the working-tree main.pdf")
    ok &= (errors == warnings == boxes == undef == fresh.count("??") == 0 and pages == "43"
           and fresh == tree and author == "Curated by Paata Ivanisvili")
    print("ALL CHECKS PASS" if ok else "SOME CHECK FAILED")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
