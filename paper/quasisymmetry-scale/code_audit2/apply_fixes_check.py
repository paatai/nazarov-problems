"""Apply the replacements of AUDIT_paper_2.md to a copy of main.tex, written to /tmp/audit2_fixcheck/main_fixed.tex.

Checks that every old string occurs exactly once. Does not modify the paper. Compile the copy with pdflatex in /tmp.
"""
import re, sys
t = open('/workspace/paper/quasisymmetry-scale/main.tex').read()
md = open('/workspace/paper/quasisymmetry-scale/AUDIT_paper_2.md').read()
blocks = re.findall(r"```latex\n(.*?)\n```", md, re.S)
M3, M4 = blocks[0], blocks[1]
fixes = []
# M1
fixes.append((r"It does not say that a nonzero limit must fail to be smooth across $V$: the conclusion $b\equiv0$ is allowed by the statement, for instance when",
              r"It does not say that the limit off $V$ is nonzero: the conclusion $b\equiv0$ is allowed by the statement, for instance when"))
# M2
fixes.append((r"forces the positivity set to meet every cap of radius $\vartheta_{n,1}$,",
              r"forces the positivity set to meet every cap of radius larger than $\vartheta_{n,1}$,"))
# M3: whole last sentence of Remark 6.1
m = re.search(r"The two radii in Lemma~\\ref\{lem:C\} cannot be interchanged:.*?when \$n\\in\\\{20,50,200\\\}\$\.", t, re.S)
assert m, "M3 sentence not found"
fixes.append((m.group(0), M3))
# M4: sentences 4-5 of Remark 3.10
m = re.search(r"In \\cite\{NPS\}, \$\\delta_N\$ must satisfy .*?at least like \$\\exp\(-N\^\{c'\}\)\$\.", t, re.S)
assert m, "M4 sentences not found"
fixes.append((m.group(0), M4))
# M5
fixes.append((r"around one diameter of a cap of radius $r\ge4\jo/(n+\frac12)$.",
              r"around one diameter of a cap of radius $r$ with $4\jo/(n+\frac12)\le r\le\pi/2$."))
fixes.append((r"is impossible on caps that are large compared with the wavelength.",
              r"is impossible on caps of radius at most $\pi/2$ that are large compared with the wavelength."))
# S1, S2
fixes.append((r"By Proposition~\ref{prop:fail} the construction of Section~\ref{sec:proofA} does not give this.",
              r"By Proposition~\ref{prop:fail}, for $K>\jo$ the construction of Section~\ref{sec:proofA} (with $a\ge a_1$ and $R\ge R_1(a)$) does not give this."))
fixes.append((r"By Theorem~\ref{thm:Ap}, such a bound would be sharp up to the constant.",
              r"For $c<\jo$, Theorem~\ref{thm:Ap} shows that such a bound would be sharp up to the constant; for $c\ge\jo$ a matching upper bound is the subject of Problem~\ref{prob:K}."))
# C1, C2, C3
fixes.append((r"\begin{lemma}[{\cite[(6.2), (6.3)]{NPS}}]", r"\begin{lemma}[{\cite[(6.3), (6.4)]{NPS}}]"))
fixes.append((r"\cite[Lemma~6.1]{NPS}", r"\cite[Lemma~6.6]{NPS}"))
fixes.append((r"; arXiv:math/0402412.", r"; arXiv:math/0402412v2 (theorem, section, equation and page numbers cited in this paper refer to this version)."))
# P1, P2, P3
fixes.append((r"; p.~31 of arXiv:math/0402412v2, lines 1602--1624 of the source file)", r"; p.~31 of arXiv:math/0402412v2)"))
fixes.append((r"The footnote of \cite{NPS} quoted in the introduction", r"The footnote of \cite{NPS} mentioned in the introduction"))
fixes.append((r"$P_N(w)=\sum_j\alpha_jw^j$", r"$\mathcal P_N(w)=\sum_j\alpha_jw^j$"))
fixes.append((r"$\Re f_N=\frac12T_N[P_N(2\,\cdot/\delta)]$", r"$\Re f_N=\frac12T_N[\mathcal P_N(2\,\cdot/\delta)]$"))
for old, new in fixes:
    c = t.count(old)
    if c != 1:
        print("COUNT", c, "for:", old[:90]); sys.exit(1)
    t = t.replace(old, new)
import os
os.makedirs('/tmp/audit2_fixcheck', exist_ok=True)
open('/tmp/audit2_fixcheck/main_fixed.tex', 'w').write(t)
print("applied", len(fixes), "fixes; remaining bare P_N:", len(re.findall(r"(?<!mathcal )P_N\(", t)))
