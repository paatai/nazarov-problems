Curated by Paata Ivanisvili

# N045, positive pairs in fixed dimensions (statements T1, T2): blind reconstruction

Source: `blind_inputs/N045_fixed_d_blind_L1.md` (md5 b785accafd18da1cc181c510c8445d39), the 17 coefficient files in `blind_inputs/N045_fixed_d_forms/`, and in the repository `targets/riesz-null-forms-integer/constructor_A.md` ([A]) and `constructor_A4.md` ([A4]). No verifier, log or report of others was used. Level 1.

## Table of verdicts

| claim | verdict | level |
|---|---|---|
| T1, pairs (m,d_1(m)), m = 16,...,32: (A1), (A2), (A3) for all 17 forms | PROVED (computer-assisted: exact rational arithmetic for (A1), (C1)-(C3); ball arithmetic for (A3)) | 1 |
| T1, pairs (d_1(m)-m,d_1(m)) | PROVED (duality of [A4], extended to half-integer exponents: Lemma 4) | 1 |
| T2 (i), (ii) | PROVED from T1, Theorem 3 of [A] and the allowed fact for s <= 15 or d-s <= 15 | 1 |
| Consequences (N050 for 1 < n < d <= 64; N045 for non-integer s > 1, s < d <= 62) | PROVED from T2 and Theorem 2 of [A] (Theorem 2 itself not rechecked) | 1 |

## Main ideas

(A1) is an exact identity between Laurent polynomials in P^(1/2), Q^(1/2), R^(1/2), with c_B = 2(s-1). (A2) follows from two linear conditions on the coefficients: u+v <= H+k and sum_u beta(k,u,0) = 0 for each k. After expanding the powers of D/(PQ) the multipliers are finite sums of Im(conj(G_v)G_u) with Gamma quotients G_u (formula (2.9) of [A] holds for half-integer exponents). Positivity: for |(l+De-2)/2+i eta| large by the series in the inverse modulus, whose first 2K+1 orders cancel exactly; for the finitely many remaining l by Taylor polynomials with Cauchy remainders. The dual pairs follow from Theorem 8(b) of [A4]. T2 is bookkeeping with restriction and integration over fibres.

---

# 1. T2 from T1, and the consequences: PROVED (given T1)

[A] = `constructor_A.md`, [A4] = `constructor_A4.md`. Used: Theorem 3 of [A] (with erratum 1): (i) if (s,d') is positive and s < d < d', then (s,d) is positive; (ii) if (s',d') is positive, d < d' an integer, 1 <= j <= d'-d real, 1 < s'-j < d, then (s'-j,d) is positive; and the allowed fact (F15): (s,d), s > 1, is positive if s <= 15 or d-s <= 15.

**(i)** Let 1 < n < d be integers, m = min(n,d-n). If m <= 15 use (F15). Let 16 <= m <= 32 and d <= d_1 = d_1(m).
 *n = m.* (m,d_1) is positive by T1. If d < d_1, use Theorem 3(i).
 *d-n = m.* (d_1-m,d_1) is positive by T1. If d < d_1 put j = d_1-d >= 1; then (d_1-m)-j = d-m = n, 1 < n < d and j <= d_1-d, so (n,d) is positive by Theorem 3(ii).
If d <= 64, then m <= 32 and d_1(m) >= 64 for all m = 16,...,32 (table), so every pair 1 < n < d <= 64 is covered. ∎

**(ii)** Let 1 < s < d <= 62, s real. If s is an integer use (i). Otherwise let n' = ceil(s)+1, d' = d+2 <= 64 and j = n'-s in (1,2). Since ceil(s) <= d, 1 < n' <= d+1 < d', so (n',d') is positive by (i). Theorem 3(ii) with j <= 2 = d'-d and 1 < n'-j = s < d gives that (s,d) is positive. ∎

**Consequences.** By Theorem 2 of [A] for positive pairs: (iii) of that theorem gives N050 (0 < H^n(E) < infinity and R^n bounded on L^2(H^n|_E) imply that E is n-rectifiable) for all integers 1 < n < d <= 64; (ii) gives N045 (s not an integer, nu finite, non-atomic, H^s(supp nu) < infinity, R^s_nu bounded on L^2(nu) imply nu = 0) for all non-integer s > 1 and integers d with s < d <= 62. ∎ (Theorem 2 of [A] itself was not rechecked here.)

---

# 2. The forms: (A1), (A2), the multipliers, and the dual pairs

**2.0 Notation.** s = m, H = (m+1)/2 (an integer or a half-integer), L = sum beta(k,u,v)(D/(PQ))^k([u,v]-[v,u]), [u,v] = P^(u-H)Q^(v-H)R^(1-u-v), with u > v >= 0 in (1/2)Z. V(PQ) = V(C) = 0, C = P+Q-R, D = C^2-4PQ. All powers are powers of positive numbers. In all 17 files the following holds exactly (program `alg.py`, rational arithmetic):
 (C1) u+v <= H+k for every term; (C2) sum_u beta(k,u,0) = 0 for every k; (A1) with c_B = 2(s-1), as an identity between Laurent polynomials in P^(1/2), Q^(1/2), R^(1/2).
For the last point the factor (D/(PQ))^k is expanded with
 (D/(PQ))[u,v] = [u+1,v-1]+[u-1,v+1]+[u-1,v-1]-2[u,v]-2[u-1,v]-2[u,v-1], (2.1)
which gives L = sum_{u>v} b(u,v)([u,v]-[v,u]), v >= -K, u+v <= H+K, K = max k.

**2.1 Lemma 1 ((A2)).** *(C1) and (C2) imply (A2) for B = VL.*
Proof. By homogeneity B(P,Q,R) = (PQ)^(-s/2)beta(t,C_1), t = (1/2)log(P/Q), C_1 = C/(PQ)^(1/2) in [-2,2], beta(t,C) = B(e^t,e^(-t),R), R = 2cosh t-C, (t,C) not (0,2). For |t| >= 1: M is comparable to e^(|t|/2) and mu to e^(-|t|/2) (after scaling PQ = 1), so (A2) means |beta| <= Ce^(-|t|); for |t| <= 1: M is comparable to 1 and mu^2 to R, so (A2) means |beta| <= CR^(1-H). On the curve V = d/dt, D/(PQ) = C^2-4, hence
 beta = d/dt l(t,C), l = sum beta(k,u,v)(C^2-4)^k·2sinh((u-v)t)R^(1-u-v).
*|t| >= 1.* l is odd in t; let t > 0, w = e^(-t) <= 1/e. R = (1-Cw+w^2)/w and
 l = sum beta(k,u,v)(C^2-4)^k(w^(2v-1)-w^(2u-1))(1-Cw+w^2)^(1-u-v),
where |Cw|+w^2 < 0.88, so the last factor is an analytic function of w, uniformly in |C| <= 2. The exponents 2v-1, 2u-1 are integers, >= -1 resp. >= 0. The coefficient of w^(-1) is sum_k(C^2-4)^k sum_u beta(k,u,0) = 0 by (C2). So l = c(C)+O(w), an analytic function of w, and beta = -w dl/dw = O(w) = O(e^(-|t|)), uniformly in |C| <= 2 (also for complex C).
*|t| <= 1.* 2-C = R-(2cosh t-2) lies in [0,R] and t^2 <= 2cosh t-2 <= R. So |C^2-4| <= 4R, and d/dt[2sinh((u-v)t)R^(1-u-v)] = O(R^(1-u-v)+t^2R^(-u-v)) = O(R^(1-u-v)). Thus |beta| <= C sum R^(k+1-u-v) <= C'R^(1-H) by (C1), since R is bounded. ∎

**2.2 Lemma 2 (multipliers).** *Let De = d/2+1 > H+K. Then the functions b_l of (A3) are b^_l/(2pi) with, for tau != 0, eta = tau/2, x = (l-1)/2,*
 b^_l(tau) = 2pi^(d/2)tau F_l(eta), F_l(eta) = sum_{u>v} c(u,v)Im(conj(G_v)G_u), c(u,v) = b(u,v)Gamma(De-u-v)/Gamma(u+v-1), G_u = Gamma(x+u+i eta)/Gamma(x+De-u-i eta) (2.2)
*(1/Gamma = 0 at 0,-1,-2,...).*
Proof. This is (2.9) of [A] for real exponents; the proof there (Lemmas 2.3, 2.4) uses only: (a) beta(t,theta C) = O(e^(-|t|)) uniformly for complex |C| <= 2, theta < 1, so that the expansion beta = sum C^n beta_n(t) may be integrated term by term; this is 2.1 (for |t| <= 1 one has |R| >= 2-2theta). (b) Each beta_n is a finite sum of a_i e^(alpha_i t)(2cosh t)^(-nu_i), alpha_i, nu_i real, and is O(e^(-|t|)); the Beta integral and analytic continuation in the factor (2cosh t)^(-zeta) give its Fourier transform: the arguments (nu+zeta +- (alpha-i tau))/2 of the Gamma functions are not real for tau != 0, |Im zeta| < |tau|, so there are no poles, whether or not alpha_i, nu_i are integers. (c) (q)_n/Gamma(q+n) = 1/Gamma(q). (d) Funk-Hecke, Gauss' formula for the sum over n = l+2k with c-a-b = De-u-v > 0, Abel's theorem, and domination by (A2) (s-1 < d). None of these steps uses integrality. ∎
(Tested: direct two-dimensional quadrature for three kernels, with integer and half-integer u, v and k <= 2, orders 4 and 5, d = 7, 8, 9, l = 0, 1, 2, 5: relative differences <= 3e-7; `mult_test.py`.)

**2.3 Lemma 3 (criterion).** *Let (A1), (A2) hold. If F_l(eta) > 0 for all integers l >= 0 and all eta > 0, liminf_{eta->0} F_l(eta)/eta > 0 for all l, lim_{eta->0} eta F_l(eta) > 0 for l = 1, and F_l(eta) >= c_l eta^(-N_l) for eta >= 1, then (s,d) is positive.*
Proof. By 2.2 of [A], (A2) gives the representation in (A3) with b_l continuous, bounded and even. b^_l = 4pi^(d/2)eta F_l(eta) is even; the hypotheses give b_l >= c tau^2 near 0, b_1(0) > 0, positivity for tau != 0 and the power lower bound at infinity. ∎

**2.4 Lemma 4 (dual pairs).** *Let B = VL satisfy (A1), (C1), (C2), let (s,d) be positive with this kernel, s = m >= 2 an integer, s' = d-s > s. Then (s',d) is positive.*
Proof. This is Theorem 8(b) of [A4]; its proof uses the special form of L only in Lemma 6(ii) there: □^nB is a kernel of order s+2n with (A1), (A2) and first derivatives O(M^(-s-2n-1)mu^(-s-2n-1)). The proof of that lemma uses only that near |y-z| = 0 (M = 1) B is a finite sum of terms (P-Q)^aR^bg, near |x-y| = 0 a finite sum of terms (Q-R)^aP^bg, g smooth, a >= 0 an integer, with weight b+a/2 >= 1-H; b may be real. *Near |y-z| = 0:* D/(PQ) = ((P-Q)^2-2(P+Q)R+R^2)/(PQ) has weight 1, P^(u-H)Q^(v-H)-P^(v-H)Q^(u-H) = (P-Q)·smooth, and V((P-Q)R^b g) has weight >= b, because V R = P-Q; so the weights are >= k+1-u-v >= 1-H.
*Near |x-y| = 0:* use C = (Q-R)+P (weight 1/2), R = Q+(P-C) and Taylor's formula for (Q+(P-C))^(1-u-v): L is a finite sum of monomials C^iP^aQ^b, a+b+i = 1-2H, and of remainders of weight >= 1-H. V(C^iP^aQ^b) = (a-b)C^iP^aQ^b, and with the weight w = a+i/2, a-b = 2(w+H)-1. On P = e^(-2t)Q such a monomial is a multiple of C_1^i e^(-(2(w+H)-1)t), so by the calculation in 2.1 the monomials with 2(w+H)-1 < 0 cancel by (C2), those with 2(w+H)-1 = 0 are annihilated by V, and the others have w >= 1-H (2w is an integer or 2w+2H is, so 2(w+H)-1 >= 1). V does not lower weights. ∎
So the second half of T1 follows from the first half: d_1(m)-m > m for m <= 31, and for m = 32 both pairs are (32,64).

---

# 3. (A3) for the 17 forms

**3.0 Reduction.** By Section 2 it remains to verify the hypotheses of Lemma 3 for F_l(eta) = sum c(u,v)Im(conj(G_v)G_u). Put N = (l+De-2)/2, zeta = N+i eta = rho e^(i phi), a_u = u-(De-1)/2; then G_u = Gamma(zeta+a_u)/Gamma(conj(zeta)+1-a_u). Let A = max_u max(|a_u|,|1-a_u|) (20 <= A <= 79) and rho_a = kappa A, kappa = 3 for m = 16,...,19 and 4 for m >= 20. All computations use ball arithmetic (Arb through python-flint; rational input exact); every inequality is decided with the error balls.

**3.1 Region III: rho >= rho_a, all l (N >= (De-2)/2 treated as a continuous variable).** Stirling's formula with p-1 terms, beta_k = B_(2k)/(2k(2k-1)), |R_p(z)| <= |beta_p||z|^(1-2p)sec^(2p)(arg(z)/2) for |arg z| < pi, gives
 Gamma(zeta+a)/Gamma(zeta+1-b) = zeta^(a+b-1)exp(psi_a(1/zeta)-psi_(1-b)(1/zeta)+R_p(zeta+a)-R_p(zeta+1-b)),
 psi_a(z) = (1/z+a-1/2)log(1+az)-a+sum_(k<p)beta_k z^(2k-1)(1+az)^(1-2k), analytic for |z| < 1/|a|, with the Taylor coefficients (-1)^(n+1)B_(n+1)(a)/(n(n+1)), 1 <= n < 2p-1.
Let 𝒜_uv = exp(psi_(a_u)-psi_(1-a_v)) = sum_i alpha^uv_i z^i. Since conj(G_v)G_u = [Gamma(zeta+a_u)/Gamma(zeta+1-a_v)]·conj[Gamma(zeta+a_v)/Gamma(zeta+1-a_u)] and a_u+a_v-1 = u+v-De, with t = 1/rho, Im(z^i conj(z)^j) = -t^(i+j)sin((i-j)phi) and sin(p phi)/sin(phi) = U_(p-1)(cos phi):
 P(t,phi) := rho^(2De-2H+1)F/sin(phi) = -sum_(u,v)c(u,v)sum_(i>j)(alpha^uv_i alpha^vu_j-alpha^uv_j alpha^vu_i)t^(i+j+2(H+K-u-v)-2K-1)U_(i-j-1)(cos phi)+E. (3.1)
 (a) *Cancellation.* The powers t^n, n < 0, have coefficients that vanish identically: checked in exact rational arithmetic (for i+j+2(H+K-u-v) = n+2K+1 only one parity of 2(u+v) occurs, because i+j is odd; the common factor Gamma(De-w)/Gamma(w-1) is removed).
 (b) *Tail of the series* (total degree in t above M = 150 or 110). With r = 1/(1.4A) and S_uv = max_(|z|=r)|𝒜_uv| (64 arcs, closed form of psi), |alpha^uv_i| <= S_uv r^(-i), |U_(p-1)| <= p, so the terms with i+j > M' contribute at most S_uvS_vu(M'+1)(M'+2)x^(M'+1)/(1-x(1+2/(M'+1))), x = t/r <= 1.4/kappa, for each pair (u,v). After division by t^(2K+1) the bound increases with t.
 (c) *Stirling remainders.* They change the product 𝒜_uv(z)𝒜_vu(conj z) by the factor e^delta, |delta| <= 4eps, eps = max|R_p|; |arg| <= pi/2+arcsin((3/2-u_min)/(rho-2-A)) since Re(zeta+a_u) = x+u >= -1/2+u_min. The error E_1(eta) in F is an analytic odd function of eta; for eta >= 1, |E_1|/sin(phi) <= rho|E_1|; for eta < 1, |E_1(eta)|/sin(phi) <= rho max_(|eta'|=1)|E_1(eta')| by Schwarz' lemma, where zeta = N+i eta', conj(zeta) is replaced by N-i eta', and |zeta| >= rho-2. This bound decreases in rho. In all cases it is far below the bound in (b).
 (d) *Boxes.* {0 <= t <= 1/rho_a, cos(phi) >= t(De-2)/2} is covered by boxes; on each box P is bounded below by the value at the centre minus the sum of the absolute values of all other terms of its Taylor polynomial (all orders in t, order 10 in phi, remainder |d^q U_(p-1)(cos phi)/dphi^q| <= p(p-1)^q), minus the bounds of (b), (c).
Result: P > 0 on the whole region for all 17 forms (log_region3.txt). In particular (t = 0 included) F_l(eta) >= c sin(phi)rho^(2H-2De-1), c > 0, for rho >= rho_a, which is the power lower bound of Lemma 3.

**3.2 Region I: the finitely many l with N < rho_a, 0 <= eta <= (rho_a^2-N^2)^(1/2).** For each l the eta-interval is covered by intervals [e-h,e+h]. The Taylor polynomials of degree 63 at e of G_u are computed from Arb's Gamma function for the lowest u of each class (integers, half-integers) and the recursion G_(u+1) = (x+u+i eta)(x+De-u-1-i eta)G_u; they give the Taylor polynomial of F_l. Let F also denote the analytic extension (1/2i)sum c(u,v)(G*_vG_u-G*_uG_v), G*_v(eta) = conj(G_v(conj eta)). The poles of G_u, G*_u are the points +-i(x+u+j), j >= 0. On a circle |eta-e| = r_c with r_c <= 0.6·(distance to the nearest pole), covered by arcs of radius <= 0.6, |F| <= S := (1/2)max sum|c|(|G*_v||G_u|+|G*_u||G_v|); so the remainder is at most S(h/r_c)^64/(1-h/r_c), h <= r_c/8. F > 0 on the interval is then shown by the Taylor forms of the polynomial on subintervals.
*Near eta = 0* (first interval [0,h], centre 0). F_l is odd. If no x+u is an integer <= 0, F_l(eta)/eta > 0 is shown on [0,h]. Otherwise the functions i eta G_u, analytic near 0, are used and give eta^2F_l(eta).
 – l odd (then l <= 2K+1): eta F_l(eta) > 0 is shown on [0,h]; this includes l = 1.
 – l even: here lim eta F_l(eta) = b^_l(0)/(4pi^(d/2)) = 0 exactly. Indeed l(t,C) is odd in t and tends to c(C) as t -> +oo (2.1), so b^_l(0) = 2 int c(2w.w')P_l(w.w')dsigma(w'); the coefficient of w^0 in 2.1 is
 c(C) = -C sum_k(C^2-4)^k sum_u(1-u)beta(k,u,0)+sum_k(C^2-4)^k[sum_u beta(k,u,1/2)-beta(k,1/2,0)], (3.2)
 and (C3): sum_u beta(k,u,1/2) = beta(k,1/2,0) for every k holds exactly in all 17 files. So c is odd and b^_l(0) = 0 for even l. Then F_l(eta)/eta > 0 is shown on [0,h].

**3.3 Result.** All 17 forms pass completely (16 277 boxes in region III, 114 519 intervals in region I, no failure; log_region3.txt, log_region1.txt).

| pair (m,d_1) | rho_a | M | boxes III | l in region I | intervals I | lim eta F_1(eta), eta -> 0 | F_l > 0 for all l, eta |
|---|---|---|---|---|---|---|---|
| (16,300) | 237.00 | 150 | 907 | 0..326 | 22241 | 1.89e-265 | yes |
| (17,180) | 147.00 | 150 | 853 | 0..206 | 10121 | 1.03e-138 | yes |
| (18,124) | 105.00 | 150 | 1066 | 0..150 | 5226 | 5.53e-88 | yes |
| (19,104) | 90.00 | 150 | 838 | 0..130 | 3902 | 9.61e-69 | yes |
| (20,90) | 106.00 | 110 | 723 | 0..169 | 5870 | 2.39e-57 | yes |
| (21,82) | 98.00 | 110 | 1114 | 0..157 | 5131 | 1.6e-50 | yes |
| (22,77) | 93.00 | 110 | 763 | 0..149 | 4779 | 6.58e-46 | yes |
| (23,73) | 89.00 | 110 | 730 | 0..143 | 4454 | 8.17e-43 | yes |
| (24,70) | 86.00 | 110 | 717 | 0..139 | 4750 | 2.85e-40 | yes |
| (25,68) | 84.00 | 110 | 1377 | 0..136 | 4095 | 8.97e-39 | yes |
| (26,66) | 82.00 | 110 | 582 | 0..133 | 4259 | 1.41e-37 | yes |
| (27,65) | 81.00 | 110 | 655 | 0..131 | 3994 | 1.73e-36 | yes |
| (28,65) | 85.00 | 110 | 1227 | 0..139 | 7538 | 1.78e-36 | yes |
| (29,64) | 80.00 | 110 | 1063 | 0..130 | 3935 | 6.89e-36 | yes |
| (30,64) | 84.00 | 110 | 927 | 0..138 | 7209 | 1.29e-35 | yes |
| (31,64) | 84.00 | 110 | 1196 | 0..138 | 6907 | 3.7e-36 | yes |
| (32,64) | 88.00 | 110 | 1539 | 0..146 | 10108 | 6.34e-36 | yes |

(The limits are small only because the Gamma factors are not normalized; the enclosures are far away from 0.)
*Checks of the programs (not part of the proof):* the series (3.1) and the Taylor polynomials agree with the direct evaluation of (2.2) at 60 random points of 5 forms, and the Cauchy bounds hold for 30 x 64 Taylor coefficients (`crosscheck.py`); for (32,64) and (16,300) the multipliers were computed from the kernel B = VL itself by two-dimensional Gauss quadrature with 300 bits (`quad_real.py`): agreement with (2.2) to all printed digits for (l,tau) = (0,1.6), (1,0.4), (2,5), to 3e-9 for (3,12) and to 1e-3 for (6,20), where the grid is coarse.


So the hypotheses of Lemma 3 hold for all 17 forms, and the pairs (m,d_1(m)), m = 16,...,32, are positive. With Lemma 4 this proves T1. ∎
