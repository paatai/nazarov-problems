Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) — plane-wave-concentration-exponent (N225, item (1))

Statements file: `blind_statements_A.md`, md5 224d1624bad95a7d46a20289a85baef3 (checked 03:54 PT). Work from 03:54 PT, Tuesday 22 December 2026. FIRST VERSION (04:20 PT); to be refined. Numerical check of the beam formula: `code_blind_A/beam_check.py` (output `beam_check.txt`; evidence only).

Disclosure: at 04:15 PT a shell command `ls` of the target folder was run by mistake with its output discarded (piped to `head -0`); no file name was seen. No other file of the target folder or of the forbidden list was opened.

## 0. Verdicts (first version)

| Claim | Verdict | Where |
|---|---|---|
| Theorem 2 (lower bound e^{-C eps R} for the lower tail) | **VALID** — own complete proof (Cameron–Martin shift by a Gaussian beam) | §2 |
| Corollary 3, part p_* >= 1 | **VALID** (from Theorem 2) | §3 |
| Corollary 3, part p_* <= 1 | follows from Theorem 1 (any rate c eps R / polylog(1/eps) suffices) | §3 |
| Theorem 1 (upper bound with eps / log^{5/2}(1/eps)) | **NOT RECONSTRUCTED** so far; the missing step is stated in §4 | §4 |

## 1. Setting and tools

* sigma is the normalized arc-length measure on the unit circle S^1; F is the real stationary Gaussian field with spectral measure sigma, E F(x)F(y) = int e^{i omega (x-y)} d sigma = J_0(|x-y|). F is a.s. real analytic and Delta F + F = 0.
* **RKHS (Cameron–Martin space).** H = { h_psi(x) = int psi(omega) e^{i omega x} d sigma(omega) : psi in L^2(sigma), psi(-omega) = conj psi(omega) }, ||h_psi|| = ||psi||_{L^2(sigma)}. Every h in H is real analytic with Delta h + h = 0, and |d^alpha h(x)| <= ||h|| for every multi-index alpha (Cauchy–Schwarz, |omega^alpha| <= 1).
* **Cameron–Martin formula.** For h in H the law of F + h has density exp(l_h - ||h||^2/2) with respect to the law of F, where l_h is the Paley–Wiener functional (a centred Gaussian variable with variance ||h||^2 and E[l_h F(x)] = h(x)); l_h(F + h) = l_h(F) + ||h||^2.
* **Lemma 1.1 (lower bound under a shift).** For h in H and every event S, P(F in S) >= p exp(-||h||^2/2 - ||h||/sqrt p), p = P(F + h in S).
  *Proof.* P(F in S) = E[1_S(F+h) exp(-l_h(F) - ||h||^2/2)] (apply the Cameron–Martin formula to the shift by h and use l_h(F + h) = l_h(F) + ||h||^2). By Jensen on the event B = {F + h in S}, P(F in S) >= p exp(-||h||^2/2 - E[l_h(F) | B]) and E[l_h(F) 1_B] <= ||h|| sqrt p. ∎
* **Lemma 1.2 (Faber–Krahn for Helmholtz solutions).** If u is real, C^2 on R^2, Delta u + u = 0, then every bounded component Omega of {u != 0} has area >= pi j^2, j = j_{0,1} = 2.4048... *Proof.* u restricted to Omega is Lipschitz on the closure and vanishes on the boundary, so it lies in H^1_0(Omega), and int |grad u|^2 = - int u Delta u = int u^2 on Omega. Hence lambda_1(Omega) <= 1, and the Faber–Krahn inequality lambda_1(Omega) >= pi j^2 / |Omega| gives the claim. ∎
* **Lemma 1.3 (loops).** Let u be as in 1.2 with grad u != 0 on {u = 0}, and let U be open and convex. Then the number of compact components of {u = 0} contained in U is at most |U|/(pi j^2). *Proof.* A compact component gamma is a smooth Jordan curve; the component Omega_gamma of {u != 0} inside gamma that is adjacent to gamma is bounded and contained in U (convexity), and gamma is its outer boundary curve, so gamma -> Omega_gamma is injective; the Omega_gamma are disjoint; apply 1.2. ∎
* **Integral-geometric sandwich** (Nazarov–Sodin). For open U and r > 0, with U_{-r} = {x : D(x,r) contained in U} and N_U the number of components contained in U: (1/(pi r^2)) int_{U_{-r}} N(D(x,r)) dx <= N_U. *Proof.* The left side is the sum over components gamma of |{x in U_{-r} : gamma in D(x,r)}|/(pi r^2); each term is <= 1 and vanishes unless gamma is contained in U. ∎
* **Local counts.** For a unit square Q let Q^+ be the concentric square of side 3 and nu_Q(u) the number of components of {u = 0} meeting Q. A component meeting Q is either a compact component contained in Q^+ or meets the boundary of Q^+; so nu_Q(u) <= 1 + Z(u, boundary of Q^+) by 1.3 (9/(pi j^2) < 1), where Z counts zeros on the four sides. For u = F + h, restricted to a side (a segment I of length 3 with midpoint x^0 and direction e), z -> u(x^0 + z e) is entire, and Jensen's formula gives Z(u, I) <= C (log M - log |u(x^0)|), M = max_{|z| <= 6} |u(x^0 + z e)|. Hence E nu_Q(F + h)^2 <= C (1 + log^2(1 + m_Q)), where m_Q bounds the analytic continuation of h to the complex 10-neighbourhood of Q (Borell–TIS for the complexified field on a compact set, and E log^2 |G| <= C for every one-dimensional Gaussian G with variance 1, whatever its mean).
* **Instability.** For s in (0,1/2] and a unit square Q, P(exists x in Q^{++} : |F(x)| <= s, |grad F(x)| <= s) <= C s log(1/s), Q^{++} the square of side 5. *Proof.* (F, d_1 F, d_2 F)(x) is a centred Gaussian vector with independent components of variances 1, 1/2, 1/2, so P(|F(x)| <= 2s, |grad F(x)| <= 2s) <= C s^3. Cover Q^{++} by C s^{-2} points with mesh s/K; on the event ||F||_{C^2(Q^{++})} <= K the first event forces the second at some grid point. So the probability is <= C K^2 s + P(||F||_{C^2} > K) <= C K^2 s + C e^{-K^2/C}; take K = C' sqrt(log(1/s)). (Any bound C s^alpha with alpha > 0 would do below.) ∎
* **Stability (isotopy).** Call a unit square Q stable for (F, h) if |F(x)| > 4 s_Q or |grad F(x)| > 4 s_Q for all x in Q^{++}, where s_Q = ||h||_{C^1(Q^{++})}. If x lies in a stable square and F_t = F + t h, t in [0,1], vanishes at x, then |grad F_t(x)| >= |grad F(x)| - s_Q > 3 s_Q (because |F(x)| = t|h(x)| <= s_Q), so the flow dx/dt = -h(x) grad F_t(x)/|grad F_t(x)|^2 preserves {F_t = 0} and moves points with speed < 1/3. Consequently every component of {F + h = 0} that meets no unstable square is carried by the backward flow onto a whole component of {F = 0} within distance 1/3, and this map is injective (the forward flow inverts it).
* **Law of large numbers in strips.** F is ergodic under translations (sigma has no atoms, Maruyama), and N(D(x,r)) <= r^2/j^2 by Lemma 1.3, so all moments are finite. By the mean ergodic theorem along Følner families (rectangles [-a,a] x [-b,b] with a, b -> infinity), (1/|P|) int_P N(D(x,r)) dx -> E N(D(0,r)) in L^2. With the sandwich and E N(D(0,r)) >= (kappa - eta) pi r^2 for r >= r(eta) (convergence in mean, given), the number of components contained in such a region P' (slightly larger) is >= (kappa - 2 eta)|P| with probability -> 1.

## 2. Theorem 2: VALID

**Plan.** Shift F by a Gaussian beam h in H with ||h||^2 = C eps R. Inside the beam h is large and its zero set consists of transversal, nearly straight lines, so F + h has almost no compact nodal curves there. Outside, h decays like a Gaussian in the transversal direction and changes the nodal pattern only near unstable points. A beam of width W = beta eps R across D(R) removes about kappa x (area of the beam) >= 3 eps pi R^2 components. Lemma 1.1 turns P(F + h in S) >= 1/2 into P(F in S) >= e^{-C eps R}, S = {N(R) < (kappa - eps) pi R^2}.

**2.1 The beam.** Let gamma(s) = (2 pi)^{-1/2} e^{-s^2/2} and, for A, W >= 1, psi(t) = pi A W [gamma(W t) + gamma(W(t - pi))] on the circle (angle t, d sigma = dt/2pi; gamma(W t) is cut at |t| = pi/2, an error e^{-cW^2} in every estimate below). psi is real and invariant under omega -> -omega, so h = h_psi in H is real. (a) ||h||^2 = (1/2pi) int psi^2 dt = (sqrt pi/2) A^2 W (numerically checked). (b) h(x) = A int gamma(s) cos(x_1 cos(s/W) + x_2 sin(s/W)) ds. Let theta in (0,1/2] and |x| <= R + 10 <= theta W^2. Then x_1 cos(s/W) + x_2 sin(s/W) = x_1 + b s - a s^2 + r(s), b = x_2/W, a = x_1/(2W^2), |a| <= theta, |r(s)| <= |x_1| s^4/(24 W^4) + |x_2||s|^3/(6W^3) <= C(1+s^4)/W. Since |cos(u+r) - cos u| <= |r| and int gamma(s) e^{i(bs - as^2)} ds = (1+2ia)^{-1/2} exp(-b^2/(2(1+2ia))) =: Gamma(x),

h(x) = A Re( e^{i x_1} Gamma(x) ) + E_0(x), |E_0| <= C A/W,

and the same with first and second derivatives (differentiate under the integral; each derivative produces bounded factors cos(s/W), sin(s/W)). The formula holds for complex x with |Im x| <= 10 (Gaussian integrals are entire in a and b). (c) |Gamma| = (1+4a^2)^{-1/4} exp(-b^2/(2(1+4a^2))), hence with rho = |Gamma|, phi = arg Gamma:

(2.1) h = A rho cos(x_1 + phi) + E_0, (1 - theta^2) e^{-b^2/2} <= rho <= e^{-b^2/(2 + 8 theta^2)}, |grad log Gamma| <= C(1+|b|)/W,

and on the complex 10-neighbourhood of a unit square Q, |h| <= C A e^{-b_Q^2/(2+8 theta^2)} + C A/W, b_Q = min_Q |x_2|/W.

**2.2 Regions.** Fix M >= 1, delta in (0,1), A >= 1 (absolute constants, chosen in 2.6) and let tau, tau' > 0 be defined by (1 - theta^2) A e^{-tau^2/2} = 16 M and A e^{-tau'^2/(2+8theta^2)} = delta. Then tau'^2 - tau^2 <= 2 log(16 M/delta) + 8 theta^2 tau'^2; with theta = theta(A) small enough, tau' - tau <= 2 log(16M/delta)/tau. Assume tau W <= R/10 and let

K = D(R) with |x_2| <= tau W - 3 (core), T = D(R+1) with tau W - 6 <= |x_2| <= tau' W + 6 (transition), U = D(R) with |x_2| > tau' W + 3 (far).

A connected set contained in D(R) that does not meet T lies in K or in U.

**2.3 Core.** Work on a grid of unit squares. A square Q meeting K is bad if ||F||_{C^1(Q^+)} > M; P(Q bad) <= C e^{-M^2/C} (Borell–TIS). Let gamma_0 be a compact component of {F + h = 0} contained in K and x* its point with largest x_2; the tangent there is horizontal, so d_1(F + h)(x*) = 0. If the square Q of x* is good, then |A rho cos(x_1 + phi)| <= |F| + |E_0| <= 1.1 M at x*, while A rho >= 15 M on K (up to E_0 and for W large), so |sin(x_1 + phi)| >= 0.99, and |d_1 h| >= A rho [0.99(1 - C tau/W) - C tau/W] - C A/W >= 14 M, so |d_1(F+h)| >= 13 M > 0, a contradiction. So every component of {F + h = 0} contained in K meets a bad square.

**2.4 Counting.** Every component of {F + h = 0} contained in D(R) meets T, or is contained in K (and meets a bad square), or is contained in U. A component contained in U that meets no unstable square (Section 1, for the pair (F, h)) is carried by the flow onto a component of {F = 0} contained in D(R+1) with |x_2| > tau' W + 2; this map is injective, and the image is disjoint from the components of F contained in K. Therefore

(2.2) N(F + h) <= N_{D(R+1)}(F) - N_K(F) + Err, Err = sum_{Q meets T} nu_Q(F+h) + sum_{Q bad, meets K} nu_Q(F+h) + sum_{Q unstable, meets U^{+1}} nu_Q(F+h).

**2.5 Expected error.** By Section 1, E nu_Q(F+h)^2 <= C(1 + log^2(1+m_Q)), m_Q a bound for |h| on the complex 10-neighbourhood of Q.
- *Transition:* m_Q <= C M, at most 5R((tau'-tau)W + 12) squares: total <= C log(1+M) R W log(16M/delta)/tau + C R log(1+M).
- *Core:* m_Q <= C A, at most 5 R tau W squares, Cauchy–Schwarz with P(Q bad): total <= C log(1+A) e^{-M^2/C} tau R W.
- *Far:* s_Q = ||h||_{C^1(Q^{++})} <= C A e^{-b_Q^2/(2+8theta^2)} + C A/W <= C(delta + A/W), so nu_Q has second moment <= C; P(Q unstable) <= C s_Q log(2/s_Q) <= C s_Q^{2/3}. Summing over strips |x_2| in [tau'W + jW, tau'W + (j+1)W], where e^{-b^2/(2+8theta^2)} <= (delta/A) e^{-j tau'/2}: total <= C R W sum_j (delta e^{-j tau'/2})^{1/3} + C R^2 (A/W)^{1/3} <= C delta^{1/3} R W + C R^2 (A/W)^{1/3}.

**2.6 Choice of constants.** First delta with C delta^{1/3} <= kappa/100 (tau >= 1). Then choose M = M(A) with C log(1+A) e^{-M^2/C} <= kappa/100; M = C' sqrt(log log A) works. Then A so large that C log(1+M) log(16M/delta)/tau^2 <= kappa/100, possible because tau^2 = 2 log(A(1-theta^2)/(16M)) ~ 2 log A and M ~ sqrt(log log A). Finally theta = theta(A) as in 2.2. All these are absolute constants. Now let eps <= eps_0 = kappa tau^{-1}/(10 pi) and W = beta eps R, beta = pi/(kappa tau). For R >= R_0(eps): R + 10 <= theta W^2, tau W <= R/10, C R log(1+M) + C R^2 (A/W)^{1/3} <= (kappa/100) tau W R. So E Err <= (kappa/25) tau W R and P(Err <= (kappa/6) tau W R) >= 3/4.

By convergence in mean, P(N_{D(R+1)}(F) <= (kappa + eps/20) pi R^2) -> 1. The rectangle P = [-0.99R, 0.99R] x [-(tau W - 3), tau W - 3] is contained in K, and by the law of large numbers in strips (Section 1; W/R is fixed, R -> infinity) P(N_K(F) >= (kappa - eps/20)|P|) -> 1, |P| >= 3.9 tau W R for large R. So with probability >= 1/2, for R >= R_0(eps),

N(F + h) <= (kappa + eps/20) pi R^2 - (kappa - eps/20) 3.9 tau W R + (kappa/6) tau W R <= kappa pi R^2 - 3.5 kappa tau W R + (eps/10) pi R^2 = kappa pi R^2 - 3.5 pi eps R^2 + (eps/10) pi R^2 < (kappa - eps) pi R^2.

(kappa tau W R = pi eps R^2 by the choice of beta, and (eps/20)(3.9 tau W R) <= (eps/20) pi R^2 since tau W <= R/10.)

Finally ||h||^2 = (sqrt pi/2) A^2 W = C_1 eps R with the absolute constant C_1 = sqrt(pi) pi A^2/(2 kappa tau). Lemma 1.1 with p >= 1/2 gives P(N(R) < (kappa - eps) pi R^2) >= (1/2) exp(-C_1 eps R/2 - sqrt(2 C_1 eps R)) >= exp(-C eps R) for R >= R_0(eps). ∎

*Remark.* For the upper tail this argument gives nothing: a strong beam decreases the number of components, and forcing a pattern with more components than typical (for instance a perturbed checkerboard) on a disc of radius rho needs beams that cross D(R) and remove more components in their strips (area about rho R) than are gained in their overlap (area about rho^2).

## 3. Corollary 3

*p_* >= 1 (from Theorem 2).* If p < 1 had the property with c_0 and C(eps), Theorem 2 would give e^{-C eps R} <= C(eps) e^{-c_0 eps^p R} for all large R, i.e. c_0 eps^p <= C eps for all eps <= eps_0, impossible as eps -> 0. (The event N/(pi R^2) < kappa - eps is contained in |N/(pi R^2) - kappa| > eps.)

*p_* <= 1 (from Theorem 1).* For p > 1 choose c_0 <= c eps^{1-p}/log^{5/2}(1/eps) for all eps <= eps_0 (possible since eps^{p-1} log^{5/2}(1/eps) -> 0) and c_0 <= c eps_0 / log^{5/2}(1/eps_0); for eps in (eps_0, 1) use the event for eps_0; for R < R_0(eps) put C(eps) = e^{c_0 R_0(eps)}. So every p > 1 has the property and p_* <= 1. Any rate c eps R / polylog(1/eps) in Theorem 1 would suffice.

## 4. Theorem 1: status before the hints (05:05 PT)

**Not reconstructed.** What I have:

1. *Consistency with Theorem 2 and with the variance.* A heuristic check that Theorem 1 is plausible. The local density of components n(x) is even in F and invariant under F -> tF. Its second-chaos part produces, at distance r, a covariance (2/(pi r)) |D|^2 + (oscillating terms) + O(r^{-2}), where D is the derivative of E n with respect to adding variance to the spectral measure at a pair of antipodal points. By rotation invariance D does not depend on the pair, and by scale invariance its average over the circle is 0. So D = 0: the 1/r part cancels (as in Berry's cancellation for the nodal length), and one expects Var N(R) = O(R^2 log R) rather than R^3. With Var ~ R^2 log R and the response to a unit Cameron–Martin shift of order R (Herglotz bound int_{D(R)} |h|^2 <= C R ||h||^2), the Hanson–Wright heuristics give tails exp(-c min(eps^2 R^2/log R, eps R)) = exp(-c eps R): power 1. Without the cancellation (Var ~ R^3) one would get exp(-c eps^2 R), which would contradict Theorem 1. So the logarithmic power-1 claim depends on a cancellation of Berry type, and a proof must use it in some form.

2. *Why the standard route gives power >= 2.* Gaussian isoperimetry needs a set G of measure >= 1/2 such that N(g + h) stays within eps pi R^2/2 of N(g) for all g in G and all h with ||h||^2 <= rho^2. A spread perturbation of amplitude s ~ rho/sqrt R changes the topology at about s R^2 saddle points (those with |critical value| < s). Counting each change as +-1 without cancellation forces s <~ eps, i.e. rho^2 <~ eps^2 R. Localized perturbations are harmless: a bump of height t at a prescribed point costs t^2 in the Cameron–Martin norm, so with the budget eps R they reach only o(R^2) unstable points. Strong coherent perturbations (beams) change N by at most C times the area where |h| >= 1, i.e. by C rho^2 R. So the only obstacle to power 1 is the first-order term: the sum of the +-1 effects of the saddles flipped by a spread h must be o(eps R^2), uniformly over the (R-dimensional) family of h. For a fixed h this holds in mean by the symmetry F -> -F. Uniformity over h (chaining over a net of size e^{C R log R}) needs large-deviation bounds for these signed sums, which I do not have.

3. *Missing step (smallest form).* For typical f, uniformly over h in H with ||h||^2 <= c eps R: N(f + h) - N(f) <= C int_{D(2R)} (|h|^2 + |grad h|^2) + o(eps R^2). Together with Gaussian isoperimetry this would give Theorem 1, even without logarithms.

**Update (before opening any hint): a route that gives the missing step.** Do not use isoperimetry. Let Q = P( . | bad event), H(Q|P) <= rho R, and represent Q by the Föllmer drift: X_t = B_t + int_0^t U_r dr, law(X_1) = Q, (1/2) E int ||U_t||^2 dt = H(Q|P). After averaging over translations in D(R), R -> infinity, (B, U) becomes spatially stationary with E int |U_t(0)|^2 dt <= C rho. For a bounded local functional phi with heat extension phi_t = P_{1-t} phi, Itô gives E_Q phi - E_P phi = E int <grad phi_t(X_t), U_t> dt and grad phi_t(X_t) = int_0^t Hess phi_r(X_r) dB_r + int_0^t Hess phi_r(X_r) U_r dr. The second part is O(rho) by Hardy's inequality. In the first part only the spatial average M_r of Hess phi_r(X_r) survives (U_t has its spatial spectrum on the unit circle), M_0 gives 0 by rotation + scale invariance, and |M_r - M_0| <= C sqrt(rho)/(1-r), so this part is O(rho log^{1/2}). To be written out in full.
