"""Audit 2: mechanical check of the required fixes F1-F11 of AUDIT_paper_2.md.

For every fix: the Old text must occur exactly once in main.tex (its line number is printed). Then all fixes are
applied to a copy of main.tex in a fresh temporary directory, the copy is compiled four times with pdflatex, and the
log is scanned for warnings, undefined references, overfull boxes and "??". main.tex itself is only read.
Usage: python3 f_required_fixes_check.py /path/to/main.tex
"""
import os
import re
import subprocess
import sys
import tempfile

FIXES = [
    ("F1",
     r"\emph{A good analogue for decay in distribution cannot be obtained here.",
     r"\emph{I do not succeed in obtaining a good analogue for decay in distribution here."),
    ("F2",
     r"(and l.~2222 prints $(\sin\frac\pi2)^q$ for $(\sin\frac\pi q)^q$)",
     r"(and l.~2223 and~2226 print $(\sin\frac\pi2)^q$ for $(\sin\frac\pi q)^q$)"),
    ("F3a",
     r"Corollaries~\ref{cor:loc}, \ref{cor:order}, \ref{cor:poly}, Lemma~R,",
     r"Corollary~\ref{cor:loc}, Lemma~R,"),
    ("F3b",
     r"Results marked \auditonly\ were checked by the hostile audit only: Proposition~\ref{prop:noscale},",
     r"Results marked \auditonly\ were checked by the hostile audit only: Corollaries~\ref{cor:order} and~\ref{cor:poly}, Proposition~\ref{prop:noscale},"),
    ("F3c",
     r"\begin{corollary}[order level]\label{cor:order}",
     r"\begin{corollary}[order level \auditonly]\label{cor:order}"),
    ("F3d",
     r"\begin{corollary}[exceptional sets growing polynomially at the origin]\label{cor:poly}",
     r"\begin{corollary}[exceptional sets growing polynomially at the origin \auditonly]\label{cor:poly}"),
    ("F4a",
     r"We could not consult \cite[\S1.6]{Dem} beyond the statement quoted in Section~\ref{sec:known}, so we do not know whether these functions are ``solutions'' in the sense of that remark; we record the observation for the reader.",
     r"After the reflection $x\mapsto-x$ these bounds hold on $(0,\infty)$, and bounded functions are tempered distributions; so for $1<p<2$ the reflected functions satisfy the hypotheses (1.32) of \cite[Theorem~1.6.5]{Dem} (with $d=1$) with $ab=\sin(\pi/p)$. They are not zero, so they are examples of ``solutions for $ab=\sin(\pi/p)$'' in the sense of the remark quoted in Section~\ref{sec:known}, which follows the proof of \cite[Theorem~1.6.5]{Dem}."),
    ("F4b",
     r"Havin's survey \cite[\S2.2]{Hv}, and the English file of \cite{N93}.",
     r"Havin's survey \cite[\S2.2]{Hv}, the English file of \cite{N93}, and \S1.6 of Demange's memoir \cite{Dem} (pp.~24--27)."),
    ("F5",
     "\\item \\emph{Demange's critical case.} Check Remark~\\ref{rem:demange} against \\cite[\\S1.6]{Dem}.\n",
     ""),
    ("F6",
     r"Each $f_X$ is, of course, covered by Theorem~M with the roles exchanged (Corollary~\ref{cor:exchange}).",
     r"Each $f_X$ is, of course, in the setting of Theorem~M, since its time side is bounded pointwise by $\frac32\varphi$."),
    ("F7",
     r"Theorem~M gives $h\equiv0$",
     r"Theorem~\ref{thm:Mgen} gives $h\equiv0$"),
    ("F8",
     r"At $x=-3$, $-\log|f(x)|/|x|^p$ equals $471.505$, $31.738$, $9.806$ against $B_*=471.529$, $31.825$, $\pi^2$ for $q=1.25,1.5,2$, and $B_*^{1/p}B'^{1/q}=b_2(p)$ to all printed digits; for $F_1=E/(\zeta-i)$, $\log|f_1(x)|+B_*|x|^p$ stays between $-5.1$ and $-0.29$ on $[-3,-0.5]$.",
     r"For the inverse Fourier transform $f$ of $E$, $-\log|f(x)|/|x|^p$ at $x=-3$ equals $471.506$, $31.739$, $9.806$ against $B_*=471.529$, $31.825$, $\pi^2$ for $q=1.25,1.5,2$, and $B_*^{1/p}B'^{1/q}=b_2(p)$ to all printed digits; for $F_1=E/(\zeta-i)$, $\log|f_1(x)|+B_*|x|^p$ at $x=-0.5,-1,-2,-3$ lies between $-5.29$ and $-0.28$. For $q<2$ and $|x|\ge1$ the quadrature of \texttt{r2\_extremal} along the horizontal line through the saddle point is not converged (it prints $471.505$, $31.738$, and $-5.0643$ at $q=1.25$, $x=-3$); the values above come from a quadrature on the real axis with error control and agree with an integration along the steepest-descent contour."),
    ("F9",
     r"for a Gaussian plus a bump at $-5$ the Jensen gap stays bounded ($1.53$ to $1.99$)",
     r"for a Gaussian plus a bump at $-5$ the Jensen gap stays bounded as $R$ grows from $50$ to $3200$ ($1.53$ to $1.99$ at the base point $i/2$, $6.08$ to $7.92$ at $2i$, $26.6$ to $35.8$ at $10i$)"),
    ("F10",
     r"Collect. Math. \textbf{2006}, Vol. Extra, 1--36.",
     r"Collect. Math. \textbf{57} (2006), Vol. Extra, 1--36."),
    ("F11a",
     r"Rev. Mat. Iberoamericana \textbf{19} (2003), no.~1, 23--55.",
     r"Rev. Mat. Iberoamericana \textbf{19} (2003), no.~1, 23--55, \href{https://doi.org/10.4171/RMI/337}{doi:10.4171/RMI/337}."),
    ("F11b",
     r"Math. Z. \textbf{41} (1936), 367--379.",
     r"Math. Z. \textbf{41} (1936), no.~1, 367--379, \href{https://doi.org/10.1007/BF01180426}{doi:10.1007/BF01180426}."),
    ("F11c",
     r"Graduate Studies in Mathematics \textbf{14}, Amer. Math. Soc., Providence, RI, 2001.",
     r"Graduate Studies in Mathematics \textbf{14}, Amer. Math. Soc., Providence, RI, 2001, \href{https://doi.org/10.1090/gsm/014}{doi:10.1090/gsm/014}."),
    ("F12",
     r"$3.2005$, $2.4391$, $2$ for $p=1.25,1.5,2$ (and $1.7069$, $1.4850$, $1.2929$ for $p=3,5,10$ by a direct quadrature, which is not among the programs)",
     r"$3.2005$, $2.4391$, $2$, $1.7069$, $1.4850$, $1.2929$ for $p=1.25$, $1.5$, $2$, $3$, $5$, $10$"),
]

SUGGESTIONS = [
    ("S1",
     r"This covers the levels $\Psi(t)<1$, i.e.\ $t>t_1=(9\log2/\pi)^{1/2}\approx1.41$, which is all a distribution majorant needs; in fact it covers all $t>0$.",
     r"Since $\Psi(t)<2$ for every $t>0$, this covers all $t>0$."),
    ("S2",
     r"Here [6] is Morgan's paper \cite{Mor},",
     r"The emphasis is ours. Here [6] is Morgan's paper \cite{Mor},"),
    ("S3a",
     r"in the form of \cite[\S2.3, l.~2142--2158]{N93}",
     r"in the form of \cite[\S2.3, l.~2140--2159]{N93}"),
    ("S3b",
     r"Demange \cite[Theorem~1.6.5]{Dem} proved a one-sided Morgan theorem with",
     r"For $1<p<2$, Demange \cite[Theorem~1.6.5]{Dem} proved a one-sided Morgan theorem with"),
    ("S4",
     r"Two-sided integral conditions of Beurling--H\"ormander type are treated in \cite{BDJ,BD}.",
     r"Demange \cite[\S1.6]{Dem} and the survey \cite[\S7]{BD} attribute the one-sided version to Nazarov \cite{N93}, whereas \cite[l.~2140]{N93} attributes the whole theorem to Morgan \cite{Mor}. Two-sided integral conditions of Beurling--H\"ormander type are treated in \cite{BDJ,BD}."),
    ("S5",
     r"is the hostile audit's \auditonly;",
     r"was made by the hostile audit only \auditonly;"),
    ("S6",
     r"J_s=\int_0^\pi\sin^{s+1}\theta\,d\theta .",
     r"J_s=\int_0^\pi\sin^{s+1}\theta\,d\theta=\frac{\sqrt\pi\,\Gamma(\frac s2+1)}{\Gamma(\frac s2+\frac32)} ."),
    ("S7",
     r"Lemmas~\ref{lem:H1} and~\ref{lem:cp},",
     r"Lemmas~\ref{lem:kernel}, \ref{lem:H1} and~\ref{lem:cp},"),
    ("S8",
     r"on a half-line, in which case $\Phi$ is analytic only in a half-plane",
     r"on the half-line $(0,+\infty)$ (equivalently, after the reflection $t\mapsto-t$, on $\Rm$), in which case $\Phi$ is analytic only in a half-plane"),
    ("S9",
     r"and \texttt{h5\_example\_3\_3.py} (about $70$ seconds)",
     r"and \texttt{h5\_example\_3\_3.py} (between $30$ and $70$ seconds, depending on the machine)"),
    ("S10",
     r"which is Morgan's one-sided constant.",
     r"which is the constant of the one-sided Morgan theorem."),
]


def build(src, label):
    with tempfile.TemporaryDirectory(prefix="audit2_fixed_") as d:
        with open(os.path.join(d, "main.tex"), "w", encoding="utf-8") as fh:
            fh.write(src)
        for _ in range(4):
            r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"], cwd=d,
                               capture_output=True, text=True)
        log = open(os.path.join(d, "main.log"), encoding="latin-1").read()
        pages = re.search(r"Output written on main\.pdf \((\d+) pages", log)
        txt = subprocess.run(["pdftotext", os.path.join(d, "main.pdf"), "-"], capture_output=True, text=True).stdout
        print(f"{label}: pdflatex rc =", r.returncode, "| pages =", pages.group(1) if pages else None,
              "| LaTeX warnings =", len(re.findall(r"LaTeX Warning", log)),
              "| undefined =", len(re.findall(r"undefined", log, re.I)),
              "| overfull =", log.count("Overfull"), "| underfull =", log.count("Underfull"),
              "| '??' in text =", txt.count("??"))


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "..", "main.tex")
    with open(path, encoding="utf-8") as fh:
        src = fh.read()
    ok = True
    for name, old, new in FIXES + SUGGESTIONS:
        n = src.count(old)
        line = src[:src.find(old)].count("\n") + 1 if n else None
        print(f"{name:5s} occurrences of Old = {n}, of New = {src.count(new) if new else '-'}  line {line}")
        ok &= n == 1
    print("all Old strings unique:", ok)
    patched = src
    for name, old, new in FIXES:
        patched = patched.replace(old, new, 1)
    build(patched, "copy with F1-F12")
    for name, old, new in SUGGESTIONS:
        patched = patched.replace(old, new, 1)
    build(patched, "copy with F1-F12 and S1-S10")


if __name__ == "__main__":
    main()
