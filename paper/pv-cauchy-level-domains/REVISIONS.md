Curated by Paata Ivanisvili

# Revisions of paper/pv-cauchy-level-domains

**Version 2 (final), 30 December 2026.** Merge of two independent paper audits (`AUDIT_paper_1.md`, `AUDIT_paper_2.md`; both ACCEPT WITH FIXES, no fatal and no major issue). The condition at the atoms is stated exactly in the abstract; Section 1.6 says what was known for densities, that (S) gives nothing new about the solutions themselves, and that the criterion of [A] covers positive measures, too. Credits for the conformal centre, for the S-property and for Tolsa's theorems. Four half-sentences added in proofs (Sections 7.2 and 8.1). No statement was wrong; no constant and no number of a statement or equation has changed. 15 pages, 20 references (before: 17).

**Version 1 (draft), 30 December 2026, 00:16 PT.** First version, 15 pages, `main.tex` md5 577053215132a268a13d4be5e21b6be4.

## Where the two reports differ

1. *Abstract.* Audit 2 keeps the words "every atom is asymptotically the conformal centre of its cell" and adds that this is the equation. Audit 1 rejects the words. Audit 1 is right. Let f map the unit disc onto a cell D for ν_r, f(0) = z, f′(0) > 0. Since D lies in {|w−z| < r}, Schwarz's lemma gives f′(0) ≤ r, and Theorem 1.3(b) gives |f″(0)/(2f′(0))| ≤ r|C_rν(z)|/ν({z}) ≤ ν({z})^{-1}∫_{|w−z|>r} r|w−z|^{-1}dν(w) → 0 by dominated convergence. So at the scale of the cell every atom of every measure is asymptotically the centre, and the words do not describe the solutions. Moreover the cells are level domains of the potential of ν_r and not of U. The new text has the exact condition and the addition of audit 2.
2. *Section 1.6, S-property.* Audit 2 proposes: "On smooth arcs this means that U is constant along the arcs …". For critical measures this is [MFR, Lemma 5.14], but for a density on a smooth arc it is not true in general. Example: the solution with the Cauchy transform z((z²−1)(z²−4))^{-1/2} is a density on the arc [−2,2] that is 0 on (−1,1), and there U″(x) = −∫(x−s)^{-2}dν(s) < 0. The text now has the statement at almost every point, which is in [Z, after Theorem 4]: the derivative along the tangent vanishes, and the derivatives in the two directions that point away from the tangent are equal.
3. *Section 2.1.* Audit 2 (which saw only the abstract of [To]) says that Tolsa's theorems have their hypothesis almost everywhere. In the text of [To], Theorem 1.1 is on the restriction of the measure to the set where the maximal Cauchy transform is finite, and Theorem 1.3 on the restriction to the set where C_rν(x) = o(ν(B(x,r))/r). The sentence now names these two sets. That the two cases are separate in [To] is a correct point of audit 2.

## All changes of main.tex, old and new text (A1 = audit 1, A2 = audit 2)

**1. Abstract** (A1.1, A2.3(b); minor). Old:
```latex
if and only if the level domains of the logarithmic potential of $\nu$ have two geometric properties: at $\nu$-almost every point without mass the small level domains are asymptotically symmetric about the point, and every atom is asymptotically the conformal centre of its cell. No regularity of $\nu$ is assumed. The first property characterizes the zeros of the principal value at $\nu$-almost every point without mass, for every $\nu$. If the field at an atom converges absolutely, then the second property can also be expressed by the symmetry of the level domains, with an explicit constant.
```
New:
```latex
if and only if two geometric conditions hold. At $\nu$-almost every point without mass the small level domains of the logarithmic potential of $\nu$ are asymptotically symmetric about the point. At every atom the gradient of the logarithm of the inner radius of its cell tends to $0$; a cell is a small level domain of the atom after the other charge near the atom has been removed. No regularity of $\nu$ is assumed. The first condition characterizes the zeros of the principal value at $\nu$-almost every point without mass, for every $\nu$. The second one is the equation at the atom in a geometric form; if the field at the atom converges absolutely, then it can also be expressed by the symmetry of the level domains of the potential, with an explicit constant.
```

**2. Preamble** (A2.7; cosmetic). Old:
```latex
\newcommand{\cC}{\mathcal{C}}
```
Deleted.

**3. Preamble** (A2.7; cosmetic). Old:
```latex
\DeclareMathOperator{\diam}{diam}
```
Deleted.

**4. Section 1.2, definition of U** (A1, optional 1; optional). Old:
```latex
and $2\partial U(z)=\int\frac{d\nu(w)}{z-w}$ almost everywhere. For
```
New:
```latex
and $2\partial U(z)=\int\frac{d\nu(w)}{z-w}$ almost everywhere, where $\partial=\frac12(\partial_1-i\partial_2)$. For
```

**5. Section 1.2, after Definition 1.1** (A1.3; cosmetic). Old:
```latex
So at the scale of their inner radius the small level domains
```
New:
```latex
So at the scale $h_t(x)$ the small level domains
```

**6. Section 1.2, inner radius** (A1.3; A1, optional 1; cosmetic). Old:
```latex
If $\varrho(\zeta)$ is the inner radius of $D$ at $\zeta$, then $\kappa(D,z)=\partial\log\varrho(z)$ with $\partial=\frac12(\partial_1-i\partial_2)$.
```
New:
```latex
If $\varrho(\zeta)$ is the inner radius of $D$ at $\zeta$, that is, $|g'(0)|$ for a conformal map $g$ of $\D$ onto $D$ with $g(0)=\zeta$, then $\kappa(D,z)=\partial\log\varrho(z)$.
```

**7. Section 1.2, conformal centre** (A1.4; cosmetic, credit). Old:
```latex
Then $z$ is called a \emph{conformal centre} of $D$; see Haegi \cite{Ha} and Ogawa \cite{Og}.
```
New:
```latex
Then we call $z$ a \emph{conformal centre} of $D$. (Haegi \cite{Ha} speaks of stationary points of the inner radius. Ogawa \cite{Og} uses the name conformal center for bounded convex domains, which have exactly one such point.)
```

**8. Section 1.2, cells** (A1, optional 1; optional). Old:
```latex
the cells are the level domains $D_t(z)$ for small $t$.
```
New:
```latex
the cells are the level domains $D_t(z)$ for all $t$ near $-\infty$.
```

**9. Theorem 1.8, last statement** (A1.8; cosmetic). Old:
```latex
is at most $m$. If $x\in Z$, then
```
New:
```latex
is at most $m$. If \textup{(i)}--\textup{(iii)} hold and $x\in Z$, then
```

**10. Section 1.6, first paragraph** (A2.3(a); minor). Old:
```latex
It is a test for a given measure, and not a list of the solutions.
```
New:
```latex
It is a test for a given measure, and not a list of the solutions. We do not claim that the test is easier to carry out than the equation.
```

**11. Section 1.6, Points without mass** (A1.2, A2.1; minor, credit). Old:
```latex
So (S) says that the linear term vanishes. By Theorem~\ref{thm:quoted} all solutions without atoms are such densities.
```
New:
```latex
So (S) says that the linear term vanishes, that is, that the limits of $\nabla U$ on the two sides of $\ell$ are opposite to each other. This is known: a measure without atoms is a solution if and only if it is a density on a rectifiable set and at almost every point these two limits are opposite \cite[Theorem~4]{Z}. The condition has two parts: the derivative of $U$ along the tangent vanishes (equilibrium), and the derivatives of $U$ in the two directions that point away from the tangent are equal. The second part is the $S$-property of Stahl \cite{Sta} and of Gonchar and Rakhmanov \cite{GR}; for critical measures see \cite[Lemma~5.14]{MFR}. By Theorem~\ref{thm:quoted} all solutions without atoms are such densities, and about them (S) says nothing new. New is that the symmetry alone implies that $\nu$ is such a density.
```

**12. Section 1.6, Atoms** (A1.1; minor). Old:
```latex
written as a property of a conformal map. In particular
```
New:
```latex
written as a property of a conformal map. It is stronger than asymptotic symmetry at the scale of the cell: if $f$ maps $\D$ onto a cell for $\nu_r$ as in Section~\ref{ss:criterion}, then $f'(0)\le r$ and $\bigl|\frac{f''(0)}{2f'(0)}\bigr|\le\frac{r\,|C_r\nu(z)|}{\nu(\{z\})}$, and by dominated convergence this tends to $0$ as $r\to0$ at every atom of every measure. In particular
```

**13. Section 1.6, last paragraph** (A1.2, A2.2; A2, optional; minor). Old:
```latex
The criterion does not tell which sets carry a solution, and we do not know this even for finite unions of real-analytic arcs. The proof uses that $U$ is subharmonic, and so it does not apply to complex measures. For them there is a criterion of a different kind, through the square of the Cauchy transform; see \cite{S} for densities on rectifiable sets and \cite{A} for all finite complex measures.
```
New:
```latex
The criterion does not tell which sets carry a solution. On a line a Borel set carries a solution without atoms, other than $0$, if and only if it has positive length; in the plane a Borel set carries a complex measure of this kind if and only if it is not purely unrectifiable \cite[Theorem~4]{S}. For positive measures off a line we do not know this even for finite unions of real-analytic arcs. The proof uses that $U$ is subharmonic, and so it does not apply to complex measures. There is a second criterion, through the square of the Cauchy transform: \cite[Theorem~3]{S} for densities on rectifiable sets, and \cite[Theorem~1.1]{A} for all finite complex measures. The latter applies in particular to the positive measures of this paper, and there, too, the structure of $\nu$ is a conclusion.
```

**14. Section 1.7, Uniqueness and examples** (A1, optional 2; optional, credit). Old:
```latex
or if $\nu$ has linear growth and finite Menger curvature.
```
New:
```latex
or if $\nu$ has finite Menger curvature and $\sup_{r>0}\nu(B(x,r))/r$ belongs to $L^2(\nu)$, for example if $\nu$ has linear growth.
```

**15. Section 2.1, after Theorem 2.1** (A2.6 (corrected with the text of [To]); cosmetic). Old:
```latex
Part (a) is \cite[Theorem~2]{S}; for measures it is due to Tolsa \cite[Theorems~1.1 and~1.3]{To}.
```
New:
```latex
Part (a) is \cite[Theorem~2]{S}. For measures it is due to Tolsa, on the set where $\sup_{r>0}|C_r\nu|<\infty$ \cite[Theorem~1.1]{To} and on the set where $C_r\nu(x)=o(\nu(B(x,r))/r)$ \cite[Theorem~1.3]{To}.
```

**16. Section 6.1, Conclusion** (A1, optional 3; optional). Old:
```latex
If $|y|=\varrho(\alpha)$ is the curve \eqref{eq:boundary}, then
```
New:
```latex
If $|y|=R(\alpha)$ is the curve \eqref{eq:boundary}, then
```

**17. Section 6.1, Conclusion** (A1, optional 3; optional). Old:
```latex
|\varrho(\alpha)^2-\varrho(\alpha+\pi)^2|
```
New:
```latex
|R(\alpha)^2-R(\alpha+\pi)^2|
```

**18. Section 7.2, Positivity** (A1.5, A1.6; cosmetic). Old:
```latex
and $I(\pi)=\pi$, because $a_k$ is the integral of $F$ around the cut.
```
New:
```latex
and $I(\pi)=\pi$, because the integral of $F\,dz$ around the cut is $2\pi i\,a_k$. Since $\cos$ is even and has the period $2\pi$, also $I(2\pi-w)=2\pi-I(w)$.
```

**19. Section 7.2, Positivity** (A1.6, A2.5; cosmetic). Old:
```latex
is a simple analytic arc from $p_k+\lambda$ to $p_k-\lambda$ close to the segment.
```
New:
```latex
is an analytic arc from $p_k+\lambda$ to $p_k-\lambda$ close to the segment. It is simple: if two points $w,\tilde w$ of the first arc have the same cosine, then $\tilde w$ is $w$, $-w$ or $2\pi-w$, and $I(-w)=-I(w)$, $I(2\pi-w)=2\pi-I(w)$ give $\tilde w=w$ in each case.
```

**20. Section 8.1, The balance at an atom** (A1.7, A2.4; cosmetic). Old:
```latex
so $|e^{\varrho+i\psi}-1|\le Cy$, and $\varrho+|\psi|\le Cy$ for small $y$.
```
New:
```latex
so $|e^{\varrho+i\psi}-1|\le Cy$. Since $\Lambda(0)<\infty$, dominated convergence gives $\varrho(y)\to0$ and $|\psi(y)|\le\int\frac{|\varphi(t)|}{|t|}\,\frac{|t|\,y}{t^2+y^2}\,dt\to0$. Hence $\varrho+|\psi|\le Cy$ for small $y$.
```

**21. References** (A2.1; new reference). Old:
```latex
\bibitem[Ha]{Ha}
```
New:
```latex
\bibitem[GR]{GR}
A.~A.~Gonchar and E.~A.~Rakhmanov, \emph{Equilibrium distributions and degree of rational approximation of analytic functions}, Math. USSR-Sb. \textbf{62} (1989), no.~2, 305--348.

\bibitem[Ha]{Ha}
```

**22. References** (A2.1; new reference). Old:
```latex
\bibitem[Ma]{Ma}
```
New:
```latex
\bibitem[MFR]{MFR}
A.~Mart\'inez-Finkelshtein and E.~A.~Rakhmanov, \emph{Critical measures, quadratic differentials, and weak limits of zeros of Stieltjes polynomials}, Comm. Math. Phys. \textbf{302} (2011), no.~1, 53--111; arXiv:0902.0193 (numbering as in the arXiv version).

\bibitem[Ma]{Ma}
```

**23. References** (A2.1; new reference). Old:
```latex
\bibitem[St]{St}
```
New:
```latex
\bibitem[Sta]{Sta}
H.~Stahl, \emph{The structure of extremal domains associated with an analytic function}, Complex Variables Theory Appl. \textbf{4} (1985), no.~4, 339--354.

\bibitem[St]{St}
```
