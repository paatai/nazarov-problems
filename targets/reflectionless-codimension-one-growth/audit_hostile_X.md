Curated by Paata Ivanisvili

# Hostile audit of Theorem X (N051, N052(b), Question 4.10 of Tolsa ICM 2026 for n = d-1)

Text audited: EX/n051_X_audit_version.md, md5 288ef9f3e59273d158147d88b89a2fdf (checked). Uses EX/n051_X_uses_Z2.md, md5 0e62e68ddcc9c24a559855532ca2d608 (checked) and paper/flat-reflectionless-measures/main.tex.
Started 30 December 2026, 03:16 Pacific time. Skeleton saved in the first minutes; the report is filled step by step.

## 0. Verdict per claim (final, 03:55 PST)

**Overall: VALID.** One line-by-line reading with own derivation of every formula, a second complete reading, a cross-check of all hypotheses where the lemmas are used (Step 14), four numerical test programs, attempts to refute each lemma and the theorem. No gap found. The remarks in Section 3 are cosmetic, editorial or about credit.

| Claim | Verdict | Remark |
|---|---|---|
| X1 Lemma 1 (pair (mu,u), constant b) | VALID | re-derived with the needed parts of Z2 |
| X1 Lemma 2 (compactness, support points) | VALID | "no dust" is also a published lemma of Jaye-Nazarov (Step 15) |
| X3 identities (2.1)-(2.10) | VALID | second, three-line proof of (2.7); numerical tests with u not constant on the support and on a branched solution without lower density |
| X2 Lemma 3 | VALID | |
| X4 Lemma 4 | VALID | the linear part of the penalty costs only mean values of F, no logarithm |
| X5 Proposition 5, Corollary 6 | VALID | order of constants consistent, no concentration of the tilt |
| X6 Lemma 7 | VALID | recovers the lower density locally, then as in [Flat] |
| Theorem X, Section 6 | VALID | one cosmetic correction: eps_3 at most the volume of the unit ball |

## 1. Log of the steps

### Step 1 (03:24 PST). Z2 parts used here (s = d-1, eps = 0), Lemma 1, Lemma 2

I re-derived all of Z2 that the text uses, without relying on its earlier audits.

* Z2 Lemma 1 (|F| <= C Lambda): doubling radii t_i = 6^i, B(x,3t_{i-1}) = B(x,t_i/2). Existence of large doubling radii: otherwise mu(B(x,3t_i)) grows like 6^{2di}. Both cases (doubling radii tending to 0 or a smallest one) are complete. OK.
* Z2 Lemma 2: div F = omega_d mu, cut-off. OK.
* Z2 Lemma 3 (no dust), with a general tau in place of 1/4. The induction M_{i+1} <= 6^{-2d} M_i: difference of the outer fields <= C(delta_0 + 1/L) <= tau/4, so the component of F^> along v/|v| is >= 3 tau/4 on B(z',t_i); test function phi: (tau/2) M_{i+1} <= (C/t_i) M_i^{1+1/s} <= C (C delta_0)^{1/s} M_i. Covering of G in B(z,r/4) by C 6^{di} balls of radius 3t_i gives mu(B(z,r/4)) <= C 6^{-di} mu(B(z,r)) -> 0. L and delta_0 depend only on d and tau. OK.
* Corollaries (2.2), (2.3) of Z2: OK (Lebesgue points of F on supp mu have upper density 0).
* Z2 Lemma 5 for eps = 0: K averaged over a sphere of radius rho is K 1_{|v|>rho}; the error is <= C ||DX|| rho mu(supp X). OK, and it uses only the growth of mu.
* **Lemma 1(a), (b): VALID.** In (b): F - F~ is harmonic with mean growth O(log R), so constant = b; <phi F~> = -b int phi dmu for all phi in C_c^infty (and then for Lipschitz phi by mollification, dominated convergence with |x-y|^{2-d}); phi = phi_0 gives b = 0. So the class U (mu != 0) is exactly the class of reflectionless measures with ess sup|F| <= 1.
* **Lemma 2: VALID.** L^1_loc convergence of grad(zeta u_j) = K/omega_d * Delta(zeta u_j) because these are measures of bounded mass on a fixed ball that converge weakly and K is in L^1_loc; |grad u_j| <= 1 gives L^2_loc. "Support point or zero gradient": mu_j(B(z_j,Lr)) -> 0, so F_j minus the field of the masses in B(z_j,3r) is < tau on B(z_j,r), the latter field tends to 0 in L^1; hence |grad u| <= tau near z, against |grad u| >= 3 tau/2. The hypothesis "Lambda_d-nice, reflectionless" of the no-dust lemma holds for mu_j by Lemma 1(b).

### Step 2 (03:25 PST). Sources looked up (the original texts, not from memory)

* Tolsa, ICM 2026 (arXiv 2607.16457), Section 4: "one can define a reflectionless measure for the Riesz transform R^n as a measure mu in R^d having n-polynomial growth, such that R^n_mu is bounded in L^2(mu), and such that R^n mu is zero in a BMO(mu) sense, i.e., R^n mu is constant mu-a.e." and "It is not known if they are all n-flat even in the n-Ahlfors regular case with n = d-1. Question 4.10. Let n be an integer such that 2 <= n <= d-1. If mu is a reflectionless measure with polynomial n-growth (or even n-Ahlfors regular) for the n-Riesz transform, then is mu n-flat?" So Tolsa assumes MORE than Theorem X (he also assumes L^2(mu)-boundedness). Theorem X answers the question for n = d-1 in both versions (growth; Ahlfors regular).
* Jaye-Nazarov, JEMS 21 (2019), Question 1.2(b): "If s in Z, and mu is s-AD regular, then does mu coincide with a constant multiple of the s-dimensional Hausdorff measure restricted to an s-plane?" AD-regularity is a hypothesis there. Question 10.4 there (lower growth of nonzero nice reflectionless measures) is asked only for s in (1,d-1).

### Step 3. The exact identities (2.1)-(2.6): own derivation

General point (spheres that carry mass, singular parts): u is Lipschitz, so u~ mu is a locally finite signed measure; all identities come from testing two distributional equations, (1/2)Delta(u~^2) = |F|^2 + omega_d u~ mu and div T = 0, with radial cut-offs eta_eps(|v|) that tend to the indicator of [0,rho). The limit exists for every rho that is a Lebesgue point of the three L^1_loc functions rho -> int_{dB_rho}(u~ F.nu, (F.nu)^2, |F|^2) and with mu(dB_rho) = 0; the exceptional set of rho is a null set (mu(dB_rho) > 0 for at most countably many rho). No regularity of mu is used. The product rule (1/2)Delta(u~^2) follows by mollification: u_delta -> u uniformly, Delta u_delta -> omega_d mu weakly, grad u_delta -> F in L^2_loc.

* Energy: int_{dB_rho} u~ F.nu = rho^d N + M. OK.
* (2.1): y = rho^{-2} int_S u~(z+rho w)^2 dw, y' = -(2/rho) y + 2 rho^{-d-1}(rho^d N + M) = (2/rho)(W + rho^{-d} M). OK.
* Stress tensor with X = eta v: T:DX = -((d-2)/2) eta |F|^2 + eta' |v| ((F.nu)^2 - |F|^2/2), hence (d-2) rho^d N = rho int_{dB_rho}(|F|^2 - 2 (F.nu)^2), and N' = -(d/rho)N + rho^{-d} int|F|^2 = 2 rho^{-d}[int (F.nu)^2 - rho^{d-1} N]. OK.
* (2.2): int Y^2 = int (F.nu)^2 - (2/rho)(rho^d N + M) + rho^{d-1} y. Insert: N' - y' = 2 rho^{-d} int Y^2 + 2 rho^{-d-1} M. Sign of M: plus. OK.
* (2.3): zeta = v_i (max(|v|,rho_0)^{-d} - rho^{-d})_+ is harmonic off the two spheres; jump of the normal derivative: -d rho_0^{-d} nu_i on |v| = rho_0, + d rho^{-d} nu_i on |v| = rho. So omega_d int zeta dmu = int u Delta zeta = d|B_1| (A_rho - A_{rho_0})_i, and d|B_1| = omega_d. OK, sign as stated; holds for all rho_0 < rho.
* (2.4): test with v_i on B_rho: omega_d int v_i dmu = int_{dB_rho}(rho nu_i F.nu - u~ nu_i) = rho int nu_i Y. OK.
* (2.5), (2.6): rows of div T = 0 with T_bc = P_bc - T_ee delta_bc (checked: P_bc - T_ee delta_bc = F_bF_c - (1/2)|F|^2 delta_bc). d_h^2 T_ee = -d_b d_h(F_eF_b) = d_b d_c P_bc - Delta_y T_ee. OK.

### Step 4. The key identity (2.7): a second, independent derivation (three lines)

I found a derivation that avoids (2.1), (2.2), (2.6), (2.8); it confirms (2.7) with all signs. For a.e. rho, all integrals centred at z, h = rho nu_h on dB_rho:

(A) div T = 0 tested with X = h e on B_rho:  int_{B_rho} (1/2)(F_e^2 - |F_perp|^2) = int_{dB_rho} h [F_e F.nu - (1/2)|F|^2 nu_h].
(B) energy:  int_{B_rho}|F|^2 + M = int_{dB_rho} u~ F.nu.     (D) definition of W and (B):  M + rho^d W = int_{dB_rho} u~ Y.

(B) - 2(A):  2 int_{B_rho}|F_perp|^2 + M = int_{dB_rho}[(u~ - 2hF_e) F.nu + rho nu_h^2 |F|^2]. Put u~ = psi + hF_e, F.nu = F_perp.nu + F_e nu_h; the terms with F_e^2 cancel and
2 int|F_perp|^2 + M = int_{dB_rho}[rho nu_h^2 |F_perp|^2 + psi F_perp.nu - hF_e Y], because psi - rho F_perp.nu = - rho Y.
Add (D) and use u~ - hF_e = psi, Y = F_perp.nu - psi/rho:
2 int|F_perp|^2 + 2M + rho^d W = int_{dB_rho}[rho nu_h^2|F_perp|^2 + 2 psi F_perp.nu - psi^2/rho].  This is (2.7). **VALID.**

The derivation in the text (via (2.6), (2.8), (2.1), (2.2)) was also checked line by line: tr P = -(k-1)|F_perp|^2, P_bc nu_b nu_c = (F_perp.nu)^2 - |F_perp|^2(1-nu_h^2), k-1-d = -2, d_b d_c (1/2)(rho^2-|v|^2)_+ = -delta_bc 1_B + rho nu_b nu_c sigma. (2.8) follows. OK. Small exact tests by hand with u = |h + eps f|, second order in eps: f = y_1 gives 3|B_rho| = 3|B_rho|; f = h y_1 gives 3 omega_d rho^{d+2}/(d(d+2)) on both sides.

### Step 5 (03:41 PST). (2.9), (2.10), and an independent numerical test of all identities

* (2.9), by hand: energy identity with d_1 xi and T with xi e_1 give omega_d int u~ d_1 xi dmu = - int u~ F_1 Delta xi - 2 int F_1 F.grad xi. With u~ = psi + hF_e and h Delta xi + 2 d_h xi = Delta(h xi) = d_h Delta g_1 (g_1 has compact support because xi is even in h) the terms F_eF_1 give -int F_eF_1 d_h Delta g_1 = <d_1 T_ee - d_c P_1c, Delta g_1>; the T_ee part is -<Delta T_ee, d_1 g_1> = -int P_bc d_1 d_b d_c g_1. All signs OK. **VALID.**
* (2.10), by hand: psi^2 - h^2|F_perp|^2 = u~^2 - 2h u~ F_e + 2h^2 T_ee (this is where the combination comes from), so w = s - h s' + h^2 t; s'' = 2t + 4 int chi|F_perp|^2 + 2 int u~ F_perp.grad chi + 2 kappa, t' = 2 int F_e F_perp.grad chi; hence w' = -4h int chi|F_perp|^2 - 2h int psi F_perp.grad chi - 2h kappa. w is of bounded variation, the identity holds for a.e. h_1, h_2. OK also for h < 0. **VALID.**
* Numerical test (own code, folder n051_X_audit_code; d = 3): u = ||V|-c_0| with a generic harmonic cubic V, for which Delta u is a signed measure on three level surfaces, u is NOT constant on the support and z is NOT on the support. Then M_z is large and every term is present. Results (left = right up to the grid error of the surface integrals): (2.7) rho = 0.35, 0.6, 0.8: 0.03653/0.03649, 0.47773/0.47761, 2.24645/2.24678 with terms 2M = -0.47, -2.19, -4.92; (2.9): 0.01470/0.01464 with the four terms -0.1803, 0.1940, -0.0133, 0.0141; (2.10): 0.001335/0.001335 (h > 0) and 0.001300/0.001292 (h < 0) with terms of size 0.04; (2.3) all three components to 6 digits; (2.4) to 1e-4. So all signs and constants of Section 2 are right.

### Step 6 (03:42 PST). Lemma 3 and Lemma 4

**Lemma 3: VALID.**
* u = 0 on Sigma: X = zeta x in div T = 0, mollified; x.F_delta = u_delta + O(delta) uses |F| <= 1 and x.F = u a.e. (Euler). Gives int zeta u dmu = 0 for every zeta in C_c^infty, so u mu = 0 and u = 0 on Sigma by continuity. W_0 = 0 follows from the energy identity because F.nu = u/rho.
* z in Sigma: M_z = 0 (u = 0 = u(z) on Sigma), W_z nondecreasing; W_z(infinity) = W_0(1) = 0 because u_{z,rho} -> u; W_z(0+) = 0 along rho_i chosen from the finite integral of t^{-d} int Y^2; so W_z = 0, Y = 0 a.e., F.(x-z) = u, F.z = 0 a.e. All limits are covered by Lemma 2 (gradients converge in L^2_loc, u uniformly). The case mu_0 = 0 (u_0 = b.x) has W = 0 as well (checked: |b|^2|B_1| - |b|^2 omega_d/d = 0).
* Sigma = S: Sigma is contained in its span S and is invariant under S. Translation invariant and locally finite implies c H^{dim S}; the growth bound for small rho gives dim S >= d-1; dim S = d gives F = 0. Then alpha^2 = beta^2 by T_ee = const and alpha + beta > 0. OK.

**Lemma 4: VALID.**
* Existence of the minimum: u(q) + eta|q-p|^2 >= u(p) - |q-p| + eta|q-p|^2 -> infinity, Sigma closed and nonempty. (3.1): |q-p|^2 - |z-p|^2 = 2(z-p).v + |v|^2. OK.
* (3.2): the linear part gives -2 eta (z-p).omega_d int v dmu = -2 eta (z-p).rho int nu Y by (2.4). OK (for a.e. rho; the text says "for all rho", cosmetic).
* (3.3), "the linear part costs nothing": own computation: 2 int_{rho_0}^rho t^{-d-1} M_z dt = (2 omega_d/d) int_{B_rho} u~ [max(|v|,rho_0)^{-d} - rho^{-d}] dmu (Fubini), and the linear part of u~ gives exactly -(4 omega_d/d) eta (z-p).(A_rho - A_{rho_0}) by (2.3). No absolute values are taken before the cancellation, so there is no logarithm. The quadratic part is <= C eta int_{B_rho}|v|^{2-d} dmu <= C eta rho. The g-part is >= 0 because the bracket is >= 0. OK.
* rho_0 = rho_i -> 0: the integral of t^{-d} int Y^2 over (0,rho) is finite for this fixed z and eta, since |W| <= C, |A| <= 1. So a 1-homogeneous blow-up exists at EVERY penalized minimum point; W_z(rho_i) -> 0 by Lemma 3; A_{rho_i}(z) -> mean of grad u_0 over B_1, which is 0 for m|x.e|; for u_0 = b.x the last statement of Lemma 2 (0 in all supports, 0 not in the empty support of mu_0) gives b = 0. This is where "no dust" is indispensable: without it u_0 = b.x, b != 0 would leave the term eta|z-p||b|, which is not small compared with the tilt. OK.

### Step 7 (03:42 PST). Proposition 5, Steps 0 and 1

* Direction inequality: with the projections P_f, P', P'' onto the lines of f = F/|F|, e', e'' one has ||P'-P''||_HS^2 = 2(1-(e'.e'')^2), so it is the triangle inequality squared. Integrated over B_{2^i} with N_0(2^i) >= a_0/2: |e_i - e_{i+1}| <= C eps_j 2^{i/4}. Sum, induction on i, (2.8) for N: (4.2) holds for eps_j^2 R^{1/2} <= c(a_0) and is trivial beyond. Constants depend on d, a_0 only. OK.
* (4.3): the limit has F_perp = 0 on every ball; u convex function of h, T_ee = u'^2/2 constant, so |u'| = a > 0: exactly ONE plane or none. Several parallel planes are impossible because the slope would have to return from +a to -a (negative mass); crossing planes are impossible because the tilt tends to 0. "None" (u affine, mu_j almost 0 near the plane) is excluded by 0 in Sigma_j and Lemma 2 (otherwise grad u(0) = 0, but a > 0). OK.
* (4.4): f_j = sgn(h) F_perp/eps_j is only bounded in L^2_loc and may a priori concentrate at {h = 0}. Checked that the linear limit equation needs only: F_e sgn(h) -> a strongly in L^2_loc and boundedly (so F_eF_perp/eps_j -> a f in D'), P/eps_j -> 0 in L^1_loc, and the exact equations (2.5) on all of R^d. The curl relation d_b f_c = d_c f_b holds across {h = 0} because sgn(h) does not depend on y (test functions s_n(h) phi, s_n smooth). So Delta f = 0 on R^d, no interface condition is lost. Growth int_{B_R}|f|^2 <= C R^{d+1/2} gives |Df(x)| <= C R^{-3/4} -> 0. f = w constant, and the optimality of e in B_1 (orthogonality int_{B_1} F_eF_perp = 0, weak limit against 1_{B_1}) gives w = 0. OK.
* a_j^+ - a_j^- = o(eps_j) from grad(T_ee/eps_j) -> 0 in D' tested with a difference of translates (= h-derivative of a compactly supported function). OK. b_j^+ and b_j^- may differ (shift of the plane); the text allows this.

### Step 8 (03:42 PST). Proposition 5, Steps 2-4 (the core): own derivation

* (4.5), (4.6): insert (3.2), (3.3) in (2.7); 2|psi||F_perp| <= psi^2/(2 rho) + 2 rho|F_perp|^2; multiply by 2. Constants 4 omega_d, 6, 2C are right.
* **Claim 1.** eta_j|z_j|^2 <= -u_j(z_j) <= |z_j| (comparison with q = 0 in Sigma_j). Rescaling by R_j = |z_j|: tilt eps'^2 = eps_j^2 R_j^{1/2} <= kappa^{-1/2} eps_j, penalty eta' = kappa eps_j^2 R_j = kappa R_j^{1/2} eps'^2, so eps'^2/eta' = 1/(kappa R_j^{1/2}) -> 0. Here the weight exponent 1/2 < 1 is used. eta' need not tend to 0 and this is not used (only eta' <= 1; in fact eta' <= u'(p') -> 0). N_0(R_j) >= a_0/2 since eps_j^2 R_j^{1/2} -> 0. The rescaled limit is a'|h| with the SAME e by (4.2), a' >= c(a_0). (4.6)*rho over (0,2): int_{B_2} psi'^2 <= C eta'. (4.6) over (rho_0,2rho_0): int_{B_{rho_0}} g' dmu' <= C eta' rho_0^{d+1} + o(eta'). (2.9): right side <= C(rho_0)(eta'^{1/2} eps' + eps'^2) = o(eta'). Left side: with -p' -> e_1 (p' in Sigma', |p'| = 1, h(p') -> 0): main term -2 eta' * 2a' int y_1 d_1 xi dy = 4a' rho_0^k eta'; errors C eta' rho_0^{k+1}, C rho_0^{-1} C eta' rho_0^{d+1} = C eta' rho_0^{k+1}. Contradiction for small rho_0. OK, no use of (4.9) is needed here, so there is no circularity.
* **Step 3.** (4.7) with constants depending on D, kappa and the sequence. psi_j = beta_j^{+-} + o(eps_j) on compact subsets of {h != 0} with beta = b^{+-} - u_j(z_j) +- a_j h(z_j) (checked), |beta| <= C eps_j. (4.8): in (2.10) the term -h^2|F_perp|^2 in w has the good sign at h_2 and costs only tau^2 int|F_perp|^2 at the end; the bulk and the mass terms carry the factor h <= 2 tau. Mean over h_2 in (tau,2tau) gives w <= C eps_j^2 on (0,tau) with C independent of tau. So int_{|h'|<tau} psi^2 <= C tau eps_j^2. OK. The points of Sigma_j near the plane may lie at any height in (h_1,h_2); this is covered since the mass term is bounded by 4 omega_d tau int|u~_j| dmu_j.
* (4.9): Cauchy-Schwarz near the plane, nu_h^2 <= D^2 tau^2 there. OK.
* **Step 4.** (4.10): C is the constant of (4.5), independent of kappa, rho, |z_j| (the terms with |z_j| have the factor o(1), because A_t(z_j) -> 0 and Y -> 0 in L^2). **Claim 2**: 4a|z_inf| rho^k kappa <= C kappa rho^{k+1} for every fixed rho after j -> infinity; so z_inf = 0. Conclusion with rho = 2: L_0 <= C kappa for every kappa in (0,1], L_0 does not depend on kappa. **Order of the constants: (d, a_0) -> kappa -> (D, rho, tau) -> j -> infinity; then tau -> 0; rho -> 0 (Claim 2 only); kappa -> 0.** Consistent.

**Proposition 5: VALID.** The mechanism is sound: (2.7) controls the interior tilt by boundary terms that do not see a concentration on the plane (factor nu_h^2 or psi), provided M_z and W_z are bounded below, and this is what Lemma 4 gives.

### Step 9 (03:43 PST). Corollary 6 and Lemma 7

**Corollary 6: VALID.** E(z,rho_{i+1}) <= max{(1/2)E(z,rho_i), sup_{rho_{i+1}<=s<=rho_i} Ex(z,s)} <= (1/2)E(z,rho_i) (the first part is exactly the weight (1/4)^{1/2} = 1/2; here E is the weighted supremum). So E(z,s) <= (s/rho)^{1/2} E(z,rho) with constant 1 also between the dyadic radii (checked). N: from (2.8) with the optimal e for Ex(z,rho_i). The induction keeps N >= a_0. No lower restriction on the scale s. OK.

**Lemma 7: VALID.** Checked line by line:
* (a) N_{z'}(1/4) >= (a^2|B_1| - o(1)) and E(z',1/4) <= C E(0,1): for R >= 1/4, |z'| <= 1/4, B_R(z') is contained in B_{2R}(0); radii 1/4 <= R < 1/2 separately. OK.
* (b) the lower mass bound mu(B_s(z')) >= c m_1 s^{d-1} and "every point of the plane is close to Sigma" come out of the weak convergence to 2m H^{d-1}/omega_d with m >= m_1(a_0) > 0. This is the place where the AD-regularity of [Flat] is recovered; it needs only N_{z'}(s) >= a_0'. So the part (d) taken from [Flat] (Lemma "local structure", (d)-(g)) uses no lower bound beyond this; I compared both texts.
* (c) e(z',s) and e(z'',s) for 1/16 <= s <= 1/8 are compared through e(0,1) (the two balls may be disjoint); fine.
* (d) graph constant 1/9; the missed-point argument: |y| <= (1/40)(10/9) < 1/36, |y'| <= 1/36 + 1.1/80 + theta_0/80 < 1/20. OK. u constant on Gamma: sum of n increments <= 2 theta(s_n) s_n, theta(s) -> 0 uniformly. Positivity off Sigma: needs theta_0 < m_1/(1+m_1). OK.
* V^+ and V^- are subharmonic with Delta V^+ + Delta V^- = Delta|V| = omega_d mu; the densities a^+, a^- agree mu-a.e. by differentiation with radial bumps (Besicovitch) since both numerators equal m int_{e^perp} chi + o(1) with m >= m_1. The orientation of e(z',s) (upper side = upper side) is needed and holds by (c). So V is harmonic. Last statement: |Sigma| = 0 in B, N_z(s) = s^{-d} int_{B_s}|grad V|^2. OK.

### Step 10 (03:44 PST). Z2, Proposition 6 (used as (6.1)) and Section 6

**Z2, Proposition 6: VALID** (re-derived). F = e on the component O of p (strong maximum principle for F.e). Step 1: v = u - x.e is subharmonic, nonincreasing along e, constant on a ball B of O, so constant on B + [0,infinity)e, which therefore carries no mass. Step 2 (touching point z, direction omega): lower density at z from Corollary (2.2) at the points z - t omega where |F| = 1; the field of the truncated annuli is a difference of two spherical means of F, so bounded by 2; one-sidedness gives int |omega.(y-z)||y-z|^{-d} dmu < infinity near z, so every blow-up lives on omega^perp, has a bounded density f, F' = e on one side and the reflected value on the other side, hence f = -2(e.omega)/omega_d constant, and omega = -e. Step 3: dist(.,Sigma) is constant on horizontal lines (|rho(x+v)^2 - rho(x)^2| <= |v|^2, subdivide), so O is a half-space with boundary in Sigma. Step 4: G_phi'' = -P_phi, |P_phi| <= (d-1) G_phi (N >= 0 with trace <= k g, |D^2 phi|_op <= phi checked), zero Cauchy data at h_0, Gronwall. No lower density, no regularity is used. OK.

**Section 6.** 
* sup over R^d minus Sigma of |F| equals 1: Z2 Corollary (2.3). OK. *Start:* limit has |grad u^(p^)| = 1 at a point off its support; mu^ != 0 (also directly: if mu^ = 0, then u^ = b.x, |b| = 1, against 0 in Sigma_i and Lemma 2). (6.1) and 0 in supp mu^ give u^ = |x.e|. OK.
* S_i -> infinity: Ex and N of the rescaled functions converge uniformly for 1 <= t <= S (S fixed). OK.
* *Case B.* (6.3): both functions of t are continuous, S_i is the supremum, so at t = 1 one of the two conditions is an equality, for infinitely many i the same one; it passes to the limit since F_i -> F^ in L^2_loc. OK. 0 in supp mu^: otherwise grad u^(0) = 0 and N^(t) -> 0, against N^(t) >= |B_1|/2. OK. Corollary 6 is applied to u_i with rho = t_0, a_0 = |B_1|/4 (N^i(t_0) >= 2a_0, E^i(t_0) <= eps_3) down to the scale 1/S_i, where N^i = N_{z_i}(rho_i) -> |B_1|. So N^(t) -> |B_1|, Lemma 7 for u^ gives |grad V(0)| = 1 = max |grad V|, so |grad V| = 1 near 0, (6.1), contradiction with (6.3). OK.
* *Case A.* The smallness at ALL scales R >= rho_i is known, so E(z_i,R) <= eps_3 for all R and Corollary 6 read from R = infinity gives Ex(z_i,s) = 0 for all s. No blow-down is needed. A decaying density at infinity is impossible in Case A because N_{z_i}(R) >= |B_1|/2 for all R, and by the no-dust lemma the mass of B(z_i,LR) is then at least delta_0 R^{d-1}. OK.
* **Small correction (cosmetic):** t_0 = (eps_3/|B_1|)^2 <= 1 needs eps_3 <= |B_1|; for large d the number 1/2 in the definition of eps_3 may exceed |B_1|. Fix: eps_3 = min{eps_1, eps_2, 1/2, |B_1|}.

### Step 11 (03:46 PST). Attempts to refute Theorem X

Equivalent form (Lemma 1): u Lipschitz on R^d, Delta u = omega_d mu >= 0, div(F tensor F - |F|^2 I/2) = 0, F = grad u. Candidates:

* *Half-plane {theta = pi} x R^{d-2}, density c dist^{beta-1}.* u = -c|zeta|^beta cos(beta theta) in the normal plane; T is divergence free only if (d_zeta u)^2 = const zeta^{2 beta-2} is single valued without a pole, so beta = 3/2, 5/2, ... For beta = 1/2 there is a pole 1/zeta (force on the edge) and F is unbounded. beta = 3/2 is a true solution (u = -|zeta|^{3/2} cos(3 theta/2), support ONE half-plane, u of both signs), but |F| ~ |zeta|^{1/2}, mu(B_r) ~ r^{d-1/2}: the growth condition fails for large r only. So the exponent d-1 in the growth condition cannot be replaced by d-1/2.
* *Two parallel or crossing planes, constant densities.* on one plane the mean value of F is the field of the other one, not 0. |x_1x_2| (density linear) is a solution but F ~ |x|.
* *Compact mu, or mu(B_R) = o(R^{d-1}) with F -> b at infinity.* flux of T: for compact mu, omega_d mu(R^d) b = 0; if b = 0 Pohozaev gives F = 0. In general b != 0 is excluded by the no-dust lemma (blow-down of measure 0 forces grad u = 0).
* *Decaying density and F -> 0 at infinity (blow-down 0; "homogeneous of degree < 1").* excluded in Section 6 because the argument starts at a point where |F| is almost maximal and goes UP in scale: N_{z_i} >= |B_1|/2 cannot be lost first (Case B). Homogeneous of degree < 1 has unbounded F at the vertex; growth fails for small r.
* *Cones, u homogeneous of degree 1.* Lemma 3. Independent check: u = 0 on Sigma, so on each component D of the sphere minus Sigma with u not identically 0 the restriction is a Dirichlet eigenfunction with eigenvalue d-1, hence lambda_1(D) <= d-1 and |D| is at least a half sphere (Sperner). So there are at most two such D, and if two, both are half spheres. One D only (Sigma a crack in the sphere) is what Lemma 3 excludes by the translation argument.
* *Smooth closed hypersurfaces or catenoid-type pairs of sheets.* near each component u = c_i + |V_i|, V_i harmonic across it. One component: V is a global harmonic function with bounded gradient, so affine. Between two sheets u is minimal on both, all flux enters: int over the sheets in B_r of |grad V| <= |dB_r cap region|; for ends at logarithmic distance the right side is O(r^{d-2} log r), so |grad V| would have to tend to 0 along the sheets, that is F -> 0 at infinity; then the previous row on decaying density applies.
* *Z_2-harmonic functions with branching set an ellipsoid of codimension 2 (Donaldson; Yan 2026; arXiv 2608.15722, 2608.14040).* true non-flat solutions u = |V| in R^d, d >= 3, but with quadratic growth, |F| ~ |x|.
* *mu with mass on sets of dimension < d-1, or with fat support.* the growth condition excludes the first; on the support F = 0 a.e. (Z2 (2.3) with every tau), so the support has no interior.

**Consistency check in the regular case (not a proof).** If F is a two-valued (Z_2) harmonic 1-form, |F| continuous, F in W^{1,2}_loc, zero on its branching set, then Almgren's frequency of F about a zero p of F is nondecreasing with N_p(0+) > 0, so the mean of |F|^2 over dB_r(p) grows at least like r^{2N_p(0+)}: impossible for bounded F. So F has no zeros, no branching, is single valued on R^d and constant by Liouville. Thus every sufficiently regular candidate is flat; a counterexample would have to be wild on its singular set. The proof in the text never needs this regularity. (Bounded F is a natural class: with |F| ~ |x|^{1/2} there is the half-plane solution above.)

### Step 12 (03:48 PST). Second numerical test: a branched, non-flat solution in R^3

To test the identities where the lower density fails I used an explicit true solution (d = 3, circle case of the Z_2-harmonic functions of Donaldson and Yan): oblate spheroidal coordinates rho^2 = (1+s^2)(1-t^2), z = st, s >= 0,

V = arctan s + (1/2)P_2(t)[(3s^2+1) arctan s + 3s],  u = |V|.

Near the circle V = -Re (s+it)^3 + ..., so u ~ dist^{3/2}, F ~ dist^{1/2}; the support is the unit disc and two surfaces of revolution that meet it along the circle at 120 degrees; mu(B(z,r)) ~ r^{5/2} for z on the circle (no lower mass bound). |F| ~ |x| at infinity, so it is not in the class U; it shows again that the growth condition is needed.
Result (check_branched_ring.py): (2.7) holds with relative error 1e-7 to 1e-9 for z on the circle, on the disc and off the support, several e, rho from 0.5 to 2.5 (example: z off the support, rho = 1.6: 1029.06451 = 1029.06455 with 2M = -214.1). For z on the support W_z is >= 0, nondecreasing and tends to 0 at 0, as (2.2) with M_z = 0 predicts. At the circle F = 0, in accordance with the no-dust lemma. No hidden use of a lower density in Section 2.

### Step 13 (03:50 PST). (2.2) with M != 0 and (2.9) at a branch circle

Same branched solution (check_weiss_and_slope_ring.py). (2.2) integrated between rho = 0.5 and 1.1 for a centre off the support (so that the mass term is large): W(1.1) - W(0.5) = 23.0171; square part 50.2587, mass part -27.2439, sum 23.0148 (error of the quadrature 1e-4; the sign and the factor of M_z in (2.2) are confirmed). (2.9) with the circle inside the support of xi and u~ = 0 on supp mu: the four terms -3.5693, 3.4726, 0.2140, -0.1172 add up to 7e-8; second centre 5e-7. So no term is lost at a set of codimension 2 where the density vanishes.

### Step 14 (03:52 PST). Third reading: where could positivity, growth, minimality have been used wrongly?

* *Positivity of mu* is used in: no dust (Z2 Lemma 3), convexity in (4.3) and in Case A, a^+ + a^- = 1 in Lemma 7, subharmonicity in (6.1), and the sign of int g dmu in Lemma 4. For signed mu the theorem is false (u = zigzag function of x.e with slopes +-1), and exactly these steps fail. So the proof does not prove too much.
* *Bounded F for all scales* is used in the choice of p_i (sup |F| < infinity), in |W| <= C (Lemma 4) and in the trivial range of (4.2). For the branched solution with |F| ~ |x| the proof stops at the first line of Section 6. OK.
* *Minimality on the whole support* (not only locally) is used in (3.1) for all radii rho; z_j is the minimum over the whole closed set Sigma_j. OK. No attainment of inf u on Sigma is assumed, and none is needed.
* *Uniformity:* L and delta_0 in the no-dust lemma depend on tau = |b|/2, but in every application b is the gradient of a FIXED limit (|b| = a in (4.3), 1 in Section 6, |b| of the blow-up in Lemma 4), so tau is fixed before j -> infinity. OK.
* *The point 0 against z_j:* Proposition 5 is about balls with centre 0 in Sigma, Lemma 4 about z_j. The transfer (Claim 1, Claim 2) uses 0 in Sigma_j twice (comparison u_j(z_j) + eta|z_j|^2 <= 0; p_j' in Sigma_j', which gives h(p_j') -> 0). If 0 were not in Sigma_j, the vector p_j' could be vertical and (2.9) would give nothing. OK as written.
* *Circularity:* Lemma 2 -> Lemma 3 -> Lemma 4 -> Proposition 5 -> Corollary 6 -> Lemma 7 -> Section 6, with Z2 Lemmas 1-3, 5, Corollaries (2.2), (2.3), Proposition 6 (and Z2 Lemma 4 inside its proof). None of the Z2 statements uses anything of this text. OK.
* *Dimension:* all steps work for d = 3 (k = 2); d >= 3 enters through Phi = -|x|^{2-d}/(d-2) and s >= 3/2 in Z2 only.

### Step 15 (03:53 PST). The tools for measures without lower density are in the literature (confirmation and credit)

I compared Z2, Sections 1-3, with the published papers of Jaye and Nazarov (Part I: J. Anal. Math. 135 (2018), arXiv 1409.8556; Part II: JEMS 21 (2019), arXiv 1507.08329); their T_mu(1) is the field F up to the sign.
* Z2 Lemma 3 ("no dust"), for every tau, is Part I, Lemma 6.4 (consequence of the "Collapse lemma"): for each eps > 0 there are M, tau > 0 such that |T_{mu,Mr}(1)(x)| > eps implies mu(B(x,2Mr)) >= tau r^s or mu(B(x,r)) = 0. Z2 Corollary (2.2) is their "non-degeneracy" (introduction of Part I). Part I, Corollary 6.6 says T_mu(1) = 0 m_d-a.e. on supp mu; it contains Z2 Corollary (2.3). Z2 Lemma 1 is Part I, Lemma 7.1 and Corollary 7.2; Z2 Lemma 4 is Part I, Corollary 8.5 and Lemma 8.6; the extremal measure at the start of Section 6 is Part II, Proposition 8.1.
* Consequence for the audit: the ingredient on which Lemma 2, (4.3) and Lemma 4 rest is a published and refereed theorem; this is an independent confirmation. Consequence for the credit: the sentence "New as far as we can tell: Lemma 3" in Z2 is wrong and must not go into a paper.

## 2. Table: step - what I checked - result

| Step of the text | What I checked | Result |
|---|---|---|
| Lemma 1(a) | Z2 Lemmas 1, 2, 5 (eps = 0) derived again; definition of reflectionless compared with Jaye-Nazarov 2019, Section 2.3 | OK |
| Lemma 1(b) | logarithmic growth of c_N, harmonic difference, constant b, passage from smooth to Lipschitz phi | OK |
| Lemma 2 | L^1_loc and L^2_loc convergence of gradients; no dust with tau = \|b\|/2 | OK |
| (2.1)-(2.6) | own derivation, exceptional radii, charged spheres | OK |
| (2.7), (2.8) | two derivations, numerical tests on two kinds of solutions | OK |
| (2.9), (2.10) | own derivation, numerical tests | OK |
| Lemma 3 | blow-down, blow-up, translation argument, dimension count | OK |
| Lemma 4 | existence of z, linear part, quadratic part, blow-ups at every minimum point | OK |
| Prop. 5, Step 0-1 | (4.2) for all R, one plane only, limit equation across {h = 0} | OK |
| Prop. 5, Claim 1 | exponents: eps'^2/eta' = 1/(kappa R_j^{1/2}) | OK |
| Prop. 5, Step 3 | (4.8) with C independent of tau; points of Sigma_j above and below the plane | OK |
| Prop. 5, Step 4, Claim 2 | constants independent of kappa; order of limits | OK |
| Corollary 6 | induction, factor exactly 1, no lower scale | OK |
| Lemma 7 | (a)-(d) and comparison with [Flat], parts (d)-(g) | OK |
| Section 6 | start, S_i, (6.3), cases A and B | OK (eps_3 <= \|B_1\| to be added) |
| Theorem X | candidates for counterexamples (Step 11) | no contradiction |

## 3. Issues (none fatal, none that changes the logic)

1. **[cosmetic] Section 6, definition of eps_3.** t_0 = (eps_3/|B_1|)^2 <= 1 is used. Text of the fix: "Let eps_3 = min{eps_1, eps_2, 1/2, |B_1|} for a_0 = |B_1|/4 in Corollary 6 and Lemma 7."
2. **[cosmetic] Lemma 4.** (3.2) contains an integral over dB_rho(z). Text: "Then (3.2) holds for a.e. rho > 0 and (3.3) for all rho > 0." (Only a.e. rho is used.)
3. **[editorial] Lemma 7(c), (d).** In (c) the balls B_s(z'), B_s(z'') may be disjoint. Text: "compare both vectors with e(0,1): since the integral over B_1 of |F|^2 - (F.e(0,1))^2 is at most eps_2 and N_{z'}(s) >= a_0', |e(z',s) - e(0,1)| <= C eps_2^{1/2} up to the sign." In (d), before "So for a radial bump": "The set {x in B_1: x.e(z',s) > theta(s)} is connected, does not meet (Sigma - z')/s by the second statement in (b), and contains e_0/2, which corresponds to a point above Gamma; so V^+ is meant on this side for all small s."
4. **[to be completed] The text for the sheets says d >= 2**, but Z2 is written for d >= 3. Text for d = 2: "Let d = 2, K(v) = v/|v|^2, Phi = log|v|. Z2, Lemmas 1, 2 and Lemma 5(i) for eps = 0 hold with the same proofs (now |x-y|^{1-s} = 1, and the error in Lemma 5 is at most C||DX|| (mu x mu)({|x-y| <= 2 delta}) = O(delta)). So F is bounded and div(F tensor F - |F|^2 I/2) = 0, which says that (F_1 - iF_2)^2 is holomorphic on C. It is bounded, hence constant, and F = +-P a.e. with a fixed vector P, P != 0 as mu != 0. So u is a convex function of x.P, not affine, and mu = c H^1|_L." I checked this.
5. **[credit]** see Section 6.
6. **[consistency of the project]** main.tex of the paper [Flat], subsection "What stays open", says that the question without lower bound "stays open for all 2 <= n <= d-1", and after Theorem 3 "We do not claim that reflectionless measures without a lower bound have stationary potentials". Both sentences are outdated by Lemma 1 and Theorem X (n = d-1).
7. **[suggestion]** Replace the proof of (2.7) by the three-line proof in Step 4 above; (2.8) is then needed only for the variation of N.

## 4. The points that decide the validity (own derivations: Steps 4, 6, 8)

1. **The identity (2.7)** with its signs. Own three-line proof in Step 4; numerical confirmation to 1e-7 on a branched solution. All dangerous interior terms (tilt, M_z, W_z, int psi^2) are on the left with a plus sign; the right side is a boundary integral that is blind to the plane.
2. **Lemma 4 at every penalized minimum point**: the linear part of the penalty enters only through (z-p).(A_rho(z) - A_{rho_0}(z)), and A_{rho_i}(z) -> 0 along the blow-up radii because of the no-dust lemma. So rho^{-d} M_z(rho) and W_z(rho) are >= -C eta (|z-p| o(1) + rho) as soon as the rescaled solution is close to a|h|, without logarithm and without lower density.
3. **The order of limits in Proposition 5**: penalty eta_j = kappa eps_j^2 of the size of the squared tilt; Claim 1 (weight exponent 1/2 < 1), Claim 2 and (4.10) with constants independent of kappa; then kappa -> 0.

**Not checked:** the parts of Z2 for s < d-1 (not used here); [Flat] apart from Section 4 and the lemma "local structure"; the author's programs of Remark R5 (I wrote my own). Remark R4 was only checked as a sketch (weak limits of measures with growth constant 1 that are almost reflectionless are reflectionless, then Theorem X); it is correct as a qualitative statement. I did not open the blind reconstruction or the other audit files.

## 5. What exactly is answered, what stays open

Theorem X answers Question 4.10 of Tolsa (ICM 2026) for n = d-1 completely, in both versions of the question (polynomial growth; Ahlfors regular), and with less than Tolsa assumes: L^2(mu)-boundedness of the Riesz transform, which is part of his definition of "reflectionless", is not needed (his measures satisfy the weak identity of Jaye and Nazarov). Question 1.2(b) of Jaye-Nazarov (JEMS 2019) is asked for AD-regular measures only; for s = d-1 it was already answered in this project ([Flat], Theorem 1), and Theorem X contains it. For n = 1 Tolsa records the answer as known; the printed proof (Jaye-Nazarov, arXiv 1307.1156, Proposition 8.5) is for AD-regular measures in the plane with bounded Cauchy transform, and for d = 2 the version without lower bound is elementary (Section 3, item 4). **Open:** 2 <= n <= d-2, in both versions (no local equation for the potential, |F|^2 not subharmonic); Question 1.2(a) for non-integer s in (1,d-1) outside the ranges known in this project; any quantitative form (Remark R4 is by compactness, without rate); the local structure of the support of a solution of (1.1) at points where F vanishes.

## 6. Novelty and credit (short search, 30 December 2026)

I found no paper that contains Theorem X or a classification of Lipschitz solutions of Delta u >= 0, div(grad u tensor grad u - |grad u|^2 I/2) = 0 on R^d, d >= 3. To be credited: Jaye-Nazarov (definition, boundedness of F, no-dust/non-degeneracy, weak limits, extremal measure; see Step 15; d = 2: Lecture Notes in Math. 2116); Chen-Liu-Liu, arXiv 2609.32179 (preprint, September 2026): Theorem 1.3 there gives flatness for every n WITHOUT a lower density inside a ball if the measure is flat outside this ball: the only previous partial result without lower density that I found; [Flat] (potential, stress tensor, scheme of Section 6); Weiss (monotonicity), Tavares-Terracini and Simon-Wickramasekera (Comm. Pure Appl. Math. 2016, arXiv 1012.5028, Corollary 2.6: Liouville theorem for two-valued symmetric C^{1,alpha} harmonic functions, i.e. the regular case with u constant on the support); Rodiac (d = 2, stationary harmonic functions); Caffarelli-Roquejoffre-Savin (weight at large scales). New as far as I can see: (2.7), (2.9), (2.10) as tools, the penalized minimum points on the support, the improvement of flatness in terms of the tilt without lower density (Proposition 5), Theorem X.
