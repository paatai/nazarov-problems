# Curated by Paata Ivanisvili
# trial application of the fixes 1-7 of n162_AUDIT_paper_2.md (numbers = issue numbers) to a copy of main.tex (md5 34faaf8dda9f57f854094d9a16e6ccd1)
# usage: python3 apply_fixes.py audited_main.tex output.tex   (the final text with the fixes of both audits: merged_fixes.diff)
import hashlib,sys
t=open(sys.argv[1]).read(); assert hashlib.md5(t.encode()).hexdigest()=='34faaf8dda9f57f854094d9a16e6ccd1'
F=[
("1",r"""\item There is a unit normal vector $\nu$ of $\Gamma$ at $y$ such that $D(y+c_0\rho\nu,c_0\rho)\subset\Omega_\Gamma$ and $D(y-c_0\rho\nu,c_0\rho)\cap\Gamma=\emptyset$.""",
r"""\item There is a unit normal vector $\nu$ of $\Gamma$ at $y$ such that $D(y+c_0\rho\nu,c_0\rho)\subset\Omega_\Gamma$ and $D(y-c_0\rho\nu,c_0\rho)\cap\Gamma=\emptyset$. If $\rho<\rho_*$ and the vertex $v$ next to $y$ is a corner, then $\nu$ can be chosen such that it also points away from the angle between the sides at $v$, that is, $\nu\cdot e_v<0$. We always choose $\nu$ in this way."""),
("2",r"""If in addition the equilibrium measure is doubling on the outer boundary and the points $x_j$ lie there, then $\Lambda_n\le\exp(C(\log n)^q)$ and a local law as in Theorem~\ref{thm:reg}\,(iv) are proved in \cite{PD}, with an exponent $q$ that depends on the doubling constant.""",
r"""If the outer boundary is uniformly perfect, the equilibrium measure is doubling on it and the points $x_j$ lie there, then $\Lambda_n\le\exp(C(\log n)^q)$ and a local law as in Theorem~\ref{thm:reg}\,(iv) are proved in \cite{PD}, with an exponent $q$ that depends on the constants in the first two of these hypotheses."""),
("3",r"""On the line one uses two reference points $y-a$, $y+b$ with the weights $\frac b{a+b}$ and $\frac a{a+b}$.""",
r"""On the line one uses, as in \cite{AN}, two reference points $y-a$, $y+b$ with the weights $\frac b{a+b}$ and $\frac a{a+b}$; a random choice between two reference points, as a reformulation of this averaging argument, was used by Pouchol \cite[Section~3.1]{Po}."""),
("4",r"""This is better than what follows from Theorem~\ref{thm:reg}.""",
r"""This is better than what follows from Theorem~\ref{thm:reg}. For earlier results on the distribution of Leja points, due to Pritsker and to G\"otz, see \cite[Section~1.3]{PD}."""),
("5",r"""If $\dist(z,K)\le12\Delta$, then $n\,g_K(z)\le1$.""",r"""If $\dist(z,K)\le12\Delta/\tau$, then $n\,g_K(z)\le1$."""),
("6",r"""this holds at all points at which $n\,g_K\le1$ was used before, with $1$ in place of $\log Q$ in \eqref{eq:hD} and in Step~1 of the proof of Proposition~\ref{prop:H}.""",
r"""this holds at all points at which $n\,g_K\le1$ was used before. So in \eqref{eq:hD} and in Step~1 of the proof of Proposition~\ref{prop:H} the bound $1$ for $m\,g_K$ is replaced by $\log Q\le L$, and nothing else changes there."""),
("7",r"""Then the cost of $x_m$ is at most $\gamma_m$, the value at $x_m$ of the Green function with pole $y$ of the complement of these discs.""",
r"""Then the cost of $x_m$ is at most $\gamma_m+\frac1n$, where $\gamma_m$ is the value at $x_m$ of the Green function with pole $y$ of the complement of these discs."""),
]
for k,a,b in F:
    assert t.count(a)==1,(k,t.count(a)); print('fix',k,'line',t[:t.index(a)].count('\n')+1)
for k,a,b in F: t=t.replace(a,b)
open(sys.argv[2],'w').write(t)
