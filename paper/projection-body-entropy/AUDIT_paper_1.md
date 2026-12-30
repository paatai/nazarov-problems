Curated by Paata Ivanisvili

# Paper audit 1 — N108, `paper/projection-body-entropy` ("Entropy of random simplices and fixed points of the projection body operator near a cube")

**Verdict: ACCEPT WITH FIXES.** No fatal issue. The main theorems (1.1, 1.2, 1.3, 1.5) and their proofs are correct as printed. One false statement stands inside a proof (issue 1; one-line repair, the corollary is not affected). Six minor and three cosmetic issues. All replacement texts below were applied to private copies of main.tex and problem.tex and compiled without errors.

- main.tex read: md5 `3e20cc2df676b3abc77405e4e7c9915b` (1151 lines, 26 pages); main.pdf read as well
- sheet read: `problems/N108-…/problem.tex` md5 `46b919fc77558815aa59a2a020ec76c4` (15 pages); AUDIT.md md5 `1648e3ac…`, INTEGRATION.md md5 `3cae836e…`
- audit started 29 December 2026, 17:57 PT; report finished 29 December 2026, 18:37 PT
- not read: the report of the other auditor

## 1. Table of statements

| Statement | Verdict |
|---|---|
| Section 1.1 (transformation rules, products, plane case) | VALID |
| Theorem 1.1 (cube, every d ≥ 3; prisms, d = 3) | VALID |
| Theorem 1.2 (entropy identity; change of sign) | VALID |
| Theorem 1.3 (positive gap near the cube) | VALID |
| (Ab1), (Ab2) | quoted correctly (both PDFs opened) |
| Corollary 1.4(a) | VALID, conditional |
| Corollary 1.4(b) | VALID, conditional; one quotation in its proof is FALSE (issue 1) |
| Corollary 1.4(c) | VALID WITH FIX, conditional (for d ≥ 4 a third input is missing in the statement, issue 2) |
| Theorem 1.5(a), (b), (c) | VALID, (b) conditional |
| (E1)–(E3), (J), (F), (BP) with the constant ½; (2.1), (2.2) | VALID |
| Lemma 2.1, Lemma 2.2 | VALID; closing paragraph of Section 2: fix (issue 6) |
| Lemma 3.1, (3.2)–(3.4) | VALID |
| Remark 3.2 | VALID WITH FIX (issue 5) |
| Lemma 4.1, Lemma 4.2 | VALID |
| Proposition 4.3 with the weaker (A3) | VALID |
| Remark 4.4 | VALID |
| Proposition 5.1 | VALID |
| Lemma 6.1, Lemma 6.2, Lemma 6.3, Corollary 6.4 | VALID |
| Lemma 7.1, Lemma 7.2, Lemma 7.3, Lemma 7.4, (7.3) | VALID |
| Lemma 8.1, Lemma 8.2, Section 8.3 | VALID |
| (DS) | quoted correctly from the sheet; not proved in the paper |
| (10.1)–(10.3) | VALID |
| Proposition 10.1, 10.2, 10.3, 10.4 | VALID |
| formal leading term $2\sum m_it_i$ of $R'$ (Section 10.6) | correct (formal, as said) |
| Section 11 | VALID (one word, issue 9) |
| Sheet, new parts | VALID WITH FIX (issue 7) |

## 2. Issues

**1. (major in form, one-line repair) Section 9, proof of Corollary 1.4(b), line 840. False statement.** Printed: "Saroglou proved that $\Pi^2K\subset8|K|K$ …, and that $h_{\Pi^2K}(u)=8|K|h_K(u)$ can hold for some $u$ only if $K$ is a prism." The second half is false. Let $K=\sum_{i=1}^4[-v_i,v_i]$ with $v_1,\dots,v_4\in\mathbb R^3$ in general position; this is not a prism. Put $q_1=(u\cdot v_1)\det(v_2,v_3,v_4)$, $q_2=-(u\cdot v_2)\det(v_1,v_3,v_4)$, and so on, so that $\sum q_i=0$. Then
$8|K|h_K(u)-h_{\Pi^2K}(u)=64\,\bigl(\sum_i|q_i|-|q_1+q_2|-|q_1+q_3|-|q_1+q_4|\bigr)$, and this is $0$ unless two of the $q_i$ are positive and two are negative. So equality holds for all $u\perp v_1$, and even on a non-empty open set of directions $u$. (Confirmed numerically for random $v_i$.) Theorem 1.2 in arXiv:1409.4347 is indeed worded with the maximum over $u$, but the proof there (pp. 11–12) treats only equality for all $u$. For a solution equality holds for all $u$ or for none, so the corollary is correct. The audited text (constructor, 3.11(b)) and the sheet use only the inclusion and the equality of the two bodies; the false sentence is new in the paper. Replace the sentence by:
```latex
Saroglou \cite[Theorem~1.2]{Sar15} proved that $\Pi^2K\subset8|K|K$ for every zonoid $K=-K\subset\R^3$, and that the two bodies are equal only if $K$ is a prism.
```

**2. (minor, but required) Corollary 1.4(c), abstract, Section 9: an input is not named in the statement.** For $d\ge4$ the proof uses (DS), whose proof is in no paper. In the audited statement it was an assumption. In the paper it appears only after the corollary, and not in the abstract. (The sheet names all three inputs. (Ab1), (Ab2) are named everywhere.) Replacements:
```latex
% abstract
With a second preprint of Abas and, for $d\ge4$, a theorem on direct sums from the records of this project, the solutions in $\R^d$ that are not linear images of products of segments, planar bodies and balls, if there are any, form a compact set modulo linear maps.
% Corollary 1.4(c), line 139
\item[(c)] Let $d\ge3$. Assume \textup{(Ab1)} and, if $d\ge4$, also \textup{(Ab2)} and the theorem \textup{(DS)} on direct sums that is stated in Section~\ref{sec:compact}. The set of all solutions in $\R^d$ that do not belong to $\cL_d$ is compact modulo linear maps \textup{(}it may be empty\textup{)}.
% line 143, first sentence
The theorem (DS) is a result of this project on solutions close to direct sums \cite{N108}; its proof is not contained in a paper, see Section~\ref{sec:compact}. For $d=3$ the proof of (c) uses \cite[Theorem~7]{Iv1} in place of (Ab2).
% line 826, second sentence
The statements (Ab1) and (Ab2) of Section~\ref{ss:results} are used as hypotheses, and for $d\ge4$ also the statement (DS) below.
```

**3. (minor) Abstract and line 153: wrong description of the invariant $S$.** By (10.2) $S(K)=D(\bar V_K\|\bar V_K^\circ)-\log(|K||K^\circ|)$. So $S$ is not "the relative entropy of the cone measures of $K$ and its polar body", and "the second variation of this invariant" is not that of $D$. (Theorem 1.5(a) would be true for $D$ as well, but it is not what is proved.) The sheet is correct here. Replacements:
```latex
% abstract
We also show that every solution with a positive continuous density is an ellipsoid if the operator $\Pi$ does not increase an affine invariant that is due, up to the normalisation, to Paouris and Werner, and decreases it unless $K$ is an ellipsoid. This invariant is the relative entropy of the cone measures of $K$ and its polar body $K^\circ$ minus $\log(|K||K^\circ|)$. We compute its second variation at the ball.
% line 153
Up to the normalisation this is an invariant of Paouris and Werner \cite{PW12}. It is equal to the relative entropy of the cone measures of $K$ and of its polar body $K^\circ$ minus $\log(|K||K^\circ|)$; see Section~\ref{ss:Sfunctional}.
```

**4. (minor) Section 1.3, line 172. False sentence in the outline.** "Both are small if $N$ is close to the axes": the loss is small, the gain need not be. For the uniform measure on round caps of radius $\varepsilon$ around $\pm e_i$, $d=3$, one has $\mathcal I(N)\to\log\pi-1=0.145$ as $\varepsilon\to0$: the information is scale invariant, $a_1$ contains one coordinate of $X_2$ and $X_1\vee X_2$ the other one, and the two coordinates of a uniform point of a disc are dependent. Replacement:
```latex
The loss is small if $N$ is close to the axes. We compare the gain and the loss with the mean distance $\cA$ of $N$ from the axes.
```

**5. (minor) Remark 3.2, line 354.** For the same reason "If $N$ is close to the uniform measure on small caps around the points $\pm b_i$, then $\mathcal I(N)$ is small" is false for round caps, and the example fails for them ($\Delta(N)\to0.145-\Lambda(b)>0$). It is correct for the linear images of the square caps $|\xi_k|\le\varepsilon$. Replace the text from "If $N\in\cM(\R^3)$ is close …" to the end of the bracket by:
```latex
Let $A$ be the linear map with $Ae_i=b_i$, and let $N\in\cM(\R^3)$ be close to the image, under $x\mapsto Ax/|Ax|$, of the uniform measure on the caps $\{|\xi_k|\le\eps,\ k\ne i\}$ around $\pm e_i$, $i=1,2,3$. If $\eps$ is small, then $\cI(N)$ is small, and $\Delta(N)$ is close to $-\Lambda(b_1,b_2,b_3)<0$ by \eqref{eq:gainloss}. Indeed, $\cI$ does not change if the points $X_i$ are replaced by $AX_i/|AX_i|$. So for $\cI(N)$ it is enough to consider the caps around the axes $e_i$ themselves, and there $\Delta$ and $\EE\,\Lambda$ tend to $0$ as $\eps\to0$, because in the limit the two coordinates of $\xi(a_1)/\eps$ are independent and uniform on $[-1,1]$, like those of $X_1$. (For round caps this is not true, and $\cI(N)$ does not tend to $0$.)
```

**6. (minor) End of Section 2, line 303.** "All conditional densities that occur below are bounded": the density of $\ell$ for given $(X_1,a_1)$ in Lemma 3.1 is not; it contains the factor $|a_1\cdot X_1|^{-1}$. The entropies are finite nevertheless. Replacement for the beginning of the paragraph:
```latex
By (a) the densities of $X_1$ and $a_1$, and all conditional densities that occur below, except that of $\ell$ for given $(X_1,a_1)$ in Lemma~\ref{lem:step}, are bounded for $N_T$ in place of $N$ by constants that do not depend on $T$. The exceptional density is a bounded function times $|a_1\cdot X_1|^{-1}$ by (J). The logarithms of $|x\cdot a|$, $|x\wedge y|$ and $|\det|$ are integrable with uniform bounds.
```

**7. (minor) Sheet, "A sufficient inequality", lines 344–345.** $\mu_l$ and the norm are not defined; and "in every dimension" needs the inequality in every dimension. Replacements:
```latex
If moreover \cite{Aba26a} is correct and the inequality holds in this sense for every $d\ge3$, the solutions in every dimension are exactly the linear images of products of segments, origin-symmetric planar bodies and balls.
% after the formula for S(K_t)-S(\Pi K_t):
with $\lambda_l=l(l+d-2)>2d$, $\mu_l=(d-1)r_l$, $|\mu_l|<1$, where $r_l$ is the eigenvalue, on the harmonics of degree $l$, of the mean over great subspheres, and with the $L^2$ norm for the uniform probability measure.
```

**8. (cosmetic) Figure 1.** The lines $a$, $b$ converge upwards, but "to $Z$" stands at their lower ends. Replacement (all incidences recomputed):
```latex
\draw[thick] (-0.88,-1.35)--(-1.14,1.75) node[above]{$b$};
\draw[thick] (1.4,-1.35)--(1.63,1.75) node[above]{$a$};
\coordinate (X) at (-0.947,-0.55);
\coordinate (Xp) at (-1.039,0.55);
\fill (1.473,-0.361) circle (1.6pt);
\fill (1.531,0.423) circle (1.6pt);
\node[below] at (-0.88,-1.35) {\small to $Z$};
\node[below] at (1.4,-1.35) {\small to $Z$};
```

**9. (cosmetic) Section 11(2) and sheet:** the program tests only *zonoids* of revolution ($K=Z(f)$). Write "about $1500$ zonoids of revolution". (My own test with $1600$ general bodies of revolution, $3\le d\le6$, found no violation either.)

**10. (cosmetic) Section 7:** the two limit measures $N_\star$ (line 635) and $N_*$ (line 703) cannot be told apart in print, and $N_j^*$ in Section 8 is a third object. Write for example $\bar N$ for $N_\star$ and $\bar N'$ for $N_*$.

## 3. The points that decide the validity (own derivations)

1. **Identity (1.6).** Rederived. For given $(X_1,a_1)$ the point $X_2$ has its law for given $a_1$; projection along $X_1$ maps $a_1^\perp$ onto $X_1^\perp$ with Jacobian $|a_1\cdot X_1|\,|X_1\wedge X_2|^{-(n-1)}$; the flag $(X_2,a_1)$ gives $\mathrm{Ent}(a_1)-\mathrm{Ent}(X_2)=\mathrm{Ent}(a_1|X_2)-\mathrm{Ent}(X_2|a_1)$; induction with $(N_t)_{t'}=N_{(t,t')}$. All terms $\log|a_i\cdot X_i|$, $\log|X_i\wedge X_n|$ cancel. Theorem 1.2(b) is exact: $\Delta(S_K)=\mathrm{Ent}(\bar V_{\Pi K})-\mathrm{Ent}(\bar V_K)=-\Delta(S_{\Pi K})$, no constant enters.
2. **Proposition 4.3, Step 2 with the weaker (A3)** (read before only by the integrator). $\mathbb E[1-\beta_a(G)]\le\tau^{-1}\mathbb P(X_1\in U,a_1\in[U],(X_2,X_3)\notin G)$ with $G=(U\times W)\cup(W\times U)\cup(W\times W)$, because $(X,a)$ has the density $\tau^{-1}1_U\beta_a(U\times W)$. By Lemma 4.1(b), $(X\vee\pi_\ell)(\mathcal H_X)=\frac12+O(\eta)$; by (4.5) the same for $\pi_a$; lines of $\mathcal H_X$ do not meet $W$, so $\pi_a(U)\ge\frac12-O(\eta)$; and $\pi_a(U)\le\beta_a(U\times W)+\eta\le\frac12+\eta$ by symmetry of $\beta_a$ and $U\cap W=\emptyset$. So $W\times W$ is excluded automatically. The argument is complete.
3. **Step 1, one line for two observers.** Only $d\mathcal B_x/d\mathcal B_{x'}\le(1.1/0.9)^2<2$ is used; correct. **Step 3:** $16+1$ half-open intervals of length $\frac12|D_b|$ cover a closed interval of length $8|D_b|$: $34\eta$; correct. The exchange of $(X,X')$ and $(Y,Y')$ is a symmetry of the law, so (4.4) contradicts itself.
4. **Section 7.3.** The order is: subsequence of (7.2); $T_j$; further subsequence, $N_*$; $m$; then $\theta$, $r(\theta)$, $j$, $\kappa'$; at the end $\varepsilon_j$ by a diagonal choice. No circular dependence: the constant in Lemma 7.3 comes from (7.2) and does not depend on $\theta$. In Lemma 7.4, if at most one label is missing, it is the label 2, and $X_2$ is far; on $G_{12}$ the set $Y_\theta$ shrinks to the four excluded points, on $G_{23}$ one uses $\int\rho'dN_*<\infty$. Correct.
5. **Lemma 6.2, case $k=1$ without far points; Lemma 6.3.** $V_l\le|x\wedge y|\le|x-y|$, $t=|\omega_p|+O(r)$: correct. In (6.6) all exceptional positions have conditional probability $O(u+\mathcal A_j)$; the information is at least $\pi\log(\pi/(e\alpha\alpha'))$ with $\pi\ge c\mathcal A_j$, $\alpha\alpha'\le C\mathcal A_j^2$: correct.
6. **Lemma 7.1.** The constant does not depend on $\theta$ (only the terms $o(\mathcal A_j)$ do). **Lemma 8.1** (Brouwer) and **Lemma 8.2(b)**: $\xi_l(a)=-\xi_1(x_l)+O(\lambda_j^2\mathcal A_j^2)$, so medians $0$ for $N_j$ give (1.8) for $N_j^*$; $\mathcal A_j\asymp\mathcal A_j^*$ uses $\Pi^2K_j=c_jK_j$: correct.
7. **Section 10.** All second-order terms, the kernel $\frac2\pi(1-(x\cdot y)^2)^{-1/2}$, $4\sqrt{3/2}/\pi=1.559>\frac32$, and $R'=\int\log(f^2\hat h^4/f_{\Pi L})\,dm-\int\log(gk^4)\,dm'\to2\sum m_it_i$ (with $k(n_{ij})=z_ip_i(j)/\rho_{ij}$) recomputed: correct.

**Numerical tests (floating point, evidence only).** (1.6): $f=1$, $d=3,4,5$; a zonal density, $d=3$ (difference $0.0035\pm0.0034$); $f=1+6x_1^2$, $d=4$, both informations computed from conditional densities (difference $0.0006\pm0.0016$). Theorem 1.3, $d=3$: nine measures on small caps, $\Delta/\mathcal A$ between $3$ and $10$. Theorem 1.5(c): $d=3,4,5,7$, $l=2,4,6$. Proposition 10.1(c): $l=2,4,6,8$, five digits. Proposition 10.4: 300 random Gaussian cases, no violation. The integrator's program was run: 1499 samples, no violation.

## 4. Sources

*Opened and compared:* Abas 25693580 (Theorems 1, 4, 5, 7, Corollaries 2, 3, 6, Sections 1.5 and 11) and 25693637 (Theorem 1, Corollary 2 and the sentence after it): (Ab1), (Ab2) correct. Fish–Nazarov–Ryabogin–Zvavitch arXiv:1003.4056, p. 2: the quotation is verbatim; the ellipsis stands for "(see [Ga], [K])". Saroglou–Zvavitch arXiv:1511.03381 (Theorem 1.1, Weil's theorem, "more plausible"), Ivaki arXiv:1610.03796 and 1610.07331 (Problems 12.7 and 12.9), Paouris–Werner arXiv:0909.4361 (Propositions 3.5–3.10; (3.25) is the formula used after (10.2); no projection bodies there), Milman–Shabelman–Yehudayoff arXiv:2408.08171, Section 9.2, Böröczky–Lutwak–Yang–Zhang (journal version, Theorem 1.4): correct. Saroglou arXiv:1409.4347: Theorems 1.2, 1.4 and the proof of 1.2; see issue 1. Project texts: Iv1 (Theorems 1, 6, 7, (5.3), Lemma 8.1), Iv2 (Theorem 3), the sheet and `targets/projection-fixed-points-petty/AUDIT.md` for (DS), claim E1 with the addition on convergence: correct. Volume and page numbers of eight journal papers agree with Crossref. The records of the two cited preprints on Petty's conjecture for $d=3$ and for bodies of revolution exist with these titles; the DOI for $d\ge4$ resolves, its page was not accessible to me. The repository of Vázquez is not public (404), as the paper says.

*Not opened:* Weil 1971, Schneider 1987, Lutwak 1993 and 1996, the books of Schneider, Gardner, Cover–Thomas, Schneider–Weil. The constant $\frac12$ in (BP) was checked with the general formula and by total masses.

**Conditional results.** Theorems 1.1, 1.2, 1.3, 1.5(a), (c), Section 10: no preprint is used (checked in the proofs). Corollary 1.4 and Theorem 1.5(b): (Ab1), (Ab2) are named in the statements, in the abstract and on the sheet; (DS) only on the sheet (issue 2).

**Introduction, novelty.** The source asks for all fixed points; the paper says clearly that this stays open (abstract, Section 11). The older results of the project are described correctly; the cube was named as an open case in the earlier version of the sheet. I found no earlier statement on solutions near a cube in the texts above.

**Formal points.** Title page, pdfauthor, acknowledgments sentence, no e-mail address, no undefined reference, no overfull line: in order, paper and sheet (both compiled here). AUDIT.md, INTEGRATION.md: statements and numbers agree with the paper; nothing to correct except "bodies of revolution" (issue 9), also in STATUS.md.

## 5. Optional improvements

1. Theorem 1.2(b): add the reason to the statement: $\Delta(S_K)=\mathrm{Ent}(\bar V_{\Pi K})-\mathrm{Ent}(\bar V_K)$.
2. After Theorem 1.5: the argument of (a) works for every $\mathrm{GL}(d)$-invariant functional; $S$ is a natural choice because of (c).
3. (F) for $n=2$: say "orthogonal maps" (the rotations have two orbits on the flags).
4. Section 1.4, "Solutions near ellipsoids": add "(unrefereed)" to \cite{Aba26b}.
5. Section 1.1: the question is older; the sheet quotes Bourgain–Lindenstrauss (1988) and Weil's problem in the AIM list. One sentence would do.
6. Section 10.4: say that the remark on $w(p)$ and the logarithmic Minkowski inequality is background and not used.
7. Section 10.6: say that $w_i$ is the mass of each of the two bumps at $x_i$ and $-x_i$, and that they are reflections of each other.
