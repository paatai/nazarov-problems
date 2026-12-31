Curated by Paata Ivanisvili

# Hostile audit: N131, FAR_CONTENTS_FINAL_D.md (line D, far clusters)

Audited file (md5 checked): d358b01d534118734453c4623ae42e2b. 30 December 2026, 15:44-15:58 PT.

## Verdict

| Statement | Verdict | Reason in one line |
|---|---|---|
| Lemma 1 (kernels) | VALID | signs, constants, d-bar step and type checked; 2/pi is sharp (own proof and numerical test) |
| Lemma 2 (part F_C) | VALID | multiplier correct also for T\C on both sides; uniformity in x_0 correct |
| Theorem 3, (3.2) | VALID WITH FIXES | proof correct; F1: "good" must be defined by A*_+(C) <= \|C\|/2; F2: one sentence on h -> 0 for the bound of A_eta |
| Corollary 4 | VALID | all cases checked; 250 random tests |
| Corollary 5 | VALID WITH FIXES | algebra correct; F3: definition of the numbers a_i, c_j; F4: an a-priori bound is needed to use it |

No gap in the main line, nothing false except digits (list of |E(g)| after (3.2)). The four fixes are written out in Sections 4 and 5.2. Lemma 23 of many_intervals.md and Lemmas 4, 5 of [B] are used as quoted.
**Warning W1 (Section 5.2):** the contents of Theorem 3 grow faster than theta, so they may not simply be multiplied by theta in the sup argument.

## 1. What I read

FAR_CONTENTS_FINAL_D.md, MAIN_READY_FAR_CONTENTS.txt, and for the quotations BOUND_FINAL_D.md ("[B]") and one_set.md (both audited: valid). many_intervals.md (Lemma 23) is not among the files I was given; I use its statement as quoted in [B], 6(d). No blind report was opened.

## 2. Lemma 1 (kernels): VALID

| Step | What I checked | Result |
|---|---|---|
| Branch | for z in C_+ arg(z/(z-d)) lies in (-pi,0), so arg G in (-pi/2,0): G > 0 for x < 0 and x > d, G = -i(x/(d-x))^{1/2} on (0,d) from above | correct |
| Signs | Phi' = -i gamma G, so d_x v = gamma Im G, d_y v = gamma Re G: v = 0 on (-inf,0], decreasing on (0,d), constant on [d,inf); d_y v(x+i0) > 0 outside (0,d), = 0 on (0,d). So v (even in y) is harmonic across (0,d) and subharmonic in C | correct |
| Height | gamma int_0^d (x/(d-x))^{1/2}dx = gamma d Beta(3/2,1/2) = gamma pi d/2 | correct; also checked by integration in C_+ |
| v <= gamma\|Im z\| | Phi = -i gamma(z+(d/2)log z)+O(1), so v-gamma Im z = gamma(d/2)arg z+O(1) is bounded and harmonic in C_+, with boundary values v <= 0 | correct |
| Uniform continuity | v-gamma\|Im z\| is the Poisson integral of v on R, which is bounded and uniformly continuous (constant outside [0,d]) | correct |
| Step 2 | m_0^+ is nondecreasing, bounded, 0 on [0,d_0), constant for large y; upper step functions (value at the right end of each cell) exist with finitely many steps, and sum alpha_k/d_k = int (step function) y^{-2}dy tends to int m_0^+ y^{-2}dy. On y > 0 the functions for the left side vanish, so V(y) <= -m_0^+(y) <= -m(y) | correct |
| Step 3, d-bar | weight 2 pi t V subharmonic; on supp d-bar chi, V >= -omega(rho) since V(0) = 0; right side <= C_rho e^{2 pi t omega(rho)}. alpha~ is smooth near 0, so psi(0) = 1; psi is entire | correct |
| Step 3, pointwise bound | sup of V on D(z,rho) is <= V(z)+omega(rho): together exp(pi t(V+2omega)) | correct |
| Decay | b = pi t(g-gamma)/5 >= b_0 > 0 for t >= 1, so (sin(by)/(by))^5 <= C(1+\|y\|)^{-5} with C independent of t: total decay (1+\|y\|)^{3-5} | correct |
| Type | pi t gamma+5b = pi t g, and type pi t g with L^2 on R means support in [-tg/2,tg/2] | correct |
| Order of constants | eps -> step functions, gamma -> rho -> C; then all t >= 1 | correct |

**The constant 2/pi is sharp for one obstacle [d,inf).** *Own proof.* Suppose psi_t have support in [-tg/2,tg/2], psi_t(0) = 1, |psi_t| <= e^{o(t)} on R, |psi_t| <= e^{-pi t(alpha-o(1))} on [d,inf). By (F3) in the domain C\(R\(0,d)), for 0 < x < d,
(1/(pi t))log|psi_t(x)| <= g(x(d-x))^{1/2}-alpha P_x(X >= d)+o(1), P_x(X >= d) = (2/pi)(x/d)^{1/2}(1+O(x/d)),
and the same harmonic function bounds the left side at all points near 0; it equals Re( -c z^{1/2} )+O(|z|^{3/2}), c = d^{1/2}((2/pi)alpha/d-g), cut along the negative axis. If c > 0, its mean over |z| = r is negative, which contradicts log|psi_t(0)| = 0 and the mean value inequality. So g >= (2/pi)alpha/d.
*Numerical test* (own program, high-precision ball arithmetic; K = sup|psi(0)|^2/int w|psi|^2, w = e^{2 pi t alpha} on the obstacle [d,L], 1 elsewhere, type g = 1, d = 1). For a finite obstacle the same construction with G = (z(z-L-d)/((z-d)(z-L)))^{1/2} gives the critical height alpha_c(L); it tends to pi/2 for L -> inf.

| L | alpha_c(L) | (1/2 pi t)log K at alpha = .8, 1, 1.2, 1.5 times alpha_c, t = 8 | the same, t = 16 |
|---|---|---|---|
| 1.5 | 2.457 | +.030, -.006, -.083, -.248 | +.020, +.002, -.067, -.225 |
| 3 | 1.891 | +.028, -.008, -.084, -.245 | +.020, +.000, -.068, -.246 |
| 8 | 1.676 | +.027, -.009, -.087, -.252 | |

(The small positive values below alpha_c are the usual (log t)/t terms.) The change of sign is at the predicted height. So the cost (2/pi)alpha/d of a long obstacle cannot be improved; for a short obstacle the lemma is not optimal.

## 3. Lemma 2 (the part F_C): VALID

- *Multiplier.* k_t^(xi) = integral of psi_t^ over [xi-t(b+g/2),xi-t(a-g/2)]. For xi in [ta,tb] this interval contains [-tg/2,tg/2]: value psi_t(0) = 1. For xi >= t(b+g) it lies in [tg/2,inf), for xi <= t(a-g) in (-inf,-tg/2]: value 0. As C consists of consecutive components, every component of T\C lies completely in one of these two half-lines, also if both occur. The two gaps next to C are treated with the same g. Correct.
- *Estimate.* |psi_t(x_0-y)||F(y)| <= C(1+|x_0-y|)^{-2}exp(pi t(eps-m(y)+m(y)+o(1))): the obstacle heights cancel exactly. Correct.
- *K and supp m.* m = 0 on a neighbourhood of the closed set K, and supp m is compact: so dist(K,supp m) > 0. This is needed for one d_0 for all x_0 in K. Correct.
- *Uniformity in x_0.* m~(u) = sup_{|delta'|<=delta}m(x_0-u+delta') has m~_0^{+-}(y) <= m^{-+}_{x_0}(y+delta) (points on the other side of x_0 up to distance delta < d_0 do not count, m = 0 there), and int m_{x_0}(z)(z-delta)^{-2}dz -> int m_{x_0}(z)z^{-2}dz. So one psi_t serves |x-x_0| <= delta; finitely many for compact parts of K; one more (height max m on both sides at a large distance) for all large |x|. Correct.
- *Hypothesis "m upper semicontinuous"* is not used. Cosmetic.
- *Remark (3)* of the text (m replaced by (m-lambda)^+) is correct with the same proof; "m = 0 near x_0" becomes "m <= lambda near x_0".

## 4. Theorem 3: VALID WITH FIXES (F1, F2)

| Step | What I checked | Result |
|---|---|---|
| (a) off J' | F_{T_0} = F-sum F_{T_i}; off J': \|F\| <= 1 off S, <= e^{pi t(c_j+o(1))} on S n H_j; \|F_{T_i}\| <= e^{pi t(B+o(1))} on all of R. Together e^{pi t(B_+ + o(1))} | correct |
| (a) on J' | (F3) for (log\|e(-cz)F_{T_0}\|-pi t B_+ -o(t))^+, type pi t h_0; the additive constant in (F3) may depend on F (it is <= Ct by the bound of \|\|F\|\|_2) | correct |
| (a) result | m of (3.1) is bounded with compact support and majorizes on all of R, also on H_j\S and J'\S | correct |
| (b) continuity of M | in one gap of J' u H_1 u ... fix x_*; for x in this gap m_x^+(y) = R(x+y), R(z) = sup_{[x_*,z]}m, so the right part is (2/pi) int R(z)(z-x)^{-2}dz: continuous; the same on the left | correct |
| (b) sup off E' | R\E' is closed, contained in the open set where M is continuous and < g_i, and M -> 0 at infinity: the supremum is < g_i. dist(R\E',supp m) > 0, so Lemma 2 applies | correct |
| (c) Lemma 23 | E' does not depend on t and F; [B], 6(d) with phi(x) = sin(pi kappa t x)/(pi kappa t x); A*_+(K+[-kappa,kappa]) -> A*_+(K) by monotonicity | correct (Lemma 23 quoted) |
| (3.2) | int m_x^+ y^{-2}dy = int y^{-1}dm_x^+(y) = B_+/d+h_0 I; with s = l'(1-cos phi)/2, I = int_0^{pi/2}cos phi/(c-cos phi)dphi: this is the stated formula. Compared with numerical integration in 3 cases | correct |
| obstacles behind J' | c_j <= B_+ <= h_0 l'/2+B_+ always holds: they never contribute; an obstacle in front of J' only lowers the contribution of J' | correct (the condition in brackets is automatic) |

**F1 (to be fixed: "good").** The text uses "for a good set A*_+(C) = |C|/2". In one_set.md, 25.3, T is good if A(T,T') <= 1/2 for all T' (a property of T alone), while A*_+(C) = lim_h sup_{|S|=1}A(S,C+[-h,h]) needs all small neighbourhoods; continuity of A* in h is not proved anywhere in the files I have. Also only "<=" is true in general and needed. *Replace the end of the definition of A*_+ in Section 0 by:* "In this text a finite union C is called good if A*_+(C) <= |C|/2; this holds, for instance, if A(S,C+[-h,h]) <= |S||C+[-h,h]|/2 for all S and all small h > 0. (In the theta*-argument A*_+(C) <= theta|C|/2 for every C.)"

**F2 (to be fixed: last sentence of Theorem 3).** Lemma 5 of [B] needs the bound also for S+[-h,h], T+[-h,h], and its convergence for h -> 0. *Add at the end of the proof:* "For the last sentence apply the first one to S+[-h,h], T+[-h,h] and let h -> 0: the intervals, the heights and B_+ decrease to those of (S,T), g_i-2h increases to g_i, so M_h(x) -> M(x) for x outside J' u H_1 u ... , and limsup|E_h(g_i-2h)| <= |E(g_i)|, because E(g) is defined with '>='. Now use Lemma 5 of [B]."

**Wrong digits (cosmetic, not used).** |E(g)| for h_0 = l' = 1, B_+ -> 0 is 2.72, 2.09, 1.48, 1.28, 1.19, 1.11 (g = 1/3, 1/2, 1, 3/2, 2, 3), not 2.79, 2.10, 1.49, 1.29, 1.19, 1.10: solve (2/pi)I(1+2d) = g, |E| = 1+2d.

### 4.1 Tests of Lemma 2 and Theorem 3 with the true exponents

Own program: K_C(x) = sup{|F_C(x)|^2 : F in PW_{tT}, int_{R\S}|F|^2 <= 1} etc. in high-precision ball arithmetic; "content" = slope of (1/2 pi)log K between t = 9 and 18. B, c_j in Theorem 3 are the computed contents, so this tests the theorem itself, not a weaker consequence.

| Example (T_0 = S_0 = [0,1]) | true content of T_i | bound of Theorem 3 | \|E(g_i)\| |
|---|---|---|---|
| 1: T_1 = S_1 = [3,3.4] | 0.204 | 0.381 | 1.90 |
| 2: T_1 = [2,2.3] (rest of T on both sides), T_2 = [3.3,3.8], S_1 = [2.5,2.8] | 0.161 | 0.371 | 2.48 |
| 2: the same, T_2 | 0.255 | 0.619 | 2.48 |
| 3: T_1 = four pieces of length .1 with gaps .05, from 1.8; S_1 = [-1.7,-1.4] | 0.068 | 0.532 | 2.66 |
| 4: T_1 = [1.7,2]; S_1 = [1.3,1.45], S_2 = [-.45,-.3] | 0.166 | 0.361 | 2.41 |

No contradiction; the theorem loses a factor of about 2 for one piece, and much more for a chain of short pieces.
Lemma 2 directly (S = [0,1], T = [0,1] u [1.5,1.6], g = .5): the exponent of sup|F_C(x_0)| is positive only for dist(x_0,S) < about .15 (.028 at distance .02) and is at the (log t)/t level beyond, while M >= g up to distance about .65. The same picture for g = 1 and for C = [0,1] with T\C on both sides.

## 5. Corollaries

### 5.1 Corollary 4: VALID

| Step | What I checked | Result |
|---|---|---|
| contributions add | m_x^+ of a maximum of obstacles is <= the sum of the single ones, so M <= (part of J')+(part of the H's) | correct |
| (i) d_0 >= X'/2 | the part of J' decreases in d_0 (integrand cos/(c-cos)): <= e_0 | correct |
| (i) d < D/2 | same side: next H at distance >= d+eta_j+D >= D; other side: d+d_k >= D, so d_k > D/2. Sum (2/pi)(c_j/d+c/D+2c/D); d > rho_j gives (2/pi)c_j/d < kappa_1 g. Total < g-2c/(pi D) or < g if c = 0 | correct |
| (i) d >= D/2 | (2/pi)4c/D = 8c/(pi D): total <= g-kappa_1 g < g | correct |
| (ii) d_0 < X'/2 | no H_j between x and J' (X' > d_0); those behind J' are hidden; the others at distance >= X'/2 on one side only: 4c/(pi X') | correct |
| existence of rho_0 | kappa_1 > 0 and D <= X' give kappa_0 > 0; the left side decreases from infinity to 0 | correct |

Test: 250 random admissible configurations (1-4 intervals H_j on both sides): directly computed |E(g)| <= bound in all (excess < 5*10^{-5}, grid error); often nearly equal.

### 5.2 Corollary 5: VALID WITH FIXES (F3, F4)

The algebra is correct (A(1-q) <= f(L'+lambda' s L/2)/2, q = lambda lambda' f s/4, and the insertion). The contents are finite before the system is solved: sup|F_C| <= (t|C|)^{1/2}||F||_2 <= (t|C|)^{1/2}C_1e^{C_1t}. Two points are missing.

**F3 (which numbers are a_i, c_j).** Theorem 3 for (S,T) uses c_j as bound of |F| on S_j; Theorem 3 for (T,S) gives a bound of the part of F with frequencies in tS_j. Section 0 identifies the two only for bounds that are continuous under S -> S+[-h,h], T -> T+[-h,h]; the actual contents are not known to be continuous. *Add before "Theorem 3 for both sets":* "Let a_i(h) be the smallest content bound of T_i+[-h,h] for the pair (S+[-h,h],T+[-h,h]), and a_i = lim_{h -> 0+}a_i(h) (a_i(h) is nondecreasing in h); c_j in the same way. Let A_i(h) be the smallest uniform bound of A_eta(T+[-h,h],S+[-h,h]) on T_i+[-h,h]. By Section 0 and Lemma 5 of [B], a_i(h) <= A_i(h) <= lim_{h' -> h+}a_i(h'), and the same holds if a_i(h) is defined with |F| on T_i+[-h,h] and exchanged roles (Lemma 4 of [B]). So both definitions have the same limit a_i, and Theorem 3 holds for the limits (see the last step of its proof)."

**F4 (how the hypothesis can be verified).** |E(g_i)| depends on B_+ = max{a_i,c_j}, which is unknown; so the inequality |E(g_i)| <= L'+lambda' sum c_j can be checked only with an a-priori bound. *Add after Corollary 5:* "Let b be an upper bound of all contents that is already known, for instance a_i <= |hull S| max_{T_i}u_T, c_j <= |hull T| max_{S_j}u_S (one-interval bound). If the hypotheses of Corollary 4 hold with B_+ and c replaced by b and g = min g_i, the inequality holds with L' = l'+2rho_0+sum eta_j, lambda' = 4/(pi kappa_1 g), rho_0 and kappa_1 computed with b. The new bounds may be inserted for b, and so on. A solution of the nonlinear system found without an a-priori bound proves nothing."
*Why this matters:* for T = S = [0,1] u [1+R,1+R+f], R = 1.5, f = .2, Corollaries 4 and 5 together have TWO self-consistent solutions, content/(f/2) = 2.47 and 3.05; the smaller one is proved only because the one-interval bound 2.79 lies below 3.05. For R = 2, f = .4 there is none.

**W1 (warning for the use in the theta*-argument; not an error of this text).** Section 0 allows A*_+(C) <= theta|C|/2. But the contents enter Theorem 3 on both sides, so its bounds grow FASTER than theta: with theta, Corollary 5 reads a_i <= (theta|T_i|/2)(L'+theta lambda' s L/2)/(1-theta^2 lambda lambda' f s/4). For T = S = [0,1] u [1+R,1+R+f], with Theorem 3 itself, content(theta)/(theta content(1)) is

| R, f | theta = 1.1 | 1.3 | 1.6 |
|---|---|---|---|
| 2, .2 | 1.018 | 1.056 | 1.120 |
| 2, .4 | 1.048 | 1.164 | (one-interval bound is better) |
| 3, .4 | 1.024 | 1.076 | 1.165 |

So the principle R(theta x) <= theta R(x), on which Lemma 1 of SUP_ARGUMENT_FINAL_A.md rests, is false for these bounds: contents computed with A*_+(C) = |C|/2 must not be multiplied by theta there. The final inequality has to be verified with the contents a_i(theta), c_j(theta) for every theta in (1,8 log 2/pi]. *A sentence saying this should be added to Section 0.*

**Remark (2) of the text** is confirmed: starting from the one-interval bound and iterating Theorem 3 (4-9 steps) I get, for R = 1.5: 1.41, 1.89 (f = .05, .2); R = 2: 1.29, 1.65, 2.29; R = 3: 1.19, 1.46, 1.88; R = 5: 1.12, 1.33, 1.64 (text: 1.41, 1.91; 1.29, 1.63, 2.31; 1.19, 1.45, 1.89; 1.13, 1.33, 1.63). *Cosmetic:* "the N = 1 price is 2+R+f": the one-interval bound is smaller, (1+R+f)(R+1/2)/(R(R+1))^{1/2} (3.11 instead of 4.05 for R = 2, f = .05). For R <= 1.5, f = .4 Theorem 3 does not improve it.

**Title and purpose.** "Without hulls" is true for the set T_i whose content is estimated. The hulls of the far parts of the OTHER set do enter: E(g) contains all H_j, and in Corollary 5 H_j = hull S_j, so L' contains sum|hull S_j|. One may take smaller H_j (the components); then only the gaps with M >= g count. A sentence should say this.

## 6. Two final paragraphs

**(1) What the text answers.** It gives a new price for far clusters of T, which is good if a far cluster has a long hull and small measure and S has far parts too. It does not decide whether the exponent is pi|S||Sigma|; it is one more source of universal-type bounds, but NOT a universal bound in the sense of [B]: it depends on S. So it cannot be used as rule (B1) of the theta-argument; in a pair argument both sets have to be treated together, as in Corollary 5, and theta has to be carried through (W1).

**(2) Novelty and credit (short search).** The construction of Lemma 1 (subharmonic majorant plus Hoermander's d-bar theorem) is the standard way to multipliers of Beurling-Malliavin type: Koosis, The Logarithmic Integral; with d-bar: Bourgain, and A. Cohen, Higher dimensional fractal uncertainty (thesis, 2025). What seems new is the explicit additive cost (2/pi)alpha/d and its use to separate spectral clusters. I found no source for Lemma 2 or Theorem 3. For the project in general: L. D. Abreu, M. Speckbacher, arXiv:2607.19192 (July 2026), claim the exact Donoho-Stark inequality ||P_Omega M_E|| <= ||P_Omega M_I|| for one interval Omega and every E; I did not check it.
