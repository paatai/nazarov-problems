Curated by Paata Ivanisvili

# Hostile audit of R10: no reflectionless measures for d = 3, s near 7/5 (N047, N052(a))

Frozen files: EX/n047_R10_audit_version/ (constructor_R_NR1.md md5 f92344fa..., reduction_R9_S3.md md5 197fe3ea..., certificate cert_s1400.txt md5 d51d7a58..., verify_M.cpp md5 bb9112cb...).
Started 2026-12-30 10:37 PST, finished 11:43 PST. No blind report on this target was opened.

## 0. Verdict table (final, 11:43 PST)

**The claim stands: for d = 3 there is eps_0 > 0 such that for |s-7/5| < eps_0 the only reflectionless mu >= 0 with mu(B(x,r)) <= r^s is 0. No gap found.** One fix is needed in the reduction (the known border slip); the rest is cosmetic.

| Part | Verdict | Remark |
|---|---|---|
| (a) Theorem R (reduction_R9_S3.md) | **VALID WITH FIXES** | Fix 1 (border R/16 between (I) and (IIa)); integrability, Fubini, origin, last step checked; own direct proof of (4.1) in Section 4 |
| (b) Sections 2-5 of constructor_R_NR1.md (Theorem 2) | **VALID** | Fix 2 is cosmetic; the identity (2.4) = (4.3) with all boundary terms also confirmed numerically (1e-5) |
| (c) program verify_M.cpp and certificate | **VALID** | read line by line, run reproduced (0 failures); a second rigorous program written from (4.3) alone also gives 0 failures (Step 12); Fix 3, Fix 4 cosmetic |
| (d) openness in s | **VALID** | compactness; eps_0 not explicit |

Uses as proved: [CI] (thm:small, prop:main, lem:limit; read, not audited again).

## 1. Log of the steps

### Step 1 (10:43 PST). First reading of both texts, program started

* md5 sums of the frozen files agree with MAIN_READY_R10.txt. Program compiled with the given options (g++ 13.3) and started on one processor.
* First reading: the logic is Theorem R (three-point kernel b with integral 0 over mu^3, positive in (y,z)) + local form in the extension + pointwise 4x4 inequality + computer check. No obvious break. Details follow.

### Step 2 (10:44 PST). Theorem R (reduction_R9_S3.md), line by line

* **Facts from [CI]: quoted correctly.** (3.1) is prop:main for the measure translated by p, nu = chi_{9R}mu, kappa = 2(sigma-s) < 2(k-s), i.e. sigma < k; hypothesis (H) of [CI] holds for s <= 3. (3.2) is thm:small. lem:JN gives T_delta. Here s = 1.4, sigma = 1.995 < 2: allowed (constants blow up as sigma -> 2, no matter).
* **(2.1), (2.2): OK** in all regions; exponents recomputed: G_1, G_2, G_4 give (r_1/r_2)^{1-g} or (r_1/r_2)^g, G_3 gives sigma-e, g, sigma; (IIa) e_0 = max(s,s'-1,e) < sigma; (IIb) theta = s+1 (far source) or 3D-s-tau (far argument), > s because tau < 3D-2s. tau >= s may be assumed because s < D.
* **Border slip: confirmed.** With the border R/8 in (IIa), |x_1| = R/8-0, |x_2| = R/8 can be arbitrarily close, and (IIa) has no factor for r_12. Fix 1 below ((I): |x_2| >= R/8, |x_1| >= R/16; (IIa): |x_1| < R/16). After this |x_1-x_2| >= R/16 in (IIa), and in (I) all moduli are ~ R, which is all that is used.
* **Lemma 3.2: OK.** t < k is chosen with t > 3D-2s, 2s+t > 3D, s+2t > 3D, t != theta: possible since 3D < k+2s < 2k+s. (I): Schur test, then (3.1): R^{-b-kappa}m(R), b+kappa = 3D-2s; summable at 0 (t > 3D-2s) and at infinity (s < 3D-2s, i.e. D > s). (IIa): R^{-A+s+2t} at 0; R^{-A+2s+max(s,tau)}log R at infinity. (IIb): exponents theta+s+t-A > 0, s+2t-A > 0 at 0; 2s+max(s,tau)-A < 0 at infinity. I recomputed all of them.
* **Lemma 4.1, 4.2: OK.** int_0^1 D_r^2dr/r < infinity a.e. gives int_{|x-z|<1}|x-z|^{-s}dmu(z) < infinity a.e., so T_delta -> T pointwise a.e., bounded, int T f dmu = 0 for all f, T = 0 a.e.; the difference formula passes to the limit. No conditional convergence is left: each G_i is absolutely integrable over mu^3 by (M) and Lemma 3.2, then Fubini. "V = const" is used only for almost all pairs. No truncation is needed.
* **Origin: OK.** Any point with (3.2) (mu-almost every point of supp mu). For the kernel of R only G_2 and G_5 occur, so T(0) = 0 is not even needed. No atoms because mu(B(x,r)) <= r^s; total mass infinite is allowed (growth r^s and D > s).
* **Lemma 5.1: OK.** |b(x;y,z)| <= C_F|y-z|^{-e_1}, e_1 < sigma, near compact F x F; mollification error eps^{sigma-e_1}int D_{4eps}dmu -> 0; F increases to R^d minus {0,x}: dominated convergence on the left (x with int int |b| < infinity), monotone on the right.
* **Last step: OK.** 0 = int b(x;mu,mu)dmu(x) >= int(int h(x,y)dmu(y))^2dmu(x) > 0 if mu != 0.

### Step 3 (10:47 PST). constructor_R_NR1.md, Section 2 (kernel, condition (M))

* (2.1)-(2.4): OK. |x'| = 1/|y'|, |x'-e_1| = |y'-e_1|/|y'| give (2.3); Phi(y,x;z) = -Phi(x,y;z); degree -A in both terms; (2.4) by oddness of K' (absolutely convergent, |v|^{-s'} with s' < 3). For e = 0, H = 0 it is the form Q_x of [CI].
* Lemma 2.1: OK, second derivation. HH(x,y), HH(y,x) <= C|x-y|^{-s-1}m_1^{-e} and difference <= C|x-y|^{-s}m_1^{-e-1} for comparable moduli (h_1-h_0 vanishes on |y| = 1, so it is O(|y-e_1|^{-s})); <= C m_1^{-s-1-e}(m_1/m_2)^{tau_1}, tau_1 = max(e+j_0,s+1-m), otherwise. (I): eta = min(kappa/2,n_0) = 0.405 > 0. (IIa): e_0 = max(s,s'-1) = 1.59 < sigma. In "y small" the ratio of the moduli can be up to 1/2; there the first bound for HH gives the same estimate (cosmetic). (IIb): theta = s'-1+e = 1.7 or s+1+e-tau_1 = 1.65, both > s = 1.4.
* Numbers: sigma = 1.995 < 2, A = 4.21 in (4.2,4.8), tau_1 = 0.86 < min(1.11,1.41), s'-1+e = 1.7 > 1.4. The margins sigma < 2 (0.005) and A > 3s (0.01) are small but strict; nothing else is needed.
* (H1) holds for H = sum of C_i|y-e_1|^{-i}|y|^{i-m}: H-H_0 = sum C_i rho^{-i}(|y|^{i-m}-|y|^{e-s-1+m}) = O(rho^{1-i_0}). Two of the C_i have different signs, so H > 0 is not trivial; the program checks it.

### Step 4 (10:47 PST). Sections 3 to 5 (local form, matrix, (P))

* **Weight and partial integrations: OK.** a_0 = s'-3 = -0.41 in (-1,0). -t^{a_0}U_t = gamma-kernel average of m, uniformly -> gamma m; U_t = O(t^{-a_0}); grad_yU continuous up to t = 0 (s' < 3). (3.2), (3.3): integrate over t > eps; the terms with X_t = O(t) are O(eps^{1+a_0})|grad_yU|^2 + O(eps^{1-a_0}) -> 0. All fields P f, p f have normal component t f, so t^{a_0}t f -> 0 on t = 0.
* **Singular points: OK.** Weighted area of a half-sphere of radius delta is c delta^{s'}. At x: supp m is away from x, so U is smooth there; fluxes delta^{s'-s}. At 0: delta^{s'-tau_2}, tau_2 = 0.75. At infinity U = O(|p|^{1-s'}), grad U = O(|p|^{-s'}), fluxes -> 0. The integrals of the densities converge absolutely (near x: rho^{s'-s-1}; near 0: |p|^{s'-tau_2-1}; at infinity: rho^{s'-s-3} from c^2).
* **(3.4): OK.** kappa/2-1+n_0 = 0 removes |grad U|^2; the null Lagrangian div_a(-(s+1)n_0rho^{-s-3}P U^^2/2) gives the missing half of the mixed term and (s+1)n_0^2rho^{-s-3}U^^2, because N-s-3 = -2n_0; its fluxes are delta^{s'-s} at x and R^{s'-s-2} at infinity.
* **(4.2): OK.** Exponents of all nine fluxes recomputed: kappa+eta/2, kappa-eta_1/2, kappa-eta_1 at x; s'-1-j_0 = 1.05, s'-1-j_d = 0.84, N+c_z = 0.63 at 0; s'-m-3, (s'-3-m-eta_2)/2, -eta_2 at infinity. (4.1) for the 305 terms is enforced by the exponent test of the program (negative exponent = failure).
* **(4.3): OK** (derived again; and Step 5). c = u(x) is an unknown of the form (fourth variable), any sign, may be 0.
* **Lemma 4.1 and (P): OK.** M[xi] >= xi_4^2/(M^{-1})_{44}, continuous and positive; a compact set G of positive measure in t > 0 is enough, no uniformity up to x, 0, infinity is needed. General x: h(x,z) = gamma_0^{1/2}|x|^{s'-1+e-A/2}phi(x-z)|z|^{-e}, exponent checked. h is continuous and positive for x != z, x, z != 0.

### Step 5 (10:47 PST). Own program for M(p), directly from (4.3)

n047_R10_audit_code/matrix_from_43.py: 160 digits, first order jets in the four variables (y_1,y_2,y_3,t), div_a computed as div+a_0X_t/t in R^4, h_0 by the inversion, no frame and no scaling before the end. Result: the 6x6 form splits into M(p) and H times the identity on the two normal directions (defect < 1e-65), and M in the scaled coordinates agrees with verify_M at 504 points (126 per region, z = exp(u) with u down to -80) with relative difference <= 9e-12 (the program prints 12 digits).

### Step 6 (10:55 PST). Two numerical tests of the chain (2.4) -> (3.4) -> (4.3) -> (P), own programs

* **Identity with all boundary terms** (identity_check.py). m = Gaussian on the axis. Left: gamma Q[m] from (2.4), integral over R^3, potential by the hypergeometric function, no extension. Right: int t^{a_0}{M(p)[(W_1,W_2,W,c)]+H|normal gradient|^2}dp with the full certificate (F_a, F_b, F_c), own matrix. Centre 0.4, width 0.45: 18.88569 against 18.88599; centre 2, width 0.6: 4.737618 against 4.737662. Relative difference 1.6e-5 and 0.9e-5 (quadrature of the extension). So signs, constants, null Lagrangians and the vanishing of all fluxes are right.
* **Direct test of (P)** (direct_Q.py). 43 Gaussians on the axis, widths from 0.012 to 2.7, concentrated at x, at 0 and far away, arbitrary real coefficients: the matrix of Q is positive (40 independent functions), minimum of Q[m]/u(e_1)^2 = 0.0792. The certificate gives the lower bound gamma_0 = gamma^{-1}int t^{a_0}lam dp = 0.0021. Consistent.

### Step 7 (10:58 PST). The program: run and tests

* **Run of verify_M (unchanged, options as given), one processor, 19.6 minutes:** last line "VERIFIED : cells 25494 (with splits 46086), subcells 1212214, depth 9, failures 0". Region counts 8242/8242/8242/768 cells and 11175/80317/42133/1078589 rectangles, identical with the table in 6.4.
* **Taylor models against own values** (cells_driver.cpp, check_cells.py): 60 random cells, 9 of them last cells z in [0,e^{-80}] (tested with z = e^{-80} to e^{-200}, 400 digits), 4 points per cell, 11 functions: 2640 values from my own matrix program, all inside polynomial +- remainder bound; largest ratio error/bound 0.17.
* A hardened variant is running (other compiler with strict floating point, error allowance of exp, log, sin, cos enlarged from 2^{-50} to 2^{-44}, extra margin 1e-6 in every positivity test, floating point flags printed). Result in Step 14.

### Step 8 (11:00 PST). Reading of verify_M.cpp, line by line

* **Interval arithmetic: OK.** Pair (-lower, upper), rounding mode upward: +, -, *, 1/x correct (all four products are taken for each bound; 1/x only if 0 is outside). exp, log, sqrt, sin, cos: computed in the mode "nearest", then widened (documented errors of the library are below 1 ulp = 2^{-52}; allowance 2^{-50}); extrema of sin, cos inside an interval are treated, arguments stay in [0,3.26]. volatile variables tie these calls to the rounding mode. The compiler could in principle move other operations across a change of the mode; see the hardened run.
* **Jets: OK.** Graded recursions for exp, 1/x, log checked. With the box as argument the coefficients of order q+1 enclose f_alpha(xi) for all xi in the box: Lagrange remainder, rigorous.
* **Matrix: OK.** Every entry compared by hand with (4.3) in the four coordinate systems (log-derivatives, exponents of z, frame components of p, P, grad chi, k_chi, the change W_rho = D+n_0W/rho). The cancellation (n_0e/2)rho^{-s-1}sin(theta) is an exact integer test. (F-1)/rho is computed directly for z > e^{-14}, else as a mean of derivatives over [0,z]: enclosure correct, also for the coefficients. Negative scaled exponent = failure, so (4.1) is tested term by term.
* **Last cells z in [0,e^{-80}]: OK**, z is an interval parameter, Taylor expansion only in theta. (Lemma 4.1 needs only z > 0.)
* **Positivity test: OK.** Affine part minus beta I positive at the four corners, beta >= norm (row sums) of all other terms; convexity gives the whole rectangle; interval Cholesky is a valid test. H: lower bound > 0. Division of rectangles is exact in binary.
* **Covering: OK** (covering.py): cells rebuilt from the loops, 317 x 26 = 8242 and 768 of 968; adjacent, theta up to 3.25 > pi; middle region [-2.75,2.75] x [0,2.75] minus cells inside the discs of radius 0.3678 < 1/e or outside |p| = 2.7183 > e; 5 million test points, also on both sides of the three circles: none uncovered.

### Step 9 (11:00 PST). Section 7 (openness) and the Corollary

* **OK.** If s_n -> 7/5 and mu_n != 0 are nice reflectionless for s_n: normalize sup r^{-s_n}mu_n(B(x,r)) = 1, mu_n(B(0,1)) >= 1/2; weak limit nu, nu(closed unit ball) >= 1/2, nu(B(x,r)) <= r^s, reflectionless by [CI, Lemma lem:limit] with eps_n(T) = 0 (that lemma allows s_n -> s). Contradiction to (NR) for 7/5. Nothing special about 4/3 is used. eps_0 is not explicit.
* Corollary: the proof of [CI, thm:mp] uses only (NR) for the given s, 0 < s < d-1 and [MP, Theorem E]. OK.

### Step 10 (11:05 PST). Size of the margin (own matrix, not rigorous)

Smallest eigenvalue of the scaled matrix on grids of 0.25 to 1.2 million points per region (scan.py), and with 130 digits for u down to -100: x-end 2.2e-4 (at rho = 0.361, theta = 0.738), 0-end 5.2e-5 (at |p| = 1/e, theta = 2.64), infinity 9.3e-5 (at |p| = e, theta = 2.46), middle region (no scaling) 2.2e-6 (at (-2.1375,1.73), |p| = 2.75, where the entries themselves are small). Limits z -> 0: 1.8e-4 at 0, 1.5e-4 at infinity. verify_M (eval) gives the same values. No point with a nonpositive eigenvalue. The scaled H is >= 3.0e-3. The sentence in 6.4 "smallest eigenvalues about 1.6e-4" is true only for the limits (cosmetic, Fix 3). The widths of the intervals (<= 1.5e-8 near x, 1e-12 in the middle region) are far below the margin.

### Step 11 (11:08 PST). Negative control and exact conditions

* **The positivity test is not vacuous** (control.cpp): with M'-delta I in place of M' the 26 cells of the 0-end next to |p| = 1/e pass for delta = 5.15e-5 and fail for 5.25e-5, exactly in the cell theta in [2.625,2.75]; the true minimum is 5.2131e-5 at theta = 2.643 (own 60-digit value). In the middle region near (-2.14,1.73): pass for 1.8e-6, fail for 2.0e-6 (minimum over the cells, which reach |p| = 2.85).
* **conditions.py** (exact rational arithmetic, own): (H2), the exponents in (H1), (4.1) for each of the 305 terms, and "sum of the leading coefficients of F_b at x = n_0e/2 = 0.022275" hold.

### Step 12 (11:20 PST). A second rigorous program, written from (4.3) alone: also VERIFIED

indep_verify.cpp (own, 119 lines; no line taken from verify_M.cpp). Differences in method: Taylor model arithmetic (polynomial of degree 8 on the cell plus one remainder number) instead of derivatives on boxes; rounding to nearest, all rounding errors estimated and added to the remainder, so no use of the rounding mode; own formulas for the four coordinate systems; the quotients ((1+t)^a-1)/t by a power series with remainder; floating point Cholesky with a safety term instead of interval Cholesky; another partition: discs of radius e^{-7/8} = 0.417 about x and 0, |p| >= e^{3/4} = 2.117, and the cells of [-2.25,2.25] x [0,2.25].

| region | cells | cells after splitting | rectangles | failures | time |
|---|---|---|---|---|---|
| rho <= 0.417 | 2067 | 9601 | 9220 | 0 | 64 s |
| \|p\| <= 0.417 | 2067 | 3031 | 85970 | 0 | 26 s |
| \|p\| >= 2.117 | 2067 | 10425 | 59530 | 0 | 44 s |
| the rest | 452 | 14288 | 685273 | 0 | 87 s |

Checks of this program: its values agree with matrix_from_43.py at 32 points (2e-12); its Taylor models contain the 400-digit values at 240 points of 60 random cells (2640 tests), 9 of the cells being last cells z in [0,e^{-79}]. Options: g++ -O3 -march=native -ffp-contract=off -std=c++17 ; ./indep_verify cert_s1400.txt all

### Step 13 (11:28 PST). Stress test of condition (M)

majorant_test.py: 1.2 million random triples for each of four ranges of scales (moduli and close pairs with ratios up to e^3, e^7, e^14, e^28 = 10^12), corrected regions, one set of exponents (eta = 0.405, e_0 = 1.59, theta = 1.65, tau = 0.86). sup |G_2|/MM = 1.1, 5.0, 0.2 and sup |G_5|/MM = 0.6, 3.0, 0.2 in (I), (IIa), (IIb); no growth with the separation. So Lemma 2.1 is confirmed, also numerically.

### Step 14 (11:43 PST). Hardened run of verify_M.cpp: VERIFIED

Other compiler (clang 18, -O2 -ffp-model=strict, which respects changes of the rounding mode), allowance for exp, log, sqrt, sin, cos 2^{-44} in place of 2^{-50}, and 1e-6 subtracted in every positivity test (matrix and H). Result: "VERIFIED : cells 25494 (with splits 46086), subcells 1274234, depth 10, failures 0"; floating point flags: no invalid operation, no division by zero, no overflow; rounding mode still "upward" at the end. So M' >= 1e-6 I in the four regions of the text, and effects of the compiler or of the library cannot matter.

## 2. Fixes (exact text)

**Fix 1 (to be fixed, reduction_R9_S3.md, Section 1, definition of MM; known slip).** Replace the three conditions by
"(I) if |x_2| >= R/8 and |x_1| >= R/16; (IIa) if |x_2| >= R/8 and |x_1| < R/16; (IIb) if |x_2| < R/8."
In the proof of (2.1), (2.2), region (IIa), replace "one has modulus R_1 < R/8" by "one has modulus R_1 < R/16, so its distance from the two others is at least R/16". In Lemma 3.2 (I) replace "B(0,2R) minus B(0,R/8)" by "B(0,2R) minus B(0,R/16)". In Section 7, "Region (I)" and "(IIa)" are meant in this sense. Nothing else changes. Without the fix (2.1) is false as stated: for G_1 with |x| = R/8-0 and y close to x, |G_1| ~ |x-y|^{1-s'}, which is not bounded by MM in (IIa).

**Fix 2 (cosmetic, constructor_R_NR1.md, Lemma 2.1, bounds for HH).** After "exchange the roles." add: "If m_1/16 <= m_2 <= m_1/2, then |x-y| >= m_1/2, and the first bound gives |HH(x,y)|, |HH(y,x)| <= C m_1^{-s-1-e}; so the second bound holds for all m_2 <= m_1/2." (It is used in (IIa), where the ratio of the moduli can be up to 1/2.)

**Fix 3 (cosmetic, 6.4).** Replace the last sentence by: "The smallest eigenvalues (not rigorous, fine grid) are 2.2e-4 in the x-end, 5.2e-5 in the 0-end (at |p| = 1/e), 9.3e-5 at infinity (at |p| = e), and 2.2e-6 for the unscaled matrix M in the middle region (at |p| = 2.75); the limit matrices at 0 and at infinity have 1.8e-4 and 1.5e-4."

**Fix 4 (addition, end of 6.5).** "The compiler must not move floating point operations across a change of the rounding mode. To exclude an influence, the program was compiled a second time with another compiler in strict floating point mode, with the allowance for exp, log, sin, cos enlarged to 2^{-44} and with 1e-6 subtracted in every positivity test; the result is the same." (See Step 14; the second program of Step 12 does not use the rounding mode at all.)

## 3. The points that decide the validity (own derivations)

1. **Absolute convergence (Theorem R).** At the scale R = largest modulus the kernel has size R^{-A} times factors for close points. For three points at comparable distance from 0 the close pairs are paid by (3.1): R^{-b} int int D_r^2 dr/r dmu <= C R^{-b-kappa}m(R) = C R^{2s-A}m(R). At infinity m(R) <= R^s gives R^{3s-A}: one needs A > 3s. At 0 m(R) <= C_tR^t, t < 2, gives R^{t+2s-A}: one needs A < 2+2s and an origin of typical dimension. These two conditions are exactly (1.1); the weight |y|^{-e} is what moves A from s+s' < 4 above 3s = 4.2. Everything else in Section 3 of the reduction is of lower order. After this the integral of b over mu^3 is 0 by Fubini, without any limit procedure.
2. **Exact square (3.4).** X = P rho^{-s-1}: DX = rho^{-s-1}(I-(s+1)P^P^T), div_aX = kappa rho^{-s-1}. So the field term gives (kappa/2-1)rho^{-s-1}|grad U|^2+(s+1)rho^{-s-1}U_rho^2, and the potential term n_0rho^{-s-1}(u-u(x)) gives n_0rho^{-s-1}|grad U|^2-(s+1)n_0rho^{-s-2}U^U_rho. With n_0 = 1-kappa/2 the full gradient disappears, and one null Lagrangian completes the square (s+1)rho^{-s-1}(U_rho-n_0U^/rho)^2. This is why s' > 2 (extension without defect at t = 0) makes positivity a pointwise question. The numerical identity test in Step 6 confirms the final formula with all terms.
3. **Pointwise inequality.** 4x4 matrix in two variables; verified with a valid method (Step 8), run reproduced (Step 7), verified again by an independent rigorous program (Step 12), matrix and Taylor bounds confirmed with 160 to 400 digits (Steps 5, 7, 12), test not vacuous (Step 11).

**Order of the constants.** s = 7/5; s' = 2.59, e = 0.11, m = 1.54, i_0, j_0, eta's and the certificate; then sigma = 1.995, D = A/3 = 1.40333; tau = 0.86, exponent (r_1/r_2)^{0.405}, e_0 = 1.59, theta = 1.65 (G_5, x or y far); then t in (1.41,2), t != theta; gamma_0 >= 0.0021 (not used). eps_0 comes last, from compactness, not explicit.

## 4. A direct proof of (4.1) (own, makes Theorem R independent of lem:JN)

By (3.1) and Cauchy-Schwarz int_K int_{|x-z|<1}|x-z|^{-s}dmu(z)dmu(x) < infinity for compact K. Let f be Lipschitz with compact support and int f dmu = 0, g the cut-off in the definition [CI, (pairing)], x_0 a point with int_{|x_0-z|<1}|x_0-z|^{-s}dmu(z) < infinity. Now the double integral with g can be separated, by oddness it is int f(y) int K(x-y)g(x)dmu(x)dmu(y); in the second integral K(x-x_0) can be subtracted because int f dmu = 0. The sum is
<R(f mu),1> = int f(y) int [K(x-y)-K(x-x_0)]dmu(x)dmu(y) + (int f dmu) int K(x-x_0)g(x)dmu(x) = -int f V_{x_0} dmu, V_{x_0}(y) = int[K(y-x)-K(x_0-x)]dmu(x).
So int f V_{x_0}dmu = 0 for all f with int f dmu = 0, V_{x_0} is constant mu-almost everywhere, and V_{x_0}(y)-V_{x_0}(y') = 0 is (4.1) for almost all pairs. QED

## 5. What the result answers; novelty

**The question of the sheets.** N052(a) is Question 1.2(a) of Jaye and Nazarov: s not an integer, mu(B(x,r)) <= r^s, mu reflectionless; is mu = 0? The answer is yes for d = 3 and |s-7/5| < eps_0, in exactly the form of the source: no lower bound for mu, no boundedness of the operator on L^2(mu), no symmetry. N047 (maximum principle of Eiderman and Nazarov) follows for the same s, d = 3. Proof status: computer-assisted; the hand part is complete, the computer part is one inequality for a 4x4 matrix in two real variables. Still open: for d = 3 the s between 4/3+eta and 7/5-eps_0 and between 7/5+eps_0 and 2-eta' (none of the numbers is explicit; the constructors now extend the certificate to intervals of s); all non-integer s in (1,d-1) away from the known ranges for d >= 4 (this kernel needs 2 < s' < 4-s and an extension with s' < 4, so the text is for d = 3 only); integer s.

**Novelty and credit (short search, 30 December 2026).** The case 1 < s < d-1 is called open in Jaye-Nazarov-Reguera-Tolsa (arXiv 1602.02821), Jaye-Nazarov (arXiv 1309.6661, 1507.08329, 1604.02014) and Prat-Tolsa (arXiv 1502.01483); Tolsa's survey of 2026 (arXiv 2607.16457) lists the integer case as open. I found no paper that treats an s in the middle of (1,2) for d = 3. Tools to be credited: positive symmetrization over three points (Melnikov; Mateu-Prat-Verdera for 0 < s < 1), reflectionless measures (Jaye-Nazarov), the extension of Caffarelli-Silvestre, vector field identities of Pohozaev type for it (Ros-Oton-Serra, arXiv 1207.5986), null Lagrangians with a matrix inequality found by semidefinite optimization, interval arithmetic. New, as far as I can see: the combination, in particular the exact square (3.4) for s' > 2 and the weight |y|^{-e} with an origin of typical dimension.

**Not checked.** The proofs in [CI] were only read (Sections 3 to 7, no error found; the symbol k_l is positive on a grid for s = 1.4, 0 < kappa < 1.2), not audited again; [MP, Theorem E] for the Corollary; the hardware and the library functions beyond the tests above. 

