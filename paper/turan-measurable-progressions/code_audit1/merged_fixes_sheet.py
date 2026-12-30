# Curated by Paata Ivanisvili
# Changes on the sheet N129 after the two audits of paper/turan-measurable-progressions. Base: md5 4c3ffbe5d9c727f98c2742c93cc35ff5.
# Use: python3 merged_fixes_sheet.py old.tex new.tex
import sys,hashlib
s=open(sys.argv[1]).read()
assert hashlib.md5(s.encode()).hexdigest()=="4c3ffbe5d9c727f98c2742c93cc35ff5"
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
s="% Curated by Paata Ivanisvili\n"+s
rep(r"the first two papers are final (two independent paper audits each), the third one is a draft ---",r"the three papers are final (two independent paper audits each) ---")
# audit 2, M1, replacement 4; audit 1, Issue 9 and O4
rep(r"So if $I$ is one period, the constant is $4/\pi$ for these frequencies.",
r"So if $I$ is one period, the constant is $4/\pi$ for these frequencies. For one period arcs are the extremal sets also if both suprema are replaced by $L^q$ means, $0\le q<\infty$ (Gorbachev and Tikhonov \cite{GT}). For half a period Ganzburg \cite[Theorem~3.4]{Gan1} proved a sharp inequality for the value at an end point: $|Q(a)|\le T_{2n}(\cot\frac{|E|}4)\sup_E|Q|$ for measurable sets $E\subset[a,a+\pi]$, $|E|>0$, and real trigonometric polynomials $Q$ of degree $n$. A paper of Lukashov and Akt\"urk \cite{LA} and the thesis of Akt\"urk \cite{Ak} contain inequalities of Remez type for trigonometric polynomials on intervals shorter than the period; we could read only the abstracts, and they do not state the inequality.")
# audit 2, M1, replacement 5
rep(r"For intervals of other lengths we found no statement of this kind (searches of 29 December 2026).",
r"For half a period and the value at an end point there is a sharp inequality of Ganzburg \cite[Theorem~3.4]{Gan1}. For the supremum over intervals of other lengths than the period we found no statement of this kind (searches of 29 December 2026; the full texts of \cite{LA,Ak} were not accessible).")
# state of the paper
rep(r"version~1.1, 12~pp.; draft, paper audit pending).",r"version~1.2, 16~pp.; paper final, passed two independent paper audits; its Section~10 was added after the audits and is still to be read by a second reader).")
# bibliography
rep(r"\bibitem{Gan} M.~I.~Ganzburg",r"""\bibitem{Gan1} M.~I.~Ganzburg, \emph{Polynomial inequalities on measurable sets and their applications}, Constr.\ Approx.\ \textbf{17} (2001), no.~2, 275--306, DOI 10.1007/s003650010020.
\bibitem{LA} A.~Lukashov, M.~A.~Akt\"urk, \emph{Remez type inequality for trigonometric polynomials on an interval}, AIP Conf.\ Proc.\ \textbf{1470} (2012), 42--44, DOI 10.1063/1.4747634.
\bibitem{Ak} M.~A.~Akt\"urk, \emph{Generalization of the classical polynomial inequalities for several intervals case}, Ph.D. thesis, Fatih University, Istanbul, 2014, no.~382767 of the national thesis center of Turkey.
\bibitem{GT} D.~V.~Gorbachev, S.~Yu.~Tikhonov, \emph{Remez inequality in $L^p$}, preprint, hexagon:2612.11544v1 (2026), \url{https://hexagonmath.org/2612.11544v1}.
\bibitem{Gan} M.~I.~Ganzburg""")
open(sys.argv[2],"w").write(s); print(hashlib.md5(s.encode()).hexdigest())
