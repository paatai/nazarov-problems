Curated by Paata Ivanisvili

# N131, reflection theorem (Theorem R, Corollary 7d): hostile audit

Target: `n131_R_audit_version/limit_theorem.md`, md5 2024e8a98ceebb9332f4b02bdda1e26e (checked), 118 lines. Started 30 December 2026, 10:52 PST.
Role: hostile auditor. No blind reconstruction and no other audit of this text was read. Programs: `n131_R_audit_hostile_code/`.

## Verdicts

**Theorem R and Corollary 7d are correct. No fatal error and no gap in the idea. One missing hypothesis in Lemma 2 (true where the lemma is used) and one quoted theorem that has to be written out; the rest is cosmetic.**

| claim | verdict |
|---|---|
| Section 1, (1.1)-(1.5) | VALID WITH FIXES (issues 2, 3, 4, cosmetic) |
| Lemma 1 (curvature, signs) | VALID |
| Lemma 2 (gluing) | VALID WITH FIXES (issue 1: norm bound e^{Kt} in the second case, one line in the first) |
| Lemma 3 | VALID |
| Section 3, Lemma 4 | VALID |
| Lemma 5, Lemma 6, Proposition 7 | VALID |
| Proposition 8 | VALID |
| Proposition 9 (reality across the slits) | VALID (issue 6, cosmetic) |
| 7a, 7b = Theorem R | VALID WITH FIXES (issue 5: wording of the statement) |
| 7c (criterion) | VALID WITH FIXES (issues 2, 8) |
| 7d = Corollary, cases (1) and (2) | VALID (issue 7, cosmetic) |

## Log of the audit (step - what I checked - result)

All sections were read twice.

### Section 1

* Duality of p and |.|, (1.1): correct ((R minus S_{s+|sigma|})+sigma lies in R minus S_s).
* (1.2): Taylor polynomial of degree Ct on a piece of length >= c of the closure of R minus S_s, sup norm of a polynomial of degree n on (0,1) at most (n+1) times its L^2 norm (sum of 2k+1 = (n+1)^2). Correct, also at the end points of S_s.
* (1.3): correct; the consequence "p_{w'} <= e^{Ct}p_w for |w-w'| <= 1" has in addition a factor (1+|w|)^{1/2}, harmless (used for bounded w only). COSMETIC.
* (1.4): kernel recomputed: spectrum of phi is [-gamma t/2, gamma t/2], k^ = 1 on t Sigma_j and 0 on the other components, |phi(u)| <= (R/(2e|u|))^n for |u| >= R/2. For REAL points with distance >= R from S_{3s_0} the proof gives |F_j| <= t^C without the factor e^{Ct/|w|}; this stronger form is used in 7c. COSMETIC (say so).
* (1.5): Martin function <= C sqrt(distance) near the end points, uniformly in s; imaginary shifts for |x| > R' by the kernel k(.+i tau). Holds for all w in C (shift of F). Correct.

### Section 2

* Lemma 1(a): supremum of log|v.F|. SIGN: p is the norm on the dual bundle, log p(v(w)) is subharmonic for holomorphic v, i.e. the dual metric is seminegative; |.|_w is the quotient metric of the flat trivial bundle C x PW_{t Sigma} (norm ||.||_s) under F -> F(w), hence semipositive. The metric is real analytic and positive definite (the evaluation is onto). On C Griffiths = Nakano. Correct.
* Lemma 1(b): Laplacian of log||k_w||^2 = 4 dist(dbar k, C k)^2/||k||^2 (k_w antiholomorphic), choice of v'(w_0) by a norm-preserving extension from {F(w_0) = 0}, division by z-w_0 stays in PW_{t Sigma} because every component vanishes at w_0. Correct.
* Lemma 2: weight e^{-psi} = |w-w_0|^{-2}(1+|w|^2)^{-2}, (Laplacian psi)^{-1} = (1+|w|^2)^2/8: the product is |w-w_0|^{-2}/8, integrable over the vertical strip in the second case. u(w_0) = 0 since u is holomorphic near w_0. Constraint on R minus S_s in both cases (disc of radius eta t^{-2} inside or outside the transition zone): correct, the only input is p_x(e) <= Ct there. Decay: kappa_j in PW_{t Sigma_j}, |kappa_j(z_k)| >= t^{-C}e^{t g_j(z_k)} recomputed, h_j = O(|x|^{-2}), V' = (V-h)/P = O(1/|x|): V' is the vector of an element of PW_{t Sigma} (Paley-Wiener for each component), norm t^C. Correct with one addition: the step "as in (1.4) |V_j(z_k)| <= t^C e^{t g_j}" needs a bound e^{Ct} for the components of G on supp chi. First case: true by the scalar maximum principle for each G_j (|G_j| <= p_w(e_j) <= e^{Ct} on Z). Second case: the element of PW_{t Sigma} has to have L^2 norm <= e^{Ct}; this is a missing hypothesis, true in 7b. TO BE WRITTEN.
* Lemma 3: follows (chi changes between the distances 2 eta and 3 eta).

### Section 3

* (3.1): one-sided maximal function of the measure d D_R on [0,3s_0]: the bad set for R has measure <= C_R/Lambda_R; Lambda_R = 2^{R+2}C_R/s_0 leaves a good s in [s_0,2s_0] for all R at once. D_R increases by <= C_R t by (1.5). Correct.
* m_sigma = log of the largest quotient p_{s+sigma}/p_s; m_sigma <= (1/2) log of the quotient of the determinants because all eigenvalues are >= 1. Correct.
* Lemma 4(a): no end point of S_s or S_{s+sigma} in D(w_0,2r) for sigma <= r and large t, so |F| <= Ct on D minus S_s also for ||F||_{s+sigma} <= 1; Lemma 3 (third case, b >= 0) and averaging over the radii: m_sigma <= C(sigma t+log t); then (1.1). The collar costs t^C because all exponents are Hoelder 1/2 by (1.5). (1.5) is used for s+sigma slightly larger than 2s_0: harmless. Correct.
* Lemma 4(b): derivative of the Gram matrix in s recomputed: K_s' = sum over the end points of k_i(w)k_i(w)^*, so (log det K_s)' = sum |k_i(w)|_w^2 and (log p^2)' <= the same sum. Lemma 1(b) makes |k_i|_w^2 e^{C|w-w_0|^2/d^2} subharmonic. +-d_x p <= d_s p from (1.1). Correct.
* Lemma 4(c): correct (harmonic extension of |x|: y log(2r/y)-type bound; second inequality from Lemma 3 with a constant section).

### Section 4

* Lemma 5: gauge change to block form, cluster norms by Schur form and scaling, equation for E (off-diagonal part) recomputed, exponent of the kernel -(c_1-2 eps-4 delta_1)T|w-w'|; E is holomorphic because the integrand is holomorphic and Q is convex. Correct.
* Lemma 6: Wiener-Masani factor on a small circle; H <= I by Lemma 1(a) and H >= 1/4 by Lemma 1(b) with |w-w_0|^2/d^2: recomputed (|V|_w^2 = <H^{-1}y,y> for V = B^T y). dbar A_H between 0 and C/r_0^2; energy bound for dH from dbar d tr H >= |dH|^2 (uses H <= I); so |A_H| <= C/r_0. d_x K in the frame B is H(A_H+tM)+adjoint, bounded by Ct by Lemma 4(b). Fourier expansion on circles: ||M-iB_0|| <= ||M+M^*||. Contradiction for beta -> infinity: limit nilpotent by Lemma 5, but within C_1 eps of a skew-hermitian matrix of norm 1. Order: C_1 first, then eps, then t. Correct. This is where the choice of s(t) is indispensable (bounded real part of the connection).
* Proposition 7: characteristic polynomials are gauge invariant up to O(1/t), so they glue to a polynomial over the connected set U; Z = the points where the number of distinct roots drops (discrete). Correct.

### Section 5

* psi_t >= 0 since conjugation is an involution; psi_t -> psi locally uniformly on C by (1.5); psi(w) <= C/|w|. Proposition 8: G(w) = e^{t alpha_k(w)} conj(V_1) is holomorphic with |G|_w <= e^{t psi_t(w)+o(t)} (dual form of (4.1) recomputed: |V|_w = max e^{-t Re alpha_k}|y_k|); Lemma 3, first case; discrete Z removable for the continuous function psi. Correct.

### Section 6, Proposition 9

* 6a: psi is Lipschitz on the slit by Lemma 4(a) (C log t/t disappears in the limit); h >= psi in the half-discs; the mean of h over a small circle is h(x_0)+J(x_0)r/pi+o(r) (integral of log(r/|s|) over (-r,r) is 2r); so (6.1) for a.e. x_0 gives J >= 0 and the mean value inequality at x_*. Correct. Points with psi(x_*) = 0 are trivial.
* 6b: |Re zeta_k| <= C in the half-disc from horizontal difference quotients (Lemma 4(a) is uniform up to the slit); bounded holomorphic symmetric functions of 1/(zeta_k-2C); Fatou, constant term nonzero a.e. Correct.
* 6c: L(r) <= Ar+L(2r)/8. Diameter: Lemma 4(a). Good arc: chain of local forms (4.1) along the radius, Hoelder continuity (1.5) across points of Z and at the end x_0; uniform on the arc by equicontinuity. Bad arcs: harmonic measure O(eps^2) in the half-disc. Lower bounds by Lemma 3 with constant sections. Correct.
* 6d: for fixed n the limit t -> infinity along the sequence, T = t r_n; the cluster form of Lemma 5 is needed because the roots at x_0+r_n zeta only converge to the beta_c. t_n may be taken from a further subsequence that depends on n (frames on x_0+r_n Q); harmless. (6.2) up to the real axis by (i). Correct.
* 6e: the ring of the subexponential sequences modulo the small ones is a field; V-hat splits as the sum of V_b with b = Re beta, and the splitting is the same from above and from below, because both describe [V] on the real axis (minimum and maximum of b over the support are read off for xi > 0 and xi < 0). (alpha): maximum principle for constant sections with V.e = 0 across the slit; (beta): subharmonicity of log p(v) for constant v; (gamma): p(e) <= Ct on the slit; (delta): psi(x_0) > 0 forces e.J_nV to be exponentially small on the scale T_n. Adapted basis for two filtrations: exists. X in the basis with J_{b'}X = W != 0: gamma^+(X)+gamma^-(X) <= 0 <= gamma^+(W)+gamma^-(W). Signs of (6.1) recomputed. Correct.

### Section 7

* 7a: Jensen on the part |x| > R_1 gains |w|^{-1/2}, which compensates the factor (1+|w|)^{1/2} of |e_j|_w. So psi_t -> 0 uniformly on vertical strips. This is needed (the collar in 7b is an infinite strip) and it is proved.
* 7b: the half-line x < c contains the part of S that is larger: S reflected from the right lies in S on the left. The reflected function has the spectrum t Sigma because of the complex conjugation. The input of Lemma 2 is only |F(2c-x)| <= Ct for x < c off S_s and the norm t^C e^{t psi_t} on the strip. Correct (norm hypothesis of Lemma 2: ||F||_2 <= e^{Ct}).
* 7c: Schur complements, p_y(v) >= |v_j|/|e_j|_y, quotient forms, determinant inequality of `targets/abn-exponent-4/constructor_A.md`, Theorem 2 (I checked its proof: Cauchy-Binet, spectrum of the determinant in the ONE interval t(Sigma_1+...+Sigma_N) of length t|Sigma|, maximum principle; with S_s in place of S and S_eps the boundary bound is (1.2)). Correct. For |y| >= R_1 the bound t^C needs the stronger real form of (1.4).
* 7d: all four inequalities recomputed: (b_*+c_L)/2 <= b iff e_R <= (b-a+e_L)/2; b >= 2c_R-c_L iff e_R+e_L/2 <= (b-a)/2; (c_R+b_*)/2 <= b iff e_R <= (b-a)/3 (this is the only place where the third is needed: the point b_* has to be reflected onto x_0, which may be c_R); case (2): (x_0+b+g)/2 <= b+g/2 iff c_R <= b. Points beyond b_* go to b_* by the trivial mirrors c >= b_*; no use of (1.5) and no loss there. Correct.

### Numerical tests (own programs)

All numbers below are taken by script (`extract.py`) from saved output files (folder `out/`). An earlier version of this section contained numbers written from memory, some of them wrong; it was withdrawn and replaced.
(N1) `abn_hp.py`: Phi = log(1/(1-lambda)) by Gauss-Legendre-Nystroem; 35 decimal digits plus 60 guard bits at T = 8, 127 digits at T = 75. Check against the classical asymptotics for two intervals: T = 24: 71.6366 against 71.6272; more nodes change nothing in 12 decimals.
(N2) *Search for a counterexample to 7d*: S = [0,1] with 1-3 satellites as in case (1), or one as in case (2); Sigma = 2 or 3 intervals; hill climbing on D = Phi(S,t Sigma)-Phi(two intervals, same T). 11 completed climbs without lower bounds for the pieces (T = 8, 14): best D per climb between -0.51 and -1.35. 16 completed climbs with pieces and gaps >= .03, .06 or .1 (T = 10, 14; 2220 evaluations): best D between -7.2 and -2.1. Since the best value of every climb is negative, D < 0 in all evaluations of these climbs. For the 16 best shapes the rate (Phi(29.6)-Phi(22))/(7.6 pi) lies in [.8255,.9224]; two intervals have .9936; 1-lambda is between 1e-32 and 1e-36 at the end.
(N3) *Fixed pairs of different lengths, up to T = 75* (`t4b.py`), last rate / rate of two intervals: S = [0,1]u[1.1,1.4], Sigma = [0,.6]u[.8,1.2]: .518/.998, 1-lambda = 1e-41 at T = 60; S = [0,1]u[1.005,1.5], Sigma = [0,.5]u[.505,1.005]: .609/.998, 1e-45; S = [-1/3,-.02]u[0,1]u[1.02,4/3], Sigma = [0,.3]u[.32,.7]u[.72,1.04]: .351/.998, 1e-38 at T = 75; two more pairs in the file. No sign of a counterexample.
(N4) *Sharp form.* 7c gives more than the statement: A(S,Sigma) <= |Sigma|m(S), with equality for an interval Sigma. So for the same S, E = Phi(S,t Sigma)-Phi(S,t I), |I| = |Sigma|, must be <= o(t). `w1_test.py`, T = 8, 180 evaluations each for S = [0,1]u[1.25,1.5] and S = [-1/3,-g]u[0,1]u[1+g,4/3], g = .05, .2: E < 0 always. BUT the control is not informative: for two shapes S that violate every reach condition (equal intervals at the distances .5 and 1) E < 0 as well in all 360 evaluations. So this test failed to refute the corollary, and it cannot show that the reach conditions matter.
(N5) *Reality* (Section 6), `t1.py`, `t3.py`: psi_t(w) = (1/2t) log of the largest eigenvalue of K(w)^{-1}conj K(w). Two against two intervals, nine real points: maximum .185, .114, .072, .066, .054 for T = 6, 12, 18, 24, 30, always at x = .95 next to an end point of S; at 11 real and complex points .154, .087, .035, .015 for T = 8, 16, 24, 32; three against three intervals: .127, .057, .060, .045 (not monotone). This is compatible with psi_t -> 0 like (log t)/t; near the end points the decay is slow, and T <= 32 does not prove more.
(N6) *Theorem R*, `t2.py`: rho = (1/2t) log of the largest eigenvalue of K(c-d)^{-1}K(c+d). Maximum over six admissible mirrors and six distances d: +.075, +.047, -.003 for T = 10, 20, 30. For the mirror c = 1.15, which is not admissible, rho(d = .05) = .179, .211, .219: it does not decrease. (For c = .55, also not admissible, it does decrease: the condition is sufficient, not necessary.) This test has a working control.

### The points that decide the validity, own derivations

**(D1) Gluing without a maximum principle for the metric (Lemma 2).** The exponents of |.|_w are of size t, the curvature is only known to be >= 0, so there is no maximum principle for |G|_w from Lemma 1 alone. The replacement: given G on Omega with |G|_w <= 1 near the edge, solve dbar u = G dbar chi with the metric itself as weight; semipositivity gives int |u|_w^2 e^{-psi} <= t^C, with u(w_0) = 0. The entire vector V = chi G-u is then again a competitor in the definition of |.|_{w_0}: (i) its components have the right exponential type because |u_j| <= |u|_w p_w(e_j); (ii) its sum V.e is <= t^C(1+|x|)^3 on R minus S_s because there p_x(e) <= Ct, and this is the ONLY constraint in the norm ||.||_s; (iii) the polynomial growth is removed at cost t^C by dividing by a polynomial with zeros at height t^3. So |G(w_0)|_{w_0} <= t^C. The metric is reproduced by its own L^2 sections; this is why vectors with G.e = 0 do not feel R minus S_s.

**(D2) No loss under complex conjugation across the slits (Section 6).** Suppose psi(x_0) > 0 at a slit point at which all limits exist. On the scale r_n the norms are max e^{T Re(beta zeta)}|C_beta v| above and below, with the same splitting by b = Re beta. For a constant section V in the b-part the exponent is -b xi+|eta| gamma^{+-}(V). Two mean value inequalities are available: for V with V.e negligible (D1 with G.e = 0): gamma^+ + gamma^- >= 0; for dual vectors v (plain subharmonicity of log p(v)): min gamma^+ + min gamma^- <= 0 over the V with v(V) != 0. If conjugation increases norms by e^{t psi}, then for normalized V with maximal increase the image W = conj V/|conj V| satisfies |W.e| = |V.e| e^{-t psi} <= e^{-ct}, so W is in the first class. A basis adapted to both filtrations gives X in the second class with image W != 0. Hence the growth of log|conj V|_w-log|V|_w has a mean >= 0 around x_0 to first order, that is the jump of the normal derivative of psi is >= 0: psi is subharmonic across the slit; psi >= 0, psi -> 0 at infinity, so psi = 0. The order of the limits is t -> infinity first (for fixed r_n), then r_n -> 0; I checked that every relation used is available in this order.

**(D3) From reflection to the exponent (7c, 7d).** At a point x_0 that dominates every y off S_s for ALL v and every x in S_s for v = e, the determinant of the N components at x_0 is p_{x_0}(e)^2 det Kbar(x_0), while on R minus S_s it is at most t^C det Kbar(y) <= e^{o(t)}det Kbar(x_0). The determinant is one function with spectrum in ONE interval of length t|Sigma|. So p_{x_0}(e)^2 <= exp(2 pi t|Sigma|u(x_0)+o(t)), and u <= |S_s|/2. The common factor det Kbar(x_0) cancels; it may be exponentially large. Domination for all v is exactly what a mirror gives; the thirds are what is needed to send b_* to x_0 by ONE mirror for every possible position of x_0 in [c_L,c_R].

### Order of the choices

S, Sigma, s_0 -> constants C of Section 1 -> Lambda_R -> s(t) -> subsequence (s_infinity, frames, local forms, psi) -> in Lemma 6: C_1, then eps, then t -> in 6c: eps(sector), then A(x_0) -> r_n, then t_n -> c in a compact set -> x_0(t) -> t -> infinity -> s_0 -> 0. No circle.

### List of issues (none is fatal; complete text of each fix)

1. **Lemma 2, second case: a norm hypothesis is missing.** TO BE FIXED (one line, true in the only application 7b). Replace "(in the second case: the vector of an element of PW_{t Sigma})" by "(in the second case: the vector of an element G of PW_{t Sigma} with ||G||_2 <= e^{Kt})", and insert at the beginning of *Growth*: "On supp chi we have |G_j(w)| <= e^{Ct+t g_j(w)}. In the second case this is the estimate in (1.3) with ||G||_2 <= e^{Kt}. In the first case |G_j| <= |G|_{s,w}p_{s,w}(e_j) <= e^{Ct} on supp grad chi; every component of {chi > 0} minus supp grad chi is a bounded open set whose boundary lies in supp grad chi, because chi vanishes near the boundary of Omega; so the maximum principle for the scalar function G_j gives the bound there. Hence int |V_j|^2e^{-2t g_j}(1+|w|)^{-6}dA <= e^{Ct}." (Without a quantitative bound the step "As in (1.4) |V_j(z_k)| <= t^C e^{t g_j(z_k)}" is not justified, since (1.4) uses ||F||_infinity <= e^{Ct}.) In 7b(ii) add: "||G||_2 = ||F||_2 <= e^{Ct} by (1.2)."
2. **7c, |y| >= R_1.** COSMETIC. (1.4) as stated has the factor e^{Ct/|w|}. Add to (1.4): "For real x with dist(x,S_{3s_0}) >= R the proof gives |F_j(x)| <= t^C||F||_s", and choose R_1 in 7c such that this holds for |y| >= R_1.
3. **(1.3), last sentence.** COSMETIC. Add "for |w| <= R, C = C(R)", or the factor (1+|w|)^{1/2}.
4. **(1.5) in Lemma 4(a)** is used for the parameter s+sigma, which may be slightly larger than 2s_0. COSMETIC. State (1.5) for s <= 5s_0/2, |varsigma| <= s_0/2.
5. **Wording of Theorem R.** COSMETIC. "every sequence t -> infinity has a subsequence and numbers s(t) in [s_0,2s_0], independent of c, such that the Gram matrices for S_{s(t)} satisfy conj K_t(2c-x) <= e^{o(t)}K_t(x)". The text says "along every sequence", but the proof passes to a subsequence.
6. **6d.** COSMETIC. For each n the frames on x_0+r_nQ converge only along a further subsequence of t; t_n is taken from it.
7. **7d.** COSMETIC. Delete "use (1.5) or": for x in S_s with x > b_* the trivial mirror (x+b_*)/2 >= b_* maps x to b_*. With (1.5) one would only get the factor e^{C sqrt(s_0) t}.
8. **7c quotes a theorem from another file.** TO BE WRITTEN. The determinant inequality should be stated and proved in the text with S_s in place of S and S_eps (half a page; the boundary bound is then (1.2)).

### What I did not check

The L^2 theorem for dbar, Wiener-Masani and Fatou are used as quoted. Nazarov's inequality is quoted. The numerical tests are floating point tests with balls for the linear algebra; they are not part of the proof.

### (1) Does this answer the question of the sheet?

No, it is a partial result, but a substantial one. The sheet asks for kappa^* = pi for all pairs of sets of finite measure. The missing first step named there is the bound kappa(E,Sigma) <= pi|E||Sigma| for all pairs of finite unions. Corollary 7d proves it if ONE of the two sets (by symmetry either one) contains an interval I and lies in the interval that is longer by |I|/3 at each end, or is I together with one more interval that ends at most |I|/2 beyond I; the other set is an arbitrary finite union. This contains cases that were open on the sheet, for instance two intervals of lengths a < b with gap+a <= b/2. It says nothing about two sets that both have several comparable pieces far apart, and nothing about uniformity in the number of components of Sigma. The result is asymptotic for fixed shapes; a uniform constant for all such S with at most M components and all Sigma with at most N components should follow from the compactness item of the sheet (the class of S is closed under limits), which I did not check.

### (2) Prior results (short search, 30 December 2026)

Searched: sharp exponent in Nazarov's inequality, multi-interval time-frequency limiting. Found: Nazarov 1993, Jaming 2007 (unspecified constants), Widom 1994 (sine kernel on a union of intervals, one interval on the other side), Abreu-Speckbacher 2026 (one set an interval), 2026 preprints on multiband prolate matrices (width of the plunge region, not the rate of 1-lambda_0). No result with the exponent pi for two sets that are both unions of several intervals, and no reflection argument of this kind, was found.

Finished 30 December 2026, 11:50 PST.
