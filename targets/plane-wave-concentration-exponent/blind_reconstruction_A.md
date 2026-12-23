Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) — plane-wave-concentration-exponent (N225, item (1))

Statements file: `blind_statements_A.md`, md5 224d1624bad95a7d46a20289a85baef3 (checked 03:54 PT). Work from 03:54 PT, Tuesday 22 December 2026. First version 04:20 PT; the main step for Theorem 1 was found at 04:37 PT; full proof written 04:50 PT. **The level-2 hints were not opened.** No constants are optimized.

Disclosure: at 04:15 PT a shell command `ls` of the target folder was run by mistake with its output discarded (piped to `head -0`); no file name was seen. No other file of the target folder or of the forbidden list was opened.

Code (evidence only, nothing in the proofs depends on it): `code_blind_A/beam_check.py` (beam formula of Section 2.1), `code_blind_A/inequality_checks.py` (auxiliary inequalities of Section 4), `code_blind_A/variance_check.py` (growth of Var N, a consequence of the cancellation in Section 4.5), outputs in the `.txt` files.

## 0. Verdicts

| Claim | Verdict | Where |
|---|---|---|
| Theorem 1 (upper bound with eps / log^{5/2}(1/eps)) | **VALID** — own complete proof; it gives the better exponent c eps R / log(1/eps) | Section 4 |
| Theorem 2 (lower bound e^{-C eps R} for the lower tail) | **VALID** — own complete proof (Cameron–Martin shift by a Gaussian beam) | Section 2 |
| Corollary 3 (p_* = 1) | **VALID** (p_* >= 1 from Theorem 2, p_* <= 1 from Theorem 1) | Section 3 |

No correction of the statements is needed. By-product: in Theorem 1 the factor log^{5/2}(1/eps) can be replaced by log(1/eps) (Theorem 1' in Section 4).

External facts used: the theorem of Nazarov and Sodin quoted in the statements file (convergence of N(R)/(pi R^2) to kappa almost surely and in mean), and textbook facts: Faber–Krahn, Jensen's formula, the Borell–TIS inequality, Bulinskaya's lemma (F has a.s. no singular zeros), Maruyama's ergodicity criterion and the mean ergodic theorem, Itô's formula, martingale representation, Girsanov's theorem.

## 1. Setting and tools

* sigma is the normalized arc-length measure on the unit circle S^1; F is the real stationary Gaussian field with spectral measure sigma, E F(x)F(y) = int e^{i omega (x-y)} d sigma = J_0(|x-y|). F is a.s. real analytic and Delta F + F = 0.
* **RKHS (Cameron–Martin space).** H = { h_psi(x) = int psi(omega) e^{i omega x} d sigma(omega) : psi in L^2(sigma), psi(-omega) = conj psi(omega) }, ||h_psi|| = ||psi||_{L^2(sigma)}. Every h in H is real analytic with Delta h + h = 0, and |d^alpha h(x)| <= ||h|| for every multi-index alpha (Cauchy–Schwarz, |omega^alpha| <= 1).
* **Cameron–Martin formula.** For h in H the law of F + h has density exp(l_h - ||h||^2/2) with respect to the law of F, where l_h is the Paley–Wiener functional (a centred Gaussian variable with variance ||h||^2 and E[l_h F(x)] = h(x)); l_h(F + h) = l_h(F) + ||h||^2.
* **Lemma 1.1 (lower bound under a shift).** For h in H and every event S, P(F in S) >= p exp(-||h||^2/2 - ||h||/sqrt p), p = P(F + h in S).
  *Proof.* P(F in S) = E[1_S(F+h) exp(-l_h(F) - ||h||^2/2)] (apply the Cameron–Martin formula to the shift by h and use l_h(F + h) = l_h(F) + ||h||^2). By Jensen on the event B = {F + h in S}, P(F in S) >= p exp(-||h||^2/2 - E[l_h(F) | B]) and E[l_h(F) 1_B] <= ||h|| sqrt p. ∎
* **Lemma 1.2 (Faber–Krahn for Helmholtz solutions).** If u is real, C^2 on R^2, Delta u + u = 0, then every bounded component Omega of {u != 0} has area >= pi j^2, j = j_{0,1} = 2.4048... *Proof.* u restricted to Omega is Lipschitz on the closure and vanishes on the boundary, so it lies in H^1_0(Omega), and int |grad u|^2 = - int u Delta u = int u^2 on Omega. Hence lambda_1(Omega) <= 1, and the Faber–Krahn inequality lambda_1(Omega) >= pi j^2 / |Omega| gives the claim. ∎
* **Lemma 1.3 (loops).** Let u be as in 1.2, let U be open and convex, and let grad u != 0 on {u = 0} ∩ U. Then the number of compact components of {u = 0} contained in U is at most |U|/(pi j^2). *Proof.* A compact component gamma is a smooth Jordan curve; the component Omega_gamma of {u != 0} inside gamma that is adjacent to gamma is bounded and contained in U (convexity), and gamma is its outer boundary curve, so gamma -> Omega_gamma is injective; the Omega_gamma are disjoint; apply 1.2. ∎
* **Integral-geometric sandwich** (Nazarov–Sodin). For open U and r > 0, with U_{-r} = {x : D(x,r) contained in U} and N_U the number of components contained in U: (1/(pi r^2)) int_{U_{-r}} N(D(x,r)) dx <= N_U. *Proof.* The left side is the sum over components gamma of |{x in U_{-r} : gamma in D(x,r)}|/(pi r^2); each term is <= 1 and vanishes unless gamma is contained in U. ∎
* **Local counts.** For a unit square Q let Q^+ be the concentric square of side 3 and nu_Q(u) the number of components of {u = 0} meeting Q. A component meeting Q is either a compact component contained in Q^+ or meets the boundary of Q^+; so nu_Q(u) <= 1 + Z(u, boundary of Q^+) by 1.3 (9/(pi j^2) < 1), where Z counts zeros on the four sides. For u = F + h, restricted to a side (a segment I of length 3 with midpoint x^0 and direction e), z -> u(x^0 + z e) is entire, and Jensen's formula gives Z(u, I) <= C (log M - log |u(x^0)|) <= C (log^+ M + log^- |u(x^0)|), M = max_{|z| <= 6} |u(x^0 + z e)|, log^- = max(-log, 0). Hence E nu_Q(F + h)^2 <= C (1 + log^2(1 + m_Q)), where m_Q bounds the analytic continuation of h to the complex 10-neighbourhood of Q (Borell–TIS for the complexified field on a compact set, and E (log^- |G|)^2 <= C for every one-dimensional Gaussian G with variance 1, whatever its mean).
* **Instability.** For s in (0,1/2] and a unit square Q, P(exists x in Q^{++} : |F(x)| <= s, |grad F(x)| <= s) <= C s log(1/s), Q^{++} the square of side 5. *Proof.* (F, d_1 F, d_2 F)(x) is a centred Gaussian vector with independent components of variances 1, 1/2, 1/2, so P(|F(x)| <= 2s, |grad F(x)| <= 2s) <= C s^3. Cover Q^{++} by C s^{-2} points with mesh s/K; on the event ||F||_{C^2(Q^{++})} <= K the first event forces the second at some grid point. So the probability is <= C K^2 s + P(||F||_{C^2} > K) <= C K^2 s + C e^{-K^2/C}; take K = C' sqrt(log(1/s)). (Any bound C s^alpha with alpha > 0 would do below.) ∎
* **Stability (isotopy).** Call a unit square Q stable for (F, h) if |F(x)| > 4 s_Q or |grad F(x)| > 4 s_Q for all x in Q^{++}, where s_Q = ||h||_{C^1(Q^{++})}. If x lies in a stable square and F_t = F + t h, t in [0,1], vanishes at x, then |grad F_t(x)| >= |grad F(x)| - s_Q > 3 s_Q (because |F(x)| = t|h(x)| <= s_Q, so |grad F(x)| > 4 s_Q), so the flow dx/dt = -h(x) grad F_t(x)/|grad F_t(x)|^2 preserves {F_t = 0} and moves points with speed < 1/3. Consequently every component of {F + h = 0} that meets no unstable square is carried by the backward flow onto a whole component of {F = 0} within distance 1/3, and this map is injective (the forward flow inverts it).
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

## 4. Theorem 1: VALID, with a better logarithm

**Theorem 1'.** There are absolute constants $c,\varepsilon_0>0$ and numbers $R_0(\varepsilon)$ such that for $0<\varepsilon\le\varepsilon_0$ and $R\ge R_0(\varepsilon)$
$$\mathbb P\Big\{\Big|\frac{N(R)}{\pi R^2}-\kappa\Big|>\varepsilon\Big\}\le 2\exp\Big(-\frac{c\,\varepsilon}{\log(1/\varepsilon)}\,R\Big).$$
Since $\log(1/\varepsilon)\le\log^{5/2}(1/\varepsilon)$ for $\varepsilon\le1/e$, this implies Theorem 1.

**Idea.** Let $Q=\mathbb P(\cdot|A)$, $A$ a bad event with $\mathbb P(A)\ge e^{-\rho R}$. Write a field with law $Q$ as Brownian motion plus an adapted drift $U$ with $\mathbb E\int\|U_t\|^2dt\le2\rho R$ (Föllmer). Seen from a random point of $D(R)$ the drift has size $\sqrt\rho$. For a local bounded functional $\varphi$ of the field the change $\mathbb E_Q\varphi-\mathbb E\varphi$ is computed by the Itô formula applied twice. The part linear in the drift contains only the diagonal part of the second derivative of $\mathbb E\varphi$, and this part is 0 because $\varphi$ is invariant under rotations and under $F\mapsto\lambda F$. The rest is quadratic, $O(\rho)$, for every bounded $\varphi$, without any smoothness. So $N(R)$, which is a sum of bounded local functionals of different ranges, changes by $O(\rho\log(1/\rho))R^2$.

Notation: $C$ is an absolute constant, $C(m,s_0)$ depends only on $m$ and $s_0$; $⨍_{D(R)}=(\pi R^2)^{-1}\int_{D(R)}$ is the mean over $D(R)$; $\langle\cdot,\cdot\rangle$, $|\cdot|$ are Euclidean, $|\cdot|_{HS}$ is the Hilbert–Schmidt norm; $J_n$ is the Bessel function.

### 4.1 Windows

Identify $\mathbb R^2=\mathbb C$, $\omega\cdot x=\mathrm{Re}(\omega\bar x)$. For $h=h_\psi\in H$, $n\in\mathbb Z$, $x\in\mathbb R^2$ let
$$a_n(h;x)=\int\psi(\omega)\,\omega^n e^{i\omega\cdot x}\,d\sigma(\omega).$$
By the Jacobi–Anger expansion $e^{i\omega\cdot y}=\sum_n i^nJ_n(|y|)e^{-in\theta_y}\omega^n$,
$$h(x+y)=\sum_{n\in\mathbb Z}i^nJ_n(|y|)e^{-in\theta_y}\,a_n(h;x).\tag{4.1}$$
The symmetry of $\psi$ gives $\overline{a_n}=(-1)^na_{-n}$. Let $E_m$ be the real Euclidean space of all $a=(a_n)_{|n|\le m}$ with $\overline{a_n}=(-1)^na_{-n}$, $|a|^2=\sum|a_n|^2$, $\dim E_m=2m+1$, and $\Pi_x:H\to E_m$, $\Pi_xh=(a_n(h;x))_{|n|\le m}$. The adjoint is $\Pi_x^*b=\sum_{|n|\le m}b_n\omega^{-n}e^{-i\omega\cdot x}$, so $\Pi_x\Pi_x^*=\mathrm{Id}$. For $a\in E_m$ let $f_a(y)=\sum_{|n|\le m}i^nJ_n(|y|)e^{-in\theta_y}a_n$, a real solution of $\Delta f+f=0$ on $\mathbb R^2$. A rotation of the plane about 0 acts on $E_m$ by $a_n\mapsto e^{in\alpha}a_n$. The expansion (4.1) around $x$ also defines $a_n(F;x)$ and $\Pi_xF$ for the random field, and $\Pi_xF$ is a standard Gaussian vector in $E_m$ for every $x$.

*Two estimates.* For $R\ge1$, $h\in H$, $n\in\mathbb Z$:
$$\int_{D(R)}|a_n(h;x)|^2dx\le C_0R\|h\|^2,\qquad \int_{D(R)}|\Pi_xh|^2dx\le(2m+1)C_0R\|h\|^2;\tag{4.2}$$
$$\|\Pi_x\Pi_y^*\|\le C(m)\min(1,|x-y|^{-1/2}).\tag{4.3}$$
(4.2): $\psi\omega^n$ has the norm of $\psi$, so take $n=0$. $\int|h|^2e^{-|x|^2/2R^2}dx=\iint\psi(\omega)\overline{\psi(\omega')}2\pi R^2e^{-R^2|\omega-\omega'|^2/2}d\sigma d\sigma'\le CR\|\psi\|^2$ by the Schur test. (4.3): the entries of $\Pi_x\Pi_y^*$ are $\int\omega^{n-n'}e^{i\omega\cdot(x-y)}d\sigma$, of modulus $|J_{n-n'}(|x-y|)|$.

### 4.2 The drift

A cylindrical Brownian motion in $H$ is $B_t=\sum_i\beta_i(t)e_i$ with an orthonormal basis $(e_i)$ and independent standard Brownian motions $\beta_i$; $B_1$ has the law of $F$; $\Pi_xB_t$ is a standard Brownian motion in $E_m$ for each $x$; for adapted Hilbert–Schmidt operators $\mathcal G_r$ on $H$, $\mathbb E\|\int_0^t\mathcal G_rdB_r\|^2=\mathbb E\int_0^t\|\mathcal G_r\|_{HS}^2dr$.

**Lemma 4.1 (Föllmer).** Let $A$ be an event of the field $F$, $\mathbb P(A)>0$, $Q=\mathbb P(\cdot|A)$. On a filtered probability space (expectation $\mathbb E$) there are a cylindrical Brownian motion $(B_t)_{0\le t\le1}$ and a progressively measurable $H$-valued process $U_t$ such that $X_t:=B_t+\int_0^tU_rdr$ satisfies: $X_1$ has law $Q$, and $\mathbb E\int_0^1\|U_t\|^2dt\le2\log(1/\mathbb P(A))$.

*Proof.* Let $W$ be a cylindrical Brownian motion under $\mathbf P$, $F=W_1$, $q=1_A(F)/\mathbb P(A)$, $q_t=\mathbf E[q|\mathcal F_t]=1+\int_0^t\langle S_r,dW_r\rangle$ (martingale representation), $\mathbf Q=q\mathbf P$. Then $\inf_tq_t>0$ $\mathbf Q$-a.s., because $q_1=0$ $\mathbf P$-a.s. on the event that $q_t$ hits 0. Put $U_t=S_t/q_t$. By Girsanov, $B_t=W_t-\int_0^tU_rdr$ is a cylindrical Brownian motion under $\mathbf Q$, and $X_1=W_1$ has law $Q$ under $\mathbf Q$. With $T_j=\inf\{t:q_t\le1/j\}\wedge1$ we have $\log q_{T_j}=\int_0^{T_j}\langle U,dB\rangle+\frac12\int_0^{T_j}\|U\|^2dt$, and the stochastic integral has $\mathbf Q$-mean 0 since $\mathbf E_{\mathbf Q}\int_0^{T_j}\|U\|^2\le j^2\|q\|_\infty\mathbf E\int\|S\|^2<\infty$. As $q_t\le1/\mathbb P(A)$, $\frac12\mathbf E_{\mathbf Q}\int_0^{T_j}\|U\|^2\le\log(1/\mathbb P(A))$; let $j\to\infty$. ∎

From now on $\rho\in(0,1]$, $R\ge4$, $\mathbb P(A)\ge e^{-\rho R}$, and $B,U,X$ are as in the lemma. So
$$\mathbb E\int_0^1\|U_t\|^2dt\le2\rho R,\qquad \mathbb E\int_0^1\int_{D(2R)}|\Pi_xU_t|^2dx\,dt\le4(2m+1)C_0\rho R^2.\tag{4.4}$$

### 4.3 Local entropy

**Lemma 4.2.** (a) For a.e. $x$ the law of the path $(\Pi_xX_t)_{0\le t\le1}$ has relative entropy at most $h_x=\frac12\mathbb E\int_0^1|\Pi_xU_t|^2dt$ with respect to the Wiener measure $\mathbb W_m$ on $C([0,1];E_m)$, and $⨍_{D(R)}h_xdx\le(2m+1)C_0\rho$.
(b) If $H(Q'|P')\le h$ and $P'(\mathcal E)\le p\le e^{-4}$, then $Q'(\mathcal E)\le\sqrt p+4h/\log(1/p)$.
(c) If $\mathcal E\subset C([0,1];E_m)$ and $\mathbb W_m(\mathcal E)\le p\le e^{-4}$, then $⨍_{D(R)}\mathrm{Prob}\{\Pi_xX_\cdot\in\mathcal E\}dx\le\sqrt p+4(2m+1)C_0\rho/\log(1/p)$.

*Proof.* (a) $Y_t=\Pi_xX_t=\beta_t+\int_0^tv_rdr$ with $\beta=\Pi_xB$, $v=\Pi_xU$. Stop the drift when $\int_0^t|v|^2$ exceeds $k$; for the stopped process $Y^k$ the measure $\exp(-\int v^kd\beta-\frac12\int|v^k|^2)\mathbf Q$ is a probability (Novikov) under which $Y^k$ is a Brownian motion, so by the data-processing inequality the entropy of the law of $Y^k$ is at most $\mathbb E[\int v^kd\beta+\frac12\int|v^k|^2]\le h_x$. The laws of $Y^k$ converge in total variation to that of $Y$, and the entropy is lower semicontinuous. The average is (4.4) (for $D(R)$ the constant is $\frac12\cdot2C_0/\pi$). (b) Let $q=Q'(\mathcal E)$, $p_0=P'(\mathcal E)$. Data processing and $(1-q)\log(1-q)\ge-q$ give $q(\log(q/p_0)-1)\le h$. If $q>\sqrt{p_0}$, then $\log(q/p_0)-1\ge\frac12\log(1/p_0)-1\ge\frac14\log(1/p_0)$, so $q\le4h/\log(1/p_0)$. (c) follows. ∎

### 4.4 Two elementary facts

*Heat extension.* For a Borel function $\varphi:E_m\to[-1,1]$ let $\varphi_t(a)=\mathbb E\varphi(a+\sqrt{1-t}\,g)$, $g$ standard Gaussian in $E_m$, $0\le t<1$. Then $\partial_t\varphi_t+\frac12\Delta\varphi_t=0$ and, with $s=1-t$,
$$|\nabla\varphi_t|\le s^{-1/2},\qquad|\nabla^2\varphi_t|_{HS}\le\sqrt2\,s^{-1},\qquad|\nabla^3\varphi_t[u]|_{HS}\le\sqrt6\,s^{-3/2}|u|\quad(u\in E_m).\tag{4.5}$$
Indeed for a symmetric matrix $T$: $\langle\nabla^2\varphi_t(a),T\rangle=s^{-1}\mathbb E[\varphi(a+\sqrt sg)(\langle Tg,g\rangle-\mathrm{tr}\,T)]$, and the last factor has variance $2|T|_{HS}^2$; $\langle\nabla^3\varphi_t(a)[u],T\rangle=s^{-3/2}\mathbb E[\varphi(a+\sqrt sg)\,\mathcal H]$, where $\mathcal H$ is the Hermite polynomial of the tensor $u\otimes T$, with variance $3!\,|\mathrm{Sym}(u\otimes T)|^2\le6|u|^2|T|_{HS}^2$. The bounds do not depend on $m$; this is important.

*Hardy inequalities.* For measurable $v\ge0$ on $(0,1)$, with $\|v\|^2=\int_0^1v^2$:
$$\int_0^1v(t)\int_0^t\frac{v(r)}{1-r}\,dr\,dt\le2\|v\|^2,\qquad\int_0^1v(t)\Big[\int_0^t\Big(\int_0^r\frac{v(r')}{(1-r')^{3/2}}dr'\Big)^2dr\Big]^{1/2}dt\le\|v\|^2.\tag{4.6}$$
*Proof.* Put $t=1-e^{-\tau}$, $v(t)=e^{\tau/2}f(\tau)$; then $\|v\|=\|f\|_{L^2(0,\infty)}$. The first left side is $\iint_{\tau'<\tau}e^{-(\tau-\tau')/2}f(\tau')f(\tau)\le2\|f\|^2$. With $k(u)=e^{-u}1_{u>0}$ the inner integral in the second is $e^{\tau_r}(k*f)(\tau_r)$, the bracket is $e^\tau\,(k*(k*f)^2)(\tau)$, and the left side is $\int f\,(k*(k*f)^2)^{1/2}d\tau\le\|f\|\,\|k*f\|\le\|f\|^2$. ∎

### 4.5 The second-order estimate (main step)

**Proposition 4.3.** There is an absolute constant $C_*$ with the following property. Let $m\ge1$, $\rho\in(0,1]$, $\delta\in(0,1)$, and let $\varphi:E_m\to[-1,1]$ be Borel, invariant under rotations, with $\varphi(\lambda a)=\varphi(a)$ for all real $\lambda\ne0$. Then there is $R_1=R_1(\varphi,m,\rho,\delta)$ such that for all $R\ge R_1$ and all events $A$ with $\mathbb P(A)\ge e^{-\rho R}$, $Q=\mathbb P(\cdot|A)$,
$$\Big|\mathbb E_Q⨍_{D(R)}\varphi(\Pi_xF)\,dx-\mathbb E\,\varphi(\Pi_0F)\Big|\le C_*(2m+1)\rho+\delta.$$

*Proof.* Let $D=D(R)$, $L=\sqrt R$, $\chi_L(x)=L^{-2}\chi(x/L)$ with a smooth radial probability density $\chi$ supported in the unit disc, and
$$V(t)^2=\mathbb E\int_{D(R+L)}|\Pi_xU_t|^2dx,\qquad\|V\|^2=\int_0^1V^2dt\le4(2m+1)C_0\rho R^2.$$

*Step 1 (the last moment).* Under $\mathbb W_m$, $\varphi_t(w_t)=\mathbb E[\varphi(w_1)|w_r,r\le t]\to\varphi(w_1)$ a.s. as $t\uparrow1$. So for every $p>0$ there is $t_1=1-s_0<1$, depending on $\varphi,m,\delta,p$ only, with $\mathbb W_m\{|\varphi_{t_1}(w_{t_1})-\varphi(w_1)|>\delta/4\}\le p$. By Lemma 4.2(c), if $p=p(m,\rho,\delta)$ is small, $⨍_D\mathbb E|\varphi_{t_1}(\Pi_xX_{t_1})-\varphi(\Pi_xX_1)|dx\le\delta/2$. Fix this $t_1$.

*Step 2 (Itô twice).* On $[0,t_1]$ all derivatives of $\varphi_t$ are bounded. Since $\varphi_0(0)=\mathbb E\varphi(\Pi_0F)$,
$$\mathbb E\varphi_{t_1}(\Pi_xX_{t_1})-\mathbb E\varphi(\Pi_0F)=\mathbb E\int_0^{t_1}\langle\nabla\varphi_t(\Pi_xX_t),\Pi_xU_t\rangle dt .$$
$\varphi$ is even, so $\nabla\varphi_0(0)=0$, and Itô's formula for $\nabla\varphi_r(\Pi_xX_r)$ gives
$$\nabla\varphi_t(\Pi_xX_t)=\int_0^t\nabla^2\varphi_r(\Pi_xX_r)\,\Pi_xU_r\,dr+\int_0^t\nabla^2\varphi_r(\Pi_xX_r)\,d\Pi_xB_r .$$
Integrate over $x\in D$: $\pi R^2\big(⨍_D\mathbb E\varphi_{t_1}(\Pi_xX_{t_1})dx-\mathbb E\varphi(\Pi_0F)\big)=T_2+T_1$ with
$$T_2=\int_0^{t_1}\mathbb E\int_D\Big\langle\int_0^t\nabla^2\varphi_r(\Pi_xX_r)\Pi_xU_rdr,\Pi_xU_t\Big\rangle dx\,dt,\qquad T_1=\int_0^{t_1}\mathbb E\int_D\Big\langle\int_0^t\nabla^2\varphi_r(\Pi_xX_r)d\Pi_xB_r,\Pi_xU_t\Big\rangle dx\,dt .$$

*Step 3.* By (4.5), Cauchy–Schwarz in $(x,\text{probability})$ and (4.6): $|T_2|\le\sqrt2\int_0^1\int_0^t(1-r)^{-1}V(r)V(t)drdt\le2\sqrt2\,\|V\|^2$.

*Step 4 (splitting $T_1$).* Let $g_r(x)=1_D(x)\nabla^2\varphi_r(\Pi_xX_r)$, a symmetric matrix on $E_m$, and $M_r=\chi_L*g_r$ (local means on the scale $L$, $1\ll L\ll R$), $G_r=g_r-M_r$. The fluctuating part $G_r$ will not contribute, because $U_t(x)$ has all its frequencies on the unit circle; the local mean $M_r$ starts from $\nabla^2\varphi_0(0)$, which does not contribute because of the invariances, and changes only through the drift. We have $T_1=T_{1a}+T_{1b}$,
$$T_{1a}=\int_0^{t_1}\mathbb E\int\Big\langle\int_0^tG_r(x)d\Pi_xB_r,\Pi_xU_t\Big\rangle dx\,dt,\qquad T_{1b}=\int_0^{t_1}\mathbb E\int\Big\langle\int_0^tM_r(x)d\Pi_xB_r,\Pi_xU_t\Big\rangle dx\,dt .$$

*Step 5 ($T_{1a}=o(R^2)$).* For a bounded matrix function $g$ with compact support let $\mathcal G[g]=\int\Pi_x^*g(x)\Pi_x\,dx:H\to H$. Then $T_{1a}=\int_0^{t_1}\mathbb E\langle\int_0^t\mathcal G[G_r]dB_r,U_t\rangle_Hdt$ (stochastic Fubini; $G_r$ is bounded for $r\le t_1$ and has compact support). On the complexification $L^2(\sigma)$ the operator $\mathcal G[g]$ has the kernel $\sum_{n,n'}\omega^{-n}\omega'^{n'}\hat g_{nn'}(\omega-\omega')$, $\hat g(\xi)=\int g(x)e^{-i\xi\cdot x}dx$, so
$$\|\mathcal G[g]\|_{HS}^2\le(2m+1)^2\iint|\hat g(\omega-\omega')|_{HS}^2\,d\sigma(\omega)d\sigma(\omega').\tag{4.7}$$
*Claim:* for $u\in L^2(\mathbb R^2)$ supported in $D(2R)$,
$$\iint|\hat u(\omega-\omega')|^2d\sigma d\sigma'\le C\int|\hat u(\zeta)|^2\big(|\zeta|^{-1}+R^{1/2}\big)d\zeta .\tag{4.8}$$
Let $\eta\in C_c^\infty$, $\eta=1$ on $D(0,2)$. As $u=u\,\eta(\cdot/R)$, $\hat u=(2\pi)^{-2}\hat u*R^2\hat\eta(R\cdot)$, and Cauchy–Schwarz gives $|\hat u(\xi)|^2\le C\int|\hat u(\zeta)|^2R^2(1+R|\xi-\zeta|)^{-4}d\zeta$. So the left side of (4.8) is at most $C\int|\hat u(\zeta)|^2\nu_R(\zeta)d\zeta$, $\nu_R(\zeta)=\int R^2(1+R|\xi-\zeta|)^{-4}d\nu(\xi)$, $\nu$ the law of $\omega-\omega'$. For $0<r\le1$: $\nu(D(\zeta,r))\le Cr\min(1,r/|\zeta|)$ if $|\zeta|\le1$, and $\le Cr^{3/2}$ if $|\zeta|\ge1$. (For fixed $\omega'$ the arc $\{\omega:|\omega-\omega'-\zeta|<r\}$ has measure $\le Cr$ and is empty unless $||\omega'+\zeta|-1|<r$, i.e. unless $\omega'\cdot\zeta/|\zeta|$ lies in an interval of length $\le3r/|\zeta|$ next to $-|\zeta|/2$; the measure of such $\omega'$ is $\le Cr/|\zeta|$ if $|\zeta|\le1$, because then $|\zeta|/2\le1/2$ stays away from 1, and $\le Cr^{1/2}$ if $|\zeta|\ge1$.) Summation over the dyadic annuli $|\xi-\zeta|\sim2^i/R$ gives $\nu_R(\zeta)\le C(|\zeta|^{-1}+R^{1/2})$, which is (4.8).
Now $\hat G_r(\zeta)=(1-\hat\chi(L\zeta))\hat g_r(\zeta)$ and $|1-\hat\chi(L\zeta)|^2\le C\min(1,L|\zeta|)$. By (4.7), (4.8), Plancherel and (4.5), $\|\mathcal G[G_r]\|_{HS}^2\le C(2m+1)^2(L+R^{1/2})\int_D|\nabla^2\varphi_r(\Pi_xX_r)|_{HS}^2dx\le C(m,s_0)R^{5/2}$ for $r\le t_1$. Hence $|T_{1a}|\le(C(m,s_0)R^{5/2})^{1/2}\int_0^1(\mathbb E\|U_t\|^2)^{1/2}dt\le C(m,s_0)R^{5/4}(2\rho R)^{1/2}\le C(m,s_0)R^{7/4}$.

*Step 6 ($T_{1b}$).* Itô's formula for $\nabla^2\varphi_r(\Pi_yX_r)$, $y\in D$, integrated against $\chi_L(x-y)dy$, gives with $M_0:=\nabla^2\varphi_0(0)$ and $w:=\chi_L*1_D$
$$M_r(x)=w(x)M_0+M_r^{n}(x)+M_r^{d}(x),$$
$$M_r^n(x)=\int_D\chi_L(x-y)\int_0^r\nabla^3\varphi_{r'}(\Pi_yX_{r'})[d\Pi_yB_{r'}]\,dy,\qquad M_r^d(x)=\int_D\chi_L(x-y)\int_0^r\nabla^3\varphi_{r'}(\Pi_yX_{r'})[\Pi_yU_{r'}]\,dr'dy .$$

(i) *The term $wM_0$: here the invariances are used.* $M_0$ commutes with the rotations $a_n\mapsto e^{in\alpha}a_n$, and $E_m$ contains each frequency $|n|$ once; so $\langle M_0a,a\rangle=\sum_{|n|\le m}\lambda_n|a_n|^2$ with real $\lambda_n=\lambda_{-n}$. By homogeneity $\varphi_t(0)=\mathbb E\varphi(\sqrt{1-t}\,g)=\mathbb E\varphi(g)$ does not depend on $t$, so the heat equation gives
$$\sum_{|n|\le m}\lambda_n=\mathrm{tr}M_0=\Delta\varphi_0(0)=-2\,\partial_t\varphi_t(0)|_{t=0}=0 .$$
The operator $\mathcal G[wM_0]$ has the kernel $\hat w(\omega-\omega')\,k(\omega'/\omega)$ with $k(e^{i\alpha})=\sum\lambda_ne^{in\alpha}=-\sum\lambda_n(1-\cos n\alpha)$, so $|k(e^{i\alpha})|\le C(m)\alpha^2$. As $|\hat w(\xi)|\le|\hat1_D(\xi)|\le CR^2(1+R|\xi|)^{-3/2}$, $\|\mathcal G[wM_0]\|_{HS}^2\le C(m)\int_0^\pi\alpha^4R^4(1+R\alpha)^{-3}d\alpha\le C(m)R$. The contribution of $wM_0$ to $T_{1b}$ is $\int_0^{t_1}\mathbb E\langle\mathcal G[wM_0]B_t,U_t\rangle dt$, of modulus at most $(C(m)R)^{1/2}(2\rho R)^{1/2}\le C(m)R$.

(ii) *The noise term.* For a symmetric matrix $T$ with $|T|_{HS}=1$, $\langle M_r^n(x),T\rangle=\int_0^r\langle z_{r'},dB_{r'}\rangle$ with $z_{r'}=\int_D\chi_L(x-y)\Pi_y^*b_{r'}(y)dy$, $|b_{r'}(y)|\le\sqrt6(1-r')^{-3/2}$. By (4.3), $\|z_{r'}\|^2\le C(m,s_0)\iint\chi_L(x-y)\chi_L(x-y')|y-y'|^{-1/2}dydy'\le C(m,s_0)L^{-1/2}$. So $\mathbb E|M_r^n(x)|_{HS}^2\le C(m,s_0)L^{-1/2}$, and the contribution to $T_{1b}$ is at most $\int_0^{t_1}(C(m,s_0)R^2L^{-1/2})^{1/2}V(t)dt\le C(m,s_0)R^2L^{-1/4}$.

(iii) *The drift term.* By (4.5), Minkowski's inequality and Young's inequality for $\chi_L*$,
$$\Big(\mathbb E\int|M_r^d(x)|_{HS}^2dx\Big)^{1/2}\le\sqrt6\int_0^r(1-r')^{-3/2}V(r')dr'.$$
Since $\Pi_xB$ is a standard Brownian motion in $E_m$, $\mathbb E|\int_0^tM_r^d(x)d\Pi_xB_r|^2=\mathbb E\int_0^t|M_r^d(x)|_{HS}^2dr$. So by Cauchy–Schwarz and (4.6) the contribution to $T_{1b}$ is at most
$$\sqrt6\int_0^1V(t)\Big[\int_0^t\Big(\int_0^r(1-r')^{-3/2}V(r')dr'\Big)^2dr\Big]^{1/2}dt\le\sqrt6\,\|V\|^2 .$$

*Step 7.* Altogether $\pi R^2|⨍_D\mathbb E\varphi_{t_1}(\Pi_xX_{t_1})dx-\mathbb E\varphi(\Pi_0F)|\le(2\sqrt2+\sqrt6)\|V\|^2+C(m,s_0)R^{15/8}$. Divide by $\pi R^2$, use the bound for $\|V\|^2$ and Step 1, and let $R$ be large. ∎

*Remark (the invariances are needed).* If $\varphi$ is not homogeneous, $\mathrm{tr}M_0\ne0$ in general and the term (i) is of order $\sqrt\rho R^2$. Example: for $\int_{D(R)}(F^2-1)dx$ replace $F$ by $(1+\varepsilon)F$; on $D(R)$ this costs an entropy of order $\varepsilon^2R$, so a deviation $\varepsilon\pi R^2$ has probability at least $e^{-C\varepsilon^2R}$, and the power is 2. So a proof of Theorem 1 must use that nodal sets do not change under $F\mapsto\lambda F$.

### 4.6 Decomposition of $N(R)$ by diameters

Let $\rho\in(0,\rho_0]$, $\ell_0=4\log(1/\rho)$, $\ell_k=2^k\ell_0$, and let $K$ be the least $k$ with $\ell_k\ge1/\rho$; so $1/\rho\le\ell_K<2/\rho$ and $K\le C\log(1/\rho)$. Let $\vartheta(u)=1$ for $u\le1$, $2-u$ for $1\le u\le2$, $0$ for $u\ge2$; $w_0(d)=\vartheta(d/\ell_0)$, $w_k(d)=\vartheta(d/\ell_k)-\vartheta(d/\ell_{k-1})\ge0$ for $k\ge1$. Then $\sum_{k\le K}w_k(d)=\vartheta(d/\ell_K)$, and for $k\ge1$ $w_k(d)\ne0$ only if $\ell_k/2<d<2\ell_k$.

For a real solution $u$ of $\Delta u+u=0$ in $\mathbb R^2$ whose zeros in the disc in question are regular ($\nabla u\ne0$), let $\mathcal C(u)$ be the set of compact components of $\{u=0\}$ and
$$n_k(u;x)=\sum_{\gamma\in\mathcal C(u)}w_k(\mathrm{diam}\,\gamma)\,\frac{\vartheta(\mathrm{dist}(x,\gamma)/\ell_k)}{I_k(\gamma)},\qquad I_k(\gamma)=\int_{\mathbb R^2}\vartheta(\mathrm{dist}(y,\gamma)/\ell_k)dy\ge\pi\ell_k^2 .$$
A term is non-zero only if $\gamma\subset D(x,4\ell_k)$. By Lemma 1.3 there are at most $16\ell_k^2/j^2$ such $\gamma$, so $0\le n_k\le16/(\pi j^2)<1$. Moreover $n_k(u;x)=n_k(u(x+\cdot);0)$, and $n_k(\cdot\,;0)$ is invariant under rotations about 0 and under $u\mapsto\lambda u$, $\lambda\ne0$.

**Lemma 4.4.** For $R\ge\ell_K$ and $T(u)=\#\{\gamma\in\mathcal C(u):\gamma\subset D(R),\ \mathrm{diam}\,\gamma\ge\ell_K\}$,
$$\Big|N(R;u)-\sum_{k=0}^K\int_{D(R)}n_k(u;x)dx\Big|\le CR\ell_K+T(u).$$
*Proof.* The sum of integrals is $\sum_\gamma c(\gamma)$, $c(\gamma)=\sum_kw_k(\mathrm{diam}\,\gamma)\int_{D(R)}\vartheta(\mathrm{dist}(x,\gamma)/\ell_k)dx/I_k(\gamma)\in[0,\vartheta(\mathrm{diam}\,\gamma/\ell_K)]$. If $\gamma\subset D(R)$ has distance $\ge2\ell_K$ from the circle $\partial D(R)$, then $c(\gamma)=\vartheta(\mathrm{diam}\,\gamma/\ell_K)$, which is 1 if $\mathrm{diam}\,\gamma\le\ell_K$. If $\gamma$ has distance $\ge2\ell_K$ from $D(R)$, $c(\gamma)=0$. The other $\gamma$ with $\mathrm{diam}\,\gamma<2\ell_K$ lie in the annulus $||x|-R|<4\ell_K$, which is covered by $CR/\ell_K$ discs of radius $\ell_K$; each such $\gamma$ is contained in the concentric disc of radius $4\ell_K$ of one of them, so by Lemma 1.3 their number is at most $CR\ell_K$. ∎

**Lemma 4.5.** $\mathbb E_QT(F)\le C\rho R^2$, and $\mathbb E_{\mathbb P}T(F)\le C\rho R^2$.
*Proof.* Let $\ell=\ell_K/2$. A connected set of diameter $\ge\ell_K$ has a projection of length $\ge\ell_K/\sqrt2>\ell$ on one of the axes, so it meets the grid $\{x_1\in z_1+\ell\mathbb Z\}\cup\{x_2\in z_2+\ell\mathbb Z\}$ for every $z\in[0,\ell)^2$. So $T(F)$ is at most the number of zeros of $F$ in $D(R)$ on the lines of the grid. Averaging over $z$, $T(F)\le\ell^{-1}\int_{D(R+1)}(\zeta_1(x)+\zeta_2(x))dx$, $\zeta_i(x)$ the number of zeros of $F$ on the segment $x+[-\frac12,\frac12]e_i$. By Jensen's formula in the disc $|z|\le2$, $\zeta_i(x)\le\log M_i(x)-\log|F(x)|$ with $M_i(x)=\max_{|z|\le2}|F(x+ze_i)|\le e^2\sum_n|a_n(F;x)|/|n|!$ (by (4.1) and $|J_n(z)|\le|z/2|^{|n|}e^{|\mathrm{Im}z|}/|n|!$). Now $a_n(F;x)$ under $Q$ is $a_n(B_1;x)+\int_0^1a_n(U_t;x)dt$, so by (4.2), (4.4) $\mathbb E_Q⨍_{D(R+1)}|a_n(F;x)|^2dx\le C$, and by concavity of the logarithm $\mathbb E_Q⨍\log M_i\le C$. The law of $F(x)=a_0(F;x)$ under $Q$ has entropy at most $h_x$ (Lemma 4.2(a) with $m=0$) with respect to $N(0,1)$, so by the Gibbs variational inequality $\mathbb E_Q\frac12\log(1/|F(x)|)\le h_x+\log\mathbb E|g|^{-1/2}$, and the mean of $h_x$ is $\le C\rho$. Hence $\mathbb E_QT\le CR^2/\ell\le C\rho R^2$. For $\mathbb P$ take $U=0$. ∎

Take expectations in Lemma 4.4 under $\mathbb P$, divide by $\pi R^2$ and let $R\to\infty$ (convergence in mean): $|\kappa-\sum_{k\le K}\mathbb E\,n_k(F;0)|\le C\rho$. Subtract from the same relation under $Q$:
$$\Big|\mathbb E_Q\frac{N(R)}{\pi R^2}-\kappa\Big|\le\sum_{k=0}^K\Big|\mathbb E_Q⨍_{D(R)}n_k(F;x)dx-\mathbb E\,n_k(F;0)\Big|+C\rho+\frac{C\ell_K}R.\tag{4.9}$$

### 4.7 From $n_k(F;x)$ to functions on $E_m$

Fix $k\le K$; $m=m_k=\lceil60\ell_k\rceil$, $r_k=4\ell_k+1\le5\ell_k$, $\eta=e^{-m/2}$. For $a\in E_m$ let $\varphi_k(a)=0$ if $f_a$ has a singular zero in the closed disc of radius $r_k$, and otherwise
$$\varphi_0(a)=n_0(f_a;0),\qquad\varphi_k(a)=\min\big(n_k(f_a;0),\,C_6/\ell_k\big)\quad(k\ge1),$$
$C_6$ an absolute constant chosen below. $\varphi_k$ is Borel (it is continuous on the open set of regular $a$ by the next lemma), rotation invariant, and $\varphi_k(\lambda a)=\varphi_k(a)$, $\lambda\ne0$.

**Lemma 4.6 (stability).** Let $u,\tilde u$ be real solutions of $\Delta u+u=0$, $0<\eta\le1/8$, $\|u-\tilde u\|_{C^1(D(0,r_k))}\le\eta^2$, and let there be no $y\in D(0,r_k)$ with $|u(y)|\le2\eta$ and $|\nabla u(y)|\le2\eta$. Then $|n_k(u;0)-n_k(\tilde u;0)|\le C\eta$.
*Proof.* Let $v=\tilde u-u$, $u_\tau=u+\tau v$. At a zero $y$ of $u_\tau$ in $D(0,r_k)$, $|u(y)|\le\eta^2<2\eta$, so $|\nabla u_\tau(y)|\ge2\eta-\eta^2\ge\eta$. The flow of $-v\nabla u_\tau/|\nabla u_\tau|^2$ preserves $\{u_\tau=0\}$ and has speed $\le\eta$. It carries a compact component $\gamma\subset D(0,4\ell_k+\frac12)$ of $\{u=0\}$ injectively onto a compact, relatively open, connected subset of $\{\tilde u=0\}$, i.e. onto a component $\tilde\gamma$, at Hausdorff distance $\le\eta$; the backward flow does the same for $\tilde u$. So the components with non-zero weights are paired. For a pair, $|\mathrm{diam}\,\gamma-\mathrm{diam}\,\tilde\gamma|\le2\eta$, the distances to a point differ by $\le\eta$, $|I_k(\gamma)-I_k(\tilde\gamma)|\le C\eta\ell_k$ and $I_k\ge\pi\ell_k^2$; so the weights differ by $\le C\eta\ell_k^{-3}$. There are $\le C\ell_k^2$ pairs. ∎

**Lemma 4.7.** For $\rho\le\rho_0$, $R\ge4$ and all $k\le K$: $\mathbb E_Q⨍_{D(R)}|n_k(F;x)-\varphi_k(\Pi_xF)|dx\le C\rho$ and $\mathbb E|n_k(F;0)-\varphi_k(\Pi_0F)|\le C\rho$.
*Proof.* It is enough to treat $Q$ (for $\mathbb P$ take $U=0$). Both functions have values in $[0,1]$. Consider the events

$\mathcal B_1(x)$: $\|F(x+\cdot)-f_{\Pi_xF}\|_{C^1(D(0,r_k))}>\eta^2$;
$\mathcal B_2(x)$: $|f_{\Pi_xF}(y)|\le2\eta$ and $|\nabla f_{\Pi_xF}(y)|\le2\eta$ for some $y\in D(0,r_k)$;
$\mathcal B_3(x)$ (only for $k\ge1$): $n_k(f_{\Pi_xF};0)>C_6/\ell_k$.

Outside of them the difference is $\le C\eta\le C\rho$ by Lemma 4.6 (with $u=f_{\Pi_xF}$).

$\mathcal B_1$: if $|n|>m$ and $|y|\le r_k\le m/12$, then $|J_n(|y|)|\le(e|y|/2|n|)^{|n|}\le e^{-2|n|}$, and $|\nabla(J_n(|y|)e^{-in\theta_y})|\le|J_{n-1}|+|J_{n+1}|\le Ce^{-2|n|}$. By (4.1) the norm in $\mathcal B_1$ is at most $C\sum_{|n|>m}e^{-2|n|}|a_n(F;x)|$, whose mean over $D(R)$ has $Q$-expectation $\le Ce^{-2m}$ (as in Lemma 4.5). So $⨍Q(\mathcal B_1(x))dx\le Ce^{-2m}\eta^{-2}=Ce^{-m}\le C\rho$.

$\mathcal B_2$: this is an event $\{\Pi_xF\in\mathcal E_2\}$. Under $\mathbb P$, outside $\mathcal B_1(0)$ it implies $|F|\le3\eta$, $|\nabla F|\le3\eta$ somewhere in $D(0,r_k)$, so by the instability estimate of Section 1 $\mathbb P(\mathcal E_2)\le Ce^{-m}+C\ell_k^2\eta^{1/2}\le e^{-m/8}$ for $\rho\le\rho_0$. By Lemma 4.2(c), $⨍Q(\mathcal B_2(x))dx\le e^{-m/16}+32(2m+1)C_0\rho/m\le C\rho$.

$\mathcal B_3$: $n_k(f_a;0)\le(\pi\ell_k^2)^{-1}\#\{\gamma\in\mathcal C(f_a):\gamma\subset D(0,4\ell_k),\mathrm{diam}\,\gamma>\ell_k/2\}$, and each such $\gamma$ meets one of the 62 segments $\{y_1=i\ell_k/4\}$, $\{y_2=i\ell_k/4\}$, $|i|<16$, of $D(0,4\ell_k)$. Such a segment is contained in $\{z+te:|t|\le4\ell_k\}$ with $|z|<4\ell_k$, $e\perp z$ a unit vector. Jensen's formula in the disc $|t|\le4e\ell_k$ bounds the number of zeros of $f_a$ on it by $\log\max_{|t|\le4e\ell_k}|f_a(z+te)|-\log|f_a(z)|$. The functions $i^nJ_n(|y|)e^{-in\theta_y}=\int\omega^{-n}e^{i\omega\cdot y}d\sigma(\omega)$ extend to $y\in\mathbb C^2$ with the bound $e^{|\mathrm{Im}\,y|}$, so the maximum is $\le e^{11\ell_k}\sum_{|n|\le m}|a_n|$. For $a=\Pi_0F$: $\mathbb P(\sum_{|n|\le m}|a_n|>e^{\ell_k})\le(2m+1)e^{-\ell_k}$; $f_a(z)$ is Gaussian with variance $\sum_{|n|\le m}J_n(|z|)^2\ge\frac12$, so $\mathbb P(|f_a(z)|\le e^{-\ell_k})\le2e^{-\ell_k}$. So outside an event of $\mathbb P$-probability $\le(2m+200)e^{-\ell_k}\le e^{-\ell_k/2}$ the number of these $\gamma$ is at most $62\cdot13\,\ell_k$. This fixes $C_6=806/\pi$ and gives $\mathbb P(\mathcal E_3)\le e^{-\ell_k/2}$; by Lemma 4.2(c), $⨍Q(\mathcal B_3(x))dx\le e^{-\ell_k/4}+8(2m+1)C_0\rho/\ell_k\le C\rho$, because $\ell_k\ge\ell_0=4\log(1/\rho)$ and $m\le61\ell_k$. ∎

### 4.8 End of the proof

Apply Proposition 4.3 with $\delta=\rho$ to $\varphi_0$ (values in $[0,1]$, $m_0\le61\ell_0$) and to $(\ell_k/C_6)\varphi_k$, $1\le k\le K$ (values in $[0,1]$, $m_k\le61\ell_k$). For $R\ge R_2(\rho)$ and every event $A$ with $\mathbb P(A)\ge e^{-\rho R}$,
$$\Big|\mathbb E_Q⨍_{D(R)}\varphi_0(\Pi_xF)dx-\mathbb E\varphi_0(\Pi_0F)\Big|\le C\ell_0\rho,\qquad\Big|\mathbb E_Q⨍_{D(R)}\varphi_k(\Pi_xF)dx-\mathbb E\varphi_k(\Pi_0F)\Big|\le\frac{C_6}{\ell_k}\big(C_*(2m_k+1)\rho+\rho\big)\le C\rho .$$
($R_2(\rho)$ is finite because for given $\rho$ there are finitely many functions $\varphi_k$, which depend only on $\rho$.) With Lemma 4.7 and (4.9),
$$\Big|\mathbb E_Q\frac{N(R)}{\pi R^2}-\kappa\Big|\le C\ell_0\rho+C(K+1)\rho+\frac{C\ell_K}{R}\le C_8\,\rho\log(1/\rho)\qquad(R\ge R_2(\rho),\ \rho\le\rho_0).\tag{4.10}$$
Now let $\rho=c\,\varepsilon/\log(1/\varepsilon)$, $R\ge R_2(\rho)$, and let $A$ be one of the events $\{N(R)/(\pi R^2)>\kappa+\varepsilon\}$, $\{N(R)/(\pi R^2)<\kappa-\varepsilon\}$. If $\mathbb P(A)\ge e^{-\rho R}$, then the left side of (4.10) is $\ge\varepsilon$, while the right side is $\le3cC_8\varepsilon$ for $\varepsilon\le\varepsilon_0(c)$; this is impossible if $3cC_8<1$. So $\mathbb P(A)<e^{-\rho R}$ for both events. ∎

### 4.9 Remarks

1. The two sources of the logarithm are the range $\ell_0\sim\log(1/\rho)$ of the basic window and the number of dyadic scales of diameters between $1$ and $1/\rho$. Together with Theorem 2 the exact order of the exponent is between $\varepsilon R/\log(1/\varepsilon)$ and $\varepsilon R$ (for $R\ge R_0(\varepsilon)$).
2. $R_0(\varepsilon)$ is not effective here because of Step 1 of Proposition 4.3 (martingale convergence for a discontinuous $\varphi$); it could be made effective with the instability estimate.
3. Numerical checks (evidence only, not used): `code_blind_A/inequality_checks.py` (constants in (4.2), (4.5), (4.6), (4.8)); `code_blind_A/variance_check.py` (number of closed components in a square of side $S=25,50,100$, two independent runs with 6000, 4000, 1500 samples each: $\mathrm{Var}N/S^2\approx0.0020,\ 0.0030,\ 0.0037$, that is $\mathrm{Var}N/S^3$ decreases from $8\cdot10^{-5}$ to $4\cdot10^{-5}$, while for the non-homogeneous functional $\int(F^2-1)$ the ratio $\mathrm{Var}/S^3\approx2.0$–$2.1$ is constant; this agrees with the cancellation, but the sizes are too small to tell $S^2$ from $S^2\log S$). An earlier check, the density of components for the spectral measure $(1+\eta\cos2\theta)d\sigma$, was dropped before it was finished: its linear term in $\eta$ vanishes by rotation invariance alone, so it does not test the homogeneity.

## 5. Special cases and consistency

* *Small $R$.* The restriction $R\ge R_0(\varepsilon)$ is natural: $\mathbb EN(R)/(\pi R^2)-\kappa$ is of order $1/R$ in general (components cut by the boundary), so for $\varepsilon\ll1/R$ the probability in Theorem 1 is not small; there the right side is $\ge1$ for small $c$ anyway.
* *Fixed $\varepsilon$.* Both theorems give $e^{-c(\varepsilon)R}$, the known order in $R$.
* *Theorem 1 against Theorem 2.* $c\varepsilon/\log^{5/2}(1/\varepsilon)\le C\varepsilon$: no contradiction, and Theorem 1' is still compatible with Theorem 2.
* *Range of $\varepsilon$ in Theorem 2.* $\varepsilon_0<\kappa$ is needed (the event is empty for $\varepsilon\ge\kappa$); this is covered by "there are absolute constants".

## 6. Literature (searched after the proofs were written, 04:52–04:53 PT; short search, five queries)

* F. Nazarov, M. Sodin, *On the number of nodal domains of random spherical harmonics*, Amer. J. Math. 131 (2009), arXiv:0706.2409: exponential concentration for spherical harmonics with $c(\varepsilon)\gtrsim\varepsilon^{15}$, and $\mathbb P\{N<\kappa' n^2\}\ge e^{-C(\kappa')n}$ for small $\kappa'$; they ask to reduce the power 15.
* Y. Rozenshein, IMRN 2017, arXiv:1604.00638: arithmetic random waves, power $(d+2)^2-1$, i.e. 15 for $d=2$.
* L. Priya, *Concentration for nodal component count of Gaussian Laplace eigenfunctions*, arXiv:2012.10302 (Ann. Inst. H. Poincaré Probab. Statist.): for the random plane wave $\mathbb P\{|N(R)/\pi R^2-\kappa|>\varepsilon\}\le Ae^{-a\varepsilon^{16}R}$ for all $R$, and a lower bound $e^{-C R}$ for the event that $N(R)/\pi R^2$ is below a small constant.
* D. Beliaev, M. McAuley, S. Muirhead, arXiv:2303.07823: $\mathrm{Var}\,N(R)\le cR^{7/2}$ for the random plane wave; arXiv:1908.10708: at certain non-zero levels the variance is at least $cR^3$ (consistent with the remark after Proposition 4.3: without homogeneity the behaviour is different).
* The representation of the relative entropy by the Föllmer drift: H. Föllmer (1985); J. Lehec, Ann. Inst. H. Poincaré Probab. Statist. 49 (2013), arXiv:1006.3028. A proof of the part that is used is given in Lemma 4.1.

I found no published result with the power 1 of $\varepsilon$ (or any power below 15) and no published lower bound with the correct dependence on $\varepsilon$. No search result showed text from a copy of this repository.
