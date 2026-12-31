Curated by Paata Ivanisvili

# Paper audit def_1 (hostile referee 1): N027, "The best constant in the weighted weak-type inequality has no formula"

**Verdict: ACCEPT WITH FIXES.** 0 fatal, 0 major, 5 minor, 1 cosmetic issue. main.tex md5 `4a938b22511df498bfd294b378610353`, main.pdf md5 `1280760b4ba34ff246b45700e4a02386` (37 pages), folder EX/n027_paper_def_audit_version. Started 30 December 2026, 16:26 PT; finished 18:49 PT. The report of the other auditor was not opened.

**Is P(log2 7/4) <= 1.26915 proved? Yes, with the help of a computer.** The chain is: (1) h <= Phi for an explicit function Phi (Prop. 6.5; 1.22*10^9 inequalities for Phi and 1.19*10^9 for the auxiliary function F, for exactly defined numbers, all repeated by me, also with a stricter treatment of the rounding errors); (2) a supersolution of the limit problem for the datum of Phi with directed rounding, G_0(2^-11) <= 0.346078833 (repeated); (3) the tail 4.4*10^-6 (by hand). Sum: 1.2691445 < 1.26915, all errors on the safe side. The value of P for this majorant without error bounds is 1.26914 (own solver; it agrees with the certificate up to 10^-7 on [2^-11,1]), not 1.26918; the number 1.26918 of the blind reader comes from the accuracy of his program (about 10^-4). The true value is about 1.26890.

**Is "no formula" proved? Yes,** in the precise sense of Theorem 1.1: not definable in any o-minimal expansion of the real field, and in no Hardy field. The proof uses Theorems 3.1 and 5.1 (by hand) and only the inequality between the two certified numbers. Nothing is said about single values C(Q).

## Table of statements (line of main.tex)

| Statement | Content | Verdict |
|---|---|---|
| Theorem 1.1 (67) | C(Q), and every function with the error (1.2), is not definable in an o-minimal expansion of the real field, and its germ is in no Hardy field | VALID (uses the two certified numbers) |
| Theorem 1.2 (80) | C(Q) = 2Q + (Q kappa^2/6)(Lambda + P(Lambda) + o(1))^2, P Lipschitz, 1-periodic | VALID (no computer) |
| Theorem 1.3 (87) | P(log2 5/4) >= 1.26918, P(log2 7/4) <= 1.26915 | VALID (computer-assisted; runs repeated) |
| Prop. 2.1 (148) | the exact problem (Y1) to (Y5) | VALID |
| Lemma 2.2 (180) | h <= min(E_1(u,v), E_1(v,u)) | VALID |
| Lemma 2.3 (220) | S(u,v/2) >= S(u,v), bounds for S | VALID |
| Prop. 2.4 (233) | y >= uv + kappa h | VALID |
| Lemma 2.5 (266) | the limit problem: unique solution, comparison, properties (a) to (e) | VALID |
| Lemma 2.6 (302) | H_t concave for the datum of h, P Lipschitz and periodic | VALID |
| Theorem 3.1 (309) | liminf (T - Lambda - P(Lambda)) >= 0 | VALID |
| Lemmas 3.2 (334), 3.3 (367), 3.4 (386), 3.5 (393) | three inequalities, data, a priori bound, comparison | VALID |
| Theorem 4.1 (441) | the first number | VALID (computer-assisted) |
| Lemmas 4.2 (459), 4.3 (481) | subsolutions, the end | VALID |
| Remark 4.4 (511) | 1.26887 for 7/4; values 1.26922, 1.26891 without error bounds | VALID (first part repeated; second part agrees with own values up to 2e-5) |
| Theorem 5.1 (516), Cor. 5.2 (521) | limsup (T - Lambda - P(Lambda)) <= 0; the same with P[pi], pi >= pi^h | VALID |
| Prop. 5.3 (547), Remark 5.4 (555) | upper bound for data with (D1) to (D3); the simple case | VALID |
| Lemmas 5.5 (600), 5.6 (610), Cor. 5.7 (674) | entropy inequality, first family of supersolutions | VALID |
| Prop. 5.8 (712) | y <= W on all scales | VALID |
| Lemma 5.9 (767) | fine properties of the solution of the limit problem | VALID |
| Lemma 5.10 (805) | the exact biconcave functions F[Sigma,p] | VALID |
| Lemma 5.11 (820) | expansion of L_u | VALID WITH FIX (last sentence, Issue 1) |
| Lemma 5.12 (838) | comparison near one value u_0 | VALID |
| Lemmas 5.13 (952), 5.14 (1020) | march in u, deep region | VALID |
| Lemma 5.15 (1062) | the second family Y_p | VALID |
| Lemma 5.16 (1069) | comparison at the corner | VALID (one clause to add, Issue 1) |
| Prop. 5.17 (1113), Lemma 5.18 (1140) | C(Q) <= 2Q(1+x_c); the oscillation tends to 0 in the mean | VALID |
| Theorem 6.1 (1173) | the second number | VALID (computer-assisted) |
| Lemmas 6.2 (1180), 6.3 (1230), 6.4 (1264) | comparison for h; functions on the lattice; scaling of level functions | VALID |
| Prop. 6.5 (1289) | finite list (C), (D), (E), (F) implies h <= Phi | VALID |
| Lemmas 6.6 (1343), 6.7 (1375), 6.8 (1390) | small u; supersolution of the limit problem; the tail | VALID (6.7: jumps to be allowed, because the program has them, Issue 4) |
| Section 6.7 (1398 to 1435) | what the two programs prove | VALID WITH FIX (text of "Contact", "Result", "The limit problem", Issues 2 to 4; the numbers do not change) |
| Remark 6.9 (1440) | other certificates 1.26908, 1.26911 (not used) | not checked (programs not in the folder; values possible) |
| Section 7.1, Remark 7.1 (1464), Section 7.2 | proof of Theorem 1.1; second proof; open questions | VALID |
| Appendix A (1478) | proof of Prop. 2.1 | VALID |
| Introduction, quotations, references, earlier project papers | | correct, except one sentence on the credits (Issue 6) |

## Derivations

**The value of P for the majorant of Section 6 (question about 1.26918).** Own solver and certificate agree, and a second, coarser solver is compatible with them; none gives 1.26918.
(1) Own solver `lp.cpp`, written from the text only (Phi built from h64.bin by (6.2) to (6.4), limit problem by Runge-Kutta steps, no error control): P[pi+](log2 7/4) = 1.269142, 1.269139, 1.2691379, 1.2691377 for 64, 128, 256, 512 values of rho per octave.
(2) Second own solver `lpnaive2.py` (J by the series (2.13), supremum over a fine grid of eta from t^2/4 on, Heun steps): 6K_0 at t = 0.001 is between 1.26898 and 1.26904 for seven grids (accuracy a few 1e-5); solver (1) has there 1.26906. This program is only a check of the method.
(3) The certificate `upper_inner.cpp`: at t = 1/2 G_0 <= 0.1044141565, own value 0.1044141562; at t = 2^-11 G_0 <= 0.346078833, own value 0.34607871. So up to t = 2^-11 the certificate is sharp up to 1e-7, and the rest is the tail: 2.7e-5 in P is paid, the true contribution is 2.0e-5.
Test data without h: S = 0 gives 1.07379 and S = t log2(1/t) gives 3.23783 with both own solvers (they differ by 1.5e-5). The blind report prints 1.07393 and 3.23781 for the same data, that is, errors of about 1e-4 with both signs. For exactly his two functions (F~ of his input file, without the admixture, V(u) = 2^(-q-3), resp. twice this number) my solver gives 1.26911 and 1.26909; he had printed 1.26923 and 1.26918. So 1.26918 is not a property of the majorant: it is the accuracy (about 1e-4) of his program. (His log of 16:52 PT now expects 1.26914 to 1.26915 too.) With F in place of Phi, without the correction terms, I get 1.269337.

**Own crude computation of both numbers from the definitions** (`hsolve.cpp`: value iteration for h from (2.8) on a dyadic lattice; `lph.cpp`: limit problem; double precision, no error control, nothing taken from the programs of the paper):

| points per octave | P(log2 5/4) | P(log2 7/4) |
|---|---|---|
| 16 | 1.269101 | 1.268794 |
| 32 | 1.269184 | 1.268875 |
| 64 | 1.269206 | 1.268895 |
| extrapolated | 1.26921 | 1.26890 |

So both inequalities of Theorem 1.3 are true numerically, the second one with the margin 2.5e-4, and the remarks "1.26922, 1.26891" in the paper are plausible. The gap of only 3e-5 is a property of the certificates and not of the numbers. Own values for 14 phases (64 points per octave) lie between 1.268895 (b = 1.75) and 1.269218 (b = 1.1875), with one maximum and one minimum; this agrees with Section 7.2 (2) of the paper.

**Section 2.** Lemma 2.2 (E_1): both tangent formulas, C^1 gluing, f(l) = 0.0403, B(l) = 0, both kinds of jumps derived again: right. Lemma 2.3, Prop. 2.4: right. Lemma 2.5 (limit problem): existence, comparison, neutral mode, the explicit bound (constants 4.2, 0.053, 1.603 < 1.61), (e): right. Lemma 2.6: right.
**Section 3.** chi, sigma, Phi, N-bar, v_* recomputed (g_1 = A^2/4 + tB); Lemma 3.2 (a) to (c), Lemmas 3.3 to 3.5, the vertex: all steps derived again, no gap.
**Section 4.** Lemma 4.2 (8 <= eps_0 eta, sign of beta_k), Lemma 4.3, (4.3), final arithmetic (1.591119 - 0.0000012 - 0.321928 = 1.269190): right. Both programs read: only admissible operations, rounding downwards, inclusion test as described.
**Section 5.** Derived again line by line: Lemma 5.5; Lemma 5.6 (concavity in all regions, slopes at v = 0, diagonal, reductions of the jumps); Cor. 5.7; Prop. 5.8 (Step 0, four cases); Lemma 5.9; Lemma 5.10; Lemma 5.11; Lemma 5.12 (A) to (D) with all sizes; the march, Lemma 5.13, Steps 1 to 4; Lemma 5.14; Sigma, x_c, (f1) to (f3); Lemmas 5.15, 5.16; Prop. 5.17; Lemma 5.18, (D1) to (D3). No gap in the use. The last sentence of Lemma 5.11 is not true for all k that the lemma admits, see Issue 1; where it is used, k(u) = O(u l^C), and there it is right.
**Section 6, theory.** Lemma 6.2, the function Phi (values of V, V < y/7, Phi <= F, growth (6.5) on every kind of cell), Lemma 6.3, C_p and phi_p, Lemma 6.4 (coverings, equality on the overlaps, kinds (alpha) and (beta)), Prop. 6.5 (Steps 1 to 3; case v+ = 1 is covered by J = n-1), Lemma 6.6, Lemma 6.7, Lemma 6.8 (tail 4.31e-6), final arithmetic 1.2691445: derived again, right.

**Section 6, the program upper_outer.cpp.** (1) *The function in the program is the function of the text:* the matrix B built by my own code from (6.2) to (6.4) and h64.bin agrees with the dump of the program in all 2.59 million entries (largest relative difference 1.3e-17), also all values V. (2) *Complete run for Phi* (34 minutes): 1220346125 conditions, 517212554 rectangles, 92 lines "exception" = 50 pairs, 0 violations, smallest slack 3.4e-15 p: identical with the log. (3) *Exceptions:* for all 50 pairs Phi = F at all points z concerned (own test, difference 1.7e-18), and y_{i+1} y_J > 2 p-bar. (4) *Direct test of (6.1) for Phi with own level functions* (`cptest.cpp`): for 400 random levels p in [2^-23, 1] the least level function was approximated from below on a lattice with twice as many points, and the inequality was evaluated at 6*10^8 random jumps, u, v+, v- anywhere in the cells: smallest value of the difference -5.4e-18 p, that is, rounding errors. So nothing between the nodes is overlooked.
(5) *Logic of the program, read line by line* against Prop. 6.5: loops over all pairs with y_{i+1} y_J >= p-bar/2, kinds of the level functions, C_p with exchanged variables for u <= s < v+, interpolation in p, the barrier c theta, (D), the two conditions at y_{k0}, (E) with both tests and the special case, v- = 0, last cell: they are the conditions of the text.

(6) *Phi against rigorous lower bounds of h:* at all 9437184 points of the lattice of lower_outer (256 points per octave, also between the nodes of Section 6) Phi is larger than the certified lower bound of h; the smallest value of the difference divided by uv(1-u)(1-v) is 2.6e-5. Against my own approximation of h: 9.0e-5.
(7) *Complete runs of all programs:* upper_outer for F (13 minutes) and next to (1,1): 0 violations, numbers identical with the logs; upper_inner: 1.26914523; lower_outer and lower_inner: 0.2651865855, 1.26919141, and 1.26887898 for 7/4, identical with the logs.
(8) *upper_inner.cpp,* read line by line: datum (cells, E_* below t_*, the value at t_* from above), linear majorants in t on each step, overshoot in rho, both ends of the step, hull with the margin rd, convexity in rho in Bernstein form, tail: right. The monotonicity of c_rho, which Lemma 6.7 needs, is tested by the program at the ends of the steps only; my own test shows it on whole steps with a large margin (smallest value of ((1-t)+t dG/drho)/(1-t^5) 0.1997; Lemma 5.9(b): 0.2 for the exact solution).
(9) *Stricter complete run for Phi* (`upper_outer_safe.cpp`, 33 minutes): the third inequality of (6.12) with g and g' smaller and mu larger by 2e-17 p before the square roots: 0 violations, the same 50 exceptional pairs. The contact index is monotone in J at all 711079 places where (E) uses this. The last node without contact has always u v- >= 0.50 p (needed: 1/30). For the 34 pairs whose level is closer than 1e-5 to a computed level the certificate for W was computed again with the actual lambda: smallest margin 2.4e-17 (needed 1e-17).
(10) *Size of the evaluation errors:* 49000 random conditions in six ranges of levels, evaluated again with 113 bits (`upper_outer_err.cpp`): the errors of g, g' and mu are at most 2.2e-18 p. So the claimed 1e-17 p is right for these three numbers.
(11) *Proposed new versions of the two programs* (`upper_outer_v2.cpp`, `upper_inner_v2.cpp`; the old programs plus tests, nothing is weakened): upper_outer additionally tests the third inequality as in (9), raises W at the inserted nodes (Issue 2), repeats the certificate for the 34 close pairs, tests the monotonicity of the contact index and u v- >= P/30. Complete run for Phi (33 minutes): 0 violations, the same 50 pairs, the same smallest slack 3.4e-15 p; W is raised by at most 2.1e-17 p, and afterwards the smallest margin of (6.7) at the ordinary nodes is 1.5e-16 (2.1e-17 for the close pairs; needed 1e-17). Complete runs for F (11 minutes) and next to (1,1): 0 violations, all other numbers as in the old logs. upper_inner tests all hypotheses of Lemma 6.7 on whole steps: again 1.26914523.

**Section 7.** T~^2 - T^2 = o(Lambda), T~ - T -> 0, both limits along the two phases; Miller's dichotomy with x = 1/kappa; Lambda definable from exp; monotonicity theorem; Hardy fields: T~ and Lambda solve first-order equations over K (Lambda' recomputed). Right. So "not definable in any o-minimal expansion of the real field" and "in no Hardy field" follow from (7.1), and only the two numbers are used.
**Appendix.** Steps 1 to 6 derived again (homogeneity, w_1 > Q, monotonicity in s, the two cases p >= p_1 and p < p_1, (Y5)): right.
**Introduction.** Quotation from arXiv:1612.03958, Section 3.2: verbatim, bold B as in the source. Quotation from the article, p. 2095: verbatim; the first passage is not in the article. Companion papers [Ex] and [MTS]: described correctly (the open question on Q -> C(Q) is in the last section of [Ex]). [RSS]: abstract of arXiv:2203.15047 says exactly this. The theorems of [Mi], [Ros] and [Spei] are quoted correctly (texts compared). One wrong credit: Issue 6. All bibliographic data agree with Crossref.
**Small tests** (`lemmas.py`): Lemma 2.2 with (2.9), Lemma 5.5, (5.2), (5.9) at 10^6 random points each: no violation.

## Issues

**1. (minor) Lemma 5.11, last sentence (line 825), and its proof (line 832).** The sentence for p = 0 is not true for all k that the lemma admits. The term (kappa^2/4) k(u)^2 is kappa delta k(u)^2/(4 Lambda); it is O(kappa delta A(u) l^C/Lambda) only if |k(u)| <= l^C A(u). Example: k = 3(1-t), u -> 0: the term is 9/4 kappa delta/Lambda, and the stated error is kappa delta u l^C/Lambda. The only use, in (5.34), is right: there k^nat(u) = O(l^C u). Three replacements:

Old: `If $p=0$, the error term is $O(\kappa\delta A(u)\ell^C\Lambda^{-1}+\delta^4)$.`
New: `If $p=0$ and $|k(u)|\le\ell^CA(u)$, the error term at $u$ is $O(\kappa\delta A(u)\ell^C\Lambda^{-1}+\delta^4)$.`

Old: `for $p=0$ they contain a factor $u$, except for squares of $O(\delta^2)$.`
New: `for $p=0$ and $|k(u)|\le\ell^CA(u)$ they contain a factor $u$, except for squares of $O(\delta^2)$.`

Old (proof of Lemma 5.16, line 1078): `Lemma~\ref{lem:expand} applies to $\Sigma^\natural$ on $[u,1]$.`
New: `Lemma~\ref{lem:expand} applies to $\Sigma^\natural$ on $[u,1]$, and $|k^\natural|\le\ell^CA$ there.`

**2. (minor) Section 6.7, "Contact" (line 1416), and `upper_outer.cpp`.** "The program checks that W satisfies (6.7) ... with a margin for the rounding errors in f" is not true at t_* and at the eight points. There (6.7) for Phi is decided by a formula, there is no margin, the program allows -3e-17, and the printed smallest value is -9.2e-18. So with the numbers as they are W is not exactly biconcave. Remedy: at these nodes, if they are not in the contact set, W is raised until (6.7) holds (by less than 3e-17 p_1), and then (6.7) is tested again at the neighbouring nodes. My version of the program does this; result of the complete run: Derivations, (11). Texts:

Old: `with a margin for the rounding errors in $f$, and that`
New: `with a margin for the rounding errors, and that`

Old: `(On the axes the two functions are equal.)`
New: `(On the axes the two functions are equal.) If $y_j$ is $t_*$ or one of the eight points, \eqref{eq:latconc} for $\Phi$ is decided by a formula, see (i) below, and for $W$ it holds up to rounding errors only. At the nodes $(x,y_j)\notin\mathcal C$ of this kind, and at $(y_j,x)$, the number $W$ is therefore replaced by one that is larger by less than $3\cdot10^{-17}p_1$, such that \eqref{eq:latconc} holds. The program checks that \eqref{eq:latconc} is still true at the neighbouring nodes, and the change is smaller than the slack in \eqref{eq:pair}. If $(x,y_j)\in\mathcal C$, then the node before it belongs to $\mathcal C$ too, so $W=\Phi$ at the three nodes in question.`

**3. (minor) Section 6.7, "Result" (line 1428), and the test in `upper_outer.cpp` (function `sat`).** "The error of one evaluation of (6.12) is smaller than 10^-17 p" is right for g, g' and mu, but it is not the error of the third inequality: an error eps of g changes (g^(1/2)+g'^(1/2))^2 by about eps(1+(g'/g)^(1/2)) (the same with g and g' exchanged), and the quotient of the two numbers is large for some conditions (example: 7.8e-8 p and 3.4e-15 p). So a slack of 2e-17 p in the third inequality alone proves nothing there. The stricter test (g, g' smaller and mu larger by 2e-17 p before the roots) has no violation in a complete run, so the result is right. Replace the test (new program, see Issue 5) and the text:

Old: `The error of one evaluation of \eqref{eq:pair} is smaller than $10^{-17}p$.`
New: `In one evaluation of \eqref{eq:pair} the errors of $g$, $g'$ and $\mu$ are smaller than $10^{-17}p$.`

Old: `Apart from the identities, all conditions hold with a slack of at least $2\cdot10^{-17}p$; for $\Phi$ the smallest slack is $3.4\cdot10^{-15}p$.`
New: `Apart from the identities, $g$ and $g'$ are at least $2\cdot10^{-17}p$, and the third inequality in \eqref{eq:pair} holds also with $g-2\cdot10^{-17}p$, $g'-2\cdot10^{-17}p$ and $\mu+2\cdot10^{-17}p$ in place of $g$, $g'$ and $\mu$; so the rounding errors do no harm. For $\Phi$ the smallest slack is $3.4\cdot10^{-15}p$.`

**4. (minor) Lemma 6.7 (line 1375) and `upper_inner.cpp`: hypotheses that are not checked literally.** (a) The lemma wants absolutely continuous G_i. In the program G is raised at the ends of the steps (rounding upwards, payment for eps_0), so it has small jumps. They go in the good direction, but the lemma does not speak about them. (b) "c_rho nondecreasing in rho" is needed on whole steps; the program tests it at the ends of the steps only, and Section 6.7 does not mention it. (c) The distance from a convex function is measured without the condition that this function is nonincreasing (G is constant beyond rho_n). All three are harmless: the version `upper_inner_v2.cpp` in my folder tests (b) and (c) on whole steps with directed rounding, and a complete run gives the same number 1.26914523 (smallest slope of c_rho in rho: 0.1997(1-t^5), t the upper end of the step). Texts:

Old (Lemma 6.7): `and let $G_i(t)$, $0\le i\le n$, be absolutely continuous on $[\tau,1]$ with $G_i(1)\ge0$.`
New: `and let $G_i(t)$, $0\le i\le n$, be functions on $[\tau,1]$ with $G_i(1)\ge0$ that are absolutely continuous except for finitely many jumps with $G_i(t-)\ge G_i(t+)$.`

Old (its proof): `and Lemma~\ref{lem:LP}(a) gives the claim. If $\hat G\le G`
New: `and Lemma~\ref{lem:LP}(a) gives the claim; the jumps do no harm, because they increase $G_\rho$ when $t$ decreases. If $\hat G\le G`

Old (last sentence of the lemma): `If $G_\rho(t)$ is only within $\eps_0$ of a convex function of $\rho$, the same is true if`
New: `If $G_\rho(t)$ is only within $\eps_0$ of a convex and nonincreasing function of $\rho$, the same is true if`

Old (last sentence of its proof): `with $\hat G$ convex in $\rho$, then`
New: `with $\hat G$ convex and nonincreasing in $\rho$, then`

Old (Section 6.7, line 1430): `The distance of $G_\rho$ from its convex hull in $\rho$ is measured; it is $\le\eps_0=6.6\cdot10^{-15}$ on all steps.`
New: `On every step the program checks that $c_\rho$ increases in $\rho$, and it measures the distance of $G_\rho$ from the largest convex and nonincreasing function of $\rho$ below it; this is $\le\eps_0=6.6\cdot10^{-15}$ on all steps. At the ends of the steps $G_\rho$ is only raised.`

**5. (cosmetic) Folder `certificates/`.** (a) `upper_outer_Phi.log` was made with an earlier program (md5 6f67741d... in its second line; the file in the folder has 742e8192...). My complete run with the file of the folder gives the same numbers, so nothing is wrong. If Issues 2 to 4 are accepted, take the new programs and the new logs from my folder (`upper_outer_v2.cpp`, `upper_inner_v2.cpp`, `logs_v2/`). (b) README, part 1, "quick test": the command writes its output to `h64.bin`. In this folder it destroys the data file of the second number, which has the same name (and nearly the same format). Use another name; new text in `README_new.md`. (c) README: "with 8 threads the ninth digit is different: 0.2651865876": my run with 8 threads gave 0.2651865855, as in the log. (d) `h64.bin` (10.7 MB) is not in the folder that I got. It must be delivered with the paper, otherwise nobody can check the second number.

**6. (minor) Section 1.5 "What was known" (line 101): credits for the lower bounds.** "Lower bounds are in [NRVV15, NRVV18, IV17, Os21], following ideas of [LNO] for the Hilbert transform" is right for [IV17] only (its abstract says so). [NRVV15] (June 2015) and [NRVV18] (arXiv December 2016) are older than [LNO] (October 2017), use the Bellman function, and give smaller powers of the logarithm (every p < 1/5, with an improvement to 2/7, and p = 1/3). [Os21] gives an explicit construction, different from the argument of [LNO], as its introduction says. The companion paper [Ex] has it right.

Old: `is due to Lerner, Ombrosi and P\'erez \cite{LOP}, and Os\k{e}kowski \cite{Os17} found explicit special functions for it. Lower bounds are in \cite{NRVV15,NRVV18,IV17,Os21}, following ideas of \cite{LNO} for the Hilbert transform.`
New: `is due to Lerner, Ombrosi and P\'erez \cite{LOP}; Os\k{e}kowski \cite{Os17} proved it with explicit special functions. The first lower bounds, of order $Q(\log Q)^p$ with $p\le\frac13$, are in \cite{NRVV15,NRVV18}. The order $Q\log Q$ is in \cite{IV17}, following the ideas of \cite{LNO} for the Hilbert transform, and in \cite{Os21}, with an explicit construction.`

## Optional improvements

1. Section 6.7, "The numbers F(x,y)": the program multiplies beta_1 by 1+10^-15; write "$\beta_1$ is $1+10^{-15}$ times the smallest number for which ...".
2. Remark 6.9: the programs for 1.26908 and 1.26911 are not in the folder. Add them, or say so.
3. Remark 6.9: two independent tests could be mentioned: (6.1) at 6*10^8 random jumps on 400 levels, and Phi >= certified lower bound of h at all 9437184 points of the lattice of Section 4 (smallest relative difference 2.6*10^-5).
4. Section 6.7, "The limit problem": one sentence that the value for Phi without error bounds is 1.26914, so that the distance to 1.26891 comes from Phi and not from the second program.
5. The folder `sections/` repeats main.tex; it should not be published.

## Sources

Opened: arXiv:1612.03958 (Section 3.2, quotation verbatim), the published article [NRVV18] (p. 2095, verbatim); the project papers [Ex] = `paper/a1-weak-type-exact` and [MTS] = `paper/weak-type-multipliers`; the texts of [Mi] (theorem and proposition, also "definable" = with parameters) and [Ros] (Corollary 1 to Theorem 2): both are quoted correctly and used with the right hypotheses; [Spei] (main theorem and the special case of differential equations). Abstract and introduction only: [NRVV15], [IV17], [LNO], [Os17], [Os21]. Abstract only: [RSS], [DrM]. **Not opened:** [Dr] (only the monotonicity theorem is used) and [LOP].

## Files

`n027_AUDIT_paper_def_1_code/`: `apply_corrections.py` (all replacements of Issues 1 to 4 and 6; the result has md5 `56f52dd1813bb3ddb29e1bf95536ec64` and compiles, 37 pages, no warnings), `README_new.md`, `upper_outer_v2.cpp` (md5 `d1c2cdcd2be3f8115955c03d7d0d21ef`), `upper_inner_v2.cpp` (md5 `eec7a1ffeb8b8807c0696a6c3cec82c6`), their complete logs `logs_v2/`, own programs, `logs.txt`.

## Log
- 16:28 PT: files copied, skeleton.
- 16:39 PT: whole text read once; own value of P[pi+](log2 7/4): 1.26914 (not 1.26918).
- 16:57 PT: Sections 2 to 6 derived again by hand; complete runs of the programs going on; a stricter version of upper_outer.cpp is prepared.
- 17:02 PT: own crude values of both numbers.
- 17:18 PT: complete run of upper_outer for Phi: 0 violations, all numbers of the log reproduced (34 minutes); complete run of upper_inner: 1.26914523; second own solver of the limit problem.
- 17:22 PT: program function = text function; exceptions checked; direct test of (6.1) at 6*10^8 points.
- 17:27 PT: all complete runs finished and equal to the logs; Section 7, appendix, introduction, references; draft of the issues; stricter runs started.
- 18:03 PT: strict run for Phi finished: 0 violations. A new version of upper_outer.cpp with all additional tests is running (complete runs for Phi and F).
- 18:36 PT: new version of upper_outer.cpp, complete run for Phi: 0 violations. Texts of [Mi], [Ros], [Spei] and introductions of the papers on C(Q) compared: Issue 6.
- 18:47 PT: complete runs for F: 0 violations. Code folder written.
- 18:49 PT: report finished.
