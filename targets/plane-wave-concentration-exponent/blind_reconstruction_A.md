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
* **Cameron–Martin formula.** For h in H the law of F + h has density exp(l_h - ||h||^2/2) with respect to the law of F, where l_h is the Paley–Wiener functional (centred Gaussian, variance ||h||^2, l_h(h) = ||h||^2 for the translated variable).
* **Lemma 1.1 (lower bound under a shift).** For h in H and every event S, P(F in S) >= p exp(-||h||^2/2 - ||h||/sqrt p), p = P(F + h in S).
  *Proof.* P(F in S) = E[1_S(F+h) exp(-l_h(F) - ||h||^2/2)] (apply the Cameron–Martin formula to the shift by h and use l_h(F + h) = l_h(F) + ||h||^2). By Jensen on the event B = {F + h in S}, P(F in S) >= p exp(-||h||^2/2 - E[l_h(F) | B]) and E[l_h(F) 1_B] <= ||h|| sqrt p. ∎
* **Lemma 1.2 (Faber–Krahn for Helmholtz solutions).** If u is real, C^2 on R^2, Delta u + u = 0, then every bounded component Omega of {u != 0} has area >= pi j^2, j = j_{0,1} = 2.4048... *Proof.* u restricted to Omega is Lipschitz on the closure and vanishes on the boundary, so it lies in H^1_0(Omega), and int |grad u|^2 = - int u Delta u = int u^2 on Omega. Hence lambda_1(Omega) <= 1, and the Faber–Krahn inequality lambda_1(Omega) >= pi j^2 / |Omega| gives the claim. ∎
* **Lemma 1.3 (loops).** Let u be as in 1.2 with grad u != 0 on {u = 0}, and let U be open and convex. Then the number of compact components of {u = 0} contained in U is at most |U|/(pi j^2). *Proof.* A compact component gamma is a smooth Jordan curve; the component Omega_gamma of {u != 0} inside gamma that is adjacent to gamma is bounded and contained in U (convexity), and gamma is its outer boundary curve, so gamma -> Omega_gamma is injective; the Omega_gamma are disjoint; apply 1.2. ∎
* **Integral-geometric sandwich** (Nazarov–Sodin). For open U and r > 0, with U_{-r} = {x : D(x,r) contained in U} and N_U the number of components contained in U: (1/(pi r^2)) int_{U_{-r}} N(D(x,r)) dx <= N_U. *Proof.* The left side is the sum over components gamma of |{x in U_{-r} : gamma in D(x,r)}|/(pi r^2); each term is <= 1 and vanishes unless gamma is contained in U. ∎
* **Local counts.** For a unit square Q let Q^+ be the concentric square of side 3 and nu_Q(u) the number of components of {u = 0} meeting Q. A component meeting Q is either a compact component contained in Q^+ or meets the boundary of Q^+; so nu_Q(u) <= 1 + Z(u, boundary of Q^+) by 1.3 (9/(pi j^2) < 1), where Z counts zeros on the four sides. For u = F + h, restricted to a side (a segment I of length 3 with midpoint x^0 and direction e), z -> u(x^0 + z e) is entire, and Jensen's formula gives Z(u, I) <= C (log M - log |u(x^0)|), M = max_{|z| <= 6} |u(x^0 + z e)|. Hence E nu_Q(F + h)^2 <= C (1 + log^2(1 + m_Q)), where m_Q bounds the analytic continuation of h to the complex 6-neighbourhood of the sides of Q^+ (Borell–TIS for the complexified field on a compact set, and E log^2 |G| <= C for every one-dimensional Gaussian G with variance 1, whatever its mean).
* **Instability.** For s in (0,1] and a unit square Q, P(exists x in Q^{++} : |F(x)| <= s, |grad F(x)| <= s) <= C s, Q^{++} the square of side 5. *Proof.* (F, d_1 F, d_2 F)(x) is a centred Gaussian vector with independent components of variances 1, 1/2, 1/2, so P(|F(x)| <= 2s, |grad F(x)| <= 2s) <= C s^3. Cover Q^{++} by C s^{-2} points with mesh s/K; on the event ||F||_{C^2(Q^{++})} <= K the first event forces the second at some grid point. So the probability is <= C K^2 s + P(||F||_{C^2} > K) <= C K^2 s + C e^{-K^2/C}; take K = C' sqrt(log(1/s)) to get C s log(1/s), which is enough below (any power s^alpha with alpha > 0 would do). ∎
* **Stability (isotopy).** Call a unit square Q stable for (F, h) if |F(x)| > 4 s_Q or |grad F(x)| > 4 s_Q for all x in Q^{++}, where s_Q = ||h||_{C^1(Q^{++})}. If x lies in a stable square and F_t = F + t h, t in [0,1], vanishes at x, then |grad F_t(x)| >= |grad F(x)| - s_Q > 3 s_Q (because |F(x)| = t|h(x)| <= s_Q), so the flow dx/dt = -h(x) grad F_t(x)/|grad F_t(x)|^2 preserves {F_t = 0} and moves points with speed < 1/3. Consequently every component of {F + h = 0} that meets no unstable square is carried by the backward flow onto a whole component of {F = 0} within distance 1/3, and this map is injective (the forward flow inverts it).
* **Law of large numbers in strips.** F is ergodic under translations (sigma has no atoms, Maruyama), and N(D(x,r)) has a finite second moment. By the mean ergodic theorem along Følner families (rectangles [-a,a] x [-b,b] with a, b -> infinity), (1/|P|) int_P N(D(x,r)) dx -> E N(D(0,r)) in L^2. With the sandwich and E N(D(0,r)) >= (kappa - eta) pi r^2 for r >= r(eta) (convergence in mean, given), the number of components contained in such a region P' (slightly larger) is >= (kappa - 2 eta)|P| with probability -> 1.

## 2. Theorem 2: VALID

**Plan.** Shift F by a Gaussian beam h in H of norm ||h||^2 = C eps R. Inside the beam h is large and has nodal lines that are transversal straight lines; F + h has almost no compact nodal components there. Outside, h decays like a Gaussian in the transversal direction, so the configuration is unchanged except near unstable points. The beam of width W = beta eps R kills about kappa x (area of the beam) = c eps R^2 components. Lemma 1.1 turns P(F + h in S) >= 1/2 into P(F in S) >= e^{-C eps R}.

**2.1 The beam.** Let gamma(s) = (2 pi)^{-1/2} e^{-s^2/2}, A >= 1, W >= 1, and psi(t) = pi A W [gamma(W t) + gamma(W(t - pi))] on the circle (angle t; d sigma = dt/2pi; the Gaussian is cut at |W t| = pi W/2, which costs e^{-cW^2}). Then psi is real, psi(omega) = psi(-omega), and h = h_psi satisfies

(a) ||h||^2 = (1/2pi) int psi^2 dt = (sqrt pi / 2) A^2 W (up to e^{-cW^2});

(b) h(x) = A int gamma(s) cos(x_1 cos(s/W) + x_2 sin(s/W)) ds. For |x| <= R <= W^2/100, write x_1 cos(s/W) + x_2 sin(s/W) = x_1 + b s - a s^2 + r(s) with b = x_2/W, a = x_1/(2W^2) (|a| <= 1/200) and |r(s)| <= C(1 + s^4)/W. By the Gaussian integral int gamma(s) e^{i(bs - a s^2)} ds = (1 + 2ia)^{-1/2} exp(-b^2/(2(1+2ia))) =: Gamma(x),
h(x) = A Re( e^{i x_1} Gamma(x) ) + E_0(x), ||E_0||_{C^2(D(R))} <= C A / W.
The same formula holds for the analytic continuation of h to the complex 6-neighbourhood of D(R), with b, a complex.

(c) Consequences: with rho = |Gamma|, phi = arg Gamma, h = A rho cos(x_1 + phi) + E_0, 0.99 e^{-b^2/1.99} <= rho <= e^{-b^2/2.01}, and |grad log Gamma| <= C(1 + |b|)/W. So rho and phi vary on scale W / (1 + |b|), and the analytic continuation of h to the 6-neighbourhood of a unit square Q is bounded by C A e^{-b_Q^2/2.1} + C, b_Q = dist(Q, {x_2 = 0})/W.

**2.2 Regions.** Fix M_F >= 1 (to be chosen) and define tau, tau' by 0.99 A e^{-tau^2/1.99} = 16 M_F and A e^{-tau'^2/2.01} = delta (delta a small absolute constant). Core K = D(R) and {|x_2| <= tau W - 3}; transition strip T = D(R+1) and {tau W - 6 <= |x_2| <= tau' W + 6}; far set U = D(R) and {|x_2| > tau' W + 3}.

**2.3 Core.** Call a unit grid square Q in the core bad if ||F||_{C^1(Q^+)} > M_F; P(Q bad) <= C e^{-M_F^2/C}. In a good square, on {F + h = 0} we have |A rho cos(x_1 + phi)| <= |F| + |E_0| <= 1.1 M_F <= 0.07 A rho, hence |sin(x_1 + phi)| >= 0.99, and d_1 h = -A rho sin(x_1 + phi)(1 + d_1 phi) + A (d_1 rho) cos(...) + d_1 E_0 has modulus >= 0.9 x 16 M_F; so |d_1(F + h)| >= 13 M_F > 0 on the zero set. At the highest and the lowest point (in x_2) of a compact nodal curve, d_1(F + h) = 0. So every compact component of {F + h = 0} contained in the core meets a bad square.

**2.4 Counting.** Every component of {F + h = 0} contained in D(R) (i) meets T, or (ii) is contained in the core (then it is compact and meets a bad square), or (iii) is contained in U. For (iii), components meeting an unstable square are counted separately; the others are carried injectively onto components of {F = 0} contained in D(R+1) and {|x_2| > tau' W + 2}, which are disjoint from the components of F contained in the core. Hence

N(F + h) <= N_{D(R+1)}(F) - N_K(F) + Err, Err = sum over Q meeting T of nu_Q(F + h) + sum over bad Q in K of nu_Q(F + h) + sum over unstable Q meeting U^+ of nu_Q(F + h).

**2.5 Expected error.** With §1 (local counts, instability) and 2.1(c):
- transition: number of squares <= C R W (tau' - tau) + C R, each with E nu_Q <= C (1 + log(1 + M_F)) since the amplitude there is <= 16 M_F; and tau' - tau <= 2 log(16 M_F / delta)/tau;
- core: <= C R W tau log(1 + A) e^{-M_F^2/(2C)} (Cauchy–Schwarz);
- far: <= C sum_Q (s_Q log(1/s_Q))^{1/2} with s_Q <= C(A e^{-b_Q^2/2.1} + A/W), which is <= C R W delta^{1/3}/tau' + C R^2 (A/W)^{1/3}.
The last term needs care: the remainder E_0 = O(A/W) is present in the whole disc. Since W = beta eps R, the term C R^2 (A/W)^{1/3} = o(R^2) as R -> infinity for fixed eps; it is absorbed for R >= R_0(eps).

**2.6 Choice of constants.** The gain is N_K(F) >= (kappa - eta)|K| >= 3.7 (kappa - eta) tau W R with probability -> 1 (§1, LLN in strips), and N_{D(R+1)}(F) <= (kappa + eta) pi (R+1)^2 with probability -> 1 (given convergence). Choose M_F = C sqrt(log log A) so that the core error is <= 0.01 kappa tau W R, and A so large that the transition error 4 C R W log(16 M_F/delta) log(1 + M_F)/tau <= 0.01 kappa tau W R (possible because tau^2 ~ 2 log A); delta small so that the far term is <= 0.01 kappa tau W R. By Markov, Err <= 0.12 kappa tau W R with probability >= 3/4. Then with probability >= 1/2 (for R >= R_0(eps), eta = eps/10):
N(F + h) <= kappa pi R^2 - 3.5 kappa tau W R + O(eta R^2) <= (kappa - eps) pi R^2 if W = beta eps R with beta = pi / (kappa tau) (and eps <= eps_0 so that tau W <= R/10, R >= 100/(beta eps)^2 so that R <= W^2/100).
Finally ||h||^2 <= A^2 W = (pi A^2 / (kappa tau)) eps R = C eps R, and Lemma 1.1 gives P(N(R) < (kappa - eps) pi R^2) >= (1/2) exp(-C eps R/2 - sqrt(2 C eps R)) >= exp(-C' eps R). ∎

## 3. Corollary 3

*p_* >= 1 (from Theorem 2).* If p < 1 had the property with c_0 and C(eps), Theorem 2 would give e^{-C eps R} <= C(eps) e^{-c_0 eps^p R} for all large R, i.e. c_0 eps^p <= C eps for all eps <= eps_0, impossible as eps -> 0. (The event N/(pi R^2) < kappa - eps is contained in |N/(pi R^2) - kappa| > eps.)

*p_* <= 1 (from Theorem 1).* For p > 1 choose c_0 <= c eps^{1-p}/log^{5/2}(1/eps) for all eps <= eps_0 (possible since eps^{p-1} log^{5/2}(1/eps) -> 0) and c_0 <= c eps_0 / log^{5/2}(1/eps_0); for eps in (eps_0, 1) use the event for eps_0; for R < R_0(eps) put C(eps) = e^{c_0 R_0(eps)}. So every p > 1 has the property and p_* <= 1. Any rate c eps R / polylog(1/eps) in Theorem 1 would suffice.

## 4. Theorem 1: status

Not reconstructed yet. Gaussian concentration (isoperimetry in the Cameron–Martin space) with a worst-case stability estimate gives only a power >= 2: a shift of norm rho spreads, by the Herglotz bound int_{D(R)} |h|^2 <= C R ||h||^2, over amplitudes s ~ rho / sqrt R, and flips about s R^2 saddle connections, so worst-case stability needs rho^2 <~ eps^2 R. A power-1 bound needs a second-order (quadratic) stability estimate: for typical f, the change N(f + h) - N(f) is <= C ||h||^2 R + o(eps R^2) for all h with ||h||^2 <= c eps R, i.e. the first-order (sign) contributions of the flipped saddles cancel uniformly in h. I have not found a proof of this.
