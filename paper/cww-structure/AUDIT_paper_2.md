Curated by Paata Ivanisvili

# N034, paper cww-structure ("The Bellman function of the Chang-Wilson-Wolff problem between 1 and sqrt 3"): paper audit 2 (hostile referee)

**Verdict: ACCEPT WITH FIXES.** No fatal and no major issue. 8 minor and 2 cosmetic issues (6 minor + 2 cosmetic in the paper, 2 minor on the sheet); no statement of a theorem, lemma or certificate changes.
Read: paper/cww-structure/main.tex, md5 2c0ea903d9f54316f9d944028a51278a; sheet problems/N034-what-is-b-on-1-3/problem.tex, md5 f87e6c6c361218be12061872473a0cd9.
(The files are not in the branch at commit 6803ee8d2; I read the copies with these md5 sums in EX/integration/n034/.)
Started 2026-12-29 21:03 PT. Finished 22:19 PT. Not read: the report of paper auditor 1; the target folder (AUDIT.md, INTEGRATION.md) only after my own reading.

## Table of statements

| statement | verdict | remark |
|---|---|---|
| (F1), (F2) (facts from NVV) | VALID | compared with the TeX source; (F2) also verified directly: it is equivalent to (1-ab)^2 >= 0 |
| (F3) | VALID WITH FIX (issue 1) | the strict inequality is not stated in the source |
| Lemma 2.1 (derivative formulas) | VALID | all formulas, also g_mu, g_h, checked at 60 random points with 40 digits (own program) |
| Lemma 2.2 (signs) | VALID | re-derived; corner values P = -0.020358..., R = 0.032879... |
| Lemma 2.3 (one maximum) | VALID | re-derived |
| Proposition 2.4 (density of the gain) | VALID | psi_ab, both logarithmic derivatives of w re-derived |
| Lemma 2.5 (concave in Phi) | VALID | |
| Theorem 3.1 (four points) | VALID | identities for D_1, D_2, K_1, K_2, E_1, E_2, Theta_R, Theta_P re-derived; 5*10^6 quadruples tested |
| Lemma 3.2 (constants by hand) | VALID | every constant recomputed; in 3*10^6 random quadruples the largest S/w_14 is 0.27, the smallest K/w_14 is 0.25 |
| Lemma 3.3 = (C1) | VALID | chain rule re-derived; A, B of the program = mixed derivatives (difference < 10^-39 at 60 points); program rerun, certified |
| Section 4.1, formulas (4.1) (limits T -> 0) | VALID | re-derived (R-hat, P-hat, g-hat, y-hat, psi-hat) |
| Proposition 4.1 = (C2) (contact chain) | VALID | fixed point argument and enclosures for j >= 26, j >= 10 checked in chain.py line by line; rerun, same digits |
| Proposition 4.2 (c >= c_*) | VALID | re-derived |
| Lemma 4.3 (curve of best pairs) | VALID | re-derived |
| Proposition 4.4 = (C3) (functions H_i) | VALID WITH FIX (issue 6) | induction for K_i, delta_i re-derived (loss 1.96+1.94 < 4); zone_graph.py read line by line |
| Definition 5.1, Lemma 5.2 (combination) | VALID | |
| Lemma 5.3 (slopes) | VALID | (5.4), its monotonicity in rho_-, rho_+ and (5.5) re-derived by hand |
| Theorem 5.4 = (C4) (tree) | VALID | steps (1)-(6) re-derived; zone_tree.py verifies exactly (5.3) with separate suprema, eta > 0, w+(sqrt3/4)T S_4^2 < S_4, (5.10), and (d) with the final r-hat |
| Lemma 5.5 (exchange) | VALID | |
| Theorem 5.6 (strong inequality) | VALID | both cases re-derived: labels of different level (u', u'' = neighbours of u), membership after sorting, one-sided derivatives at the minimum |
| Corollary 5.7 | VALID | |
| Lemma 6.1 (optimal labels) | VALID | |
| Lemma 6.2 (criterion) | VALID | |
| Proposition 6.3 = (C5) (ends of the gap) | VALID WITH FIX (issue 5) | formula (6.6) re-derived (Delta^2/(2k) times w/2); zone_ends.py read line by line (function sol, tail 0.36 > 0.3499, the cut in `X1` needs a test, see issue 5) |
| Corollary 6.4 | VALID | |
| Proposition 6.5 (all arcs) | VALID | constant 16/7, choice of m, n, uniform o(1), (6.7)-(6.10) re-derived |
| Lemma 7.1 (B-hat) | VALID | |
| Proposition 7.2, reduction to minimum points | VALID | b >= a+2/a: m >= 1 and M_b <= 0 checked |
| Lemma 7.3 = (C6) (far pairs) | VALID | Cases I-IV complete; third part of Case I checked (m > e_{i+1}: coordinate in zone i+1 between 1/2 and 1); boxes and tests of zone_far.py read line by line; formula of global_g.py re-derived |
| Theorem 8.1 (c = c_*, B = B-hat) | VALID | hand part: all numbers recomputed: p_min = 1.22532, p_c phi(1) = 0.7453, 0.76/0.9025 = 0.8421, 0.369, 0.862 |
| (C7) = (8.2), (8.3) | VALID | left.py read line by line: boxes (b,s) cover the regions, all three upper bounds for Phi(1)-Phi(m) are correct |
| Proposition 9.1 (extremal splittings in a zone) | VALID | Step 1 (variation of L 8^-n against 2^-n) and all equality cases of Step 2 re-derived |
| Theorem 1.1 (i)-(vi) | VALID | all parts of Section 9.2 re-derived; issue 8 is a missing half sentence in part (iv) |
| Corollary 1.2 | VALID | |
| Corollary 1.3 (not attained for x > 1) | VALID WITH FIX (issue 1) | the reduction to a nonzero top coefficient and the descent in the level are correct |

## Issues (paper: line numbers of main.tex; replacement texts are complete)

**1 (minor). Section 2.1, (F3), line 134.** NVV, Section 2.6, states and proves the inequality for Phi only with ">=". The strict form is needed in Corollary 1.3 (no extremal splitting for x >= sqrt3). It follows from their proof. Replace the first sentence of (F3) by
```latex
(\S2.6) $2\Phi(M(a,b))>\Phi(a)+\Phi(b)$ if $a<b$ and $M(a,b)\ge\sqrt3$. (In \cite{NVV} this is stated with $\ge$. The inequality is strict, because in the series $\sum_{k\ge1}x\bigl(\frac{x^{2k}}{2k+1}-1\bigr)\tau^{2k+1}$ of the proof all coefficients are non-negative for $x\ge\sqrt3$ and the one with $k=2$ is positive.)
```
**2 (minor). Abstract, line 40, first sentence; Section 1.1, line 49.** As printed the abstract does not define B: constants have square function 0, so without "mean zero" the measure would always be 1; and by Corollary 1.3 there is no largest measure for x > 1. Replace by
```latex
Let $\BB(x)$ be the supremum of the measures of the sets $\{f\ge x\}$ over all functions $f$ on $[0,1]$ with mean zero whose dyadic square function is at most $1$.
```
and in line 49 "then $\BB(x)$ is the largest probability of a total gain of at least $x$" by "then $\BB(x)$ is the supremum of the probabilities of a total gain of at least $x$".

**3 (minor). Abstract, line 40.** For an integer s the two ends are not in the intervals of two dyadic neighbours (b > sqrt3 lies in no interval). Replace "Each point of $I_s$ has exactly one extremal splitting, and its two ends lie in the intervals of the two dyadic neighbours of $s$." by
```latex
Each point of $I_s$ has exactly one extremal splitting. Its two ends lie in the intervals of the two dyadic neighbours of $s$; for an integer $s$ they lie in $I_{s-1}$ (with $I_0=\{1\}$) and beyond $\sqrt3$.
```
**4 (minor). Section 1.3, line 98, last sentence.** "In contrast to the bridge on [0,1] ... the points without an extremal splitting have positive measure" is no contrast: on [0,1] extremal splittings are known only for the countably many x with dyadic B(x). Replace by
```latex
So, in contrast to the bridge on $[0,1]$, the points of the bridge are replaced by intervals; the points without an extremal splitting still have positive measure.
```
**5 (minor). Proof of Proposition 6.3 (line 652) and `zone_ends.py`, function `X1`.** `X1` cuts at `ye`, which is only a lower bound for the coordinate of e_{i+1}. This is an enclosure only if no argument is below lambda_{i+1}(e_{i+1})/T^4. Part (d) covers one subtraction of R-hat, the recursion makes several, and the program does not test it. I recorded all arguments (check_X1_arguments.py): the smallest one is 0.0224, the critical value at most 0.0035, so the certificate is valid. Add to `X1` the line `assert lo(L) > arb("0.09")*sq(sq(s.rho))`, and after "give small intervals which contain the coordinates of $a$ and $b$." insert
```latex
(The end $e_{i+1}$ of $\dom_1$ is known only approximately. This does not matter: all arguments of $X_1$ in these iterations are larger than $0.02$, while $\lambda_{i+1}(e_{i+1})/T^4\le0.09\,(T_{i+1}/T_i)^4<0.0036$; the program checks this.)
```
**6 (minor). Proposition 4.4 (b), line 410.** For 1/2 <= zeta <= zeta_c existence and uniqueness of a(b) are not certified by zone_graph.py (its cells cover only [zeta_c, zeta_E]) but by the calls of the routine `left` in zone_far.py. Replace the first sentence after "\emph{The point $a(b)$.}" by
```latex
It is checked that $0.09Y^4<\hat g(Y,1-2\zeta)<0.48Y^4$ for all coordinates $Y$ of points of $N_i$ and all $\zeta\in[\frac12,\zeta_E]$ (for $\zeta\ge\zeta_c$ by \prog{zone\_graph.py}; for $\zeta\le\zeta_c$ by the same routine in \prog{zone\_far.py}, during the computation of \cert{C6a} and \cert{C6b}).
```
**7 (cosmetic). Section 7.2, line 802.** The program uses 128 such points, not "some twenty". Replace "uses some twenty points of the form" by "uses about $30$ points $x(b)$ and $128$ points of the form".

**8 (cosmetic). Section 9.2, part (iv), line 919.** Proposition 6.5 bounds the length of I_s only for non-integers. Replace the first sentence by
```latex
The bounds for the lengths are Proposition~\ref{p:arcs}; for the integers $s=i,i+1$ the bound for the length of $I_s$ is trivial, because $\sqrt3-q_s\le5T_i$.
```
**9 (minor, sheet, line 59).** "fails it for small $\tau$ when $0\le x<\sqrt3$" is false for x = 0 (there Phi(-y)+Phi(y) = 2Phi(0)). Replace "$0\le x<\sqrt3$" by "$0<x<\sqrt3$".

**10 (minor, sheet, line 123).** Same point as issue 4. Replace "The differences to $[0,1]$: ... have positive measure." by
```latex
The differences to $[0,1]$: the points of the bridge are replaced by intervals, and there are no corners inside $(1,\sqrt3)$. The points without extremal splitting still have positive measure.
```

## The ten points of STATUS.md

1. Theorem 5.4: correct; the program tests exactly the conditions of the proof (separate suprema in (5.3), final r-hat in (d)). No circle: (d) uses only numbers and the domains.
2. Lemma 5.3: correct; the largest constant r of all lower levels is used in (5.5), the individual constants in (5.3) and (5.9), both allowed.
3. Theorem 5.6: correct in both cases, also when two labels coincide.
4. Proposition 6.3: correct; formula (6.6) and the tail are right; see issue 5 for the function `X1`.
5. "L_s is not a point": correct.
6. Lemma 7.3: the four cases are complete; for a = 1 only (7.4) is used, as it must be.
7. Zones i >= 10: remainder estimates correct (82458 values tested for T in [0,3*10^-7] and [0,0.01], and for numbers T); the induction for K_i, delta_i closes with K = 140.
8. Lemmas 3.2, 3.3: correct.
9. Section 9: correct (equality cases, arcs with integer labels); see issue 8 for a missing half sentence.
10. Citations: see issue 1; everything else that is used from arXiv:2204.01336 is proved there without a computer. The credits to Eriksson are right: his (12) is the formula for R_b, his (21) is equation (4.2), his table of z_i equals the one of Proposition 4.1, his Theorem 6 gives the limit ratio.

## Optional improvements

1. Section 1.3: "The lengths of the arcs decrease like 8^{-n}": only the upper bound C 8^{-n} is proved; better "are at most $C8^{-n}$".
2. Sheet, line 96: the enclosures of I_1, I_2, I_3 are correct but weaker than those of Section 11 of the paper; use [1.4054,1.40750] in I_1 in [1.4011,1.40767], [1.6201,1.63338] in I_2 in [1.6136,1.63364], [1.7010,1.70946] in I_3 in [1.6989,1.70953].
3. Section 7.2, "Bounds for G": say that the convexity of G is used on the whole interval (1,sqrt3], not only in zone i (chords from x(b) to sqrt3).
4. Section 10.1, row (C3): add zone_far.py (issue 6).
5. Sheet, header and "State of the checks": to be updated after the paper audits.

## Does the theorem answer the question? What was not checked

The source only says that there is no clear idea about B on (1, sqrt3). The theorem says for every x whether there is a best first bet, that it is unique and where its ends lie, and gives an algorithm with a proved error bound. This is an answer in the form "describe the extremal splittings"; there is no closed formula, and paper and sheet say so.
Opened: arXiv:2204.01336 (TeX source, Sections 1, 2.3-2.8, 3.1), Eriksson's PDF (version 1), abstracts of arXiv:1307.3451 and 2102.11568, Crossref data of [NVV] and [BGH]. Not opened: the full text of BGH, CWW, BD15, SVZZ.
Not checked: the interval arithmetic of the library Arb itself; the second program set was run (all certified, same output) but not read line by line; the sheet's older results (A)-(C) of 6 December and its number 1.2*10^-9 (at 8 test points I find at most 6*10^-10; my own solver resolves only 10^-8 there).
The files were not in the branch when I started; the audit refers to the md5 sums above.

## Independent computations (programs in n034_paper_audit2_code/), results
- value_iter.py: brute-force iteration for B, uses only c: B(1.05),...,B(1.7) agree with Section 11 to 7*10^-7, always from below.
- tree_solver.py, run_tree.py: own solver from the definitions; q_s, r_s for s = 1/4,...,3 agree with the table to 8 digits.
- limit_zone.py: floating point values of the quantities themselves in all zones i <= 11: criterion (b) -0.0056,-0.0017,-0.0021,-0.0018,-0.0024,-0.0025..., (c) -0.00124,-0.0031,-0.0017,-0.00145,-0.0015,...; (C6a) >= 0.00162, (C6b) >= 0.0052. All certified bounds are consistent (weaker).
- limit_ends.py: xi_r = 0.1265, xi_q = 0.0928, 0.3160, 0.2002, coverage 0.020, 0.68, 2.30, 3.25 percent: Section 11 confirmed.
- tree_check.py: numerical Lipschitz constants of X_s (levels <= 6, domains of the paper) 0.0653, 0.864, 2.197, 2.973, 3.161, 3.245, 3.240 (limit) < r-hat of the paper; order and gap sizes confirmed.
- global_E.py: E on grids (161 values of a, about 1000 of b per zone) in the zones 0, 1, 2: nothing below -5*10^-6 (my interpolation error); among the far pairs values near 0 occur only at the pairs (B). A test, not a proof.
- rigorous_C5_zone0.py: own ball arithmetic proof of Prop. 6.3 (b), (c) for i = 0 (input: the value of c_* and, for the tail n > 6, D_{n+1} < 0.6 D_n from Theorem 5.4): criteria -0.00560523 and -0.00124300.
- scaled_containment_test.py: 82458 values (170 digits) of all functions of scaled.py, also for T in [0,t_0] at once: all inside the balls.
- Second program set of the paper rerun: all certified, outputs identical.
