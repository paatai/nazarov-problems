# Curated by Paata Ivanisvili
# Applies the corrections B1-B12 of n055_AUDIT_paper_v2_1.md to a copy of main.tex (md5 53bb060f...). Usage: python3 apply_fixes.py in.tex out.tex
import sys
t=open(sys.argv[1]).read()
F=[]
F.append(("B1",r"""for every $l$ the arguments of the Gamma functions that occur there stay in compact subsets of $(0,\infty)$, except for $a_0=-\frac12+\frac14(s_+-s_-)$, which stays in a compact subset of $[-\frac12,0)$.""",
r"""for every $l$ the numbers $a_l+M_1$, $a_l+M_2$ and $a_l+M_1+M_2$ that occur there stay in compact subsets of $(0,\infty)$, and $a_l=\frac{l-1}2+\frac14(s_+-s_-)$ stays in a compact subset of $[0,\infty)$ if $l\ge1$, and of $[-\frac12,0)$ if $l=0$."""))
F.append(("B2",r"""By (L1) we have $\nu_\sigma\le C_\sigma\rho^{A-\lambda}$ on $B(0,2\rho)$ and $\nu_\sigma(B(0,2\rho))\le C\rho^{s-\lambda}$.""",
r"""By (L1) we have $\nu_\sigma+|\nabla\nu_\sigma|\le C_\sigma\rho^{A-\lambda}$ on $B(0,2\rho)$ and $\nu_\sigma(B(0,2\rho))\le C\rho^{s-\lambda}$. (The bound for the gradient is needed for $s=k$, because then $K_s*q$ is a principal value.)"""))
F.append(("B3",r"""So under the hypotheses of Theorem~\ref{t:L}, (L2) holds for all exponents smaller than $2(k-s)$, with constants that depend on the exponent.""",
r"""For exponents $\kappa_e\le\kappa_-$ the conclusion of the proposition follows directly from (L1) and (L2): we have $r^{-\kappa_e}\le\rho^{\kappa_--\kappa_e}r^{-\kappa_-}$ for $r\le\rho$, and the radii $r\ge\rho$ contribute at most $C\rho^{s-\kappa_e-3\lambda}$ to $h_{\kappa_e}(\chi_\rho\,\nu)$ if $\kappa_e>-2$. So under the hypotheses of Theorem~\ref{t:L}, (L2) holds for all exponents in $(-2,2(k-s))$, with constants that depend on the exponent."""))
F.append(("B4",r"""By \cite[Lemma~14.4(a)--(c)]{PG} and \eqref{eq:C} the condition \cite[(14.2)]{PG} holds, and by \cite[(14.15)]{PG} and the remark after it""",
r"""If $\kappa$ is close to $s-1$, then the condition \cite[(14.2)]{PG} holds. This follows from Lemma~\ref{l:phase} by continuity and compactness, as in the proof of Lemma~\ref{l:mult}(ii); under \eqref{eq:C} it is also contained in \cite[Lemma~14.4(a)--(c)]{PG}, for all $\kappa<s-1$. By \cite[(14.15)]{PG} and the remark after it"""))
F.append(("B5",r"""For $s=k$ the Lebesgue measure on $\R^k$ satisfies (L3), and the decay is necessary.""",
r"""For $s=k$ the Lebesgue measure on $\R^k$ satisfies (L3), if the integral is understood as the limit of the integrals over $\{|x-y|<R\}$ for $R\to\infty$; so a condition of decay is necessary."""))
F.append(("B6a",r"""For $1<s<\frac43+\eta_d$ with some $\eta_d>0$ there is no measure $\mu\ne0$ of this kind \cite[Theorem~1]{CI}. For most of the other non-integer $s$ it is open whether there is one \cite[Question~1.2]{JN19}.""",
r"""There is no measure $\mu\ne0$ of this kind for $1<s<\frac43+\eta_d$ with some $\eta_d>0$ \cite[Theorem~1]{CI}, for $s$ slightly larger than an integer $n\in[2,d-2]$ for many pairs $(n,d)$, among them all pairs with $d\le11$ \cite[Theorem~1]{NI}, and for $s$ slightly smaller than $d-1$ \cite[Theorem~1]{BC}. For the other non-integer $s$ it is open whether there is one \cite[Question~1.2]{JN19}."""))
F.append(("B6b",r"""\bibitem{Eil} S.~Eilertsen""",
r"""\bibitem{NI} Curated by Paata Ivanisvili, \emph{Reflectionless measures for Riesz transforms of dimension slightly larger than an integer}, companion paper, 2026.
\bibitem{BC} Curated by Paata Ivanisvili, \emph{Reflectionless measures for Riesz transforms of codimension slightly larger than one}, companion paper, 2026.
\bibitem{Eil} S.~Eilertsen"""))
F.append(("B7a",r"""So \eqref{eq:PD} holds with $A=1-\gamma$.""",r"""So Lemma~\ref{l:hole} gives \eqref{eq:PD} with $A=1-\gamma$."""))
F.append(("B7b",r"""and \eqref{eq:PD} holds with $A=\frac s3-\gamma$.""",r"""and Lemma~\ref{l:hole} gives \eqref{eq:PD} with $A=\frac s3-\gamma$."""))
F.append(("B8",r"""\approx2.561""",r"""\approx2.562"""))
for i,l in enumerate(["% BLIND: Theorem 1.3 (Theorem H4 of constructor H3): hostile audit VALID, blind reconstruction in work.\n",
 "% BLIND: part (ii) for 4 < s < d-3, d >= 12 (Theorem H3(a)): hostile audit VALID, blind reconstruction in work.\n",
 "% BLIND: the case s = 2 of Theorem 9.1 (Theorem G2): blind reconstruction in work. The +eps for s = 3 and s >= 5 is new in this paper.\n"]): F.append(("B9"+"abc"[i],l,""))
F.append(("B10",r"""\bibitem{RUR} \emph{Riesz transforms and uniform rectifiability in higher codimension}, preprint, 24 September 2026, doi:10.83295/x64v-efgw.""",
r"""\bibitem{RUR} \emph{Riesz transforms and uniform rectifiability in higher codimension}, unrefereed preprint dated 24 September 2026, released 6 October 2026, doi:10.83295/x64v-efgw; no human author is named."""))
F.append(("B11",r"""and let $j\ge0$ be the first index with $\mu(B(0,R_{j+1}))\le\Gamma m_j$. It exists, because $m_i\le(2R_i)^s$. We have""",
r"""and let $j\ge0$ be the first index with $\mu(B(0,R_{j+1}))\le\Gamma m_j$. We may assume that $m_0>0$, since otherwise $\cH(0,R)=0$. Then $j$ exists, because $m_i\le(2R_i)^s$. We have"""))
F.append(("B12",r"""for all good pairs of all measures $\nu$.""",r"""for all good pairs with $\delta_\nu(x,r)<\infty$ of all measures $\nu$; since $\cW<\infty$, the other pairs do not matter."""))
for n,a,b in F:
    c=t.count(a); print(n,"found",c,"" if c==1 else "<<<<<<<<")
    t=t.replace(a,b)
open(sys.argv[2],"w").write(t)
