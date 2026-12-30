Curated by Paata Ivanisvili

# N131, weighted reflection theorem (Theorem Rw, Lemma 8w, Theorem W, Corollaries W1, W2): hostile audit

Target: `n131_O_audit_version/weighted_reflection.md`, md5 0d27366179c889d2b504cb741b2d4ad6 (checked), 80 lines. Started 30 December 2026, 11:23 PST.
Role: hostile auditor; the same auditor as for limit_theorem.md ("[L]", report `n131_R_audit_hostile.md`). No other audit of this text was read.

## Verdicts

**All claims are correct relative to [L], which I audited before (valid, one missing hypothesis in its Lemma 2). No fatal error, no gap in the idea; five small corrections (list of issues). The same missing hypothesis of Lemma 2 of [L] has to be added in Lemma 2w.**

| claim | verdict |
|---|---|
| Section 1, (1.1)-(1.5) with weight | VALID WITH FIXES (issue 2, cosmetic) |
| Lemma 2w, Lemma 3w | VALID WITH FIXES (issue 1: norm bound in the second case) |
| Section 3 (good enlargement), Sections 4, 5 | VALID |
| Proposition 9w (contact set and complement) | VALID |
| Theorem Rw | VALID |
| Lemma 8w | VALID (issue 3, cosmetic) |
| Theorem W | VALID (issue 4, cosmetic) |
| Corollary W1 | VALID |
| Corollary W2 | VALID, for any beta_i that are universal bounds; their source (one_set.md) was not audited |

## Log of the audit (step - what I checked - result)

### Section 1 (attack point 1)

* Setting: l_s(x) is a maximum over |x'-x| <= s; for x not in S_s all these x' are off S. Correct for upper semicontinuous l. The sentence "the intervals of constancy keep their number and have lengths >= c for all s <= 3s_0" excludes steps that are single points (upper semicontinuous step functions may have them; then l_s has a step of length 2s). COSMETIC: require steps of positive length.
* (1.1): recomputed; a larger s means a smaller set and a smaller weight. Correct.
* (1.2): polynomial argument on each interval of constancy; at a jump the bound holds with the smaller of the two values. Correct.
* (1.5): the exceptional x (in S_{s'} minus S_s, or l_{s'}(x) > l_s(x)) lie on the LOW side of a point of A_s, within delta. Next to them, away from that point, the same step continues with the same value for both parameters; so the neighbour interval J carries the bound with l_s(x), not with the higher value. Two-constant estimate in D(x,c) minus J: harmonic measure of the circle O(sqrt(delta)), |F| <= e^{Ct} there. The contribution of these x to ||F||_s^2 is <= t^C e^{2C sqrt(delta) t}. Imaginary shifts: x may be an end point of its interval J, harmonic measure at x+i tau is O(sqrt|tau|). Correct. So the jumps of the exponent do not spoil the equicontinuity: the metric is continuous although the constraint jumps.
* (1.4): R_1 beyond the support of l_{3s_0}; the real form p_y(e_j) <= t^C is stated here (in [L] it is only used).

### Sections 2 and 3

* Lemma 2w: p_{s,w}(e) <= t^C e^{pi t l_s(x)} on D(x, eta t^{-2}) by (1.5), (1.2). Every term of V.e carries the same factor e^{pi t l_s(x)}, which the weight removes; h.e is bounded without the factor and l_s >= 0. Correct, with the same missing norm hypothesis in the second case as Lemma 2 of [L] (issue 1 of that report).
* Lemma 3w: follows.
* Section 3: d/ds of ||F||_s^2: every jump of l_s moves with speed 1 into the side of the smaller l, that is of the larger weight; so the derivative is minus the sum of (difference of the weights)|F(p)|^2. Gram matrix derivative as in [L] with omega_p^{1/2}F(p). (3.1) follows from (1.5). Lemma 4(a): sets and weights coincide in D(w_0,2r). Lemma 4(b): 1(b) holds for every weight on R minus S_s. Correct.
* Sections 4, 5: only points of U occur; correct.

### Section 6, Proposition 9w (attack point 2)

* The set of the good x_0 (Fatou limits of the roots from both sides, Lebesgue point of J) has full measure in D and R; whether x_0 is in C or in N is asked for this one point only. The argument is pointwise: no regularity, no measure and no structure of C is used. chi is the limit along the fixed subsequence (one further diagonal choice), equicontinuity by (1.5). Correct.
* Case C: |log p_{x_0}(e_n)| = t_n|chi_{t_n}(x_0)-pi a| <= T_n/n is possible because for fixed n (fixed r_n) t_n may be taken as large as we like. So (e_n) is a class of size exactly 1 in the dual space, nonzero. (gamma): p_x(e_n) <= Ct_n for x = x_0+r_n xi, since l_s = a on D. (alpha): the correction uses the extremal vector E_n with e.E_n = 1, |E_n| = 1/p(e) (it replaces e_1 of [L], whose norm would be too large relative to 1/p(e) if a > 0); recomputed: the change has the norm |e_n.V_n|/p(e_n), small on the scale T_n. (delta): e_n is real, so e_n.J_nV = e^{-t psi}conj(e_n.V). Correct.
* Case N: for a constant section V with |V|_{x_0} = 1 the exponents of |V|_w on D(x_0, r_n) are O(t_n r_n) by 6c, while |V.e| <= p_{x_0}(e) <= e^{t_n(pi a-3 eps)}. Third case of Lemma 3w needs |V.e| <= e^{tb+pi t a} with tb >= -C t_n r_n: true as soon as C r_n <= 3 eps. So the mean value inequality holds for EVERY V, that is gamma^+ + gamma^- >= 0 on all of V_b; together with (beta) for the adapted basis the slope jumps vanish there. (gamma), (delta) are indeed not needed. Correct.
* psi(x_0) > 0 is used only in case C, (delta). In case N the inequality (6.1) holds without it.

### Section 7, Theorem Rw

* 7a: unchanged because l = 0 for |x| >= R_1-1 and |e_j|_w has the old bound (weight <= 1). l_s(2c-x) <= l_s(x): both cases y' > c and y' <= c recomputed; in the first x' = 2c-y' is off S because |x'-x| <= s and x is off S_s. (ii): the bound e^{pi t l_s(x)} for the reflected function is what Lemma 2w asks for. Correct (norm hypothesis as in [L]).

### Section 8, Lemma 8w (attack point 3)

* |D(y)|^2 <= det K(y) for the part of an orthonormal basis: K(y) >= RR^* as forms, determinants are monotone. So the factor p_y(e)^2 <= Ct^2 e^{2 pi t l_s(y)} appears once, as the length of the direction e, and det Kbar(y) <= e^{o(t)}det Kbar(x_0) because the quotient form is the infimum over v+Ce of a form that is dominated for ALL v. This is simpler than 7c of [L] (no minors K^{(j)}) and correct; it also proves 7c.
* |y| >= R_1: det K(y) <= t^C and det Kbar(x_0) >= c, so the boundary value there is <= log det Kbar(x_0)+C log t; l_s = 0 there. Correct.
* (F3) is quoted for continuous boundary functions, l_s is a step function. COSMETIC: l_s is bounded and upper semicontinuous, hence a decreasing limit of continuous functions, and E_x is continuous along decreasing sequences.
* Constants: log p, not log p^2, on the left: |Sigma|u+E l with the factor pi t. Consistent with [L] (l = 0) and with the definition of A.

### Section 9, Theorem W (attack point 4)

* c_R, c_L in [a,b]; b-c_L = (l+e_L)/2, c_R-a = (l+e_R)/2, c_L <= c_R. 
* Condition (i) for c in [c_R, b+g_R/2], e_R > 0: S beyond c lies in (c,b] or [b+g_R,b_*] (nothing lies in the first gap). Images: lower bound 2c-b_* >= 2c_R-b_* = a in both cases. Upper bound: for x in (c,b] the image is < c <= b; for x in [b+g_R,b_*] it is <= 2c-b-g_R <= b, exactly because c <= b+g_R/2. For c in (b,b+g_R/2] only the second case occurs. So every image lies in the ONE component [a,b]; the other components on the left are not needed. For e_R = 0: c in [(a+b)/2,b] images [2c-b,c), c >= b nothing to reflect. Correct.
* Condition (ii): for x < a: y-b = (a-x)+2(c-(a+b)/2) >= a-x, this needs c >= (a+b)/2, true since c >= c_R. For x in (b,c), x off S: y > x. So l(y) <= l(x). It is used only for x off S, and then y is off S by (i). Correct. The weight has to be a function of the distance to [a,b] on BOTH sides; this is why W2 takes the same L on both sides.
* (A): image c_L, mirror (x+c_L)/2 <= b+g_R/2 iff e_R+s <= (l+e_L)/2+g_R. From (W1) e_R <= l/2-e_L/2, so there is room g_R+e_L > 0. Correct also for x in S_s minus S and for x in the first gap.
* (B): lower condition x_0+y >= c_L+b >= 2c_R iff e_R+e_L/2 <= l/2, this is (W1); upper condition c_R+b_* <= 2b+g_R iff 3e_R <= l+2g_R, this is (W2). Both are needed for the worst positions x_0 = c_L, y = b and x_0 = c_R, y = b_*, and both are attained as equalities, so no room is lost and none is missing. y > b_*: trivial mirror to b_*, which is a point (not in R minus S_s) at which the same mirror argument works. e_R = 0: 2c >= c_L+b >= a+b. Correct.
* x_0(t) may jump with t; the mirrors c = (x_0(t)+y)/2 stay in a compact set of admissible mirrors, and Theorem Rw is uniform there. s(t) and the subsequence do not depend on c. Correct.
* Limit s_0 -> 0: "uniformly on [a,b] (up to the end points ...)" is loose. COSMETIC. Fix: "For y in S_s minus S near an end point p of S E_y^{S_s}l_s(X) = l(p+-)+O(sqrt s) (l(p+-) the value of l next to p); outside S_s l_s differs from l only within s of a jump of l, and jumps have a positive distance from S, so for x in S this set is hit with probability <= Cs. By the strong Markov property |E_x^{S_s}l_s(X)-E_x^S l(X)| <= C sqrt s for all x in S."

### Corollaries W1, W2 (attack point 5)

* W1: l = 0; A(S,Sigma) <= |Sigma| max_{[a,b]}u_S <= |Sigma|m(S). The conditions contain the thirds of [L] (e <= l/3 gives (W1), (W2)). They do not contain case (2) of [L] (one satellite with e_R <= l/2 and a small gap): there the centre of S_2 is a further mirror. The text says so in Remark (2). Correct.
* W2: F has int over R minus T of |F|^2 <= 1; beta_i bounds F on K_i uniformly; on K_i dist <= D_i, so l >= beta_i, also if D_i <= e_* (then L = max beta). So the norm on R minus T_0 with weight e^{-2 pi t(l+eps)} is <= C(eps). This is a legitimate use: Theorem W needs only this norm, and L+eps on {dist <= rho} is again nonincreasing. Theorem W then bounds F on T_0. Correct.
* Exit from T_0 replaced by exit from [a,b]: w(x) = E_x^{T_0}l(X); for x in [a,b] w(x) = E_x^{[a,b]}w(X) (strong Markov, [a,b] is a component of T_0); w = l = L(dist) off T_0; on T_0 minus [a,b] w <= sup L = L(dist), because dist <= e_* there and L is constant = max beta on [0,e_*]. So w(X) <= L(dist(X,[a,b])). Correct. This is why L has to be extended by its maximum on [0,e_*].
* End: on T_0 the exponent is <= 1/2 by (W), on K_i it is <= beta_i <= 1/2; so A(T,T') <= 1/2. Correct.

### Numerical tests (attack point 6)

Own programs; all numbers taken from saved output files (folder `n131_R_audit_hostile_code/out/`).
(M1) *W1, sharp form.* Theorem W with l = 0 gives A(S,Sigma) <= |Sigma|m(S), with equality for an interval Sigma. So for the same S, E = Phi(S,t Sigma)-Phi(S,t I), |I| = |Sigma|, must be <= o(t). Hill climbing over Sigma with 2, 3, 4 intervals (`w1_test.py`) for shapes at the limit of the conditions: [0,1]u[1.25,1.5] (e_R = 1/2, g_R = 1/4, equality in (W1), (W2)); three components with e_R = e_L = 1/3, gaps .05 and .2; e_R = .45, e_L = .1, g_R = .175; e_R = .4, e_L = .2, g_R = .1 (equality in (W1), (W2)). T = 8: 180 evaluations for each of the five shapes, T = 14: 108 for three of them: E < 0 in all 1224 evaluations; the best Sigma are intervals with one tiny extra piece.
   *The control failed:* for two shapes that violate the conditions strongly (two equal intervals at the distances .5 and 1) E < 0 as well in all 360 evaluations. So W1 was not refuted, but this test says nothing about whether the conditions (W1), (W2) are close to necessary. It is not evidence for them.
(M2) *Theorem Rw* (`wgram.py`), S = [0,1]u[1.2,1.3], Sigma = [0,.55]u[.8,1.25], mirrors .7, .85, 1.05, five distances. Weight .4 on (-.6,0), .2 on (1.3,1.6), so (ii) holds: maximum of rho = +.025, -.058, -.077, -.068 for t = 6, 12, 18, 24. Weight .45 on (1.3,2.2) only, (ii) violated: maximum +.79, +.89, +.95, +.99, growing. Here the control works: hypothesis (ii) is visible in the data.
(M3) *Reality with contact and without* (Section 6): S = [0,1], l = .35 on (1,1.5). chi/pi at x = 1.05: .360 at t = 30 (contact, limit .35), at x = 1.35: .259 (no contact). Maximum of psi_t over nine points: .165, .108, .082, .066, .053 for t = 6, 12, 18, 24, 30, always at x = 1.45, in the non-contact part next to the jump of l at 1.5. Compatible with psi_t -> 0; slow, as in the case l = 0 next to end points.
(M4) *Constants in Theorem W* (`thmW.py`): S = [0,1], l = .3 for distances <= .5. Exit probability from 1/2 within .5: 2/3 (quadrature and formula), so the claimed exponent is B = 1/2+.3*2/3 = .7. (1/(pi t))log max p_x(e) for t = 6, 12, 18, 24: Sigma an interval: .648, .671, .678, .683 (tends to B from below, so there is no wrong factor); Sigma = [0,.9]u[.95,1.05]: .600, .626, .633, .636; Sigma = [0,.55]u[.8,1.25]: .430, .452, .458, .460. No violation.

### The points that decide the validity, own derivations

**(E1) The dichotomy at a point x_0 of R minus S (Section 6).** Let the step of l at x_0 be a, and P = lim t^{-1}log p_{x_0}(e) <= pi a. The constraint on functions F is |F| <= t^C e^{pi t a} near x_0. For a constant section V one can compare with V minus (V.e)E, E the extremal vector with E.e = 1, |E| = 1/p(e).
If P = pi a, vectors with |V.e| < e^{-ct}|V|p(e) are, up to an exponentially small change, vectors with V.e = 0; these do not see the constraint, and the maximum principle holds for them across the line. Only the direction e is constrained, and conjugation maps vectors with maximal growth into the unconstrained class because V.e keeps its modulus while |V| grows by e^{t psi}.
If P < pi a, then |V.e| <= |V|p(e) <= e^{t(P+o(1))}, which is smaller than e^{pi t a} by an exponential factor of fixed rate, while on a disc of radius r the exponents of the norm change by O(rt) only. So NO vector sees the constraint in a small disc, and the maximum principle holds for all V.
There is no third case at a point, and in both cases the inequality gamma^+ + gamma^- >= 0 holds for the image W = Jhat X. The boundary of the contact set causes no trouble, because the inequality (6.1) is needed at almost every single point, not uniformly.

**(E2) The weight enters once (Lemma 8w).** D(y) = det of the N components of N functions. The bound |D(y)|^2 <= det K(y) = p_y(e)^2 det Kbar(y) splits off exactly one length. Only the direction e is measured by the norm on R minus S, so only p_y(e) carries e^{pi t l(y)}; the quotient directions are bounded by those at x_0 through the mirrors, which hold for all v. Hadamard's inequality for the N rows F_j would give the product of the numbers p_y(e_j), which the norm on R minus S does not control individually. At x_0 the same factorization is an equality. Hence p_{x_0}(e)^2 <= exp(2 pi t(|Sigma|u(x_0)+E_{x_0}l)+o(t)): the length |Sigma| comes from the determinant (spectrum in the Minkowski sum), the weight from one row.

### List of issues (none is fatal; complete text of each fix)

1. **Lemma 2w, second case.** TO BE FIXED together with Lemma 2 of [L]. Add to the hypothesis: "in the second case 𝐆 is the vector of an element G of PW_{tΣ} with ‖G‖_2 ≤ e^{Kt}". In Section 7(ii) add: "‖G‖_2 = ‖F‖_2 ≤ e^{Ct} by (1.2)."
2. **Setting.** COSMETIC. "l is constant on finitely many intervals of positive length, and at a jump it takes the larger value" (this excludes isolated larger values, for which the number and the lengths of the steps of l_s are not stable as s -> 0).
3. **(F3) for step functions, Lemma 8w.** COSMETIC. Add: "l_s is bounded and upper semicontinuous, so it is the limit of a decreasing sequence of continuous functions; (F3) for these and monotone convergence give (F3) for l_s."
4. **End of the proof of Theorem W.** COSMETIC. Replace "uniformly on [a,b] (up to the end points ...)" by the three lines given above in the audit of Section 9.
5. **Quoted facts.** TO BE WRITTEN in a final text. (F3), (F4), the determinant D and the notation E_x, X_tau come from two other files.
Suggestion: Lemma 8w with l = 0 contains 7c of [L] and avoids the minors K^{(j)}; it could replace 7c.

### What I did not check

one_set.md itself: Theorem 19, Lemma 24, Lemma 25 and (B2), that is, the source of the universal bounds beta_i. Corollary W2 is correct for any numbers beta_i that are universal bounds in the sense of 25.1. The numerical statements in Section 26 of that file and the program behind them. Everything quoted by [L] (L^2 theorem, Wiener-Masani, Fatou, Nazarov's inequality).

### (1) Meaning for the question of the sheet

W1 enlarges the class of sets for which the exponent pi is proved against every finite union: from reaches <= l/3 on both sides to (W1), (W2), for example e_R = l/2, e_L = 0, g_R >= l/4, with any number of components behind the first gap. W2 is a test that can treat sets with further components far away, if universal bounds beta_i <= 1/2 are known for them. Neither statement settles the general case; sets with several comparable components far apart are not covered by W1.

### (2) Novelty

No separate search was made for the weighted version; the search in the report on [L] found neither a reflection argument nor the exponent pi for two unions of several intervals.

Finished 30 December 2026, 11:50 PST.
