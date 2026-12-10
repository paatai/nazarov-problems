#!/usr/bin/env python3
"""Paper audit 1, version 5: check the required Old/New replacements.

For each pair, Old must occur exactly once in main.tex (and still exactly once
when the replacements are applied in order).  The patched copy is built with
four pdflatex passes in a fresh temporary directory, and the log and the text
of the PDF are checked.

Usage: python3 check_fixes.py [path/to/main.tex]
"""
import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile

EXPECTED_MD5 = "034d2e9f82962748a9a0424e89959dcd"

FIXES = [
    # R1: rounding in the proof of Lemma 9.9 (e^{1/2}/(1-e^{-1/2}) = 4.19021...)
    ("R1a",
     r"\le4.19\,e^{-\gamma/8}$",
     r"\le4.2\,e^{-\gamma/8}$"),
    ("R1b",
     r"the claim follows from $4.19/32+1/64\le0.15$",
     r"the claim follows from $4.2/32+1/64\le0.15$"),
    # R2: the behaviour of the bound (eq:circle) as alpha -> 0
    ("R2a",
     r"As $\alpha\to0$ the bound grows like $2.954\sqrt\pi\,(4b/a)\log(1/\alpha)$.",
     r"As $\alpha\to0$, the term of~\eqref{eq:circle} with $\operatorname{arcsinh}$ grows like"
     r" $2.954\sqrt\pi\,(4b/a)\log(1/\alpha)\,\|h\|$; the term with $\vartheta(\alpha)\P_a(\tau_b<V)$"
     r" grows like $\alpha^{-1/2}$, but its factor $\P_a(\tau_b<V)$ is exponentially small in $\gamma$"
     r" by Lemma~\ref{lem:upcross}."),
    ("R2b",
     r"is $O(1+\log^+(1/\alpha))$ (Lemma~\ref{lem:circle})",
     r"is $O(1+\log^+(1/\alpha))$ for $\alpha\ge\gamma^{-3}$ (Lemma~\ref{lem:circle})"),
    # R3: the double-dagger paragraph after Proposition 9.13
    ("R3",
     r"The extension to $|x|\le4\gamma^{1/2}$ changes only the bounds $V/(b^2\alpha_0)<24\gamma$ and"
     r" $\vartheta(\alpha_0)\le1+14.2\gamma^{1/2}$ of its proof into $V/(b^2\alpha_0)\le48\gamma$ and"
     r" $\vartheta(\alpha_0)\le1+20.1\gamma^{1/2}$,",
     r"The extension to $|x|\le4\gamma^{1/2}$ changes only the three bounds of its proof that use"
     r" $|x|<2(2\gamma)^{1/2}$, namely $3.55r_0\le10.1\gamma^{1/2}$ in part~(i), $V/(b^2\alpha_0)<24\gamma$"
     r" and $\vartheta(\alpha_0)\le1+14.2\gamma^{1/2}$, into $3.55r_0\le14.2\gamma^{1/2}$,"
     r" $V/(b^2\alpha_0)\le48\gamma$ and $\vartheta(\alpha_0)\le1+20.1\gamma^{1/2}$,"),
    # R4: the legend of the mark (*) and the range of Proposition 9.13
    ("R4",
     r"These are Proposition~\ref{prop:twoclock}, Theorem~\ref{thm:L} and Corollary~\ref{cor:M}.",
     r"These are Proposition~\ref{prop:twoclock} for $|x|<2(2\gamma)^{1/2}$ (its extension to"
     r" $|x|\le4\gamma^{1/2}$ is marked~\newinpaper{} after its proof), Theorem~\ref{thm:L} and"
     r" Corollary~\ref{cor:M}."),
    # R5: Remark 9.14(a), where Lemma 8.16 is used and where gamma^{1/2} comes from
    ("R5",
     r"The proof of Theorem~\ref{thm:L} uses Lemma~\ref{lem:densitya} only in part~(iii) of the proof of"
     r" Proposition~\ref{prop:twoclock}, at the levels of the level--shell pairs, and only in the form"
     r" $A(\gamma)\le C\gamma^{1/2}$ with an absolute constant $C$; the factor $\gamma^{1/2}$ of"
     r" Theorem~\ref{thm:L} comes from this bound alone. For levels $a\ge1$ this form is"
     r" Corollary~\ref{cor:arrivaldensity}(b). The levels $a\in[a_1,1)$, which serve the targets with"
     r" $r_1/2\le|y|<1$, are reached there from starts",
     r"The proof of Theorem~\ref{thm:L} uses Lemma~\ref{lem:densitya} in part~(iii) of the proof of"
     r" Proposition~\ref{prop:twoclock}, at the levels of the level--shell pairs, and, for the far"
     r" starts, in Steps~5(b)--(d) of the proof of Theorem~\ref{thm:Lold}; it uses it only in the form"
     r" $A(\gamma)\le C\gamma^{1/2}$ with an absolute constant $C$, and the factor $\gamma^{1/2}$ in"
     r" front of $\log\gamma$ in Theorem~\ref{thm:L} comes from this bound in part~(iii) alone. For"
     r" levels $a\ge1$ this form is Corollary~\ref{cor:arrivaldensity}(b). The levels $a\in[a_1,1)$,"
     r" which serve the targets with $r_1/2\le|y|<1$, are reached in part~(iii) from starts"),
    # R6: other times 1 < T < 2 (for 3/2 < T < 2 the stated obstruction is void)
    ("R6a",
     r"(d) \emph{Other times.} For $1<T<2$ the argument does not extend directly: at the time $T$, the"
     r" hits with $\tau_a\in[T-1,\frac12)$ are covered neither by Lemma~\ref{lem:densitya}, which bounds"
     r" the density of $\tau_a$ on $[\frac12,\infty)$ only, nor by part~(ii) of the proof of"
     r" Proposition~\ref{prop:twoclock}, which needs $T-\tau_a-1$ bounded away from $0$. For"
     r" $t\ge T\in(1,2)$ the best bound we know is",
     r"(d) \emph{Other times.} For $1<T<\frac32$ the argument does not extend directly: at the time"
     r" $T$, the hits with $\tau_a\in[T-1,\frac12)$ are covered neither by Lemma~\ref{lem:densitya},"
     r" which bounds the density of $\tau_a$ on $[\frac12,\infty)$ only, nor by part~(ii) of the proof"
     r" of Proposition~\ref{prop:twoclock}, which needs $T-\tau_a-1$ bounded away from $0$. For"
     r" $\frac32<T<2$ there are no such hits, since $\tau_a<\frac12$ gives $T-\tau_a-1>T-\frac32$, and"
     r" we expect the argument to give a bound $C(T)\gamma^{1/2}\log\gamma$; no check has seen this,"
     r" and we do not claim it. For $t\ge T\in(1,2)$ the best bound proved here is"),
    ("R6b",
     r"for $t\ge T\in(1,2)$ the best upper bound we know is",
     r"for $t\ge T\in(1,2)$ the best upper bound proved here is"),
    ("R6c",
     r"For $1<T<2$ the obstruction is the one described in Remark~\ref{rem:Lnew}(d).",
     r"For $1<T<\frac32$ the obstruction is the one described in Remark~\ref{rem:Lnew}(d)."),
]


def build(tex_text, label):
    d = tempfile.mkdtemp(prefix="a1v5_%s_" % label)
    with open(os.path.join(d, "main.tex"), "w") as f:
        f.write(tex_text)
    for i in range(4):
        r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"],
                           cwd=d, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=600)
        if r.returncode != 0:
            return d, {"pass_failed": i + 1}
    log = open(os.path.join(d, "main.log"), errors="replace").read()
    txt = subprocess.run(["pdftotext", "main.pdf", "-"], cwd=d, stdout=subprocess.PIPE,
                         universal_newlines=True).stdout
    pages = re.search(r"Output written on main\.pdf \((\d+) pages", log)
    res = {
        "errors": len(re.findall(r"^! ", log, re.M)),
        "latex_warnings": len(re.findall(r"LaTeX Warning|Package \S+ Warning|Class \S+ Warning", log)),
        "undefined": len(re.findall(r"undefined", log, re.I)),
        "overfull": log.count("Overfull"),
        "underfull": log.count("Underfull"),
        "question_marks_in_pdf": txt.count("??"),
        "pages": int(pages.group(1)) if pages else None,
        "ack_sentence_in_pdf": txt.replace("\n", " ").count(
            "This work was done with Grok Bot and Cursor agents."),
    }
    return d, res


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "..", "main.tex")
    src = open(path).read()
    md5 = hashlib.md5(src.encode()).hexdigest()
    print("main.tex md5 %s (%s)" % (md5, "expected" if md5 == EXPECTED_MD5 else "UNEXPECTED"))
    ok = True
    for lab, old, new in FIXES:
        n = src.count(old)
        print("%-4s Old occurs %d time(s) in main.tex" % (lab, n))
        ok &= (n == 1)
    patched = src
    for lab, old, new in FIXES:
        n = patched.count(old)
        if n != 1:
            print("%-4s Old occurs %d time(s) when applied in order" % (lab, n))
            ok = False
            continue
        patched = patched.replace(old, new)
    print("all Old strings unique and applicable in order:", ok)
    if not ok:
        sys.exit(1)
    for lab, old, new in FIXES:
        assert patched.count(new) >= 1, lab
    print("patched md5 %s" % hashlib.md5(patched.encode()).hexdigest())
    for label, text in (("orig", src), ("patched", patched)):
        d, res = build(text, label)
        print("build %-7s in %s: %s" % (label, d, res))
        shutil.rmtree(d, ignore_errors=True)


if __name__ == "__main__":
    main()
