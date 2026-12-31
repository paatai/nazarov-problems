Curated by Paata Ivanisvili

# N052(a), d = 3: a certificate with one mode in t, s beyond 1.45 (constructor R)

30 December 2026. Computer-assisted (interval arithmetic). Continues `constructor_R_NR1.md`, `NR2`, `NR3` ([NR1] to [NR3]). The use of modes in w = t^2/r^2 is due to S3 (log 30 December, 12:05; `reduction_R9_S3.md`, Proposition 8.2); here it is written in the flux form of [NR3].

## 1. Result

> **Theorem 6 (computer-assisted).** (NR) holds in R^3 for all s in J = [1.45,1.471]. With [CI], [NR2], [NR3]: for all 1 < s < 1.471+eps_0 with some eps_0 > 0.

## 2. The criterion with one mode

Notation of [NR3, Section 2]: A, a, alpha, b, beta, gamma_c, q, G, lam (F_c = 0). Let p_1 = p.e_1, r = |p-p_1e_1| (so r^2 = |y_perp|^2+t^2), w = t^2/r^2 in [0,1], b_0 = (s'-4)/2,
J_1(w) = (b_0+2)w-(b_0+1), j_1 := -J_1(0) = (s'-2)/2, n_1 = (s'-2)/(s'+2), lam_1 = 2s'.
r^2J_1(w) = t^2-(b_0+1)|y_perp|^2 is annihilated by Delta_a (Delta_a t^2 = 2(s'-2), Delta_a|y_perp|^2 = 4). For fixed (p_1,r) let d sigma be the probability measure on the half-sphere {(y_perp,t) in R^2 x (0,oo): |y_perp|^2+t^2 = r^2} with density proportional to t^{a_0}; in the variable w it is (b_0+1)w^{b_0}dw times the uniform measure of the angle of y_perp. Then int J_1 d sigma = 0, int J_1^2 d sigma = n_1, and J_1 is an eigenfunction of the tangential part of Delta_a with the eigenvalue -lam_1/r^2.
**Projections.** For a function W on Omega let W_0 = int W d sigma, W_1 = n_1^{-1} int WJ_1 d sigma (functions of (p_1,r)). For coefficient functions that depend on (p_1,r) only:
(2.1)  int (A grad W.grad W+2W a.grad W+alpha W^2)d sigma >= [A grad W_0.grad W_0+2W_0a.grad W_0+alpha W_0^2]+n_1[A grad W_1.grad W_1+2W_1a.grad W_1+(alpha+lam_1H/r^2)W_1^2],
if H > 0 and G = alpha-A^{-1}a.a >= 0. (Write the integrand as A Y.Y+H|grad_tau W|^2+G W^2, Y = grad'W+A^{-1}aW, grad' = gradient in (p_1,r), grad_tau = tangential gradient; Y depends linearly on W, so Bessel's inequality for the orthogonal functions 1, J_1 applies to A Y.Y and to G W^2, and int |grad_tau W|^2d sigma >= n_1(lam_1/r^2)W_1^2. For the last inequality put the derivative on J_1: as J_1 is a function of t^2, t^{a_0}d_tJ_1 = O(t^{1+a_0}) -> 0 for t -> 0, so int grad_tau W.grad_tau J_1 d sigma = (lam_1/r^2) int WJ_1 d sigma without a boundary term (t^{a_0}d_tW itself does not vanish on supp m), and the inequality follows from the Cauchy-Schwarz inequality. The same partial integration gives the term lam_1gW_1/r^2 in (2.2).)
**The multiplier.** Let g = r^2 ghat with ghat = ghat(rho,|p|), and g~ = j_1g+gJ_1(w). g~ = 0 for t = 0. So by [NR1, (3.2)] int t^{a_0}grad g~.grad U dp = gamma int g~(y,0)dm = 0 (the fluxes at x, 0, infinity tend to 0 for the exponents below). Since U = W+c chi and chi does not depend on w, the average over d sigma is
(2.2)  0 = int [ j_1 grad g.(grad W_0+c grad chi)+n_1(grad g.grad W_1+lam_1gW_1/r^2) ] r^{s'-1}dp_1dr.
**Null Lagrangians.** For fields F_a, F_b as in [NR3] and one more field F of the same kind: int div_a[F_aW^2+2c F_bW]t^{a_0}dp = 0 and int div_a[F W_1]r^{s'-1}dp_1dr = 0 (W_1 = 0 for r = 0; div_a on functions of (p_1,r) is the divergence with the weight r^{s'-1}).
**The densities.** Put b^ = b+(1/2)j_1grad g, gamma^ = gamma_c+j_1grad g.grad chi, t_0 = beta-A^{-1}a.b^,
b_1 = F,  beta_1 = div_aF-(1/2)(Delta_a g-lam_1g/r^2) = div_aF-(1/2)r^2[Delta_a ghat+4(ghat_rho/rho+ghat_{|p|}/|p|)]  (because Delta_a r^2 = 2s' = lam_1 and p_perp.P = p_perp.p = r^2),
G_1 = G+lam_1H/r^2,  t_1 = beta_1-A^{-1}a.b_1,
(2.3)  lam^ = gamma^-A^{-1}b^.b^-t_0^2/G-n_1[A^{-1}b_1.b_1+t_1^2/G_1].
(In (2.2) the term n_1c grad g.grad W_1 is written as 2c(1/2)grad g.grad W_1; adding the null Lagrangian of a field F-(1/2)grad g gives b_1 = F and beta_1.)
> **Theorem 7.** Let s, s', e, H satisfy the conditions of [NR1, Theorem 2] on the kernel. If H > 0 and G > 0 for all p != 0, x in the closed half-plane, if lam^ is integrable with the weight r^{s'-1}, and E := int int lam^ r^{s'-1}dp_1dr > 0, then (NR) holds for this s in R^3.

*Proof.* As for [NR3, Theorem 5]: gamma Q[m] = omega int int {average over d sigma of the form (2.1) of [NR3]} r^{s'-1}dp_1dr. Insert (2.1), add c times (2.2) and the null Lagrangians, and complete the squares for the two pairs (grad W_0,W_0) and (grad W_1,W_1), which are now independent. The result is >= c^2 omega E. QED

*Remark.* t_1^2/G_1 = r^2t_1^2/(r^2G+lam_1H) <= t_1^2/G. The program uses the last, simpler bound in some cells near the axis with very small rho.

## 3. The certificate

J = [1.45,1.471], s_m = 1.4605, h_m = 0.0105; s' = 2.523, e = 0.2155, m = 1.493 (fixed), i_0 = s+1/5, j_0 = s-0.7605. H is a sum of 16, F_a of 98, F_b of 146, ghat of 48 and F of 96 terms of the form [NR3, (3.1)] (coefficients linear in s, factor w^{-(s-s_m)}); file `certK_1450_1471.txt` (types H, A, B, G, F; exponents times 10^5). Numerical values of E at the ends and in the middle: 0.0039, 0.0031, 0.0023. (At infinity the integrand decays only like |p|^{-0.074}: grad q gives the exponent 2(s+1-e-j_0)-m+2-N = 0.074. A quadrature must go to about |p| = e^{120}.)
**Conditions for s in J.** 2 < s' = 2.523 < 2.529 <= 4-s; A = s+2.954 > 3s because s < 1.477, A < 2+2s; tau_1 = max(e+j_0,s+1-m) = s-0.493 <= 0.978 < min(1+e,A-2s) = min(1.2155,2.954-s); s'-1+e = 1.7385 > s; j_0 < s'-1; j_d = s+1-e-m = s-0.7085 < s'-1; |H-H_0| = O(rho^{1-i_0}). So Theorem R of [S3-R] applies with sigma = (s+s')/2 < 2, D = A/3.
**Exponents.** At x: F_a = O(rho^{-s-1.6}), F_b = O(rho^{-s-2+n_0+0.29}) as in [NR3, 2.3]; g = r^2ghat = O(rho^{0.8-s}), F = O(rho^{-s-1}), W_1 = O(rho): the fluxes of g~grad U and of F W_1 are O(rho^{s'+0.8-s}) and O(rho^{s'-s}). At 0: F_a = O(|p|^{-j_0-1}), F_b = O(|p|^{-j_d-1}), g = O(|p|^{-0.4}), F = O(|p|^{-1.6}): all fluxes are O(|p|^{s'-1.8}). At infinity: F_a = O(|p|^{-m-1}), F_b = O(|p|^{-(N+m)/2-0.1}), g = O(|p|^{1-(N+m)/2-0.1}), F = O(|p|^{-(N+m)/2-0.1}), W = O(1/|p|), grad U = O(|p|^{-s'}): the fluxes tend to 0. The integrability of lam^ is part of the verification (positive exponents in all last cells).

## 4. The verification

Program `verify_E2.cpp` (`verify_E.cpp` of [NR3] with the additional terms; without terms of type F, G it is the same computation). **Result** (30 December, one processor, options `7 3 0.25 8 160 L 2 1e-7`, two layers of J; logs `logK_0.txt`, `logK_1.txt`):

| s-interval | evaluations | cells | failures | lower bound of E(s) for all s of the interval | time |
|---|---|---|---|---|---|
| [1.45,1.4605] | 19850 | 16146 | 0 | 0.001978 | 101 s |
| [1.4605,1.471] | 18366 | 15034 | 0 | 0.001225 | 94 s |

(The intervals are enlarged by 10^{-9}; the error of the integral is about 6.5e-4, mostly from the last cells and the s-dependence.) So H > 0, G > 0 everywhere and E(s) > 0 for all s in J. (For the integration of the plane polynomials see the remark in [NR3, Section 4]: The term of order 2 in s comes from Taylor's formula with the remainder in integral form. So for fixed s the coefficients of all plane polynomials are numbers in the computed intervals that do not depend on the point of the plane, and the polynomials may be integrated term by term.)
**Addition (hostile audit, by-product).** The same functions satisfy H > 0, G > 0, E(s) >= 0.0012 also for all s in [1.470,1.477] (certificate rewritten for the centre 1.4735, `code_audit_R1213/certK_1470_1477.txt`, 0 failures; second program of the auditor: E(s) >= 0.0018). The conditions of Theorem R hold for s < 1.477. Hence (NR) holds for all 1 < s < 1.477. (The blind reader verified the certificate for s in [1.45,1.471525].)
**Checks** (not part of the proof): the density lam^ agrees with the generating Python program (`modeK.py`: 3x3 Cholesky decompositions for both fields, another formula for grad g and Delta_a g) at 24 random points to 1e-6.

## 5. Proof of Theorem 6

Theorem 7 with Sections 3 and 4; openness as in [NR1, Section 7]. QED

## Changes against the audited text (`constructor_R_NR4.md`)

| Place | Change | Fix of the audit |
|---|---|---|
| Section 2, first paragraph | half-sphere in place of quarter-sphere | 1 |
| after (2.1) | reason for the last inequality, without a boundary term | 2 |
| Section 3 | numerical values of E corrected (the old ones came from a quadrature that stopped too early) | 3 |
| Section 4 | reason for the integration term by term | 4 |
| Section 4, end | by-product: all s < 1.477 | 5 |

No formula, no certificate and no program was changed. (30 December 2026, by the integrator.)
