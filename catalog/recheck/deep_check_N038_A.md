Curated by Paata Ivanisvili

# N038: first deep reading (reader A) of a claimed solution

FINAL VERSION, Tuesday 22 December 2026, 02:31 PT. History: first version Monday 23:56 PT; version 2 (own verdict on everything except Proposition 4.2) saved Tuesday 01:23 PT, **before** I opened the report of reader B (`deep_check_N038_B.md`). The table in Section 3 and Sections 5.1, 5.2 are those of version 2; some equation numbers were shifted there and are corrected here. Third-party sources only in /tmp.

## 1. Verdict

| item | result |
|---|---|
| Claim | Fav(K_n) ~ C log n/n, C = (18/pi) sum_{j>=0} 8^{-j} (1+16^{-j}/4)^{-3/2} = 4.9016674767...; hence c log n/n <= Fav(K_n) <= B log n/n for all n >= 2 |
| Source | Y. Peng, H. Tang, Z. Zheng, *The exact asymptotic for the Favard length of the four-corner Cantor set*, preprint 2612.01998v2 (14 December 2026, 28 pp.). PDF md5 1dc620ac1d02d62e36db3531f2af8f50, main.tex md5 8816808e7da153c667587179edbcc4d2 |
| Text of the preprint without Proposition 4.2 | **VALID**, no repair needed, no computation used |
| Proposition 4.2 (integrable bound for E_j/D_k on the slopes [c,1], c > 1/2) | **GAP in the text**: the inequalities are quoted from formal files with a very large certificate |
| Repair: own proof of Proposition 4.2 by reader B (his Section 4, file version of 01:29 PT) | **VALID**. I checked it line by line (Section 4 below); its finite computation is confirmed by my own program in exact integer arithmetic, written from the text of his lemma before I opened his code |
| **Whole theorem** | **VALID WITH FIXES.** With this repair the proof is complete and does not depend on the formal supplement |
| Question of the sheet | answered completely: phi(n) = log n/n, p = 1 |

For the question of the sheet (order of magnitude) a much shorter part of the proof is enough; it is written out in Section 6. So the answer does not depend on the long Sections 5-7 of the preprint.

## 2. Match with the question

Theorem 1.1 (quoted, formulas in plain text): "For the deterministic four-corner approximants, lim n F_n/log n = C = [the series above]. In particular F_n ~ C n^{-1} log n, and there are absolute constants 0 < c < B such that c(log n)/n <= F_n <= B(log n)/n for every integer n >= 2." Here C_0 = [0,1], C_{n+1} = C_n/4 u (C_n+3)/4, K_n = C_n x C_n, F_n = (1/pi) int_0^pi |pi_theta K_n| d theta.

Question (sheet, verbatim): "Find an explicit function phi with c phi(n) <= Fav(K_n) <= C phi(n) for all n >= 2 (absolute constants 0 < c <= C < infinity). In particular, determine whether Fav(K_n) = n^{-p+o(1)} for some p, and find p."

Same sets (digits 0 and 3 in base 4, side 4^{-n}), same normalisation 1/pi over [0,pi], same range n >= 2, absolute constants. Nothing of the question stays open. (Not claimed: values of c and B, a rate of convergence.)

## 3. The preprint, statement by statement

| Statement | Verdict | What I checked |
|---|---|---|
| Section 2: sum over the shells, (2.5), changes of scale (2.6), (2.7), coefficient (2.8) | VALID | all formulas recomputed; L_{m+1}(s) = L_m(4s)/2 = 2s L_m(1/(4s)) for 0 < s <= 1/2; weights 8^{-j}; F_0, F_1 (also numerically) |
| (3.1), Lemma 3.1 (localized second moment) | VALID | re-derived; d = log_4(8/3), c_0 = (3d-2)/2 = 0.0613, c_0/(2+c_0) > 1/40, c_0/8 > 1/160; E_i = 1+2(D_0+...+D_{i-1}) also in exact arithmetic for i <= 4 |
| Lemma 4.1 (stopping) | VALID | re-derived with all constants |
| (4.3)-(4.5), (2.2): estimates near t = 1/2 | VALID | re-derived; no certificate |
| Proposition 5.1, (5.2) covariance | VALID | pair identity re-derived and tested in exact arithmetic (4 slopes, i, d <= 2); Jacobian s s' p^2/B; errors O(b^2 s') and O(b^3 (s'/b)^{1/2}) |
| Proposition 5.1, (5.3) third moment | VALID | coordinates (5.5), Jacobian, count of triples and factor 1/(16q) in (5.6), compared with the brute-force third factorial moment for i <= 4; (5.8): 4^{eta+(1+eta)sigma} 3/4 = 0.856 < 1; prefix count (5.10); d <= 64T^{-3}; decay 4^{-29s/8192} <= 4^{-s/512}; total n^{-12} |
| Proposition 6.1 (Laplace transform) | VALID | (6.2)-(6.5) re-derived; delay r, cut-off chi, cancellation word by word; 1/lambda grows by lp per block |
| (6.6) flatness, (6.7) transfer, (2.3) | VALID | re-derived; order of limits: n, then A, then delta |
| Proposition 4.2, (4.6) | GAP in the text, repaired | Section 4 below |
| (4.7), Lemma 7.1 (cubic estimate), (7.2), (2.4) | VALID, given Proposition 4.2 | nested events, plateau of phi, recursion B_{j+1} <= B_j + C_M(dT^2+T^{-eta})B_m; success probability d_0^2/(512K) |
| Section 8.1: D_j >= 3^{-j}p, (8.1), (8.3) | VALID | re-derived; 4^{1-2d} = 9/16; (8.3) needs b <= m |
| Section 8.2: criterion (8.4), growth test, inverse-square test | VALID | re-derived; (8/7)^4 9/16 < 1, (2309/2000)^4 < 16/9 |
| Section 8.3: dual test (8.5) | VALID | re-derived (Jensen, y = 4x+s) |
| Section 8.4 and the table of the eight rows | not used | sketch; the required inequalities are only in the formal files |
| Section 9: enclosure of the constant | VALID | own exact rational computation: 4.901667476774129078226... |

## 4. The proof of Proposition 4.2 by reader B

### 4.1 Line-by-line check (numbers as in his report)

| Step | Verdict | What I checked |
|---|---|---|
| Reduction to (4.1) | VALID | E_j/D_k <= 2j + 1/D_0 + sum_i E_i(1/D_i-1/D_{i-1})_+ for k >= j |
| Tool (A), inverse squares | VALID | re-derived: the i-th term is <= (i+1)^C (tau^{1/4} rho)^{i/2} V^{1/2}, tau = 9/16, so rho^4 < 16/9 suffices |
| Tool (B), (4.2) | VALID | d alpha d beta = 9 abs(xi) d xi dz; strings with entries -1, 0, 1 are determined by their base 4 sum; period 4^K; sum over R dominated by R ~ T because 4^{-4} < 4/9 <= tau; numerical control of the ratios: 0.46 (nu_0, both cases), 0.56 (nu_1) |
| Reindexing in case B | VALID | U = 3/(1+4t) = (3-u)/(1+u), Lambda u = V, Lambda(3-u) = 4U, V+Lambda = 4, V < 2 Lambda; the mean over i_l of phi((4y+V i_l)/Lambda) is comparable with phi(y); y_j is an interior point because Lambda - U = 1 and U < 1 |
| Step 1 (runs of length <= k_0) | VALID | nu_1 >= nu_0/Lam on {r <= Lam}; the tilted sum has the law nu_h; r-th moment and change of variable for each prefix; (Lam^q theta^{k'})^{-r} = e^{-Qa} theta^{-Qk_0-rk'}; freezing of the slope is allowed because k' <= k_0 <= j |
| Step 2, range j+k_0 <= n <= 2j | VALID | active mass <= C 4^{-j} D_j; (4.2) with tau_0^{k_0}(9/16)^{n-j-k_0} |
| Step 2, range 2j < n < 2(j+k_0) | VALID | active mass at depth M' at most C theta_+^{k_0} D_j 4^{-M'}; with m = M'-j one has n-j-k_0 >= 2m-1, and (9/16)^2 < 11/24 |
| Step 2, range n >= 2(j+k_0) | VALID | Y is comparable on bins (its derivative is <= C 4^{M'} Y) and bounds the active mass; n/2 >= 2k_0 |
| (4.4), induction | VALID | in the version of 01:29 PT the argument is written out and correct |
| Step 3 | VALID | with k_0 ~ kw the exponent is -QMw + (QM-1)w = -w |
| T_n in L^{q'} implies (4.1) | VALID | take eps with 2(1+eps)/(2-eps) <= q' < 1/M |
| Tests (I), (II), (III) | VALID | re-derived; near abs(x) = 1: L_{nu_1}g = g on the linear tail, 4nu_h(1,1) = 1 (case A), 4/9 (case B), 16nu_0(1,1) = 2 and 4/3 |
| Finite computation | VALID | own program, Section 4.3 |

### 4.2 Details which the text leaves to the reader (no statement changes)

1. *(4.2) for K < k_1 and for the z-derivative.* Let 0 <= w(pi) <= prod lambda_l be weights on strings of length b, and let psi(alpha,beta) = 4 phi(alpha/2CR) phi(beta/2CR). Then psi >= 1 on the square abs(alpha), abs(beta) <= CR, and psi has a nonnegative Fourier transform. Hence int psi |w^|^2 = sum w(pi)w(pi') psi^(...) does not decrease if w is replaced by the product weights; then drop the factors with index > K (modulus <= 1) and use the period 4^K. For the derivative apply this to w = c and to w = c(N+2/3) <= (4/3) prod lambda_l.
2. *Case B, second range.* The weight of the suffix depends also on the entry i_{M'} (three values). Take the maximum over these values as well.
3. *Case B, forced digits.* For the variable y only the extreme pair keeps the path inside as soon as abs(y) > 1-U/4 (not 3/4). As U >= 3/5, it is enough to take the constant c of the bins small.
4. *Step 3, layers with l > Mw.* The set {T_{k_0} >= e^{Mw}} has measure <= poly e^{-QMw} rho^{k_0} <= poly e^{-w}.

### 4.3 The finite computation, by my own program

Programs and complete output: `catalog/recheck/code_N038_A/`. They were written from the text of Lemma W and use only integers for every final inequality; floating point only proposes the test functions. All statements are for every slope of the closed cell. Endpoints of the cells are multiples of 2^{-34}. In (I) g is L_u^b(phi) rounded to integers, linear near 1, and a is a step function; in (II) and (III) all functions are step functions (psi linear on the last cell). I use the one-step inequalities T a <= K a, L psi >= theta psi, L psi_+ <= theta_+ psi_+. The final condition is checked in rational arithmetic in the form

rho sigma theta^{-2Q} (theta_+/theta)^{2(Q-1)} < (24/11)^{Q-1}  (for Q = r, q = 1; this is M < 1).

| slopes u = 3t/(1+t) | test | cells | certified |
|---|---|---|---|
| [1, 1.283203125] | inverse squares, needed rate < 1.154700 | 91 | rate <= 1.154443 |
| [1.283203125, 1.2880859375], contains t = 3/4 | Lemma W, case B, Q = r = 3 | 12 | M <= 0.9278 |
| [1.2880859375, 1.49609375] | inverse squares | 452 | rate <= 1.154423 |
| [1.49609375, 1.5], ends at t = 1 | Lemma W, case A, Q = r = 4 | 25 | M <= 0.9977 |
| the window at t = 1 again, cross-check with other exponents | Lemma W, case A, Q = r = 3 | 24 | M <= 0.9932 |

The cells cover 1 <= u <= 3/2 without a gap (580 cells without the cross-check, less than two minutes of computing time). My values of M are larger than those of reader B because my meshes are coarser; the program stops as soon as the bound is below a prescribed limit. Only M < 1 matters.

*Is the true margin larger?* Yes. Direct computation at the two exact-overlap slopes (no test functions) gives per step: t = 1: int f_b^{-4}: 2.53, int (L_{nu_h}^b 1)^4: 3.418, theta = theta_+ = 1; t = 3/4: int f_b^{-3}: 1.42, int (L_{nu_h}^b 1)^3: 2.149. This corresponds to M = 0.943 at t = 1 and M = 0.811 at t = 3/4. All certified values lie above these numbers, as they must. For Q = r = 2, 3, 4, 5 the true values of M at t = 1 are 1.042, 0.960, 0.943, 0.947, so the choice Q = 4 of reader B is the best of these.

*Plausibility of the proposition itself* (own floating-point computation, 700 slopes per range): the mean of T_n over [0.9948,1] is 1.779, 1.802, 1.808 for n = 8, 10, 12; over [0.7474,0.7525]: 3.71, 3.73, 3.74; the mean of E_n/D_n - 2n stays bounded.

## 5. Special points of the task

**5.1 Where the logarithm comes from.** Only from the directions tan(theta) = +-4^{-j}/2 and +-2*4^j, j >= 0. Near t = 1/2 the relevant slopes are t = 1/2+h with 1/n < h < b, and each dyadic shell of h contributes (9/4) log 2 to n int L_n. All errors in the window n^{-1+gamma} <= a <= n^{-gamma} are uniform in a; outside only upper bounds are used. At other slopes with an interval as projection D vanishes much more slowly (heuristically like abs(t-t_0)^a with a = log_4(4/3) = 0.21 at t_0 = 2/3), so 1/D is integrable there; this is part of Proposition 4.2. The hard slopes for the uniform bound are the exact overlaps 3/4, 255/256, 1023/1024, ..., and 1.

**5.2 Constants that depend on the finite computation.** Only B_c and W_c of Proposition 4.2. They enter the uniform integrability (4.7) on [c,1], then (2.4), then the band estimate (2.5), hence B and the existence of the limit. The value of C and the constants b, H in (2.2) do not depend on it.

**5.3 Shorter proof of the upper bound.** Yes, see Section 6: Sections 5, 6 and 7 of the preprint are not needed for the order of magnitude. Proposition 4.2 (or at least int_c^1 E_{r+1}/D dt <= C r with r ~ log n) cannot be avoided: P_n >= 1/E_n by Cauchy-Schwarz, so the upper bound itself implies int_c^1 n/E_n dt <= C log n. The neighbouring preprint arXiv:2612.32861 gives such a bound only with a power of log n. I know no proof without any computation, but the computation is now small (Section 4.3).

## 6. Complete short proof of Fav(K_n) <= B log n/n

Let A_m = int_{1/2}^1 L_m(t) dt.

*Step 1: reduction.* By symmetry F_n = (4/pi) int_0^1 L_n(s)(1+s^2)^{-3/2} ds <= (4/pi) int_0^1 L_n(s) ds. For s = 4^{-j}v with 1/4 <= v <= 1 and j < n, (2.6) gives L_n(s) = 2^{-j} L_{n-j}(v). If 1/4 <= v <= 1/2, put t = 1/(4v); then L_{n-j}(v) = 2v L_{n-j-1}(t) and 2v dv = dt/(8t^3) <= dt in absolute value. Hence

int_0^1 L_n ds <= sum_{j<n} 8^{-j}(A_{n-j} + A_{n-j-1}) + 2*4^{-n}.

So it is enough to show A_m <= C log(m+2)/(m+1): the terms with j <= n/2 give C' log n/n, the others at most C 8^{-n/2}.

*Step 2: near 1/2.* On [1/2,1/2+1/m] use L_m <= 2. For the shells I_a = [1/2+a,1/2+2a], a = 2^i/m <= b, the estimate (2.2) gives int_{I_a} L_m <= (H/m)(1+a log m). There are at most log_2 m + 1 shells and the sum of the a is at most 2b. Together: at most C log(m+2)/m.

*Step 3: the rest, c = 1/2+b.* Apply Lemma 4.1 with kappa = 2 and r = 960 log_4(m+2), rounded up. Outside a set of slopes of measure C m^{-2} one has m P_m <= C(1+E_{r+1}/D), and by Proposition 4.2 (k -> infinity) E_{r+1}/D <= B_c(2+r+W_c). Hence

int_c^1 L_m dt <= 2 int_c^1 P_m dt <= (C/m)(1 + r + int W_c) + C m^{-2} <= C log(m+2)/m. QED

Used (numbers of the preprint): (2.6), Lemma 3.1, Lemma 4.1, (4.3), (4.4) and (2.2), all without computation; and Proposition 4.2 with the proof of Section 4. The lower bound c log n/n is the refereed theorem of Bateman and Volberg.

## 7. The weakest points and why they hold

1. *Proposition 4.2 near t = 3/4 and t = 1.* Inverse moments alone fail there (rates 1.197 and 1.391 against 1.1547). The repair changes the digit law on one block of k_0 digits. The new law keeps the mass (theta ~ 1) and has the smaller mean square 11/24; the price is one tilted moment. The inequality M < 1 has a true margin of 6 % at t = 1 and 19 % at t = 3/4, and it is certified by three independent programs (two by reader B, one by me).
2. *Later digits after the block.* The increments must be summed for all n, also when half of the digits lie inside the block. The three ranges of Step 2 cover this; the needed inequality is (9/16)^2 < 11/24.
3. *Third moment, (5.3) of the preprint.* Long chain of parameters; the net exponent 29/8192 against the needed 16/8192.
4. *Delayed weight, (6.4) of the preprint.* The cancellation holds word by word, not on intervals; I recomputed the example -1/96. The gain r/L ~ 1/log n is small but sufficient.
5. *From O(log n) to o(log n) on [c,1].* (2.4) needs the cubic estimate on sets of slopes of almost full measure and uniform integrability; the order of the choices (M, d_0, K) is correct.

## 8. Attempts to refute, numerics

- Own values of Fav(K_n) by sorting all intervals: 0.92794, 0.8437, 0.7788, 0.7264, 0.6828, 0.6454, 0.6126, 0.5842 for n = 2,...,9 (quadrature error about 10^{-3}). n Fav(K_n)/log n = 2.247, 2.257, 2.286, 2.322, 2.357, 2.393 for n = 4,...,9: slowly increasing, compatible with the limit 4.90, not decisive. The values agree with those of reader B within the quadrature error.
- No conflict with known results: lower bound c log n/n (Bateman-Volberg), upper bound (log n)^A/n (arXiv:2612.32861, checked twice here).
- A first floating-point estimate of mine for the tilted moment at t = 3/4 (2.04) was below the direct value 2.149. The cause was a careless interpolation at jumps in that exploration; the exact program gives 2.14904 for this single slope. No certificate is affected.

## 9. Provenance and reception

Preprint server, version 2 of 14 December 2026, unchanged at 01:51 PT today (versions 1, 3, 4 not available). Three named human authors; automated assistance disclosed by the authors. They state that a clean build of the formal supplement has not been verified. Not refereed. No erratum, withdrawal, objection or published independent check found. The idea of auxiliary digit laws near t = 3/4 and t = 1 is due to the preprint; the repair in the form of Lemma W is a result of this project (reader B).

## 10. Proposed text for the sheet

> **Literature status:** SOLVED (preprint \cite{PTZ26}, not refereed; proof checked independently twice by this project, one proposition replaced by an own proof). Answer: phi(n) = log n/n, so p = 1, and the lower bound of Bateman and Volberg \cite{BV10} is sharp.
> *Solution.* Peng, Tang and Zheng \cite[Theorem 1.1]{PTZ26}: Fav(K_n) ~ C log n/n with C = (18/pi) sum_{j>=0} 8^{-j}(1+16^{-j}/4)^{-3/2} = 4.9016...; hence c log n/n <= Fav(K_n) <= B log n/n for all n >= 2. The main part comes from directions close to the slopes +-4^{-j}/2 and +-2*4^j, where the projection is almost an interval.
> *Check.* One proposition (an integrable bound for a quotient of energies, for slopes in [c,1], c > 1/2) rests in the preprint on a large certificate that is checked only by a formal proof. This project replaced it by an own proof with a short finite computation, verified by independent programs (`catalog/recheck/deep_check_N038_B.md`, Section 4; `deep_check_N038_A.md`, Sections 4 and 6). Automated assistance disclosed by the authors.
> *What stays open:* nothing of the stated problem. (The constants c, B are not computed.)

Bibliography:
- [PTZ26] Y. Peng, H. Tang, Z. Zheng, *The exact asymptotic for the Favard length of the four-corner Cantor set*, preprint 2612.01998v2 (14 December 2026), https://hexagonmath.org/2612.01998v2; not refereed; automated assistance disclosed by the authors.
- [BV10] M. Bateman, A. Volberg, *An estimate from below for the Buffon needle probability of the four-corner Cantor set*, Math. Res. Lett. 17 (2010), no. 5, 959-967.

## 11. Comparison with reader B

Agreement on every statement of the preprint, on the only gap, and on the final verdict. Differences: (a) he covers the slopes near t = 1/2 with inverse squares, the preprint with the growth test; both work, and my program confirms inverse squares from u = 1 on. (b) He calls c and B "not effective". I see no non-constructive step; the constants are only not computed. This does not matter for the question. (c) Before I opened his report I had an own certificate for the ordinary slopes, u in [1.0104,1.2855] and [1.2859,1.4990] (inverse squares, 777 cells), and for the two remaining windows only a floating-point version of the method of the preprint. His Lemma W is simpler, so I did not pursue this.
