Curated by Paata Ivanisvili

# N108 — paper audit 2 of "Entropy of random simplices and fixed points of the projection body operator near a cube"

**VERDICT: ACCEPT WITH FIXES.** Fatal: 0. Major: 1 (issue 1; on the sheet issue 9). Minor: 4 (issues 2, 3, 4, 10). Cosmetic: 6 (issues 5–8, 11, 13).

- main.tex: md5 3e20cc2df676b3abc77405e4e7c9915b. main.pdf: md5 92338d1e3bcf9c6aa377aaff93066889; a new build gives the same text, 26 pages, no undefined references.
- Sheet problem.tex: md5 46b919fc77558815aa59a2a020ec76c4 (new build: 15 pages, no undefined references).
- code/test_monotone_revolution.py: md5 47b4cc6059ba1abc81e6b843bbfa0cd3.
- Started 29 December 2026, 17:57 PT; finished 29 December 2026, 19:02 PT. The report of auditor 1 was not read.
- Own programs: EX/n108_code_audit2/ (evidence only, floating point).

**Summary.** Theorems 1.1, 1.2, 1.3, Corollary 1.4 (as a conditional statement) and Theorem 1.5 are correct, and the proofs in the text are complete. The parts that only the integrator had read (Proposition 4.3 with the weaker (A3), Section 7.3, Remark 3.2) are correct. The paper claims no answer to the question of the source; it excludes solutions with a positive continuous density near the cube (d >= 3) and near prisms (d = 3), and says so.

The major issue concerns no theorem, but the text around Theorem 1.5: the inequality S(Pi K) <= S(K) is printed as open "for all K" (Sections 1.2 and 11(2), sheet), with numerical support. **It is false for general K**, in every dimension d >= 3, in every neighbourhood of every body that is not a solution, and also for zonoids. For solutions it stays open. Proof, numbers and replacement texts: issue 1.

## 1. Table of statements

| Statement | What I did | Result |
|---|---|---|
| Quotation of the source, Section 1.1 | compared with the TeX source of arXiv:1003.4056; Pi K = TK implies Pi^2 K = \|det T\| K rederived (equality in Minkowski's inequality) | VALID |
| Theorem 1.1 (cube, d >= 3; prisms, d = 3) | proof followed from the end to the beginning | VALID |
| Theorem 1.2(a), Lemma 3.1 | all entropies, Jacobians and exponents rederived; own numerical test (d = 3, three densities): Delta = 0.0076, 0.1148, 0.2096 against I - E Lambda = 0.0087, 0.1173, 0.2162 (Monte Carlo error up to 0.01) | VALID |
| Theorem 1.2(b), Lemma 2.1 | laws of X_1 and a_1 for S_K and S_{Pi K}; no constant enters | VALID |
| Theorem 1.3 | see Section 2 of this report; own test in the thin limit (heights -> 0, Gaussian shapes, parallelogram-like base with parameter delta): smallest Delta/delta found by minimising over the shapes: 0.49, 0.84, 1.20, 1.41, 1.65 for delta = 0.1, 0.03, 0.01, 0.003, 0.001, so positive and growing like log(1/delta) | VALID |
| Corollary 1.4(a), (b), (c) | logic, induction, bounded matrices A_j, factors without segment summand; Saroglou's Theorem 1.2 opened | VALID as a conditional statement; (c) for d >= 4 also needs (DS): issue 3 |
| Theorem 1.5(a), (b) | product formula and both constants recomputed | VALID (see issue 1 for the text around it) |
| Theorem 1.5(c), (10.3) | recomputed; the integrator's program confirms it for d = 3, 4, 6, l = 2, 4, 6 | VALID |
| (E1)–(E3), (J), (F), (BP) | constant 1/2 in (BP) rederived in all dimensions | VALID |
| Lemma 2.2 | quotient formula, law of the projected simplex | VALID |
| Paragraph after Lemma 2.2 | one of the densities is not bounded | VALID WITH FIX (issue 2) |
| (3.2)–(3.4), Remark 3.2 | recomputed; Lambda(b) = h^3 + 3h^4/2 + O(h^5); Delta -> 0 for uniform caps at the axes checked | VALID |
| Lemma 4.1, Lemma 4.2 | recomputed; random test with 4*10^5 configurations for each of three eps: det in [0.950, 1.050], dt*/dt in [0.906, 1.103] | VALID |
| Proposition 4.3, Remark 4.4 | every step rederived, see Section 2 | VALID |
| Proposition 5.1 | sets G_j, M_j, (5.1), (A1)–(A3) | VALID |
| Lemma 6.1, Lemma 6.2, (6.4) | all cases; (6.4) and (3.2) also numerically, d = 3,...,6 (error 10^-13) | VALID |
| Lemma 6.3, Corollary 6.4 | both events have conditional probability O(A_j); order of h, kappa, kappa_1, j; M_eps, eps_1 | VALID |
| Lemma 7.1, (7.2) | constant independent of theta; choice of the pair and of the subsequence | VALID |
| (7.3)–(7.5), Lemmas 7.2, 7.3, 7.4, end of the proof | see Section 2 | VALID |
| Lemma 8.1 (Brouwer), Lemma 8.2, (8.2) | constants 2^{d-1}, 2^{d(d-1)}; one linear map centres both bodies; A_j ~ A_j^* uses the equation | VALID |
| (10.1), (10.2), formulas with Omega and as_p | recomputed, compared with Proposition 3.7 of arXiv:0909.4361 | VALID |
| Proposition 10.1(a), (b), (c) | recomputed; (c) also symbolically; coefficients 0, 1813/9216, 38727/131072 for l = 2, 4, 6 | VALID |
| Proposition 10.2(a), (b), (c) | recomputed, equality cases included | VALID |
| Proposition 10.3 | recomputed: Loewner position, kernel, 2(2/pi)sqrt(3/2) = 1.559 | VALID |
| Section 10.6: formal leading term 2 sum m_i t_i | own derivation with all constants, among them -2 log 2 | VALID as a formal statement |
| Proposition 10.4 | recomputed; equality for n = 3 and product shapes | VALID |
| Section 11(2), second question | answered here: no | issue 1 |

## 2. The points of STATUS.md, own derivations

1. *Proposition 4.3, Step 2, with W x W allowed in (A3).* Let beta_a be symmetric with beta_a(UxW or WxU or WxW) >= 1-eta. Then pi_a(U) = beta_a(UxW) + beta_a(Ux(complement of W)) <= 1/2 + eta, because UxW and WxU are disjoint and have equal mass. For typical (X, a, l) the pictures of a and l from X are eta-close; a line through X that meets V does not meet W (Lemma 4.1(b)), so the picture of l gives the mass 1/2 + O(eta) to H_X, and the points of a in W give nothing to H_X. Hence pi_a(U) >= 1/2 - O(eta). So the mass of WxW is O(eta), without any hypothesis on it. Correct.
2. *Step 1, one line for both observers.* (X', Y, Z, l') has the law of (X, Y, Z, l), and the law of l for given (X, X', Y, Y', Z) is at most (1.1/0.9)^2 < 2 times that of l'. Only this upper bound is used. Correct.
3. *Step 3.* 8|D_b| needs 16 half-open intervals of length |D_b|/2, 17 for a closed interval: 34 eta. The comparison of q with the law of t(Y) uses beta_a(Ux(complement of W)) <= eta and pi_a(U) >= 1/2 - O(eta). l is independent of (Y, Y') for given (X, X', Z, a, b), so the bound on q holds for typical (Z, a, b, X, X'). Correct.
4. *Section 7.3.* The order is: subsequence with vague limit N_*; m with four N_*-null points on G_12; theta; r(theta); kappa'; then j; last eps_j. On G_12 the set Y_theta shrinks to |y_2| = m|y_1|; on G_13 y_2 = 0; on G_23 |y_2| <= rho' <= 8 theta and int rho' dN_* < infinity, also if N_* has infinite mass near the axes. So P(X_theta)/A_j -> 0, and tau_j >= cA_j with c independent of theta (Lemma 7.3 uses (7.2) and m > 1). (A1)-(A3) follow for N_j'. Correct.
5. *Lemma 6.2, k = 1 without far points.* The terms of x and y in (3.2) are <= 0, the other d-2 terms are log(V_l/|det|) with V_l <= |x-y|; zeta <= (d-2)|x-y| t log(1/t). Correct. *Lemma 6.3:* (6.6) holds for X_1 in B_i^u with C(u + A_j); all three exceptional cases checked.
6. *Lemma 7.1.* In both parts the constant depends on r_*, w_i, d only; theta enters through o(A_j). *Lemma 7.2:* J_l(x_l) <= eta_j A_j is used exactly for the vectors x near e_l with |q_j omega| > h_2; r_j <= r gives the inclusion of the sets. Correct.
7. *Lemma 8.2(b).* xi_l(a) = -xi_1(x_l) + O(lambda_j^2 A_j^2), and lambda_j^2 A_j^2 <= C lambda_j^2 A_j A_j^*; the medians 0 of N_j give 1/2 - o(1) >= 0.4 for N_j^*. Correct.
8. *Corollary 1.4.* (a): (Ab1) + Theorem 1.1 in the dimensions 3,...,d. (b): (Ab1) twice, Theorem 1.1, Saroglou's Theorem 1.2. (c): d = 3: (a) and Theorem 7 of [Iv1]; d >= 4: (a), (DS), (Ab2). (DS) in the paper agrees with the sheet (eleventh pass) and with claim E1 of targets/projection-fixed-points-petty/AUDIT.md (audited and reconstructed).
9. *Credits.* The second inequality of Proposition 10.2(a) is Theorem 6 of [Iv1] with K = E, N = K. Correct.

## 3. Issues of the paper

### Issue 1 — MAJOR (a question printed as open has a short negative answer; no theorem and no proof is affected)
*Places:* abstract (line 59), text after Theorem 1.5 (line 169), Section 10.6 (line 1052), Section 11(2) (line 1091); sheet, lines 344–345 and 387; STATUS.md; AUDIT.md, row "Claim 1"; hypothesis (H_d) of constructor_A.md.

*What is wrong.* "We do not know whether it holds in general, neither for all K in K_+^d nor for all solutions"; "Does it hold for all K in K_+^d? In a numerical experiment ... no violation was found"; sheet: "The inequality is open, for solutions and for general K". For general K the inequality S(Pi K) <= S(K) is false.

*Reason in one line.* If S_K has a bump of width eps at +-x_1, then S(K) = (d-1) q log(1/eps) + ..., q the cone-volume mass of K at +-x_1, and S(Pi K) = (d-1) m log(1/eps) + ..., m the probability of a vertex at +-x_1 for N = S_K. Here q/m = [h_K(x_1)/|K|] / [h_{Pi^2 K}(x_1)/|Pi K|]. This quotient is 1 for all x_1 only for solutions, and its reciprocal has the mean 1 for the cone-volume measure of K; so for every other body it is smaller than 1 somewhere. The complete proof is in the remark below.

*Numbers* (own programs, d = 3, bodies of revolution, one-dimensional quadrature; checked against the integrator's spectral program for eps = 0.3 and 0.15).
 - f_K = 0.05 + (1-t^2)^4 plus polar bumps of mass 1: q = 0.21347, m = 0.22075. S(K)-S(Pi K) = +0.1464, +0.0800, +0.0465, +0.0130, **-0.0205, -0.0540**, -0.1210 for eps = 1e-3, 1e-5, 1e-6, 1e-7, 1e-8, 1e-9, 1e-11. Slope per unit of log(1/eps): -0.01455, predicted 2(q-m) = -0.01455.
 - *Zonoids are no exception.* K = Z(f_0), f_0 = 0.05 + t^2 plus an equatorial band of fixed mass and width eps, f_0 > 0: S(K)-S(Pi K) = +0.158, +0.069, +0.0361, +0.0031, **-0.0298, -0.0628** for eps = 1e-3, 1e-6, 1e-7, 1e-8, 1e-9, 1e-10. This is the class of the numerical experiment of the paper: its 1499 bodies are zonoids with positive generating density (the paper says "bodies of revolution"), and it contained no very narrow bumps.
 - *How narrow?* Formal leading term for Gaussian bumps at the facet normals of a symmetric polytope: S(K)-S(Pi K) = F_0 - 2 log(r) sum_i (m_i-q_i)^+, r = quotient of the widths of the bumps with q_i > m_i and with q_i < m_i. For the cube F_0 = 0 and m = q. Among 2500 random polytopes with 4 to 6 pairs of facets and after a local search the smallest r that gives the sign change is about 23 (four pairs of facets; poly_ratio.py). For bodies of revolution much more is needed, as the numbers above show.

*Consequence for the text.* The hypothesis of Theorem 1.5(a) for solutions is equivalent to its conclusion (Section 11(2) says this). A route through an inequality for all K must use another functional, for example R (Section 10.3); see improvement 1.

(1a) Abstract, line 59, last part. Replace
```latex
With a second preprint of Abas the solutions in $\R^d$ that are not linear images of products of segments, planar bodies and balls, if there are any, form a compact set modulo linear maps. We also show that every solution with a positive continuous density is an ellipsoid if the operator $\Pi$ does not increase an affine invariant of Paouris and Werner, the relative entropy of the cone measures of $K$ and its polar body, and decreases it unless $K$ is an ellipsoid. We compute the second variation of this invariant at the ball. For $d=3$ we give an equivalent form of the inequality for solutions, and necessary conditions for solutions. The inequality is open, and so is the question whether every solution with positive curvature is an ellipsoid.
```
by
```latex
With a second preprint of Abas and, for $d\ge4$, a theorem on direct sums from the records of this project, the solutions in $\R^d$ that are not linear images of products of segments, planar bodies and balls, if there are any, form a compact set modulo linear maps. We also consider an affine invariant of Paouris and Werner, the relative entropy of the cone measures of $K$ and its polar body $K^\circ$ minus $\log(|K||K^\circ|)$. If $\Pi$ does not increase it for the solutions with a positive continuous density, and decreases it unless $K$ is an ellipsoid, then all these solutions are ellipsoids. We compute the second variation of the invariant at the ball. For $d=3$ we give an equivalent form of the inequality for solutions, and necessary conditions for solutions. For solutions the inequality is open, and so is the question whether every solution with positive curvature is an ellipsoid. For general convex bodies the inequality is false.
```
(1b) Line 169. Replace
```latex
\emph{We do not know whether it holds in general}, neither for all $K\in\cK_+^d$ nor for all solutions.
```
by
```latex
For general $K\in\cK_+^d$ it is false, also close to the ball; see Remark~\ref{rem:false}. \emph{We do not know whether it holds for all solutions.}
```
(1c) New remark, after the proof of Theorem 1.5(b), line 885 (compiled; the paper then has 27 pages).
```latex
\begin{remark}\label{rem:false}
For general $K\in\cK_+^d$, $d\ge3$, the inequality $S(\Pi K)\le S(K)$ is false: \emph{if $K_0\in\cK_+^d$ is not a solution, then there are bodies $K\in\cK_+^d$ arbitrarily close to $K_0$ with $S(\Pi K)>S(K)$.} By the symmetry used in the proof of Lemma~\ref{lem:laws}(c) the functions $h_{K_0}/|K_0|$ and $h_{\Pi^2K_0}/|\Pi K_0|$ have the same integral $d$ with respect to $S_{K_0}$, and they are different. So there is $x_1\in\bS^{d-1}$ with $h_{\Pi^2K_0}(x_1)/|\Pi K_0|>h_{K_0}(x_1)/|K_0|$. For small $w>0$ let $K_w$ be the body with $S_{K_w}=S_{K_0}+w(\delta_{x_1}+\delta_{-x_1})$. It is close to $K_0$, so the last inequality holds for $K_w$ in place of $K_0$, too. We fix $w$ and put
\[
q=\Vb_{K_w}(\{x_1,-x_1\})=\frac{2w\,h_{K_w}(x_1)}{d\,|K_w|},\qquad m=\frac{2w\,h_{\Pi^2K_w}(x_1)}{d\,|\Pi K_w|},\qquad\text{so }q<m .
\]
For small $\eps>0$ let $K^\eps\in\cK_+^d$ be the body with $f_{K^\eps}=f_{K_0}+w\,b_\eps$, where $b_\eps\ge0$ is continuous and even, vanishes at all points at distance more than $\eps$ from $\{x_1,-x_1\}$, has the integral $1$ near $x_1$ and near $-x_1$, and satisfies $b_\eps\le C\eps^{1-d}$. Then $K^\eps\to K_w$ as $\eps\to0$. The constants $C$ and $c>0$ do not depend on $\eps$. Since $\log f_{K^\eps}\le(d-1)\log\frac1\eps+C$ near $\pm x_1$ and $\log f_{K^\eps}\le C$ elsewhere, we have $S(K^\eps)\le((d-1)q+o(1))\log\frac1\eps+C$. For $N=S_{K^\eps}$ the probability that $X_1$ is within $\eps$ of $\pm x_1$ tends to $m$ by Lemma~\ref{lem:laws}(b), and the probability that two vertices are there tends to $0$. So with probability $(d-1)m+o(1)$ one of the points $X_2,\dots,X_d$ is there, and then $|a_1\cdot x_1|\le\eps$. The set of all $a$ with $|a\cdot x_1|\le\eps$ has a surface measure at most $C\eps$. The law of $a_1$ is $\Vb_{\Pi K^\eps}$; its density is $f_{\Pi K^\eps}$ times a factor between $c$ and $C$, and $f_{\Pi K^\eps}\ge c$. So Jensen's inequality on this set gives $S(\Pi K^\eps)\ge((d-1)m-o(1))\log\frac1\eps-C$. Hence $S(K^\eps)-S(\Pi K^\eps)\to-\infty$. For a solution $q=m$, and the argument does not apply.
\end{remark}
```
(1d) Section 10.6, line 1052. Replace
```latex
Near the ball the inequality $S(\Pi K)\le S(K)$ is governed by the spectrum of the operator $\mathsf R$. At the opposite end, for densities that consist of narrow bumps, it has a different nature. We describe this for $d=3$ and for the quantity
```
by
```latex
At the ball the second variation of $S(K)-S(\Pi K)$ is governed by the spectrum of the operator $\mathsf R$. For densities with narrow bumps the inequality $S(\Pi K)\le S(K)$ is false in general, by Remark~\ref{rem:false}. The functional $R$ agrees with $S(K)-S(\Pi K)$ for solutions only. We describe for $d=3$ how the following larger quantity behaves for narrow bumps:
```
(1e) Section 11(2), line 1091. Replace
```latex
Does it hold for all $K\in\cK_+^d$? In a numerical experiment with about $1500$ bodies of revolution for $3\le d\le8$ no violation was found. The computation used floating-point arithmetic without error bounds; it is no proof, and nothing in this paper depends on it.
```
by
```latex
For general $K\in\cK_+^d$ it does not hold; see Remark~\ref{rem:false}. So a proof has to use the equation. (In a numerical experiment with about $1500$ zonoids of revolution with positive generating densities, $3\le d\le8$, no violation was found; it contained no densities with very narrow bumps.)
```

### Issue 2 — minor. Finite entropies: a false boundedness statement
*Place:* Section 2, paragraph after Lemma 2.2, line 304. "All conditional densities that occur below are bounded" is false: the density of l = P X_2/|P X_2| for given (X_1, a_1), which is used in Lemma 3.1, is the density of X_2 for given a_1 times |X_1 ^ X_2|^{n-1}/|a_1 . X_1|, and this is unbounded as a_1 . X_1 -> 0 (for n = 3 it is of order 1/|a_1 . X_1|). The entropies are finite all the same.
Replace
```latex
By (a) the densities of $X_1$ and $a_1$, and all conditional densities that occur below, are bounded for $N_T$ in place of $N$ by constants that do not depend on $T$, and the logarithms of $|x\cdot a|$, $|x\wedge y|$ and $|\det|$ are integrable with uniform bounds. So all entropies below are finite, and all expectations with respect to $T$ exist.
```
by
```latex
Let $n\ge3$. By (a) and \eqref{eq:law} the densities of $X_1$, of $a_1$, of $X_2$ for given $a_1$, of $a_1$ for given $X_2$, and of $P_{X_1}X_2/|P_{X_1}X_2|$ for given $X_1$ lie between two positive constants, and these constants can be chosen independently of $T$ if $N$ is replaced by $N_T$. The logarithms of $|x\cdot a|$, $|x\wedge y|$ and $|\det|$ are integrable with uniform bounds. The density of $P_{X_1}X_2/|P_{X_1}X_2|$ for given $(X_1,a_1)$ is not bounded, but by (J) its entropy is expressed by these quantities; see the proof of Lemma~\ref{lem:step}. So all entropies below are finite, and all expectations with respect to $T$ exist.
```

### Issue 3 — minor. Corollary 1.4(c), d >= 4: the theorem (DS) belongs to the hypotheses
*Place:* line 139, line 143, abstract. (DS) has a proof in the records of the project, but in no paper; the reader of this paper cannot check it. The abstract names only the second preprint of Abas (corrected in 1a).
Replace
```latex
Assume \textup{(Ab1)} and, if $d\ge4$, also \textup{(Ab2)}. The set of all solutions
```
by
```latex
Assume \textup{(Ab1)} and, if $d\ge4$, also \textup{(Ab2)} and the theorem \textup{(DS)} of Section~\ref{sec:compact}. The set of all solutions
```
Replace
```latex
For $d\ge4$ the proof of (c) also uses a theorem on solutions close to direct sums from \cite{N108}; we state it in Section~\ref{sec:compact}.
```
by
```latex
The theorem (DS) on solutions close to direct sums is a result of this project, recorded in \cite{N108}. We list it as a hypothesis because its proof is not contained in a paper.
```

### Issue 4 — minor. S is not "the relative entropy of the cone measures"
*Place:* line 153 and abstract (corrected in 1a). By (10.2), S(K) = D(V_K || V_K^o) - log(|K||K^o|), and the volume product is not constant. Theorem 1.5(c) is the second variation of S, not of D.
Replace
```latex
Up to the normalisation this is an invariant of Paouris and Werner \cite{PW12}, a relative entropy of the cone measures of $K$ and of its polar body; see Section~\ref{ss:Sfunctional}.
```
by
```latex
Up to the normalisation this is an invariant of Paouris and Werner \cite{PW12}. It is the relative entropy of the cone measures of $K$ and of its polar body $K^\circ$, minus $\log(|K|\,|K^\circ|)$; see \eqref{eq:SD}.
```

### Cosmetic
5. Line 115: the weights w_i in Theorem 1.3 are arbitrary, so N is close to the measure of a box. Replace
```latex
positive if $N$ is close to the surface area measure of a cube and if it is centred in a suitable sense.
```
by
```latex
positive if $N$ is close to the surface area measure of a box with edges parallel to the axes and if it is centred in a suitable sense.
```
6. Line 211: say that the source is unrefereed. Replace
```latex
by \cite[Theorem~7]{Iv1} for $d=3$ and by \cite{Aba26b} for all $d\ge3$. In Section
```
by
```latex
by \cite[Theorem~7]{Iv1} for $d=3$ and by the unrefereed preprint \cite{Aba26b} for all $d\ge3$. In Section
```
7. Line 213: the sheet and the audit record say "generating measure" for the result of Vazquez; the text is not public any more, so its recorded wording should be kept (for solutions both statements say the same). Replace
```latex
a reduction to smooth solutions whose surface area measure has full support, in an unrefereed text
```
by
```latex
a reduction to smooth solutions whose generating measure has full support, in an unrefereed text
```
8. Line 131: Corollary 2 of the second preprint measures the closeness by the excess of the surface area; the form with the Banach–Mazur distance is the sentence after it. Replace
```latex
\item[(Ab2)] \cite[Corollary~2]{Aba26b} \emph{
```
by
```latex
\item[(Ab2)] \cite[Corollary~2 and the sentence after it]{Aba26b} \emph{
```

## 4. Issues of the sheet problem.tex

9. **Part of issue 1 (major).** Line 344. Replace
```latex
\emph{The inequality is open}, for solutions and for general $K$. At the
ball it holds to second order:
```
by
```latex
\emph{For solutions the inequality is open. For general $K$ it is false}, in every dimension $d\ge3$ and arbitrarily close to every $K_0$ that is not a solution: the functions $h_{K_0}/|K_0|$ and $h_{\Pi^2K_0}/|\Pi K_0|$ have the same integral with respect to $S_{K_0}$, so the second one is larger at some point $x_1$; if one adds to the density of $S_{K_0}$ two bumps of a small fixed mass at $\pm x_1$ and lets their width $\varepsilon$ tend to $0$, then $S(K)-S(\Pi K)$ tends to $-\infty$ like $-c\log\frac1\varepsilon$, $c>0$. At the
ball the inequality holds to second order:
```
Line 387. Replace
```latex
It would be enough to prove the inequality $S(\Pi K)\le S(K)$ of the twelfth pass, with
equality only for ellipsoids.
```
by
```latex
It would be enough to prove the inequality $S(\Pi K)\le S(K)$ of the twelfth pass for all solutions, with
equality only for ellipsoids; for general $K$ it is false.
```

10. Minor. Line 345: mu_l is not defined, the norm is not named, and the bodies of the test are zonoids. Replace
```latex
with $\lambda_l=l(l+d-2)>2d$ and $|\mu_l|<1$. In a numerical test with about $1500$ bodies of
revolution, $3\le d\le8$, no violation was found (floating-point arithmetic, no error bounds; evidence only).
```
by
```latex
with $\lambda_l=l(l+d-2)>2d$, the $L^2$ norm for the uniform probability measure, and $\mu_l=(d-1)r_l$, where $r_l$ is the eigenvalue on the harmonics of degree $l$ of the operator that takes means over great subspheres; here $|\mu_l|<1$. (A numerical test with about $1500$ zonoids of
revolution, $3\le d\le8$, had shown no violation; it contained no densities with very narrow bumps.)
```

11. Cosmetic. Lines 325 and 327: the letter h stands for the entropy and for support functions in one paragraph. Use Ent: Replace
```latex
Let $h$ be the differential entropy with respect to the surface measure.
```
by
```latex
Let $\mathrm{Ent}$ be the differential entropy with respect to the surface measure.
```
Replace
```latex
h(a_1)-h(X_1)=\sum_{m=0}^{d-3}
```
by
```latex
\mathrm{Ent}(a_1)-\mathrm{Ent}(X_1)=\sum_{m=0}^{d-3}
```

The rest of the new text on the sheet agrees with the paper and is correct: the theorem, the consequences (a)–(c), the main steps, the formula with P_1 and P_2, the two inequalities with E, the credits, "Still open". With these changes the sheet compiles (16 pages).

### INTEGRATION.md, AUDIT.md, STATUS.md
12. Part of issue 1. INTEGRATION.md, "LaTeX blocks", blocks 1 and 3 contain the two sentences of issue 9 and the sentence of issue 10; change them in the same way. AUDIT.md, row "Claim 1" and "Third reading" ("1499 bodies of revolution ... no violation of S(Pi K) <= S(K)"), and STATUS.md ("Theorem 1.5 ... (open)", "1499 bodies of revolution"): write "zonoids of revolution" and add "open for solutions; false for general K (paper audit 2, issue 1)".
13. Cosmetic. AUDIT.md and STATUS.md give the md5 sum d6ceeb5c4c1852e785d5311e533c846d for audit_hostile_A.md; the file in EX/targets/projection-fixed-points-3/ has 2719f6199c62b9d3c01ed66deeaef294. One of them has to be replaced. All other md5 sums agree.
14. Correct: the new texts for problems.yaml (our_status, short_title, status_refs, papers; compared with the present entry, nothing is lost, one reference is added), the line for the openness file, "Open points". Open point 2 of INTEGRATION.md (Proposition 4.3 and Lemma 7.4 read only by the integrator) is settled by Section 2 of this report. All three texts speak of the inequality for solutions only and need no change.

## 5. Optional improvements

1. *The right inequality for all bodies, in every dimension.* Proposition 10.1(a), (b) hold for every d >= 3 with the same proof (Haar measure |det M|^{-d} dM of GL(d), Theorem 1.2(a)): with dm = f \hat h dx/(d|L|), dm' = g k dx/(d|L|) and
   R(f) = int log(f \hat h^{d+1}) dm - int log(g k^{d+1}) dm' - log(|Pi L|/|L|)
   one has R(f) = (d+1) sum_{m=0}^{d-3} E I(N_{T_m}) - D(P_1 || P_2), and R(f_K) = S(K) - S(Pi K), R(f_{Pi K}) = -R(f_K) for solutions. So "R(f) >= 0 for all f, with equality only for f = c|Ax|^{-d-1}" would be sufficient in every dimension. For R the terms with log(1/eps) of issue 1 cancel. Own tests: no violation for 3593 zonal densities, 3 <= d <= 8 (R_all_d.py), and none for 12 densities with a polar bump or an equatorial band of width down to 1e-6, d = 3 (Rnarrow.py). Evidence only. This could replace the functional S(K) - S(Pi K) in Section 1.2 and question (3) of Section 11.
2. In the remark of issue 1: the bodies can be chosen as zonoids with positive generating densities, if K_0 is such a zonoid. Add to its generating density a band of small fixed mass and of width eps around the great subsphere x_1^perp; the facets orthogonal to x_1 play the role of the bumps, and the proof is the same.
3. Proposition 10.4: if the term D(mu||G) >= 0 is kept in Gibbs' inequality, the proof gives t_i >= (1/2) D(mu_i||G_i). Then the formal leading term of R(f) itself, not only of R'(f), is at least - sum_i m_i log(m_i/m_i^*), where m_i^* is the mass of the cone-volume measure of Pi L near +-x_i.
4. (4.4): the factor 4 is not needed; |D_a| <= |D_b| is enough.
5. Section 1.4: the question is also Problem 4.4 of [Gar06]; it was asked by Bourgain and Lindenstrauss in 1988 and by W. Weil in the AIM problem list (both are on the sheet). For solutions near the ball in C^2 the sheet also names Ortega-Moreno and Schuster (2021).
6. Theorem 1.3: write "numbers beta_j >= 0 with beta_j -> 0" (negative beta_j are harmless, but confusing).

## 6. Sources, formal points, programs

*Opened and compared:* arXiv:1003.4056 (TeX source; the quotation is verbatim, one marked omission); Saroglou–Zvavitch arXiv:1511.03381 (Theorem 1.1, Section 1: "It seems more plausible, however, that ..."); Saroglou arXiv:1409.4347 (Theorems 1.2, 1.4); Ivaki arXiv:1610.03796, 1610.07331 (Problems 12.7, 12.9); Paouris–Werner arXiv:0909.4361 (Definition 3.3, Propositions 3.5–3.7; the journal version has the same number 3.7); Milman–Shabelman–Yehudayoff arXiv:2408.08171 (Theorem 1.1, Section 9.2); Boeroeczky–Lutwak–Yang–Zhang, journal version (Theorem 1.4 = Theorem 7.1); both preprints of Abas (Theorems 1, 5, Corollary 2, Section 11; no statement near the cube); front matter of arXiv:2609.13517, of DOI 10.5281/zenodo.21828435 and of the preprint with DOI 10.83295/4kne-g5h3 (dated 24 September 2026, so "September 2026" is right); [Iv1] (Theorems 1, 6, 7, Lemma 8.1, (5.3)) and [Iv2] (Theorem 3) in the repository. Bibliographic data of eleven journal papers compared with Crossref: correct.
*Not opened:* Weil 1971, Schneider 1987, Lutwak 1993, the books [CT06], [Gar06], [Sch14], [SW08], the text [Vaz26] (not public). Two web searches for solutions near the cube and for the entropy identity found nothing older.

*Formal points:* first page and pdfauthor "Curated by Paata Ivanisvili"; the sentence in the acknowledgments is there; no names of companies or products elsewhere in the paper; no e-mail addresses; 24 references, all cited; no undefined references. On the sheet the product names occur in the two usual sentences only.

*Program of the paper:* rerun, 1499 bodies, 0 violations, second variation confirmed; it tests zonoids K = Z(f_0) only (issue 1).
