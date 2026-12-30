Curated by Paata Ivanisvili

# N052(a), d = 3: no nonzero reflectionless measure for all s in (1,7/5]. One certificate, linear in s (constructor R)

30 December 2026. Computer-assisted (interval arithmetic). This text continues `constructor_R_NR1.md` (called [NR1]; MAIN_READY_R10.txt, checked by a hostile audit and a blind reconstruction; corrections in `ERRATA_R10.md`, repeated in Section 5 below). [S3-R] = `reduction_R9_S3.md`, [CI] = paper/reflectionless-cubic-identity.

## 1. Result

(NR) for s: the only measure mu >= 0 on R^3 with mu(B(x,r)) <= r^s for all x, r which is reflectionless for the s-Riesz transform is mu = 0.

> **Theorem 3 (computer-assisted).** There is eps_0 > 0 such that (NR) holds in R^3 for every s with 1 < s < 7/5+eps_0.

> **Corollary.** For these s there is C(s) with sup_{R^3}|R_s mu| <= C(s) sup_{supp mu}|R_s mu| for all mu = rho dx, rho >= 0 continuous with compact support ([CI], proof of Theorem thm:mp, which uses only (NR) for the given s).

**Which part comes from where.**
- 1 < s <= 4/3: [CI, Theorem thm:zero] (direct proof there; the same theorem gives 4/3 < s < 4/3+eta_3 with a number eta_3 > 0 from compactness that is not explicit; we do not use this part).
- 1.333 <= s <= 7/5: the certificate of this text (Sections 2, 3). So the two parts overlap exactly in [1.333,4/3], and no number eta is needed to join them.
- 7/5 < s < 7/5+eps_0: the set of all s in (1,2) with (NR) is open ([NR1, Section 7]; [CI], second part of the proof of Theorem thm:zero). eps_0 is not explicit.

## 2. The certificate: what is changed against [NR1]

The kernel, Theorem 2 of [NR1] (matrix inequality implies (NR)) and all formulas (2.1)-(4.3) of [NR1] are used without change, for each s separately. New is the choice of the functions.

**Parameters.** For all s in J = [1.333,1.4]: s' = 2.59, e = 0.11, m = 1.54 are **fixed** (they do not depend on s), also eta = eta_1 = 0.4, eta_2 = 0.2. Only i_0 = s+1/5 and j_0 = s-43/50 depend on s. So kappa = 2.59-s, n_0 = (s-0.59)/2, A = s+2.81.

**Functions.** Put sg = s-7/5 and w = rho|p|/G, G = (1+|p|^2)/2, rho = |p-x|. All functions of the certificate have the form
(2.1)  f(p;s) = w^{-sg} (c_0+c_1 tau) f*(p),  f* = rho^l|p|^jG^{g/2}(|p|^2-1)^k,  tau = (s-1.3665)/0.0335 in [-1,1],
with rational exponents l, j, g (multiples of 1/1000), k in {0,1,2} and rational coefficients c_0, c_1 (multiples of 10^{-9}) that do not depend on s: the coefficients are linear in s. File `cert_S_1333_1400.txt`. H is the sum of four such functions, f* = rho^{-i}|p|^{i-m}, i = 1.6, 1.4, 1.2, 1; F_a, F_b, F_c are sums of 305 terms Pf and pf (P = p-x). The list of exponents at s = 7/5 is that of [NR1]; the coefficients are new, also for s = 7/5.
*Reason for the factor w^{-sg}.* The map p -> p/|p|^2 changes rho, |p|, G into rho/|p|, 1/|p|, G/|p|^2, hence w into w/|p|. So
H_0(p;s) = |p|^{e-s-1}H(p/|p|^2;s) = w^{-sg}|p|^{e-12/5}H*(p/|p|^2;tau), H = w^{-sg}H*,
has the same factor. Therefore w^{sg}M(p;s) depends on s only polynomially, except for the factor (|p|/G)^{sg} at the terms that come from rho^{-s-1} (the square (s+1)rho^{-s-1}(...)^2 and n_0(1-|p|^e)rho^{-s-1}). Near x, w ~ rho, so f has the exponent l-sg of rho and all relations between the orders at x are those of s = 7/5; the same holds at 0 (w ~ 2|p|) and at infinity (w -> 2).

**The conditions of [NR1, Theorem 2] and of [S3-R, Theorem R] for every s in J.**
- 2 < s' = 2.59 < 2.6 <= 4-s. sigma = (s+s')/2 = (s+2.59)/2 in [1.9615,1.995], so s < sigma < 2. D = A/3 = (s+2.81)/3: D > s because s < 1.405; D < (2+2s)/3 because s > 0.81. (These are all conditions of Theorem R on the numbers.)
- (H1): i_0 = s+1/5 <= s+1, j_0 = s-0.86 in [0.473,0.54]; |H-H_0| <= C|y-e_1|^{1-i_0} <= C|y-e_1|^{-s}; H > 0 is part of the verification. (H2): tau_1 = max(e+j_0,s+1-m) = max(s-0.75,s-0.54) = s-0.54 <= 0.86, and min(1+e,A-2s) = min(1.11,2.81-s) = 1.11; s'-1+e = 1.7 > s.
- (4.1): j_d = s+1-e-m = s-0.65 < s'-1 = 1.59, j_0 < s'-1, c_z = -2j_d-2+j_0 = -s-1.56 > -N = -3.59, eta_1 = 0.4 < kappa. The orders of the 305 terms at x, 0 and infinity: the program checks for all s in J that every scaled exponent is identically 0 or positive.
- The coefficients of the terms p rho^{-s-1}|p|^jG^{g/2} in F_b must have the sum n_0(s)e/2 for every s. This is linear in s, so it is two exact conditions (for the sums of the c_0 and of the c_1); the program checks them in integer arithmetic.

## 3. The verification for all s in J

Program `verify_S.cpp` (one file, C++, no libraries). The matrix M(p;s) of (4.3) is multiplied by w^{sg} > 0 and scaled as in [NR1, 6.2]; the four regions are the same. s is an interval variable: on a box (cell in the plane) x [s_0-h,s_0+h] every entry is written as
F = P_0+R_0+(s-s_0)(P_1+R_1)+(s-s_0)^2(P_2+R_2).
P_0, P_1: Taylor polynomials of order 8 in the two plane variables of F and d_sF at s = s_0. P_2: Taylor polynomial of order 4 of (1/2)d_s^2F, with interval coefficients that are valid for all s in [s_0-h,s_0+h] (Taylor's formula in s with Lagrange remainder of order 2). R_i: Lagrange remainders in the plane variables, from interval enclosures of the next Taylor coefficients on the whole cell. A box with too large remainders is divided, in the plane or in s. Then the box is subdivided adaptively in the three variables; on each part let A be the affine part and beta a bound for the row sums of all other terms: if A-beta Id is positive definite at the 8 corners (interval Cholesky), then F-matrix > 0 on the part. H > 0 in the same way. The derivatives of F_a, F_b, F_c are obtained by differentiating Taylor polynomials that are computed with one order more. In the last cells (z in [0,e^{-80}]) z^g, g > 0, and its derivatives with respect to log z and s are enclosed by their suprema. As in [NR1]: directed rounding (mode "upward"); exp, log, sqrt, sin, cos are widened by 2^{-50}.
**Result** (30 December, one processor, together with other jobs; options `8 0.125 0.0625 80 0 1 1`: order 8, half-widths of the first cells, last cell at e^{-80}, one layer for the whole interval J, which is enlarged by 10^{-9}; logs `log_S_1333_1400_*.txt`):

| region | cells | cells after all divisions (plane and s) | boxes with a Cholesky test | failures | time |
|---|---|---|---|---|---|
| rho <= 1/e_E (x-end) | 8242 | 16982 | 34597 | 0 | 3 min |
| \|p\| <= 1/e_E (0-end) | 8242 | 29898 | 549313 | 0 | 5 min |
| \|p\| >= e_E (infinity) | 8242 | 25294 | 372241 | 0 | 5 min |
| the rest (contained in [-2.75,2.75] x [0,2.75]) | 768 | 140618 | 17436964 | 0 | 34 min |

(e_E = 2.718...) So for all s in J: H(p;s) > 0, and M(p;s) is positive definite for all p != 0, x; the scaled matrices are positive definite including the limits at x, 0 and infinity.
**Checks** (not part of the proof). (a) `check_arb_S.py`: direct evaluation of (4.3) from the definitions in 300-bit ball arithmetic at 160 random points (p,s), s in J, log z down to -30: all 1760 entries lie in the intervals of the program; largest width 8.5e-8. (b) `verify_S_tests.cpp`: 160 random boxes with the full half-length h = 0.0335 in s, orders 1, 3, 8: 42240 values computed directly at points of the box, all inside polynomial +- remainder; largest ratio error/bound 0.998. (c) For s = 7/5 and the certificate of [NR1] a first version of this program and `verify_M.cpp`, which treat F_a, F_b, F_c in different ways, gave the same values for all entries at 48 random points. (d) Smallest eigenvalue on a fine grid (Python, about 12000 points, not rigorous) at s = 1.333, 1.34975, 1.3665, 1.38325, 1.4: 1.56e-4, 1.71e-4, 1.68e-4, 1.70e-4, 1.41e-4 (scaling of the generating program).

## 4. Proof of Theorem 3

For s in J the hypotheses of [NR1, Theorem 2] hold by Sections 2 and 3, so (NR) holds for s. For 1 < s <= 4/3 it holds by [CI, Theorem thm:zero]. The union is (1,7/5]. The set of all s with (NR) is open, so it contains [7/5,7/5+eps_0) for some eps_0 > 0. QED

## 5. Corrections to [NR1] and [S3-R] that are used here

1. (Needed.) In the definition of the majorant MM of [S3-R] the regions are (I) |x_2| >= R/8 and |x_1| >= R/16; (IIa) |x_2| >= R/8 and |x_1| < R/16; (IIb) |x_2| < R/8. In the proof of (2.1), (2.2) there, region (IIa): "one has modulus R_1 < R/16, so its distance from the two others is at least R/16"; in Lemma 3.2 (I): "B(0,2R) minus B(0,R/16)". (Corrected in the present version of [S3-R].)
2. In [NR1, Lemma 2.1], bounds for HH, add: if m_1/16 <= m_2 <= m_1/2, then |x-y| >= m_1/2, and the first bound gives |HH(x,y)|, |HH(y,x)| <= C m_1^{-s-1-e}; so the second bound holds for all m_2 <= m_1/2.
3. The smallest eigenvalues in [NR1, 6.4] are (not rigorous) 2.2e-4 in the x-end, 5.2e-5 in the 0-end (at |p| = 1/e), 9.3e-5 at infinity (at |p| = e), 2.2e-6 for the unscaled matrix in the middle region (at |p| = 2.75); limits at 0 and infinity 1.8e-4 and 1.5e-4. For the certificate of this text the numbers have the same size.
4. The compiler must not move floating point operations across a change of the rounding mode; the calls of exp, log, sqrt, sin, cos use volatile variables for this reason. For [NR1] two independent programs (of the auditor, without use of the rounding mode, and of the blind reader) gave the same result.
5. (Blind reader.) e+j_0 < s+1 is needed for the decay of h_0 at infinity; it follows from (H2): e+j_0 <= tau_1 < A-2s < 2 < s+1. Here e+j_0 = s-0.75.
