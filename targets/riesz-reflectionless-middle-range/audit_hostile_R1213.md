Curated by Paata Ivanisvili

# Hostile audit of R12 and R13: no reflectionless measures for d = 3 and all s in (1, 1.471+eps_0) (N047, N052(a))

Frozen files: EX/n047_R1213_audit_version/ (constructor_R_NR3.md md5 a5186590..., constructor_R_NR4.md md5 f7ca763d..., ERRATA_R12.md, code/). Earlier audits: EX/n047_R10_audit_hostile.md, EX/n047_R11_audit_hostile.md.
Started 2026-12-30 14:42 PST, finished 15:33 PST. No blind report on this target was opened.

## 0. Verdict table (final, 15:33 PST)

**VALID. For d = 3 and every s with 1 < s < 1.471+eps_0 the only nice reflectionless measure is 0. No gap found; all fixes are cosmetic. By-product: the R13 certificate proves the statement for all 1 < s < 1.477.**

| Part | Verdict | Remark |
|---|---|---|
| (1) Theorem 5 (NR3) | VALID | c is one number, all fluxes vanish, only squares are dropped (Step 3) |
| (2) Theorem 7 (NR4) | VALID | j_1, n_1, 2s', Bessel, multiplier derived again (Step 4); Fixes 1, 2 cosmetic |
| (3) exponents, Theorem R and R' on the closed intervals | VALID | exact rational test of every term at both ends (Steps 2, 9); at 1.471 the tightest margin is 2-sigma = 0.003 |
| (4a) computation R12, all s in [1.40,1.4505] | VALID | given program: 0 failures; own rigorous program: 0 failures, E(s) >= 0.0071 and 0.0021 |
| (4b) computation R13, all s in [1.45,1.471] | VALID | given program: 0 failures; own rigorous program: 0 failures, E(s) >= 0.0021; tail (exponent 0.074) treated exactly; three printed numbers wrong (Fix 3) |
| (5) chain of the intervals, openness at 1.471 | VALID | no gaps; explicit continuation to s < 1.477 (Step 10) |

Uses as proved: Theorem 2 of NR1 and Theorem R (audited in R10), R11, [CI].

## 1. Log of the steps

### Step 1 (14:46 PST). What is new against R10 and R11

* constructor_R_NR1.md and NR2.md: byte for byte the versions I audited. reduction_R9_S3.md (new md5 b457f14f...): Sections 1 to 8.2 unchanged against the R11 version; new are 8.3 (Proposition 8.2), 8.4 and Section 9. Sections 8 and 9 are **not used** by NR3, NR4 (Theorems 5 and 7 have their own proofs) and are not audited here.
* New: Theorem 5 (NR3) and Theorem 7 (NR4), three certificates, two programs. md5 sums of all frozen files agree with MAIN_READY_R12.txt, MAIN_READY_R13.txt (except the reduction, whose version is newer than the one named in MAIN_READY_R12).
* Both programs compiled with the given options; the five runs of the MAIN_READY files are started on one processor.

### Step 2 (14:47 PST). Attack point (3): exponents on the closed intervals, exact

conditions_E.py (own, rational numbers, every single term of the certificates, at both ends of each J enlarged by 1e-9; all exponents are linear in s, all conditions convex piecewise linear, so the ends decide):

* Theorem R / Theorem 2 of NR1: 2 < s' < 4-s, sigma < 2, s < D < (2+2s)/3, 3s < A < 2+2s, tau_1 < min(1+e,A-2s), s'-1+e > s, s+1+e-tau_1 > s, i_0 <= s+1, i_0-1 <= s (for H-H_0), j_0, j_d < s'-1, e+j_0 < s+1: **all hold with strict inequality.** Tightest values: (a) at 1.43: 2-sigma = 0.005, 4-s-s' = 0.01; (b) at 1.4505: D-s = 0.0013, 2-sigma = 0.00225, A-3s = 0.004, 4-s-s' = 0.0045; R13 at 1.471: 2-sigma = 0.003, D-s = 0.004, 4-s-s' = 0.006, A-3s = 0.012. Theorem R is applied for each s separately, so small margins do no harm.
* Orders of H, F_a, F_b, g, F at x, 0, infinity: as stated in NR3 (2.3, Section 3) and NR4 (Section 3), or better. All 5 x 3 fluxes tend to 0 (smallest exponent 0.76, F_bW at 0).

### Step 3 (14:47 PST). Attack point (1): Theorem 5, own derivation

* **The form (2.1): OK.** Expanded (4.3) of NR1 with F_c = 0 term by term; a, alpha, b, beta, gamma_c as in the text.
* **Completing the square loses nothing that matters.** With H > 0: A = H Id+nu rho^{-nu}P^P^^T > 0 and form = |A^{1/2}(grad W+A^{-1}(Wa+cb))|^2+G W^2+2ct W+(gamma_c-A^{-1}b.b)c^2, G = alpha-A^{-1}a.a, t = beta-A^{-1}a.b; with G > 0 this is = (square)+(square)+lam c^2. It is an identity; only two squares are dropped. The component of grad W normal to the plane of e_1, p is contained in A grad W.grad W (H|grad_perp W|^2 >= 0).
* **c is constant:** c = U(x) = u(e_1), one number for the given m, the same at every p. So int t^{a_0}lam c^2 dp = c^2 int t^{a_0}lam dp, and lam may be negative somewhere. This is exactly what the pointwise theorem did not use.
* **Limits:** on Omega minus small half-balls about x, 0 and outside a large one the identity (3.4)+(4.2) of NR1 holds with flux terms; these tend to 0 (Step 2; at t = 0 the normal components are t f and t^{a_0}t -> 0). The original density (3.4) is absolutely integrable, lam t^{a_0} too (positive exponents at the three ends), so gamma Q[m] >= omega_0E c^2. omega_0 = area factor of the half-sphere {|(y_perp,t)| = 1, t > 0}, finite because a_0 > -1.
* **(P)** follows with the continuous h(x,z) = gamma_0^{1/2}|x|^{s'-1+e-A/2}phi(x-z)|z|^{-e} > 0 as in NR1, Section 5. **Theorem 5: VALID.**

### Step 4 (14:48 PST). Attack point (2): Theorem 7, own derivation

Coordinates: p = (p_1, r omega), omega in the half-sphere {omega in S^2, omega_t > 0} (the text says "quarter-sphere", Fix 1); t^{a_0}dp = const r^{s'-1}dp_1dr dsigma(omega), dsigma = (b_0+1)w^{b_0}dw x (uniform angle), b_0 = (s'-4)/2 > -1, w = omega_t^2.

* **Numbers: OK** (by hand, and checked symbolically and by quadrature): int J_1 = 0, int J_1^2 = (b_0+1)/(b_0+3) = (s'-2)/(s'+2) = n_1, -J_1(0) = b_0+1 = (s'-2)/2 = j_1, Delta_a(r^2J_1) = 0, so the eigenvalue is l(l+s'-2) with l = 2, i.e. 2s'. For s' = 2.523: j_1 = 0.2615, n_1 = 0.11563.
* **Bessel: OK.** P is in the plane of e_1 and the radial direction, so A grad W.grad W = A grad'W.grad'W+H|grad_tau W|^2, and the integrand is A Y.Y+H|grad_tau W|^2+G W^2, Y = grad'W+A^{-1}aW. grad' commutes with the average at fixed omega, so Y_0, Y_1 are formed with W_0, W_1. int |grad_tau W|^2 >= (int grad_tau W.grad_tau J_1)^2/int |grad_tau J_1|^2 = n_1(2s'/r^2)W_1^2. The partial integration on the half-sphere puts the derivative on J_1; its conormal derivative t^{a_0}d_tJ_1 = O(t^{1+a_0}) vanishes at t = 0. (It must be done this way: t^{a_0}U_t does **not** vanish on supp m. The text does not say it: Fix 2.) G >= 0 and H > 0 are used.
* **Multiplier: OK.** g~ = j_1g+gJ_1(w) = (b_0+2)t^2 ghat(rho,|p|): zero on t = 0, smooth in t^2 away from x, 0; so int t^{a_0}grad g~.grad U = 0. The derivative grad' of w is 0, hence (2.2). U_0 = W_0+c chi, U_1 = W_1. Fluxes of g~grad U: exponents 1.85, 2.21, 1.66 (Step 2).
* **beta_1: OK** (Delta_a(r^2 ghat) = 2s' ghat+4r d_r ghat+r^2Delta_a ghat, r d_r ghat = r^2(ghat_rho/rho+ghat_{|p|}/|p|)); factor (1/2)j_1 grad g in b^, j_1 grad g.grad chi in gamma^: OK.
* **Squares:** the two pairs (grad W_0,W_0), (grad W_1,W_1) are estimated independently; the infimum over independent pairs is a lower bound for the true (coupled) pairs. (2.3) is right, with G_1 = G+2s'H/r^2 > 0. c is again one constant.
* W_0, W_1 are C^1 in (p_1,r) (U_t = O(t^{-a_0}), -a_0 > 0). **Theorem 7: VALID.**

### Step 5 (14:57 PST). The two given programs, run completely (options of the MAIN_READY files, one processor)

| run | s | evaluations | cells | failures | lower bound of E(s) | time |
|---|---|---|---|---|---|---|
| verify_E, certE_1400_1430, layer 0 of 2 | [1.400,1.415] | 18248 | 14948 | 0 | 0.00777474 | 57 s |
| verify_E, certE_1400_1430, layer 1 of 2 | [1.415,1.430] | 18252 | 14951 | 0 | 0.00699740 | 57 s |
| verify_E, certE_1430_1450 | [1.4295,1.4505] | 19940 | 16215 | 0 | 0.00192743 | 62 s |
| verify_E2, certK_1450_1471, layer 0 of 2 | [1.45,1.4605] | 19850 | 16146 | 0 | 0.00197810 | 101 s |
| verify_E2, certK_1450_1471, layer 1 of 2 | [1.4605,1.471] | 18366 | 15034 | 0 | 0.00122501 | 93 s |

All five: "VERIFIED"; counts and bounds identical with NR3 (Section 4) and NR4 (Section 4).

### Step 6 (14:57 PST). Own numerics (not interval arithmetic): lam_direct.py

* (A) H, G, lam directly from (4.3) of NR1: quadratic form in (grad W in R^4, W, c), 4-dimensional jets, 90 digits, h_0 by inversion, div_a as div+a_0X_t/t, Schur complements; for R13 plus the multiplier identity and the null Lagrangian of F-(1/2)grad g, Delta_a g by second differences. No formula of NR3, NR4 for a, b, t, lam is used. (B) own reduced formulas (variable D = W_rho-(n_0/rho)W) in bipolar coordinates X+iY = log(p/(1-p)). (A) and (B) agree at 70 random points, s at the ends, centre and at random (relative difference <= 6e-11 for lam, 1e-13 for G).
* **E(s) with an exact partition of the half-plane**, tails integrated up to |p| = e^230, two quadrature rules (difference <= 2e-7):

| certificate | left end | centre | right end | int of \|lam\| |
|---|---|---|---|---|
| (a) [1.40,1.43] | 0.0086904 | 0.0079238 | 0.0071446 | 0.163 |
| (b) [1.4295,1.4505] | 0.0033067 | 0.0027445 | 0.0021747 | 0.156 |
| R13 [1.45,1.471] | 0.0039282 | 0.0031357 | 0.0023222 | 0.159 |

All values lie in the rigorous intervals of the constructor's programs. **The numbers 0.0042, 0.0034, 0.0026 in NR4, Section 3, are not correct** (too large by about 3e-4): Fix 3, cosmetic, because the rigorous program goes to infinity with exact exponents. *The tail:* in R13 the integrand decays only like |p|^{-0.074} (per unit of log|p|). The slowest term is grad q, q ~ H_0 = O(|p|^{-(s+1-e-j_0)}): exponent 2(s+1-e-j_0)-m+2-N = 0.074 for all s of J; the other terms give 0.2 (as in R12). Centre value of E if the integral stops at |p| = e^58: 0.00377; e^80: 0.00328; e^120: 0.00314; limit 0.0031357. The error of a cut-off tail has the sign and size of the error in the text.

### Step 7 (15:01 PST). Reading of verify_E.cpp and verify_E2.cpp, line by line

verify_E2 is verify_E plus the terms of the mode (types F, G; exponents in 1/100000); without them it is the same computation.

* **Formulas: OK.** G, t, lam after the cancellation at x (kap = nu rho^{-nu}/(H+nu rho^{-nu})) derived again; grad g, Delta_a ghat, beta_1, j_1, n_1, G_1 = G+2s'H/b^2, gamma^ derived again and compared with the code; confirmed by my own values (Step 6).
* **Partition: OK, exact.** rho <= 1/2; |p| <= 1/2; xi = rho+|p| >= 2; and 1 <= xi <= 2, |eta| <= xi-1 (this is rho >= 1/2, |p| >= 1/2). Densities of b^{s'-1}da db in the elliptic coordinates (xi,eta) recomputed: 2^{-N}z^{-N}(1-z^2)^{(s'-2)/2}(1-z^2c^2)sin^{s'-1}(theta) and 2^{1-s'}((xi^2-1)(1-eta^2))^{(s'-2)/2}rho|p|. Cells in u: 0 to -160 in steps 0.5, 1, 2, 4, without gap; then z in (0,2^{-161}]. The neighbourhood of (1/2,0) (zeta < 2^{-6}) lies in the box used for sup|lam|, volume bound correct.
* **H > 0, G > 0: OK.** A division is accepted only if |a/m-1| <= 0.8 on the whole cell, for all s of the layer, m > 0. This is done on every cell, also on the last cells (z = 0 included) and near (1/2,0).
* **All s: OK.** F(s) = F(s_0)+(s-s_0)F'(s_0)+(s-s_0)^2 R(s): R is enclosed with the whole s-interval as argument. *Delicate point:* the coefficients of the plane polynomial of R are intervals, and the program integrates X^iY^j against them. This is correct only because for fixed s these coefficients do **not** depend on the point (x,y): take the remainder in the integral form R = int_0^1(1-tau)F_ss(s_0+tau(s-s_0))dtau; its Taylor coefficients in the plane are means of numbers in the computed intervals. With the Lagrange form (as the text says) the intermediate point would depend on (x,y), and the step would be wrong. Fix 4 (one sentence in the text; the program is right).
* **Tails: OK.** On the last cells |lam x density| <= sup|D| z^{g(s)}, g(s) >= g_min > 0 for all s of the layer (exact exponent, program stops otherwise), integral <= sup|D| e^{-g_minT}/g_min. So the slow decay at infinity (exponent 0.074 in R13, 0.2 in R12) is treated rigorously; nothing is cut off. (This tail is the largest part of the error 6.5e-4 in R13.)
* In R13 the program replaces G_1 by G in some cells with small rho: this makes lam^ smaller, so the lower bound stays valid (then the printed interval is a lower bound only).
* Axis cells: weight v^{s'-1} integrated exactly against the powers of v; corner cells (b = 0 at rho = 1/2 or |p| = 1/2 on the outer side) only estimated: OK. Rounding: as in the audited programs (mode upward, volatile around exp, log, sin, cos).

### Step 8 (15:08 PST). Own rigorous program for ALL s of the intervals: VERIFIED, 0 failures

indep_E.cpp (written from (4.3) of NR1 and the definitions in NR3, NR4; no line, chart or formula of verify_E, verify_E2). Exact partition of the half-plane by bipolar coordinates X+iY = log(p/(1-p)): two half-strips with z = e^{-|X|} and three charts at infinity. Variables D = W_rho-(n_0/rho)W, W_perp, W, c; elimination in this order. Every function = polynomial of degree 8 in the plane and 3 in s, plus one remainder number; rounding to nearest, all rounding errors added to the remainder. H, H+E, G are inverted only with a proof that they have no zero on the cell, for all s; last cells z in (0,e^{-72}] at x and 0, |p| >= e^{132}/1.18 at infinity, with exact exponents. **The whole interval J is one layer.**

| certificate | s | evaluations | cells | failures | E(s), y in [-1,1] | rigorous lower bound | time |
|---|---|---|---|---|---|---|---|
| (a) | [1.40,1.43] | 15000 | 11509 | 0 | 0.0079238-7.73e-4y-6.1e-6y^2 +- 2.9e-5 | **0.007116** | 22 s |
| (b) | [1.4295,1.4505] | 14554 | 11147 | 0 | 0.0027445-5.66e-4y-3.7e-6y^2 +- 2.0e-5 | **0.002154** | 22 s |
| R13 | [1.45,1.471] | 40428 | 30406 | 0 | 0.0031392-8.04e-4y-1.0e-5y^2 +- 2.0e-4 | **0.002128** | 81 s |

(Intervals enlarged by 1e-9.) The bounds are better than those of the constructor, and the centre values agree with Step 6.
Tests (check_E.py): 98 point values and 98 random boxes in (plane) x (s) against the direct evaluation (A) with 160 digits, 882 comparisons: no violation, largest ratio error/bound 0.73.
Command: g++ -O3 -march=native -ffp-contract=off -std=c++17 ; ./indep_E FILE all

### Step 9 (15:32 PST). Negative control and end-to-end test

* **The test G > 0 is not vacuous** (control_E.cpp: G replaced by G-delta M33, M33 = coefficient of W^2 before the elimination, in the chart at infinity where the ratio is smallest). Certificate (b), s = 1.44: smallest ratio G/M33 = 0.001223 (local grid); the test passes for delta = 0.00122 and fails for 0.00125, in the cell that contains the minimum. R13, s = 1.4605: minimum 0.010295; passes for 0.0102, fails for 0.0105. So G is really small (0.1 per cent of its first term in (b)), but positive, and the programs resolve it.
* **End to end** (direct_Q_R13.py): Q[m] of (2.4) of NR1 directly in R^3, without extension and without F_a, F_b, F, g, on 40 independent combinations of Gaussians: positive for all kernels; min Q[m]/u(e_1)^2 = 0.077 (s = 1.43), 0.072 (1.4505), 0.063 (1.471), against the bounds gamma_0 = omega_0E/gamma = 0.0041, 0.0012, 0.0013 of Theorems 5 and 7 (omega_0 = 2 pi/(s'-2)). Consistent.
* **Theorem R' (reduction, Section 7), closed intervals:** (7.2) 2s < s'+2e < 2+s and (7.3) j < min(1,s'+e-s), m_0 > max(s+1-s'-e,2s+1-s'-2e) hold at both ends of every J, e.g. at 1.471: 2.942 < 2.954 < 3.471; 0.7105 < 1; 1.493 > 0.988.

### Step 10 (15:32 PST). Chain of the intervals; by-product: the R13 certificate works for all s < 1.477

* **Chain: OK.** (1,4/3] [CI]; [1.333,1.4] R11; [1.40,1.43] and [1.4295,1.4505] R12; [1.45,1.471] R13. Neighbours overlap (1.40 belongs to R11 and to (a)). Union (1,1.471]. Openness at 1.471 as in R10, Step 9: OK.
* **By-product.** The same functions, continued linearly in s, satisfy H > 0, G > 0 and E(s) > 0 on the whole of [1.471,1.477]: my program gives E(s) >= 0.00183, 0 failures; the constructor's verify_E2, applied to the same certificate rewritten for the centre 1.4735 (file n047_R1213_audit_code/certK_1470_1477.txt, coefficients rounded to 1e-9), gives E(s) >= 0.00123 on [1.470,1.477], 0 failures; my program on this file: E(s) >= 0.00182, 0 failures. All conditions of Theorem R, (H1), (H2) and all flux conditions hold for every s < 1.477 (exact test at 1.477-1e-9; s' < 4-s, sigma < 2, D > s all end exactly at 1.477). So **(NR) holds for all 1 < s < 1.477**, without a new certificate and without the compactness argument at 1.471.

## 2. Fixes (exact text)

No fix is needed for the validity. All are cosmetic or additions.

**Fix 1 (NR4, Section 2, wording).** Replace "on the quarter-sphere {(y_perp,t): |.| = r, t > 0}" by "on the half-sphere {(y_perp,t) in R^2 x (0,oo): |y_perp|^2+t^2 = r^2}".

**Fix 2 (NR4, after (2.1), a missing reason).** Add: "For the last inequality put the derivative on J_1: as J_1 is a function of t^2, t^{a_0}d_tJ_1 = O(t^{1+a_0}) -> 0 for t -> 0, so int grad_tau W.grad_tau J_1 d sigma = (lam_1/r^2) int WJ_1 d sigma without a boundary term (t^{a_0}d_tW itself does not vanish on supp m), and int |grad_tau W|^2 d sigma >= n_1(lam_1/r^2)W_1^2 by the Cauchy-Schwarz inequality. The same partial integration gives the term lam_1gW_1/r^2 in (2.2)."

**Fix 3 (NR4, Section 3, wrong numbers).** Replace "Numerical values of E at the ends and in the middle: 0.0042, 0.0034, 0.0026." by "Numerical values of E at the ends and in the middle: 0.0039, 0.0031, 0.0023. (At infinity the integrand decays only like |p|^{-0.074}: grad q gives the exponent 2(s+1-e-j_0)-m+2-N = 0.074. A quadrature must go to about |p| = e^{120}.)"

**Fix 4 (NR3, Section 4, after "plus a remainder bound"; also for NR4).** Add: "The term of order 2 in s comes from Taylor's formula with the remainder in integral form. So for fixed s the coefficients of all plane polynomials are numbers in the computed intervals that do not depend on the point of the plane, and the polynomials may be integrated term by term."

**Fix 5 (addition, NR4, end of Section 4).** "The same functions satisfy H > 0, G > 0, E(s) >= 0.0012 also for all s in [1.470,1.477] (certificate rewritten for the centre 1.4735, 0 failures; hostile audit: E(s) >= 0.0018 with a second program). The conditions of Theorem R hold for s < 1.477. Hence (NR) holds for all 1 < s < 1.477."

**Fix 6 (MAIN_READY_R12).** The md5 of reduction_R9_S3.md there (0a4e9915...) belongs to a version between the R11 version and the frozen one (b457f14f...). Sections 1 to 8.2 are identical in the R11 version and in the frozen one. ERRATA_R12 is right: int |lam| b^{s'-1} = 0.156 to 0.163.

## 3. The points that decide the validity

1. **c is one number.** u(e_1) does not depend on p. Therefore the pointwise bound "form >= lam(p)c^2" may be integrated, and only the sign of the integral of lam matters. The price is that all fluxes must vanish exactly (Step 2) and that lam must be integrable up to x, 0 and infinity (exact exponents: 0.2, 0.64 to 0.72, and 0.2 resp. 0.074).
2. **Two modes.** On the half-sphere the functions 1 and J_1 are orthogonal eigenfunctions of the weighted tangential operator with natural boundary condition; so the form for W dominates the sum of the forms for W_0 and n_1^{1/2}W_1, the second one with the additional term 2s'H/r^2. The multiplier g~ = (b_0+2)t^2 ghat vanishes on t = 0 and couples c to both modes; this is what makes E larger than in Theorem 5.
3. **G is small, E is small.** Both are resolved by two independent rigorous programs with different charts, formulas and arithmetic, for all s, and by a direct evaluation with 90 to 160 digits.

**Order of the constants.** s; then s', e, m, i_0, j_0 (fixed on each J except i_0 = s+1/5, j_0 = s-const); the functions; sigma = (s+s')/2 < 2, D = A/3 > s; then as in R10. Nothing is uniform in s, nothing uniform is needed.

## 4. What the result answers; novelty

**Sheets.** N052(a) (Question 1.2(a) of Jaye and Nazarov) and N047 (maximum principle of Eiderman and Nazarov): yes for d = 3 and all s in (1,1.471+eps_0), with Step 10 for all s in (1,1.477). Open for d = 3: s in [1.477,2-eta'), where 2-eta' is the known, not explicit range below 2; for d >= 4 nothing changes. The end 1.477 comes from the parameters s' = 2.523, e = 0.2155, not from the positivity (E(1.477) = 0.0019); with other parameters and new functions the method can go further.

**Novelty and credit.** As in the reports on R10 and R11 (searches of today): no earlier result for s in the middle of (1,2), d = 3, was found. New in this step: an integrated instead of a pointwise certificate (S3, R) and the use of the first even mode of the weighted half-sphere with a multiplier that vanishes on the boundary (S3). The tools (Bessel inequality for eigenfunctions of the extension operator on the half-sphere, completing squares, null Lagrangians) are standard.

**Not checked.** [CI] and [MP, Theorem E] (used as proved); Theorem 2 of NR1 and Theorem R (audited in R10); Sections 8 and 9 of reduction_R9_S3.md (several weights, Theorem R'', Propositions 8.1, 8.2, Lemma 9.1), which NR3 and NR4 do not use.
