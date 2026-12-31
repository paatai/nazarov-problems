Curated by Paata Ivanisvili

# N052(a), d = 3: no nonzero reflectionless measure for all s in (1,1.45]. An integrated (scalar) certificate (constructor R)

30 December 2026. Computer-assisted (interval arithmetic). Continues `constructor_R_NR1.md` ([NR1]) and `constructor_R_NR2.md` ([NR2]); kernel, notation and formulas (2.1)-(4.3) are those of [NR1]. The idea to replace the pointwise 4x4 inequality by scalar conditions and one integral is due to S3 (log, 30 December, 10:23); here it is used in a "flux form" that needs no division of a residual by a small function.

## 1. Result

> **Theorem 4 (computer-assisted).** There is eps_0 > 0 such that for every s with 1 < s < 1.45+eps_0 the only reflectionless measure mu >= 0 on R^3 with mu(B(x,r)) <= r^s for all x, r is mu = 0. (So also the maximum principle holds for these s, as in [NR2].)

1 < s <= 4/3: [CI, Theorem thm:zero]; 1.333 <= s <= 1.4: [NR2]; 1.4 <= s <= 1.43 and 1.43 <= s <= 1.45: the two certificates of this text; s slightly above 1.45: openness ([NR1, Section 7]).

## 2. The integrated criterion

Let the kernel, H, h_0, h_1, U, c = U(x), chi = (1+rho^2)^{-1/2}, W = U-c chi be as in [NR1, Sections 2 to 4], nu = s+1, P^ = P/rho. Let F_a, F_b be finite sums of vector fields Pf and pf, f = f(rho,|p|), such that the fluxes of F_aW^2 and F_bW through small half-spheres about x and 0 and through large half-spheres tend to 0 (exponents in 2.3), and F_c = 0. Then the integrand of gamma Q[m] in (4.3) is
(2.1)  A grad W.grad W+2W a.grad W+alpha W^2+2c b.grad W+2c beta W+gamma_c c^2,
A = H Id+nu rho^{-nu}P^P^^T,
a = -nu rho^{-nu}(n_0/rho)P^+(1/2)grad H+F_a,   alpha = nu rho^{-nu}n_0^2/rho^2+div_aF_a,
b = nu rho^{-nu}k_chi P^+H grad chi+(1/2)chi grad H-(1/2)grad q+F_b,   beta = -nu rho^{-nu}k_chi n_0/rho+(1/2)grad H.grad chi+div_aF_b,
gamma_c = nu rho^{-nu}k_chi^2+H|grad chi|^2+chi grad H.grad chi-grad q.grad chi,   q = h_0-n_0rho^{-nu}.
**2.1.** If H > 0, then A > 0 and A^{-1}v.w = (1/H)[v.w-(nu rho^{-nu}/(H+nu rho^{-nu}))(P^.v)(P^.w)]. Put
(2.2)  G = alpha-A^{-1}a.a,   t = beta-A^{-1}a.b,   lam = gamma_c-A^{-1}b.b-t^2/G.
Completing the squares, first in grad W and then in W, we see: if H > 0 and G > 0 at p, then the form (2.1) is >= lam(p)c^2 for all (grad W,W,c).
> **Theorem 5.** Let s, s', e, H satisfy the conditions of [NR1, Theorem 2] on the kernel ((H1), (H2), 2 < s' < 4-s, 3s < A < 2+2s). If H > 0 and G > 0 for all p = (a,b), b >= 0, p != (0,0), (1,0), if t^{a_0}lam is integrable over Omega and
(2.3)  E = int int lam(a,b) b^{s'-1}da db > 0  (half-plane b > 0),
then (NR) holds for this s in R^3.

*Proof.* lam depends only on a = p.e_1 and b = |p-a e_1|; the integral over Omega = R^3 x (0,infinity) with t^{a_0}dydt is a positive constant omega_0 times E. By [NR1, (3.4), (4.2)] (F_c = 0) gamma Q[m] = int t^{a_0}(2.1)dp >= c^2 omega_0E. So Q[m] >= gamma_0u(e_1)^2 with gamma_0 = omega_0E/gamma > 0, and the proof of [NR1, Theorem 2] (Section 5 there) applies. (More exactly: gamma Q[m] is the limit of the integrals of (2.1) over the part of Omega between small half-spheres about x and 0 and a large one, since the fluxes tend to 0; the integrand is >= lam c^2, and lam is integrable.) QED
**2.2. Remarks.** lam may be negative in parts of the half-plane. For fixed H and F_a the functional E is a concave quadratic functional of F_b (a least squares problem), and E is jointly concave in (H,F_a,F_b).
**2.3. Exponents** (the weighted area of a half-sphere of radius delta is ~ delta^{s'}; W = O(rho) at x, O(1) at 0, O(1/|p|) at infinity). At x: F_a = O(rho^{-s-2+eta/2}) is enough (flux rho^{s'-s+eta/2}); here F_a = O(rho^{-s-1.6}); F_b = O(rho^{-s-2+n_0+0.29}): flux rho^{s'-s-1+n_0+0.29} = rho^{kappa/2+0.29}. At 0: F_a = O(|p|^{-j_0-1}), F_b = O(|p|^{-j_d-1}): fluxes |p|^{s'-1-j_0}, |p|^{s'-1-j_d}. At infinity: F_a = O(|p|^{-m-1}), F_b = O(|p|^{-(N+m)/2-0.1}): fluxes |p|^{s'-3-m}, |p|^{(s'-3-m)/2-0.1}. The integrability of lam at the three ends is part of the verification (all exponents of rho^N lam, |p|^N lam are positive resp. negative).

## 3. The two certificates

| | s-interval J | s' | e | m | j_0 | E at the ends and in the middle (Python, not rigorous) | file |
|---|---|---|---|---|---|---|---|
| (a) | [1.40,1.43] | 2.56 | 0.17 | 1.52 | s-0.86 | 0.0087, 0.0079, 0.0071 | certE_1400_1430.txt |
| (b) | [1.4295,1.4505] | 2.545 | 0.18 | 1.521 | s-0.87 | 0.0033, 0.0027, 0.0022 | certE_1430_1450.txt |

i_0 = s+1/5. s', e, m are fixed on each interval. H is a sum of 10, F_a of 98 and F_b of 146 terms
(3.1)  w^{-(s-s_m)}(c_0+c_1tau) rho^l|p|^jG_0^{g/2}(|p|^2-1)^k,  w = rho|p|/G_0, G_0 = (1+|p|^2)/2, tau = (s-s_m)/h_m in [-1,1]
(times P or p for F_a, F_b), s_m the centre and h_m the half-length of J, rational exponents and coefficients. (The factor w^{-(s-s_m)} has the same purpose as in [NR2].)
**Conditions for all s in J.** (a) s' = 2.56 < 2.57 <= 4-s; A = s+2.9: A > 3s because s < 1.45, A < 2+2s; tau_1 = max(e+j_0,s+1-m) = s-0.52 <= 0.91 < min(1+e,A-2s) = min(1.17,2.9-s); s'-1+e = 1.73 > s; j_0 < s'-1; j_d = s+1-e-m = s-0.69 < s'-1. (b) s' = 2.545 < 2.5495 <= 4-s; A = s+2.905 > 3s because s < 1.4525; tau_1 = s-0.521 <= 0.9295 < min(1.18,2.905-s); s'-1+e = 1.725 > s; j_d = s-0.701 < s'-1. In both cases i_0 <= s+1, and |H-H_0| = O(rho^{1-i_0}) = O(rho^{-s}). (H is O(rho^{-i_0}) at x, O(|p|^{-j_0}) at 0, O(|p|^{-m}) at infinity.) So Theorem R of [S3-R] applies with sigma = (s+s')/2 < 2, D = A/3 in (s,(2+2s)/3).

## 4. The verification

Program `verify_E.cpp` (one file, C++, no libraries). The half-plane is divided **exactly** into four parts: rho <= 1/2; |p| <= 1/2; xi := rho+|p| >= 2; and 1 <= xi <= 2 with |eta| <= xi-1, eta := |p|-rho (since rho >= 1/2, |p| >= 1/2 there). In the first two parts the variables are u = log_2(2z), z = rho resp. |p|, and v = theta/pi (theta or pi-theta, 0 <= v <= 1/2), in the third z = 1/xi and eta = cos(theta), in the last zeta = xi-1 = 2^u, eta = zeta v. All cells have dyadic corners, so they fit together without overlap.
On a cell times J every function is represented by a Taylor model: a polynomial of order 7 in the plane variables and 2 in s with interval coefficients, plus a remainder bound; the polynomials of H, F_a, F_b, div_aF_a, div_aF_b come from the same jets as in `verify_S.cpp` ([NR2]). The term of order 2 in s comes from Taylor's formula with the remainder in integral form. So for fixed s the coefficients of all plane polynomials are numbers in the computed intervals that do not depend on the point of the plane, and the polynomials may be integrated term by term. G, t, lam are computed by arithmetic of Taylor models. A division by H, H+nu rho^{-nu} or G is carried out only if the model shows that the divisor is positive on the whole cell; so (i) H > 0 and (ii) G > 0 are proved on every cell; otherwise the cell is divided. Every function carries a power z^{e(s)} with an exact exponent, so the last cells z in (0,2^{-161}] are included. (Near x the terms nu rho^{-nu}n_0/rho cancel in G and t; the program uses the formulas after this cancellation, with kap = nu rho^{-nu}/(H+nu rho^{-nu}):
G = div_aF_a+kap[(n_0^2/rho^2)H+2(n_0/rho)a_r']-a_r'^2/(H+nu rho^{-nu})-b^2a_n^2/H, a' = a without its first term, etc.)
The polynomial of lam times the density of the measure is integrated exactly over the cell; near the axis the factor v^{s'-1} is integrated exactly against the powers of v. The integral over the last cells is bounded by z^{g}/g with the exact exponent g > 0. The point (1/2,0) (zeta < 2^{-6}) contributes at most sup|lam| times the volume.
**Result** (30 December, one processor; options `7 3 0.25 8 160 L nl 4e-8`: order 7 in the plane, order 3 for the second s-derivative, first cells 0.5 x 1/16 in (u,v), last cells z <= 2^{-161}, layer L of nl layers of J, tolerance 4e-8 per cell for the remainder; logs `logE_*.txt`):

| s-interval | evaluations | cells | failures | lower bound of E(s) for all s of the interval | time |
|---|---|---|---|---|---|
| [1.400,1.415] (a, layer 0 of 2) | 18248 | 14948 | 0 | 0.007774 | 57 s |
| [1.415,1.430] (a, layer 1 of 2) | 18252 | 14951 | 0 | 0.006997 | 56 s |
| [1.4295,1.4505] (b, one layer) | 19940 | 16215 | 0 | 0.001927 | 62 s |

(The intervals are enlarged by 10^{-9}.) So H > 0 and G > 0 at every point and E(s) > 0 for all s in [1.4,1.45].
**Checks** (not part of the proof): the values of H, G, lam and of the density of the measure agree with the generating Python program (`newt.py`, a different formula: Cholesky decomposition of the 3x3 block) at 24 random points of the four parts and three values of s to 1e-6 (relative; this is the rounding of the coefficients); the rigorous value of E agrees with the numerical quadrature of that program.

## 5. Proof of Theorem 4

By Sections 3 and 4 Theorem 5 applies for all s in [1.4,1.45]. With [CI] for s <= 4/3 and [NR2] for 4/3 <= s <= 7/5 we get (NR) for 1 < s <= 1.45, and the set of s with (NR) is open. QED

## 6. Limits of the method

With one weight |y|^{-e}|z|^{-e} and coefficients that do not depend on t the maximum of E (254 functions of this type, numerical, s' and e near the ends of their ranges) is 0.0174 (s = 1.40), 0.0116 (1.42), 0.0059 (1.44), 0.0021 (1.45), -0.0001 (1.455), -0.0021 (1.46). So this method ends near s = 1.455, a little later with more functions. For larger s one needs several weights (G, S3) or another kernel (type A).

## Changes against the audited text (`constructor_R_NR3.md`)

| Place | Change | Fix of the audit |
|---|---|---|
| Section 4 | reason why the plane polynomials may be integrated term by term | 4 |
| delivery note `MAIN_READY_R12.txt` | the md5 of `reduction_R9_S3.md` there belongs to an intermediate version; Sections 1 to 8.2 are the same in all versions (not changed in the note) | 6 |
| `ERRATA_R12.md` | right: the integral of abs(lam) is 0.156 to 0.163 for the two files | 6 |

No formula, no certificate and no program was changed. (30 December 2026, by the integrator.)
