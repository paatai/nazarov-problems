Curated by Paata Ivanisvili

# Paper audit T2_1 (hostile referee 1): N141/N142, "The coefficient problem for Banach spaces whose dual has type 2"

**Verdict: ACCEPT WITH FIXES.** 0 fatal, 0 major, 3 minor (1: a false sentence in the introduction and the abstract; 2, 3: credits), 7 cosmetic. All theorems and all proofs are VALID as printed; no constant changes. Finished 30 December 2026, 12:05 PT. main.tex md5 `5a83b8d0b8708a9cc6ef71195bc308c5`, main.pdf md5 `390101e28f2ccc6f16b3993c33e8cc1f`, commit bbf0e40f6. Started 30 December 2026, 11:43 PT; skeleton written 30 December 2026, 11:43 PT. The report of the second auditor (_2.md) is not opened.

## Table of statements (line of main.tex)

| No. | Statement | Verdict |
|---|---|---|
| Thm 1 (80) | dual condition sufficient if the span Z has type 2, bound C tau c^{-4} | VALID |
| Cor 2 (86) | (a)-(d) equivalent for Z of type 2 | VALID |
| Thm 3 (100) | ellipsoid in K; L(K) <= 72 tau d^{-4} | VALID |
| Cor 4 (110) | L^p, 2 <= p < infinity; convex hull of N pairs | VALID |
| Prop 5 (120) | body with L(K) <= C without good ellipsoids | VALID |
| Thm 6 (132) | maps on the cube with bounded influences | VALID |
| Remark 1.1 (147) | nonreflexive subspaces of L^1(nu;E) contain l^1 | VALID |
| Lemma 2.1 (169) | Gaussian mean >= c^2/6 | VALID |
| Prop 3.1 (200) | quadratic form by duality | VALID |
| Prop 4.1 (242) | form gives solutions, finite and infinite systems | VALID |
| Remarks 6.1, 6.2 (384, 388) | linear maps (Ball), mean maps | VALID |
| Section 1.1, 1.3 | history, credits, comparison | VALID WITH FIX (Issues 1-6) |
| Section 8 | open questions | VALID (wording: Issue 8) |
| Sheets N141, N142 | agreement with the paper | agree; one false sentence on N141 (Issue 1), credits |

## Derivations (what I derived again)

**Proposition 4.1, infinite systems (read by nobody before): no gap.** Order of the choices: eta, r, m_k, D, n_k, then one f_sigma for every k and every sigma in {-1,1}^{I_k} (independent of k_0), then k_0, then s. (1) sum_k |r1_{I_k}| <= |r| + sum_{k>=1} 2^{-k} eta |r|: right. (2) (4.4) is possible, because a_i r_i > 0 for the finitely many i <= m_k; D depends only on rho, |r|. (3) Helly's theorem for x_1,...,x_{n_k}: the functional beta(., w_sigma) has norm <= rho|r1_{I_k}|, and the factor 1+eta is available, because r1_{I_k} is not 0. (4) |E_sigma| <= (1+eta)rho|r| + rho^2|r| <= D: right, for all sigma, k and all choices of n_k. (5) For i in I_l and k >= l: i <= m_l <= n_k, so E_i(s) depends only on the blocks before I_l; so E_i(s) = E_i(s') for the changed index i, and the change of the sign in I_k changes E_l only for l > n_k. (6) Q(s)-Q(s') = 2r_i s_i(sum_{j<>i} beta_ij r_j s_j + z_i + E_i(s)) + sum_{l>n_k} r_l s_l (E_sigma(l)-E_sigma'(l)); the second sum is at most 2D|r1_{(n_k,infinity)}| <= 2 eta a_i r_i. (7) So s_i(z_i + x_i(F_s)) >= (1+eta)a_i - eta a_i. (8) ||F_s|| <= (1+eta)^2 rho|r| <= (1+eta)^3 rho/kappa. (9) Limit: diagonal sequence, dominated sums, F in X, all inequalities closed. X must be complete (it is a Banach space). Finite systems: right.
**Proposition 3.1: no gap.** Compactness (product of the intervals [-||u|| ||w||, ||u|| ||w||]), finite intersections, minimax for a bilinear function on (compact convex) x (simplex), phi finite, subadditive, homogeneous, Hahn-Banach with l(t_q) = phi(t_q), sign of l(-u⊗u), equality of the two Gaussian distributions (zeta⊗zeta is well defined on Z⊗Z), type 2 only for the u_l, ||V|| <= 1 for the y_r, factor 2 from Cauchy-Schwarz: all right. Without the second condition delta^2/tau^2: right.
**Lemma 2.1: no gap.** Contraction step without moduli: sup(A+|t|)+sup(A-|t|) <= sup(A+t)+sup(A-t) is right for one index after another; E S^{1/2} >= p(p+b̄^2)^{-1/2}; numbers: (0.28+0.0441)^{1/2} = 0.56930 < 0.5694, 0.28/0.5694-0.28 = 0.2117, (pi/2)^{1/2}/6 = 0.20889.
**Section 5: no gap.** Real: 72 tau c^{-4}. Complex: x -> Re x is an isometry onto (X_R)*, type 2 with real Gaussian variables passes to real subspaces, constant 2c/pi, 72(pi/2)^4 = 438.4. Corollary 2: (c)=>(d) for complex scalars uses Prop. 3.1 for the real space Z and V on real sequences: right; R~u = Ru - iR(iu) is complex-linear, ||R~|| <= 2^{1/2}||R||; (d)=>(a): right.

**Section 6: no gap in the proofs.** Setting X = span K, h_K, (6.1): right (every ellipsoid is E_P with P = AA^T; h determines the set). L(K) <= d(E)^{-2}: Prop. 4.1 with rho = 1, compactness, form well defined. Theorem 3: delta = d^2/6, d(E_P) >= delta/tau; (b) 72 tau d^{-4}. Corollary 4: (E|g|^p)^{1/p} <= (p-1)^{1/2} for p >= 2, triangle inequality in L^{p/2}; maximum of 2N Gaussian variables. Proposition 5: 2/pi with Szarek's constant and concavity; Fejer kernel, coordinates of G_theta, mean over theta (mixed terms vanish), sum = N(2N+1)/(6(N+1)), 2(2N+1) >= 3(N+1) for N >= 1, d(E)^2 <= 8/N = 16/m: right (N = 1: equality 0.5 = N/2). The claim after the proof: right. Remark 6.1: T(B^m) in (kappa tau)^{-1}K, (kappa tau)^{-1} <= 72 tau d^{-4}; the change of the normalization in Ball's theorem: right. Remark 6.2: right (simplex {b >= 0, sum a_j b_j = 1} compact because a_j > 0; 1 <= |a||b| = |b|; the factor (pi/2)^{1/2} >= 1 is dropped).
**Section 7: no gap.** (a) order from the end, Lambda_{l'}(A+l) <= Lambda_{l'}(A)(1+I_{l'l}), x_l <= prod(1+I_li) <= e^r, later steps change H_l by at most sum I_li e^{-r}x_i. (b) boundary |t_j| = 1: t_j dTheta/dt_j >= 0 gives alpha <= sum_i |D_ij| <= Gamma/2; interior: second derivative 1/eps - alpha > 0 with D_jj = 1. V(t) in lambda K also if K is not closed. Tests (`tests.py`, 300 random maps, m <= 5, Gamma up to 14): min |v_i|e^r = 1.0000, min |v_i|/eps at the maximum of Theta = 1.010. Lemma 2.1 on random bodies: smallest quotient 1.06, claimed 0.209.
**Remark 1.1: no gap** (Eberlein-Smulian; Dunford's theorem for reflexive E; disjoint sets A_n = B_n minus the later B_k; Rosenthal's lemma; the estimate).

## Issues

### Issue 1 (minor, FALSE sentence). Section 1.2, line 118; the same in the abstract, line 43, and on sheet N141, line 217
"(a) of Theorem 3 is not true for all bodies with the dual condition": Theorem 3(a) has no hypothesis on the type and is true for ALL K with d(K) > 0, because tau(h_K) is always finite. Also every such K contains ellipsoids with d(E) > 0 (P = (1/N) sum u_k u_k^T for finitely many u_k in K). What Proposition 5 shows is that no bound c' = c'(c) is possible without tau. Line 118, replace the sentence by
```latex
The next result shows that the type~$2$ constant cannot be omitted in (a) of Theorem~\ref{t:ell}: the condition $d(K)\ge c$ alone does not give an ellipsoid $\cE\subset K$ with $d(\cE)\ge c'$, where $c'>0$ depends only on $c$. This is so even for bodies for which $L(K)$ is bounded.
```
Abstract, line 43, replace "We show by an example that not all bodies with the dual condition contain such ellipsoids." by
```latex
We show by an example that without the hypothesis on the type this is not true with constants that do not depend on the dimension.
```

### Issue 2 (minor, credit). Section 1.3, line 155: the closest published result is missing
M. Rudelson and R. Vershynin, Ann. of Math. 164 (2006), Theorem 1.5 = Corollary 7.8 (opened, arXiv:math/0404192): if T: l_2^n -> X, X of type 2 and l(T) >= n^{1/2}, then ||Tx|| >= alpha T_2(X)^{-1}|x| on R^sigma for some sigma with |sigma| >= alpha^2 n/||T||^2, alpha = c log^{-3/2}(2||T||). This has exactly the hypothesis of the paper (Lemma 2.1 plus type 2 of the space that contains the x_j) and is stronger than the quoted [STV, Theorem 7] for p = 2 (l_2 norm in place of weak l_2). It solves the coefficient problem, even with prescribed values, on a set of indices of proportional size. New in Theorem 1 is: all indices, all weights. Replace the sentence "Schechtman, Tomczak-Jaegermann and Vershynin ... of proportional size." by
```latex
Under this hypothesis the problem was solved for a set of indices of proportional size. Let $\K=\R$ and $J=\{1,\dots,m\}$. By Lemma~\ref{l:gauss} below, for equal weights, the operator $T\colon\ell^2_m\to Z$, $Te_j=6c^{-2}x_j$, satisfies $\E\|\sum_jg_jTe_j\|\ge m^{1/2}$. So by a theorem of Rudelson and Vershynin on operators into spaces of type~$2$ \cite[Theorem~1.5]{RV} there is a set $\sigma\subset J$ of at least $c_1m$ indices with $\|\sum_{j\in\sigma}y_jx_j\|\ge c_1|y|$ for all $y\in\R^\sigma$, where $c_1>0$ depends only on $c$ and $\tau(Z)$. Hence for $|a|\le1$ there is even $F\in X$ with $x_j(F)=a_j$ for all $j\in\sigma$ and $\|F\|\le2/c_1$. An earlier theorem of this kind, for spaces of type~$p$ and with the norm of weak $\ell_p$, is due to Schechtman, Tomczak-Jaegermann and Vershynin \cite[Theorem~7]{STV}.
```
```latex
\bibitem{RV}
M.~Rudelson, R.~Vershynin, \emph{Combinatorics of random processes and sections of convex bodies}, Ann. of Math. (2) \textbf{164} (2006), no.~2, 603--648.
```

### Issue 3 (minor, credit). Section 1.3, line 155: Theorem 3(a) is a combination of known facts
"bounds for 2-summing norms by Gaussian averages in spaces of type 2 are classical" has no reference and does not say how much is classical. N. Tomczak-Jaegermann's book (opened), Theorem 12.2(i), p = 2: l(w) <= T_2(X) pi_2(w*) for w: l_2^n -> X. By the definition of pi_2, sup{sum_j q_j beta(x_j,x_j): beta <= ||.||^2} = pi_2(u*)^2 for ue_j = q_j^{1/2}x_j; so the last statement of Proposition 3.1 is this theorem plus the minimax theorem (the Hahn-Banach step is Pietsch's domination theorem). New are the second condition in (3.2), the use for the coefficient problem, and Lemma 2.1 as the way to the hypothesis. Replace the last two sentences of the paragraph ("The tools, ... search was made.") by
```latex
The tools, Gaussian averages, a minimax argument for quadratic forms and Bang's choice of signs, are standard. The last statement of Proposition~\ref{p:form}, and so Theorem~\ref{t:ell}(a), is a combination of Lemma~\ref{l:gauss} with known facts. Let $u\colon\ell^2_m\to Z$ be linear. By the definition of the $2$-summing norm, $\pi_2(u^*)^2$ is the supremum of $\sum_j\beta(ue_j,ue_j)$ over all positive forms $\beta$ of finite rank on $Z$ with $\beta(w,w)\le\|w\|^2$, and $\E\|\sum_jg_jue_j\|\le\tau(Z)\,\pi_2(u^*)$; see \cite[Theorem~12.2(i)]{TJ}, where second moments are used. One takes $ue_j=q_j^{1/2}x_j$ and applies the minimax theorem. We give a complete proof, because we also need the second condition in \eqref{eq:form}. As far as we know, Theorems~\ref{t:main} and~\ref{t:infl} and the use of Theorem~\ref{t:ell}(a) for the coefficient problem are new; only a short search was made.
```
```latex
\bibitem{TJ}
N.~Tomczak-Jaegermann, \emph{Banach--Mazur distances and finite-dimensional operator ideals}, Pitman Monographs and Surveys in Pure and Applied Mathematics \textbf{38}, Longman Scientific \& Technical, Harlow, 1989.
```

### Issue 4 (cosmetic, credit). Section 4, last paragraph, line 315
The difficulty "element of X, not only of X**" for infinite systems was first solved by Nazarov for C(T), [Na, Part 3], by a weighted sum of functionals (read in the author's text). After "\cite[Section~3]{Ball}." add
```latex
For $X=C(T)$ Nazarov \cite[Part~3]{Na} overcomes the same difficulty in another way, by a weighted sum of functionals.
```

### Issue 5 (cosmetic). Section 1.3, line 142: the list "were known in the following cases" is not complete
Missing are U(T) and the spaces that approximate the bounded functions, and H^infinity and the disc algebra (final papers of the project). After "of spaces of vector-valued functions \cite{MM}." add
```latex
For Bessel systems in $L^2$ it is also true for the space of uniformly convergent Fourier series and for other spaces in which the bounded functions can be approximated \cite[Corollary~4]{CPU}, and for $H^\infty$ and the disc algebra \cite{HI}.
```
```latex
\bibitem{HI}
Curated by Paata Ivanisvili, \emph{On the largeness of $H^\infty$ in $H^2$: an answer to a question of Nazarov}, companion preprint, version~2.1, 2026.
```

### Issue 6 (cosmetic). Section 1.3, line 146: "Such spaces are not in the classes above"
The classes are conditions on Z, not on X, and nothing is said about the lattices and C*-algebras of [MM] (true: there Z embeds into a space of cotype 2). Replace the text from "Such spaces are not" to "It does not embed" by
```latex
If the span $Z$ of a system in $X^*$ is not reflexive, then $Z$ is not in the classes above: UMD spaces and $2$-uniformly convex spaces are reflexive, and a nonreflexive space of type~$2$ does not embed into a space of cotype~$2$ by the theorem of Kwapie\'n. This excludes the subspaces of $L^1$, the $2$-uniformly PL-convex spaces, which have cotype~$2$, as one sees by iterating the definition, and the lattices and $C^*$-algebras of \cite{MM}, for which $Z$ embeds into a space of cotype~$2$. A nonreflexive space of type~$2$ does not embed
```

### Issues 7-10 (cosmetic)
7. Line 124, "the coefficients of the bounded functions" is a linear space; write "the coefficients of the functions $f$ with $\|f\|_\infty\le1$".
8. Line 432, "(3) Are the hypotheses on the influences in Theorem 6 necessary? That is, is there": the second sentence asks the opposite. Write "(3) Can the hypotheses on the influences in Theorem~\ref{t:infl} be omitted? That is, is there".
9. Abstract, line 44: in Theorem 6(b) the influences are divided by a_i. Write "if the influence of each sign on the other coordinates, relative to the numbers $a_i$, is bounded in $\ell^1$".
10. Line 189: the inequality without moduli and without a factor is not the statement of [LT, Theorem 4.12] (moduli of the sums, factor 1/2) but the main step of its proof (from memory, the book was not opened; the paper proves the inequality itself). Write "(This is the main step in the proof of the contraction principle \cite[Theorem~4.12]{LT}.)"

## Sheets N141 and N142 (same commit)
The new items agree with the paper; statements, constants (delta = c^2/41 from (xiii), 1/(tau kappa) = 2 tau/delta^2) and proofs are correct; N142 (vii), (xii) and "What a counterexample must look like": correct (Corollary 2, (d) => (a), holds for all Z). Corrections for N141:
(a) line 217, "Not all bodies with $d(K)\ge c$ contain such ellipsoids: if" (FALSE as in Issue 1): "The condition $d(K)\ge c$ alone does not give an ellipsoid $\mathcal E\subset K$ with $d(\mathcal E)\ge c'$, where $c'>0$ depends only on $c$: if". The same sentence is in the text for `catalog/openness/E1_uncertainty.md` (INTEGRATION.md, line 22): add "with constants independent of the dimension".
(b) line 253, after "Bang's choice of signs.": "Without the last property the form $\beta$ comes from the inequality $\ell(u)\le\tau\pi_2(u^*)$ for operators $u$ from a Hilbert space into a space of type~$2$ (N.~Tomczak-Jaegermann, \emph{Banach--Mazur distances and finite-dimensional operator ideals}, 1989, Theorem~12.2) and the minimax theorem."
(c) line 253, "A related theorem, with a proportional set ... \cite[Theorem~7]{STV}.": "On a set of indices of proportional size, and there even with prescribed values, the problem was solved by a theorem of M.~Rudelson and R.~Vershynin (Ann.\ of Math.\ \textbf{164} (2006), 603--648, Theorem~1.5) on operators into spaces of type~$2$; an earlier version is \cite[Theorem~7]{STV}."
(d) After the merge: N141, line 425, and N142, line 195, "is proved in the paper named below": add "and was checked in the two audits of that paper"; N141, line 439, and N142, line 208, "draft, paper audit pending": to be changed.

## Optional improvements (in the script, option `--optional`)
O1. An example that Z need not be reflexive under (1.1), (1.3) (after Issue 6): "There are such systems with \eqref{eq:B} and \eqref{eq:D}: let $Z_0$ be separable, let $(w_k)$ be a dense sequence in its unit ball, let $X$ be the $\ell^2$-sum of $Z_0^*$ and $\ell^2$, and let $x_{2k-1}(f,h)=2^{-k-1}f(w_k)+\frac12h_k$ and $x_{2k}(f,h)=2^{-k-1}f(w_k)-\frac12h_k$. Then $c=\frac12$, and $Z$ is the $\ell^2$-sum of $Z_0$ and $\ell^2$."
O2. Proposition 5 with a number (line 373): "gives $L(K)\le5\beta^{-2}<7$, where $\beta=\min_j\|\psi_j\|_1=2\sqrt2/\pi$."
O3. Line 404, after "$\le e^r$ for all $l$.": "(By the inequality between the arithmetic and the geometric mean one can replace $e^r$ by $(1+\frac r{m-1})^{m-1}$ here and in the theorem, if $m\ge2$.)"

## Quoted results
Opened and compared: Nazarov (author's English text: conjecture, "a lot of people now (me among them) believe that it is false", the finite subsystems, Part 2 with 5 beta^{-2}, Part 3), Ball 1991 (Theorem 8, Section 3), MathOverflow 22587 (type 2 of the space in which the solution lies: right), [STV, Theorem 7], Rudelson-Vershynin, Tomczak-Jaegermann Section 12, Lust-Piquard 1997 (no type condition), [CPU, Theorem 5, Proposition 5.2: 3 Lambda/kappa = 12/kappa with M = 1, Lambda = 4], [CPR, Theorem 2], [MM, Theorem 1, Corollary 4, Proposition 6, Lemma 2.1]: all quoted correctly. Not opened: [dLKK], [DU], [Ja], [Kw], [LT], [Pi], [Ro], [Sz]; their data agree with Crossref, and the statements are the standard ones.
*Is the result known?* I found no earlier form of Theorem 1 or Theorem 6 (searches for coefficient problem, plank, Bang with type 2, cotype 2, 2-summing). Known are the parts named in Issues 2, 3. *Lunin; Kashin-Saakyan:* they are not named in the paper or on the two sheets. Lunin's theorem (selection of rows) is not used, no credit is needed. Kashin-Saakyan, Orthogonal Series, Chapter 9, treats C and orthonormal systems bounded in L^p, p > 2 (second-hand, I did not see the book); the history before Nazarov is in [CPU, Section 1], a reference to it is enough.

## Formal points and tests
First page, pdfauthor, acknowledgment sentence: right; no other product names, no e-mail addresses, no undefined references, all 16 entries cited, 10 pages. `check_paper.py` gives the printed output. `n142_AUDIT_paper_T2_1_code/`: `tests.py` with `logs.txt`; `apply_corrections.py` applies Issues 1-10 (option: O1-O3) to a copy of main.tex; both copies compile without errors, undefined references or overfull boxes (11 pages). The paper was not changed.
## Log
- 30 December 2026, 11:43 PT: paper and STATUS.md read once; skeleton.
- 11:46 PT: Sections 2, 3, 4, 5 derived again, no gap.
- 11:54 PT: Sections 6, 7 and Remark 1.1 derived again, no gap; program tests.py; companion papers and changes of the sheets read.
- 11:57 PT: sources opened: Nazarov (author's English text), Ball 1991, STV, MathOverflow 22587, Lust-Piquard 1997, Rudelson-Vershynin 2006; draft list of issues.
- 12:04 PT: Issues 1-3 written; Tomczak-Jaegermann, Theorem 12.2, read in the book.
- 12:05 PT: Issues 4-10, sheets, sources, tests; corrections compiled in a copy; report finished. The report _2.md was not opened.
