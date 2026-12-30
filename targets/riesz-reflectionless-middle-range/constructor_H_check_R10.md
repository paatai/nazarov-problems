Curated by Paata Ivanisvili

# Independent check of (R10), (R11), (R12) (constructor H)

Started Wednesday 30 December 2026, 09:28 PT; this version 09:31 PT. Own derivation and own program (code_H_check_R10/); R's programs were not opened before Section 3.

Notation: d = 3, K_s(v) = v|v|^{-s-1}, 2 < s' < 4-s, kappa = s'-s, n_0 = 1-kappa/2, a = s'-3, N = d+1+a = s'+1, dm = |y|^{-e}dmu, u = phi*m, phi(v) = |v|^{1-s'}/(s'-1), so -grad phi = K_{s'}.
U(y,t) = (s'-1)^{-1} int (|y-z|^2+t^2)^{(1-s')/2}dm(z), p = (y,t), x = e_1 = (1,0,0;0), P = p-x, rho = |P|, X = P rho^{-s-1}, W = U-c, c = U(x) = u(x).

## 1. (R10): correct
1. *First term.* int dmu(x) int K_s(y-x).(-grad u)(y)dm(y) = int (-grad u)(y).V_s[mu](y)dm(y) = 0.
2. *Potential terms.* For a general centre x put h_i(x;y) = |x|^{-s-1}h_i(Ry/|x|), R a rotation with Rx = |x|e_1. With dmu(x) = |x|^e dm(x) and an exchange of x and y the sum of the terms h_1(x;y)u(y)-h_0(x;y)u(x) is
   int int [|x|^e h_1(x;y)-|y|^e h_0(y;x)]u(y)dm(y)dm(x), so it vanishes if |y|^e h_0(y;x) = |x|^e h_1(x;y). For x = e_1 this is |y|^{e-s-1}h_0(y/|y|^2) = h_1(y), that is h_0(y) = |y|^{e-s-1}h_1(y/|y|^2). This is R's formula. For h_1 = n_0|y-x|^{-s-1}: h_0 = |y|^e h_1, because |y/|y|^2-x| = |y-x|/|y|.
3. *Degree.* -(s+s'+2e) = -A; A > 3s iff e > (2s-s')/2.
(Absolute convergence: S3's Theorem R; not checked here.)

## 2. (R11) and the volume form with weights: correct
*Extension.* div(t^a grad U) = 0 for t > 0, and -t^aU_t -> I m for t -> 0, I = pi^{3/2}Gamma((s'-2)/2)/Gamma((s'+1)/2) (0 < I < infinity because s' > 2). So for functions Psi on the half-space with sufficient decay
   I int Psi(y,0)dm(y) = int int t^a grad Psi.grad U dy dt.
*First term.* Psi = -X.grad U: grad Psi.grad U = -grad U.DX grad U-(1/2)X.grad|grad U|^2, DX = rho^{-s-1}(Id-(s+1)P^P^^T), t^{-a}div(t^aX) = (N-s-1)rho^{-s-1} = kappa rho^{-s-1}. Hence
   int int t^a rho^{-s-1}[(s+1)U_rho^2-n_0|grad U|^2]; the flux through t = 0 is t^{a+1}rho^{-s-1}|grad U|^2/2 -> 0.
*Potential terms.* Psi = h_1U-h_0c with any extension of h_1, h_0 to t > 0. With h_1 = n_0rho^{-s-1}+H:
(2.1)  I Q_x[m] = int int t^a { (s+1)rho^{-s-1}U_rho^2+H|grad U|^2+U grad h_1.grad U-c grad h_0.grad U } dy dt.
*e = 0, H = 0:* the integrand is (s+1)rho^{-s-1}[U_rho^2-n_0WU_rho/rho]. Moreover t^{-a}div(t^a rho^{-s-2}P^) = (kappa-2)rho^{-s-3} = -2n_0rho^{-s-3}, so
   int int t^a rho^{-s-2}WU_rho = n_0 int int t^a rho^{-s-3}W^2, and therefore
(2.2)  I Q_x[m] = (s+1) int int t^a rho^{-s-1}(U_rho-n_0W/rho)^2 dy dt.
   Boundary terms: rho^{kappa-2}W^2 -> 0 at rho -> 0 (W = O(rho) near x if m has a bounded density there) and at infinity (W -> -c, kappa < 2). QED
*Null space:* W homogeneous of degree n_0 about x. The proof needs only 0 < kappa < 2 and -1 < a < 1, i.e. d-1 < s' < d+1.

*Numerical test* (identity.py; three Gaussian charges with random signs, places and widths on the axis; left side: integral over R^3, right sides: over the half-space):
| s | s' | e | H | I Q_x, direct | (2.1) | (2.2) |
|---|---|---|---|---|---|---|
| 1.40 | 2.57 | 0 | 0 | 26.292648 | 26.292653 | 26.292626 |
| 1.40 | 2.20 | 0 | 0 | 23.785985 | 23.785578 | 23.785821 |
| 1.70 | 2.25 | 0 | 0 | 498.0422 | 497.9718 | 498.0228 |
| 1.40 | 2.57 | 0.125 | 0.3(1+|p|^2)^{-1.6} | 2.7278295 | 2.7278312 | - |
| 1.50 | 2.30 | 0.400 | 0.5(1+|p|^2)^{-1.5} | 39.466093 | 39.465966 | - |
(The last digits are limited by the slow decay at infinity.)

## 3. (R12): the matrix is correct (09:39 PT)
By (2.1) with W = U-c chi, the integrand of I Q_x is a quadratic form in (grad W, W, c), and t^{-a}div(t^a[F_aW^2+2F_bWc+F_cc^2]) may be added if the fluxes through t = 0, rho -> 0, p -> 0, p -> infinity vanish. For F = f(p)P or f(p)p the t-component is O(t), so the flux through t = 0 is O(t^{1+a}W^2) -> 0.
Exponents near the three points (N = s'+1), as in R's basis: at x: rho^{kappa+eta} for F_a ~ P rho^{-s-3+eta}, rho^{kappa-eta_1} for F_c ~ P rho^{-s-1-eta_1}: both -> 0 if eta > 0, eta_1 < kappa. At infinity: F_c ~ |p|^{-N+1-eta_2} gives |p|^{-eta_2}. At 0: F_c ~ p|p|^{2q_0-2} gives |p|^{2q_0+s'-1}; this needs 2q_0 > 1-s' (q_0 = e-s-1+m_0), true but only just in R's examples (0.08 for s = 1.4).
The derivatives in the directions orthogonal to x and P_perp enter only with the coefficient H, so H >= 0 is needed in addition to M >= 0.
*Numerical test of R's program* (lmi2.py, LMI2.assemble; check_R12b.py): 20 randomly chosen terms H, F_a, F_b, F_c with random coefficients, three random charges; h_0 computed from the definition h_0(y) = |y|^{e-s-1}h_1(y/|y|^2), not from R's closed formula:
| s | s' | e | I Q_x, direct | int int t^a(v^T M v+H|grad_ang W|^2) |
|---|---|---|---|---|
| 1.40 | 2.57 | 0.125 | 2.966876 | 2.966841 |
| 1.40 | 2.57 | 0.125 | 64.62786 | 64.61884 |
| 1.35 | 2.62 | 0.05 | 0.293487 | 0.293516 |
| 1.50 | 2.40 | 0.35 | 27.283759 | 27.283827 |
**So (R10), (R11) and the matrix of (R12) are confirmed.** (Terms with j < -1.6 at the origin were left out of the test, because their fluxes tend to 0 too slowly for this quadrature.)

## 4. Positivity (09:47 PT)
(a) *R's programme, repeated* (Pts3(h=0.35)): s = 1.35, s' = 2.62, e = 0.05, 160 unknowns: eps = 8.8e-4; s = 1.40, s' = 2.57, e = 0.125, 536 unknowns: eps = 4.0e-4.
**But the coefficients found are positive only on the range of the grid.** With the same scaling the smallest eigenvalue for rho = |p-x| = e^{-13}, e^{-16}, e^{-19}, e^{-22} is -0.0005, -0.004, -0.013, -0.037 (s = 1.35), i.e. it grows like rho^{-0.33}; for s = 1.40: 0 up to e^{-19}, -0.005 at e^{-25}. For |p| > e^{16} it is about -0.0006 (s = 1.35), -0.0002 (s = 1.40).
(Below rho = e^{-25} rounding errors dominate.) So the leading orders at x and at infinity must be imposed as separate conditions (limit matrices), before a rigorous verification.
(b) *One potential, measures in R^3 only* (single_spec.py; independent spectral Galerkin method with exact potentials, range e^{-5}..e^5 at 0, e^{-4.5} at x, l <= 7, modes 0, 1, 2, 4; H >= 0 with 27 functions; margin relative to a weighted L^2 form):
| s | s' | e | margin |
|---|---|---|---|
| 1.40 | 2.57 | 0.15 | +0.32 |
| 1.50 | 2.45 | 0.40 | +0.19 |
| 1.50 | 2.40 | 0.35, 0.50 | +0.16, +0.12 |
| 1.55 | 2.40 | 0.55 | +0.008 |
| 1.60 | 2.35 | 0.65 | -0.06 |
| 1.60 | 2.30 | 0.50 | -0.04 |
| 1.70 | 2.27 | 0.85 | -0.22 |
**So one potential reaches about s = 1.55 at most**, whatever the dependence of the coefficients on t. The exponents alone (condition at infinity s+1-e < (3/2)(s'-1), s' < 4-s, A < 6) would allow s < 1.8.

## 5. constructor_R_NR1.md (s = 7/5, d = 3) (10:40 PT)
Read completely (version of 10:20 PT). Sections 2 to 5 follow the derivation above; I checked in addition:
- (2.3), the antisymmetry of Phi, h_1-h_0 = O(rho^{-s}) for H = sum C_i rho^{-i}|p|^{-(m-i)} (H-H_0 = O(rho^{1-i_0}), i_0 = 1.6);
- (3.4): the null Lagrangian and its coefficient (N-s-3 = -2n_0); the fluxes delta^{kappa} at x and R^{kappa-2} at infinity;
- (4.2), (4.3), Lemma 4.1 and the step to condition (P) with h(x,z) ~ phi(x-z)|z|^{-e} > 0. No gap found. (Lemma 2.1 and [S3-R] were only read, not derived again.)
**The certificate cert_s1400.txt.** (a) Own evaluation of (4.3) from the definitions with 90 digits (cert_mp.py; no code of R): the coefficient condition for F_b holds exactly; smallest eigenvalue of the scaled matrix at 440 random points per region (log z down to -80 at the three ends):
2.3e-4 (x), 1.2e-4 (0), 1.2e-4 (infinity); in the middle region the unscaled matrix has the smallest eigenvalue 2.9e-6 > 0; H > 0 everywhere. (R: about 1.6e-4 for the scaled matrix on a fine grid; with my smaller values 1.2e-4 the statement "about" is still right.) With 40 digits the evaluation fails for log z < -70 (cancellation), as it must.
(b) R's verifier compiled and run again on another machine: regions x, 0, infinity: VERIFIED, the same numbers of cells and rectangles as in R's logs. The middle region finished later (before 10:53 PT): VERIFIED, 768 cells, 1078589 rectangles, 0 failures, as in R's log.
So warning (a) of Section 4 does not concern this certificate: the limit matrices are positive.
