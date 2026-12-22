Curated by Paata Ivanisvili

# Hostile audit of `constructor_A.md` (target `leja-complex-2`, problem N162)

Audited file: `targets/leja-complex-2/constructor_A.md`, md5 f10c46fd46dd480f7b18ffca5c63ac0e (checked at the start and at the end). Audit written Monday 21 December 2026, 22:50-23:30 PT.
I have not read `blind_statements_A.md` or any other `blind_*` file of the target. My scripts are in `code_audit_A/`; they are evidence only.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem A (Lambda_n <= n^{C_tau} for every compact K, T in K in the closed unit disc, every tau in (0,1], every start) | **VALID**, with the wording fixes F1, F2 |
| Theorem B (Lambda_n <= exp(C n^{1/2} log n) if the Green function is Hoelder continuous) | **VALID** |
| Theorem C ((cap K)^m <= norm of w_m <= (cap K)^m exp(C log^2 m), same K) | **VALID** |
| Novelty | A, B, C new as far as I can tell; credits F3, F4 to be added |
| Status of N162 | stays **partial**. The disc is settled for all tau; polynomial growth for general uniformly perfect K in C is open |

No gap was found. I checked every line of Sections 3-6. The two fixes to the proof text concern the wording of one reduction (F1) and one degenerate case (F2); no statement changes.

## 2. Required fixes

- **F1 (end of 6.3).** "Proposition 6 follows if such X_j can be chosen with S + sum log(|xi_j-z_j|/|z_j|) <= C(1+N) log(4n/d). (Then C_1 = C(1+N+l0) works...)" is not correct as an implication: the sum may be very negative, and then S is not controlled, while (6.4) has the factor tau^{-100 S}.
  Write instead the two separate bounds S <= C log(4n/d) and sum <= C(1+N) log(4n/d). Section 6.7 proves exactly these two bounds (S <= E <= C log(4n/d) by Lemma 10; the sum by the averaging argument), so nothing else changes and C_1 = C(1+N+l0) is right.
- **F2 (6.1(b)).** Chebyshev's inequality needs l0 > 0. For tau = 1 the statement (b) is empty for m >= 1, because then x_m is on T; for m = 0, G_0 = T. Say this in (b).
- **F3 (credit).** Sequences with a multiplicative error, with points allowed inside K, were introduced by L. Bialas-Ciez and J.-P. Calvi, *Pseudo Leja sequences*, Ann. Mat. Pura Appl. (4) 191 (2012), 53-75, DOI 10.1007/s10231-010-0174-x (tau-Leja = pseudo Leja of constant growth 1/tau). They remark that the argument of Taylor and Totik should give
  subexponential Lebesgue constants for constant growth; Totik 2023 proves this for all tau-Leja sequences and all K of positive capacity, without a rate. These two facts are the exact background of Theorems A and B.
- **F4 (scope of Theorem C).** Since w_n - T_n has degree < n and w_n vanishes at the nodes, w_n = T_n - (interpolant of T_n), where T_n is the monic Chebyshev polynomial of K; so ||w_n||_K <= (1+Lambda_n) ||T_n||_K. Under (H), ||T_n||_K <= n^C (cap K)^n (see 4.4 below). So for K on a line ([AN]) or on a circle (this project)
  or as in Theorem A, polynomial growth of ||w_n||/(cap K)^n follows already from the bound for Lambda_n. Theorem C is of interest for all other K. One sentence in Section 7 or 9 is enough.
- **F5 (sheet text).** Keep "partial"; say that Theorem B is weaker than the polynomial bound asked for; do not call Proposition 6 a substitute for the Key Lemma for general K. Accepted wording in Section 8.

Optional: in 6.1(b)-(c) mention that G_m is defined with the polynomial w_m, which has the interior nodes among its zeros (this is used correctly in Lemma 4).

## 3. Section 3 and Theorem C, line by line

**(P1)-(P3), Lemma 1, (3.1).** Correct. In Lemma 1 the discs of radius s about points of D(x_k,s) stay in D(x_k,2s), where |w_k| <= M e^{kG(s)}. With s = n^{-1/b}/2, G(s) <= A/n and k <= n give (3.1).

**Lemma 2.** (i) The function h = g_K - A r^b - g_{K_r} is harmonic at infinity with value -log c - A r^b + log cap K_r, and limsup h <= 0 at the boundary of U, where dist(z,K) = r <= 1. So cap K_r <= c e^{A r^b}. (ii) The mutual energy of two circles of radius r is at most log(1/|y_i-y_j|), the self-energy is log(1/r).
With r = q^{-1/b}: 2 sum log|y_i-y_j| <= q^2 log c + Aq + (q/b) log q. Correct.

**Lemma 3.** The three contributions are q l0, q log||w_s||, and Lemma 2 for the q points x_s, ..., x_{m-1}; subtracting (qs + q(q-1)/2) log c leaves (q/2) log c, which is covered by (1/2) log^+ c in L_q. The case j = 0 is trivial. Correct. This is the only place where the tau-Leja property enters the proof of Theorem C.

**The descent.** M_j > a_i for the q_i - 1 indices s_i < j < m, and M_j > a_i + 2L for the q_{i+1} - 1 indices s_{i+1} < j < m; s_{i+1} >= s_i. So the sum over s_i <= j < m is >= M_{s_i} + (q_i-1) a_i + 2L(q_{i+1}-1), and Lemma 3 gives 2L(q_{i+1}-1) <= (q_i-1)(M_{s_i}-a_i) + q_i L <= q_i L.
Hence q_{i+1} <= 1 + q_i/2, q_i <= 2 + m 2^{-i}, q_i <= 3 after ceil(log_2 m) steps, then q <= 2 (integers). The last two steps cost log^+(diam K/c) each. Final bound 2(ceil(log_2 m)+1) L_m + C = O(log^2 m), uniformly in the start. Correct.

## 4. Theorem B, line by line

**4.1 The source.** I compared the quotation with [P], Theorem 2.1 (arXiv:1307.6076 and the published version, Ark. Mat. 49 (2011), 149-173). It agrees in every term, formulas (2.1) and (2.2) there: the discrete energy is I^(Z) = -(2/(n(n-1))) sum_{j<k} log|z_j-z_k| (definition before Theorem 1.1 of [P]), it enters with the factor (n-1)/n, then -V_E, -(log r)/n, 2 m_E(Z), and 2 max g_E over dist(z,E) <= 2r;
the right side is omega_phi(r) + (D[phi]/(2 pi))^{1/2} (sum of these terms)^{1/2}. phi has to be continuous with compact support and finite Dirichlet integral. The theorem holds for every r > 0 and every compact E of positive capacity. I also re-derived it: smooth each point mass on a circle of radius r, compare the potentials of the smoothed measure and of mu_E, and use Green's formula and Cauchy-Schwarz.

**4.2 Step 1.** ((n-1)/n) I^(Z) = (2/n^2) sum_{j<k} log(1/|x_j-x_k|) <= -((n-1)/n) log c + 2(n-1) l0/n^2. Subtracting V_K = -log c leaves (log c)/n + 2(n-1) l0/n^2. Correct, including the factor (n-1)/n.

**4.3 Steps 2-4.** The circle mean of g_K about w in K with radius 2s equals int log^+(2s/|t-w|) dmu(t); this gives mu(D(w,s)) <= (A/log 2)(2s)^b, and (5.1) by integration. The Lipschitz constant of phi_w is 1/rho and D[phi_w] = 2 pi log(R_0/rho). With r = rho/n: omega = 1/n, -(log r)/n = O(log n/n), 2 max g_K <= 2A(2 rho/n)^b <= C/n.
So the total is O(n^{-1/2} log n) per node and (5.2) holds uniformly in w in K. In Step 4, truncation only increases the numerator, and at w = x_k no factor is truncated because |x_k-x_j| >= 2 rho; the single term j = k costs log(1/rho) = O(log n) in both cases. Correct.

**4.4 Uniformly perfect sets.** Ch. Pommerenke, Arch. Math. 32 (1979), 192-199 (reference checked with Crossref) gives the capacity density condition; the Hoelder continuity of g_K is stated in [P] after (2.3) ("It holds for all uniformly perfect sets", with the reference Carleson-Totik, pp. 562-563). Correct.
Remark for F4: if V_m is the maximal modulus of the Vandermonde determinant of m points of K, then V_{m+1}^{m-1} <= V_m^{m+1} (Fekete), V_{m+1} >= V_m ||F_m||_K for Fekete polynomials F_m, and log V_m <= (m^2/2) log c + C m log m by Lemma 2; so log||F_m||_K <= (2/(m-1)) log V_m <= m log c + C log m.

## 5. Theorem A, line by line

**5.1 Separation and 6.1.** (6.1) is Lemma 1 with s = 1/n, G = log(1+2/n). Lemma 4 is the Poisson-Jensen formula at x_m; zeros on T are harmless. It gives rho(x_m,x_i) >= tau for every pair of interior nodes, hence N = O(tau^{-2}) nodes in every hyperbolic ball of radius 1, and harmonic measure <= 1/100 for the bad part of T. (c) is immediate from the definition.

**5.2 Lemma 5.** At the step j the factor |X_j-x_j| is split off, and the reference for w_j may be changed to any point of G_j at the price tau^{-100}. The indices match: the point created at node j lies in G_j, the set of w_j = prod_{i<j}(z-x_i). Correct.

**5.3 Set-up of Proposition 6.** The arc |p+y_0| <= 4/n has length >= 8/n; each of the n+1 forbidden arcs has length <= 2 pi/n^2; 2 pi (n+1)/n <= 7.86 < 8 for n >= 4. The identity (X-y_0)(y-p)-(y-y_0)(X-p) = (X-y)(y_0-p) and (6.2) are correct, the distortion factor |X-p|/|y_0-p| is at most 1/(1-2/n) <= 1+4/n.
(6.3): |z_j| = |y_0-p||x_j-y_0|/|x_j-p| lies in [d/2, 4n^2]. (6.4) correct. For the final implication see F1.

**5.4 (F1)-(F6).** (F1) is Elementary Inequality 1 of [AN], with the same lambda (e^{e^lambda}(e^lambda-1) = 1, e^{-lambda} = 0.78219). (F2): concavity. (F3): c_1 = 0, c_2 = -ab/2, tail <= ab/(21|z|^2), and cos(1.46) = 0.1106 > 2/21 = 0.0952. (F4): -1/2 + (4/7)/8 = -3/7; log 9 < 24/7. (F5): 5/4 < log 4 = 1.386. (F6): the segment stays at distance >= s from the poles, because they are real; Taylor's formula with
second derivative <= 8/s^2. All correct.

**5.5 Lemma 7 (constructor's first doubt).** All cases re-derived.
 - |z| >= 8A: only 0.73 < t < pi-0.73 contributes, geometric series over dyadic shells.
 - (iii) with A < |z| < 8A: boundedly many hyperbolic balls, each point <= log 3.
 - (i) with a <= 512b: y >= b/50 bounded number of balls, each point <= log(1+20/9); y < b/50: x > 0.8997b, either |z-b| <= (0.18^2+0.02^2)^{1/2} b < b/5 and (F5), or (F6) with s = b/10 applies because x > 0.89b > 0.783b; layers of height h contain O(N b/h) nodes and each contributes O((h/b)^2), so the sum converges.
 - (i) with a > 512b: 0.9b < |z| <= 64b as before; 64b < |z| < a/8 by (F4), whose hypotheses 8b <= |z| <= a/8 hold; a/8 <= |z| < 8a: x > 0.1224a, distance from b more than 0.118a, (F6) with s = a/20.
 - (ii) by reflection. Real nodes: (F1), because 0.9 > 0.783.
 The constant is absolute; N enters linearly. **The doubt is settled: the lemma is correct.**

**5.6 The rules and Lemma 8.** The rules (S1)-(S4) and (R), (L), (U), (K) are exhaustive and disjoint, and (K) is the hypothesis of Lemma 7. Angles: (R), (S2): arctan((3/8)/(3^{1/2}/2)) = 0.4086; (U): sin theta >= 0.1925; (S3), (S4): the maximum of arg(z+4r) is arcsin(1/4) = 0.2527 (the text's 0.33 is enough), arg(z+r/8) >= 0.945. All are > pi/100. The targets are bounded intervals, so the new
points are not p. For nodes on T the node itself is an admissible new reference. For t close to pi (constructor's item 4) the angle tends to pi, no problem.

**5.7 Lemmas 9, 10 (constructor's third doubt).** All six event costs are correct (the largest additive constant is log 9 in (S3)). Lemma 10: every event except (S3) lowers Pi by at least log(20/19) (the worst case is 1.05*0.9 = 0.945 < 19/20). If |xi*| >= d/16 all references are >= d/16 and the total decrease is <= log(4n^2) + log(16n^2) + 2 log(16/d).
If |xi*| = b < d/16, then (S2) and (S4) are impossible because r >= d/2, so the first event is (S3); later (R) is impossible (r > 0.9b) and (U) never replaces b (b < r). Only a is replaced, a in [d/16, 16n^2]. **The doubt is settled: the number of events is O(log(4n/d)) also when the first reference is extremely small,** and the bound does not depend on |xi*|.

**5.8 The random path (constructor's second doubt).** Marginals: at (R), P(at -a) = alpha * (alpha'/alpha) = alpha', with alpha'/alpha < 1 because b' < b; the same for (L) and for (U) with one replacement; for two replacements and for (S3) the new position is drawn with the new weights. The node j is paid with the old reference, and the move goes to a point of phi(G_j) with the same j;
this is the order required by Lemma 5. The expectation of the node's term is exactly the cost, by linearity (no independence is needed). At most E+1 blocks of kept nodes, each <= C_2 N by Lemma 7. Hence some path has sum <= C(1+N) log(4n/d), and S <= E for every path. **The doubt is settled.**

**5.9 Section 6.8.** Upper bound ||P|| <= e n ||w_n||: correct. (a) Nodes with 1-|x_k| <= n^{-3} are moved to T at bounded cost. (b) Poisson-Jensen for P; int log|zeta-x_k| dh = log(1-|x_k|^2) <= 0 has the favourable sign; {delta < u} has harmonic measure <= 2n^4 u, so the first term loses O(log n); the second term is O(N tau^{-2} log n) by counting the nodes in annuli of the pseudohyperbolic
metric about x_k, with at most n nodes in the last annuli. The result is |w_n'(x_k)| >= n^{-C_tau} ||w_n||_T, and Lambda_n <= e n^2 n^{C_tau}. The thresholds n_0(tau) depend only on tau. Correct.

**5.10 Consistency with the negative result of this project.** The separated Key Lemma fails on the closed disc, by stacks of L concentric circles. These stacks are not tails of tau-Leja sequences of the disc if 3^{1-L} < tau. So there is no contradiction; the proof uses the tau-Leja property (Lemma 4) beyond separation.

## 6. Numerics (evidence only, one process)

- `check_lemmas.py` (output `out_check_lemmas.txt`): (F1)-(F6), the angle bounds of Lemma 8, and Lemma 7 on hyperbolic grids with a/b from 10^{-6} to 10^6: no violation; largest sum of the positive parts in Lemma 7: 0.37 for grids of spacing 1.
- `check_path.py` (output `out_check_path.txt`): the whole strategy of 6.6-6.7 on adversarial tau-Leja sequences of the disc (tau = 0.9, 0.6, 0.3, 0.1; interior, clustered, low-value and mixed choices; n = 60, 240), for many y_0 and k. With L = log(4n/d): E <= 1.12 L, cost of events <= 1.41 L, cost of kept nodes in [-0.05 L, 0]; (6.3), (6.4) and the existence of the new references
  (Lemma 8) never failed; the mean of the path cost agrees with the formula (z-scores <= 1.3). The observed exponent of |w_n'(x_k)| >= n^{-C} ||w_n|| is <= 0.71, 1.11, 1.76, 2.22 for the four values of tau.
- `check_BC.py` (output `out_check_BC.txt`): K = [-2,2] and K = two disjoint circles (capacity computed spectrally), tau = 1, 0.5, 0.1, three kinds of admissible choices: M_m <= 9 for all m <= 1200; the block inequality of Lemma 3 holds even with L_q replaced by l0 + log q; log(||w_n||/min_k |w_n'(x_k)|) <= 6.4 at n = 1200.
- `check_start.py` (output `out_check_start.txt`): tau = 1, starts a = 0, 0.5, 0.9, 0.99, 0.999, 0.9999, n up to 1023: max_k ||w_n/(z-x_k)||/|w_n'(x_k)| <= n^{0.9} in all cases, and |w_n'(x_0)| >= 1 up to rounding. No loss as |a| -> 1.

## 7. Match with the question; status

The sheet asks for (1) subexponential growth for regular K in C (known: Totik 2023), (2) polynomial growth for uniformly perfect K in C, for example in the form Lambda_n <= C n [diam K e^{nG(delta)}/delta]^C, (3) a substitute for the Key Lemma for complex points.

1. **What Theorem A settles.** For T in K in the closed disc, G(delta) = log(1+2 delta), so diam K e^{nG(delta)}/(tau delta) >= 2(2n delta)/(tau delta) = 4n/tau for every delta > 0. Hence Lambda_n <= n^{C_tau} is, up to the value of the exponent, the bound of [AN] in the form asked for, with constants depending only on tau. So the question (the form on the sheet, and Question 1.1 of the project's
   paper `paper/leja-complex`) has a positive answer for every compact K between a circle and the closed disc bounded by it: disc, circle, closed annulus, circle with some interior points added. (This remark is mine; it is one line.)
2. "tau-Leja points (tau < 1) on the disc" is listed as open on the sheet and is Problem 10.4 (`prob:disc`) of the project's paper. Theorem A answers it: yes.
3. For tau = 1 the exponent no longer depends on the starting point. The proof gives |w_n'(x_0)| >= n^{-C} ||w_n||_T >= n^{-C} with an absolute C; this answers the second question of Problem 10.5 (`prob:exp`) of the paper (is |Q(a)| >= n^{-C} ?): yes.
4. Theorem B: an explicit rate for every uniformly perfect K; weaker than (2). Theorem C: information on w_n only.
5. **Not answered:** (2) for general uniformly perfect K, and a Key Lemma for the quantity I_tau. Proposition 6 replaces the Key Lemma only for sets with T in K in the closed disc, because the references are points of T that need not be nodes.

**Recommendation: N162 stays partial (half).** The question is settled for the disc and open for general uniformly perfect K. (Another target, `leja-smooth-curves`, treats smooth outer boundaries; I have not audited it, and nothing here depends on it.)

## 8. Accepted wording for the sheet

Head line: "polynomial Lebesgue constants for Leja and tau-Leja points on every regular compact subset of a circle and on the closed disc (every tau in (0,1], every starting point, exponent depending only on tau); for every compact set with a Hoelder continuous Green function, in particular every uniformly perfect set, the explicit bound exp(C n^{1/2} log n)."

```latex
\textbf{Discs, all $\tau$.} Let $K$ be compact, $\{|z|=1\}\subset K\subset\{|z|\le1\}$, and $\tau\in(0,1]$. Every $\tau$-Leja sequence of $K$, with any starting point and with points allowed in the open disc, satisfies $\Lambda_n\le n^{C_\tau}$ for $n\ge2$, where $C_\tau$ depends only on $\tau$. For this class of sets this is the bound asked for in the Problem.

\textbf{A rate for general $K$.} Let the Green function $g$ of $K$ satisfy $g(z)\le A\operatorname{dist}(z,K)^b$ near $K$ (every uniformly perfect $K$ has this property), and let $(x_j)$ be a $\tau$-Leja sequence of $K$, $w_m(z)=\prod_{j<m}(z-x_j)$. Then, for $m,n\ge2$ and with $C$ independent of the sequence,
\[
(\operatorname{cap}K)^m\le\|w_m\|_K\le(\operatorname{cap}K)^m\exp(C\log^2m),\qquad \Lambda_n\le\exp(C\sqrt n\,\log n).
\]
For general $K$ of this kind only $\Lambda_n^{1/n}\to1$ was known before \cite{To}, and, for Leja sequences, $\exp(C\sqrt m\log m)$ in place of $\exp(C\log^2m)$ \cite[Corollary~2.3]{Pr}. The bound for $\Lambda_n$ is weaker than the polynomial growth asked for.
```

"Proof in brief" as in Section 11 of the constructor's text (it is accurate). "Still open: polynomial growth for general uniformly perfect K in C; a Key Lemma for the configurations generated by tau-Leja sequences." Do not write that the Key Lemma has been replaced for general K.

Credits on the sheet: Andrievskii-Nazarov (switching of references with two-sided weights, Elementary Inequality 1), Pritsker 2011 (Theorem 2.1; the test-function method), Steinerberger 2021 (averaging argument, the case s = 0 of Lemma 3), Bialas-Ciez and Calvi 2012 (pseudo Leja sequences), Totik 2023 (subexponential growth for all K and all tau), Ounaies 2017, Chkifa 2013, Calvi-Phung 2011 (tau = 1, start on T).

## 9. Literature check (21 December 2026, 22:50-23:25 PT)

- arXiv API, newest first: all:"Leja" with polynomial growth, Lebesgue, disc, pseudo, greedy logarithmic energy. New since the sweep: nothing on Lebesgue constants of tau-Leja sequences in C. Opened: arXiv:2610.40177 (Hofmann, Hecht, multivariate lower grids: disc Leja sequences with tau = 1 only), arXiv:2612.12279 (Do, Nguyen, Phung: condition number of Newton's formula, other question),
  arXiv:2612.03754 (Denktas: greedy sequences for the second Bernoulli kernel, not the logarithmic kernel), arXiv:2604.14326 (spheres of dimension >= 2), arXiv:2607.01836v2 (Pouchol: upper bounds only on the real line), arXiv:2406.11499 (Pouchol, random Leja points: quotes only subexponential growth for pseudo Leja points in C), arXiv:1411.5527, arXiv:1503.01731, arXiv:1612.00519.
- Papers citing Totik 2023 (4 in Crossref) and web searches (6): no bound better than subexponential for tau < 1 on the disc, and no rate for general uniformly perfect K. For the norms of Leja polynomials the best general bound found is [P, Corollary 2.3], exp(C m^{1/2} log m).
- Phung Van Manh, *On the limit points of pseudo Leja sequences*, Dolomites Res. Notes Approx. 4 (2011), 1-7: pseudo Leja sequences of the disc whose limit points fill the closed disc. The growth constants there are unbounded. This is consistent with Lemma 4: a tau-Leja sequence has at most N(tau) points in every hyperbolic unit ball, so it has no limit point in the open disc. The paper has no bound for Lebesgue constants.
- Not opened: M. Goetz, *On the distribution of Leja-Gorski points*, J. Comput. Anal. Appl. 3 (2001), 223-241 (discrepancy; only the review data); the full text of Totik 2023 (abstract and quotations only).

**Novelty verdict: Theorems A, B and C are new as far as I can tell.** B is a short application of Pritsker's theorem. [P], Theorem 2.2 and Corollary 2.3, already give for Leja points ||w_n||_K <= c^n exp(C n^{1/2} log n) (his (2.6)) and two-sided bounds for |w_n| where g_K > 1/n (his (2.5)); added here are the lower bound for |w_n'| at the nodes, by the truncated test function and the separation,
and the conclusion for Lambda_n. A and C contain new arguments (Lemma 4 with harmonic measure, Lemma 7, the descent of Section 4).

## 10. Notes for the recorder

- Append F1-F5 as an errata section to `constructor_A.md`.
- Sentences of the sheet that become outdated: the head line ("for Leja points (tau = 1) on the disc with any interior starting point (exponent depending on the start)"), "What remains", the paragraph "Discs", the clause "or for tau-Leja points on the disc" in "The separated Key Lemma fails as well", and "Still open".
- Sentences of the paper `paper/leja-complex/main.tex` (md5 0e2a464f28ca80e9e730026f4fdb413f) that become outdated or can be sharpened, not changed by me: lines 99 and 152-155 (results and novelty), Remark `rem:C` (line 475), Remark `rem:fail-scope`(1), (2) (lines 739, 741: "Question and Problem `prob:disc` remain open", "is open"), Problem `prob:disc` (line 799: answered), Problem `prob:exp` (line 804: second question answered).
- The target has no code folder; the numerics of Section 7, item 7 of the constructor's text cannot be reproduced from the repository. They are not used in the proofs, and my scripts cover the same inequalities.
