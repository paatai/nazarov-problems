Curated by Paata Ivanisvili

# N052(a), d = 3: no nonzero reflectionless measure for s near 7/5. A local certificate and its rigorous verification (constructor R)

30 December 2026. Computer-assisted (interval arithmetic). [S3-R] = `reduction_R9_S3.md` in this folder (Theorem R there: a certificate with three points and an origin implies (NR)). Data and programs: folder `code_R_certificate/` (certificate `cert_s1400.txt`, verifier `verify_M.cpp`, logs `log_s1400_*.txt`).

## 1. Results

K(v) = v|v|^{-s-1}. A measure mu >= 0 on R^3 with mu(B(x,r)) <= r^s for all x, r, which is reflectionless for the s-Riesz transform, is called *nice reflectionless*. (NR) for s: the only nice reflectionless measure is 0. Known before for d = 3: 1 < s < 4/3+eta and 2-eta < s < 2, eta > 0 not explicit.

> **Theorem 1 (computer-assisted).** There is eps_0 > 0 such that (NR) holds in R^3 for all s with |s-7/5| < eps_0.

> **Corollary.** For these s there is C with sup|R_s mu| <= C sup_{supp mu}|R_s mu| (suprema of |int K(x-y)dmu(y)| over R^3 and over supp mu) for all mu = rho dx, rho >= 0 continuous with compact support in R^3.

(The proof of the maximum principle in [CI] uses only (NR) for the given s in (1,d-1); [CI] = paper/reflectionless-cubic-identity, Theorems thm:mp and thm:zero.)

> **Theorem 2 (a pointwise matrix inequality implies (NR)).** Let 1 < s < 2, 2 < s' < 4-s, e > 0, 3s < A := s+s'+2e < 2+2s, let H satisfy (H1), (H2) of Section 2, let F_a, F_b, F_c satisfy (4.1), and let M(p) be the matrix of (4.3). If H(p) > 0 and M(p) is positive definite for every p = (a,b), b >= 0, p != (0,0), (1,0), then (NR) holds for this s in R^3.

Theorem 2 is proved in Sections 2 to 5 (it uses [S3-R, Theorem R]). For s = 7/5 the functions are given in the file `cert_s1400.txt`, and the inequality is verified in Section 6.

**Idea.** For x, y, z in E = supp mu one integrates a kernel b(x;y,z), homogeneous of degree -A about a fixed point 0 of E, whose integral over E^3 is 0 (stationarity and antisymmetry), but which is positive definite in (y,z) for every x. All integrals converge absolutely because 3s < A < 2+2s. For s' > 2 the positivity is a *local* question: the potential of the kernel |v|^{1-s'} has the usual extension to a half-space, without weight in 0 the quadratic form is an exact square ((3.4)), and with the weight |y|^{-e} (which is needed for A > 3s) positivity follows from a 4x4 matrix inequality in two real variables.

## 2. The three-point kernel

Parameters: kappa = s'-s, n_0 = 1-kappa/2, N = s'+1, phi(v) = |v|^{1-s'}/(s'-1), K'(v) = v|v|^{-s'-1} = -grad phi. Since 0 < s'-s < 4-2s < 2, we have 0 < n_0 < 1. e_1 = (1,0,0).

Let H be a function of (|y-e_1|,|y|) and
(2.1)  h_1(y) = n_0|y-e_1|^{-s-1}+H(y),  h_0(y) = |y|^{e-s-1}h_1(y/|y|^2).
As |y/|y|^2-e_1| = |y-e_1|/|y|, h_0(y) = n_0|y|^e|y-e_1|^{-s-1}+H_0(y), H_0(y) = |y|^{e-s-1}H(y/|y|^2).
For x != 0 let R_x be a rotation with R_x e_1 = x/|x| and
(2.2)  HH(x,y) = |x|^{-s-1}|y|^{-e}h_1(y'),  y' = R_x^{-1}y/|x|.
h_1(y') depends only on |y|/|x| and |x-y|/|x|. From |x'| = 1/|y'| and |x'-e_1| = |y'-e_1|/|y'| for x' = R_y^{-1}x/|y| one gets
(2.3)  HH(y,x) = |x|^{-s-1}|y|^{-e}h_0(y').
**The kernel.** b = Sym_{y,z}(G_2+G_5) with
G_2(x;y,z) = (1/2)K'(y-z)|y|^{-e}|z|^{-e}.[K(y-x)-K(z-x)],  G_5(x;y,z) = Phi(x,y;z) = {HH(x,y)phi(y-z)-HH(y,x)phi(x-z)}|z|^{-e}.
Here Phi(y,x;z) = -Phi(x,y;z), so b has the form required in [S3-R] (terms of type G_2 and G_5). b is homogeneous of degree -A about 0 and invariant under rotations. For x = e_1, rho in C_c(R^3 minus {0,e_1}) and dm = |y|^{-e}rho(y)dy, u = phi*m,
(2.4)  int int b(e_1;y,z)rho(y)rho(z)dydz = Q[m] := int {-K(y-e_1).grad u(y)+h_1(y)u(y)-h_0(y)u(e_1)}dm(y).
(Symmetrize the first term in y, z and use that K' is odd.)

**Assumptions on H.** (H1) H is smooth and positive on R^3 minus {0,e_1}, and with numbers 0 < i_0 <= s+1, 0 <= j_0, m > 0: |grad^k H| <= C|y-e_1|^{-i_0-k} near e_1, <= C|y|^{-j_0-k} near 0, <= C|y|^{-m-k} for |y| >= 2 (k = 0,1,2); and |H-H_0| <= C|y-e_1|^{-s} near e_1. (H2) tau_1 := max(e+j_0,s+1-m) < min(1+e,A-2s), and s'-1+e > s.
(For s = 7/5: s' = 2.59, e = 0.11, m = 1.54, i_0 = 1.6, j_0 = 0.54; A = 4.21 in (4.2,4.8), tau_1 = 0.86 < min(1.11,1.41), s'-1+e = 1.7. H is a sum of four terms C_i|y-e_1|^{-i}|y|^{-(m-i)}, i = 1.6, 1.4, 1.2, 1; so |H-H_0| <= C|y-e_1|^{1-i_0}.)

**Lemma 2.1.** Under (H1), (H2) the terms G_2, G_5 satisfy condition (M) of [S3-R] with sigma = (s+s')/2, D = A/3.
(*Reading of (M).* Order the moduli |x_1| <= |x_2| <= |x_3| = R. The three regions of [S3-R] have to be read as (I) |x_2| >= R/8, |x_1| >= R/16; (IIa) |x_2| >= R/8, |x_1| < R/16; (IIb) |x_2| < R/8. In the file the border for |x_1| in (I), (IIa) is R/8; then a point with modulus slightly below R/8 can be close to a second one, and the bound in (IIa) would fail. The proofs in [S3-R] remain the same word for word. [S3-R, Section 7] contains a second proof of Lemma 2.1 for a slightly smaller class of functions H, which contains ours.)
*Proof.* s < sigma < 2, s < D < (2+2s)/3, and A-2 sigma = 2e. G_2 is covered by [S3-R, (2.1)], since |y|^{-e}|z|^{-e} = m_1^{-2e}(m_1/m_2)^e, m_1 = max(|y|,|z|), m_2 = min(|y|,|z|), and e < tau_1 < A-2s.
*Bounds for HH.* Let m_1 = max(|x|,|y|), m_2 = min(|x|,|y|). If m_2 >= m_1/16, then |HH(x,y)|, |HH(y,x)| <= C|x-y|^{-s-1}m_1^{-e} and |HH(x,y)-HH(y,x)| <= C|x-y|^{-s}m_1^{-e-1}, because h_1-h_0 = n_0|y-e_1|^{-s-1}(1-|y|^e)+H-H_0. If m_2 < m_1/8, then |HH(x,y)|, |HH(y,x)| <= C m_1^{-s-1-e}(m_1/m_2)^{tau_1}: for |y| < |x|/8 this follows from h_1(y') <= C|y'|^{-j_0} and h_0(y') <= C(|y'|^e+|y'|^{e-s-1+m}); for |x| < |y|/8 exchange the roles.
We write Phi = |z|^{-e}{HH(x,y)[phi(y-z)-phi(x-z)]+[HH(x,y)-HH(y,x)]phi(x-z)} when x, y are close, and estimate the two terms of Phi separately otherwise. Let R be the largest modulus, r_1 <= r_2 <= r_3 the distances.
(I) All moduli >= R/16. If r_1 = |x-y|: |Phi| <= C R^{-2e}(r_1^{-s}r_2^{-s'}+r_1^{-s}R^{-1}r_2^{1-s'}) <= C R^{-2e}r_1^{-s}r_2^{-s'} = C R^{-2e}(r_1r_2)^{-sigma}(r_1/r_2)^{kappa/2}. If r_1 = |y-z| or |x-z|: |Phi| <= C R^{-2e}r_2^{-s-1}r_1^{1-s'} = C R^{-2e}(r_1r_2)^{-sigma}(r_1/r_2)^{n_0}.
(IIa) One modulus R_1 < R/16, two >= R/8; the small point has distance >= R/16 from the others. z small: |Phi| <= C R_1^{-e}|x-y|^{-s}R^{-e-s'} = C R^{-A}(R/R_1)^e(R/|x-y|)^s. y small: |Phi| <= C R^{-s-1-2e}(R/R_1)^{tau_1}|x-z|^{1-s'} = C R^{-A}(R/R_1)^{tau_1}(R/|x-z|)^{s'-1}; x small: the same with |y-z|. Note s, s'-1 < sigma.
(IIb) One modulus R, the others R_1 <= R_2 < R/8. z far: |phi(y-z)-phi(x-z)| <= C|x-y|R^{-s'}, so for R_1 >= R_2/8: |Phi| <= C|x-y|^{-s}R_2^{-e-1}R^{1-s'-e} = C R^{-theta}R_2^{theta-A}(R_2/|x-y|)^s, theta = s'-1+e; for R_1 < R_2/8: |Phi| <= C R^{1-s'-e}R_2^{-s-1-e}(R_2/R_1)^{tau_1}, the same theta. x or y far: with p = the other one of x, y, |HH(x,y)|, |HH(y,x)| <= C R^{-s-1-e+tau_1}|p|^{-tau_1}, so |Phi| <= C R^{-theta}|p|^{-tau_1}|z|^{-e}(|p-z|^{1-s'}+R^{1-s'}), theta = s+1+e-tau_1, and this is <= C R^{-theta}R_2^{theta-A}q with q = (R_2/|p-z|)^{s'-1} if the two small moduli are comparable and q = (R_2/R_1)^{tau_1} otherwise (e <= tau_1). In all cases theta > s by (H2). QED

## 3. The local form

p = (y,t) in Omega = R^3 x (0,infinity), a_0 = s'-3 in (-1,0), dp = dydt, x = (e_1,0), P = p-x, rho = |P|, |p|^2 = |y|^2+t^2, div_a X = div X+a_0X_t/t. For functions f of (rho,|p|)
(3.1)  div_a(Pf) = Nf+P.grad f,  div_a(pf) = Nf+p.grad f  (N = 4+a_0 = s'+1).
For rho in C_c(R^3 minus {0,e_1}) and m as above let U(p) = int (|y-z|^2+t^2)^{(1-s')/2}dm(z)/(s'-1). Then div(t^{a_0}grad U) = 0 in Omega, U = u on t = 0, U is C^1 up to t = 0 in y (since s' < 3), smooth near x, near 0 and off supp m, |U| <= C|p|^{1-s'}, |grad U| <= C|p|^{-s'} for large |p|, and -t^{a_0}U_t -> gamma m (density) uniformly for t -> 0, gamma = int_{R^3}(1+|v|^2)^{-(s'+1)/2}dv > 0. Hence, for Lipschitz functions Psi with compact support in the closed half-space, and for C^1 vector fields X with compact support there and X_t = 0 for t = 0,
(3.2)  int t^{a_0}grad Psi.grad U dp = gamma int Psi(y,0)dm(y),
(3.3)  int t^{a_0}[DX(grad U,grad U)-(1/2)div_aX|grad U|^2]dp = gamma int X.grad u dm.
((3.3): integrate the divergence of t^{a_0}[(X.grad U)grad U-(1/2)|grad U|^2X] over t > eps; X_t = O(t) and |U_t| <= Ct^{-a_0}, so the boundary terms with X_t tend to 0.)

Extend h_1, H to Omega as functions of (rho,|p|), and h_0, H_0 by (2.1) with |p|. Use (3.3) with X = P rho^{-s-1} (= K(y-e_1) on t = 0) and (3.2) with Psi = h_1U-h_0U(x). The singular points: near x, U is smooth, |X| = rho^{-s}, |Psi| <= C rho^{-s} (h_1-h_0 = O(rho^{-s}), U-U(x) = O(rho)); the fluxes through the half-sphere rho = delta are O(delta^{s'-s}) -> 0. Near 0: |Psi| <= C|p|^{-tau_2}, tau_2 = max(j_0,s+1-e-m) < s'-1 (true in our case: 0.75 < 1.59), fluxes O(delta^{s'-tau_2}). At infinity the fluxes tend to 0 since Psi -> 0 and |grad U| <= C|p|^{-s'}. As DX = rho^{-s-1}(I-(s+1)P^ P^T) with P^ = P/rho, and div_aX = kappa rho^{-s-1},
gamma Q[m] = int t^{a_0}{ (kappa/2-1)rho^{-s-1}|grad U|^2+(s+1)rho^{-s-1}U_rho^2+grad(h_1U-h_0U(x)).grad U }dp.
Let c = U(x) = u(e_1), U^ = U-c. Since h_1 = n_0rho^{-s-1}+H and U = U^+c,
grad(h_1U).grad U = n_0rho^{-s-1}|grad U|^2-(s+1)n_0rho^{-s-2}U^U_rho+c grad(n_0rho^{-s-1}).grad U+grad(HU).grad U,
and kappa/2-1+n_0 = 0. The null Lagrangian div_a(-(s+1)n_0rho^{-s-3}P U^^2/2) = -(s+1)n_0rho^{-s-2}U^U_rho+(s+1)n_0^2rho^{-s-3}U^^2 (note N-s-3 = kappa-2 = -2n_0) completes the square:
(3.4)  gamma Q[m] = int t^{a_0}{ (s+1)rho^{-s-1}(U_rho-n_0U^/rho)^2 + grad(HU).grad U - c grad(h_0-n_0rho^{-s-1}).grad U }dp.
*For e = 0, H = 0 only the square remains.* (This proves the positivity of the unweighted form for every s and s' in (2,4), and shows its null space.)

## 4. The matrix inequality

Let chi(p) = (1+rho^2)^{-1/2} and W = U-c chi; so W = O(rho) at x and W = O(1/|p|) at infinity. Let F_a, F_b, F_c be finite sums of vector fields Pf and pf, f = f(rho,|p|), with
(4.1) near x: F_a = O(rho^{-s-2+eta/2}), F_b = O(rho^{-s-1-eta_1/2}), F_c = O(rho^{-s-eta_1}), 0 < eta, 0 < eta_1 < kappa; near 0: F_a = O(|p|^{-j_0-1}), F_b = O(|p|^{-j_d-1}), F_c = O(|p|^{c_z+1}), j_d = s+1-e-m, c_z = -2j_d-2+j_0, with j_0, j_d < s'-1 and c_z > -N; at infinity: F_a = O(|p|^{-m-1}), F_b = O(|p|^{-(N+m+eta_2)/2}), F_c = O(|p|^{-N-eta_2+1}), eta_2 > 0.
Then
(4.2)  int t^{a_0}div_a[F_aW^2+2F_bWc+F_cc^2]dp = 0:
on t = 0 the normal component is O(t); the fluxes through small half-spheres about x are O(delta^{kappa}), O(delta^{kappa-eta_1/2}), O(delta^{kappa-eta_1}) (the weighted area of a half-sphere of radius delta is ~ delta^{s'}), about 0 they are O(delta^{s'-1-j_0}), O(delta^{s'-1-j_d}), O(delta^{N+c_z}), and at infinity O(R^{s'-m-3}), O(R^{(s'-3-m-eta_2)/2}), O(R^{-eta_2}).
Add (4.2) to (3.4). With D_W = W_rho-n_0W/rho and k_chi = chi_rho+n_0(1-chi)/rho (so U_rho-n_0U^/rho = D_W+c k_chi) the integrand is t^{a_0} times
(4.3)  (s+1)rho^{-s-1}(D_W+c k_chi)^2+H|grad W+c grad chi|^2+(W+c chi)grad H.(grad W+c grad chi)-c grad(h_0-n_0rho^{-s-1}).(grad W+c grad chi)
       +2W F_a.grad W+(div_aF_a)W^2+2c F_b.grad W+2(div_aF_b)Wc+(div_aF_c)c^2.
All coefficient vectors lie in the plane of e_1 and p. Let a = p.e_1, b = |p-a e_1| and let W_1, W_2 be the components of grad W in this plane, grad_perp W the rest. Then (4.3) = M(p)[(W_1,W_2,W,c)]+H|grad_perp W|^2 with a symmetric 4x4 matrix M(p), which depends only on (a,b) (and is linear in H, F_a, F_b, F_c).

**Lemma 4.1.** If H > 0 and M(p) is positive definite for all p != 0, x, then Q[m] >= gamma_0u(e_1)^2 for all m as above, with a constant gamma_0 > 0 that does not depend on m.
*Proof.* lam(p) = 1/(M(p)^{-1})_{44} is positive and continuous, and M(p)[xi] >= lam(p)xi_4^2. So gamma Q[m] >= c^2 int t^{a_0}lam dp; take gamma_0 = gamma^{-1}int_G t^{a_0}lam dp for a compact set G of positive measure in Omega. QED

## 5. Proof of Theorem 2

By Lemma 2.1 b is a sum of admissible terms. Condition (P) of [S3-R]: for x = e_1 it is Lemma 4.1 with h(e_1,z) = gamma_0^{1/2}phi(e_1-z)|z|^{-e} > 0; for general x use the homogeneity and the rotations, h(x,z) = gamma_0^{1/2}|x|^{s'-1+e-A/2}phi(x-z)|z|^{-e}. So b is a certificate for (s,sigma,A/3), and [S3-R, Theorem R] gives mu = 0. QED

## 6. The certificate for s = 7/5 and its verification

**6.1. The functions.** All functions are combinations of
f = rho^l|p|^j((1+|p|^2)/2)^{g/2}(|p|^2-1)^k, with rational exponents l, j, g (multiples of 1/1000), k in {0,1,2}, and rational coefficients (multiples of 10^{-9}). Parameters: s = 7/5, s' = 259/100, e = 11/100, m = 77/50, i_0 = 8/5, j_0 = 27/50, eta = eta_1 = 2/5, eta_2 = 1/5; kappa = 1.19, n_0 = 0.405, N = 3.59, j_d = 0.75, c_z = -2.96. H = sum of four terms, F_a, F_b, F_c together 305 terms (file `cert_s1400.txt`; letter H, A, B, C, then 1 for Pf and 0 for pf, then 1000l, 1000j, 1000g, k, 10^9 coefficient). The conditions (4.1) follow from the fact that all scaled exponents are >= 0 (6.2); the program checks this.
One linear condition is exact: the coefficients of the terms p rho^{-s-1}|p|^j((1+|p|^2)/2)^{g/2} in F_b have the sum n_0e/2 = 0.022275. It removes the leading term of the (theta,c) entry at x (the term c grad(n_0rho^{-s-1}(1-|p|^e)) of (4.3)).
**6.2. Scaled matrices.** Four regions cover the half-plane: rho <= 1/e_E (e_E = 2.718...), |p| <= 1/e_E, |p| >= e_E, and the rest (contained in [-2.75,2.75] x [0,2.75]). In the first three one uses polar coordinates (z,theta), z = rho, |p|, 1/|p|, the polar frame, near x the variable D_W instead of W_rho, and divides the rows and columns by the powers z^{sg_i/2}: (sg) = (-s-1,-i_0,-s-3+eta,-s-1-eta_1) at x, (-j_0,-j_0,-j_0-2,c_z) at 0, (m,m,m+2,N+eta_2) at infinity. Every entry of the scaled matrix M' becomes a finite sum of terms z^g(analytic function of (z,theta)) with exponents g >= 0. So M' extends continuously to z = 0, and it is verified including z = 0.
**6.3. The program** `verify_M.cpp` (one file, about 190 long lines, C++, no libraries). Interval arithmetic with directed rounding; values of exp, log, sin, cos of the standard library are widened by the relative (absolute for sin, cos) amount 2^{-50}. On a cell (rectangle in (log z,theta), or in (a,b) in the middle region) each entry of M' is written as its Taylor polynomial of order 8 at the centre with interval coefficients plus the Lagrange remainder, for which the Taylor coefficients of order 9 are evaluated on the whole cell. The quotients (F-1)/rho that appear after the cancellations at x are treated as means of derivatives. Cells with a remainder > 2e-6 are divided. On a rectangle let A(u,v) be the affine part, beta a bound for the row sums of all other terms; if A-beta I is positive definite (interval Cholesky) at the four corners, then M' > 0 on the rectangle; otherwise the rectangle is divided. H > 0 is checked in the same way. The last cells are z in [0,e^{-80}], where only theta is a variable.
**6.4. Result** (30 December, one processor; options `8 0.125 0.0625 80`: order 8, half-widths of the first cells, last cell at e^{-80}; logs `log_s1400_*.txt`):

| region | cells | cells after splitting | rectangles with a Cholesky test | failures |
|---|---|---|---|---|
| rho <= 1/e_E (x-end) | 8242 | 8998 | 11175 | 0 |
| \|p\| <= 1/e_E (0-end) | 8242 | 9182 | 80317 | 0 |
| \|p\| >= e_E (infinity) | 8242 | 9422 | 42133 | 0 |
| the rest | 768 | 18484 | 1078589 | 0 |

So M'(p) is positive definite in all regions, including the limit matrices at x, 0 and infinity, and H > 0. The smallest eigenvalues of M' (not rigorous, by a fine grid) are about 1.6e-4.
**6.5. Checks of the program** (not part of the proof). (a) `check_arb.py` evaluates (4.3) directly from the definitions (Cartesian coordinates, no scaling tricks) in 300-bit ball arithmetic: at 160 random points in the four regions (u = log z down to -30) all 1760 entries lie in the intervals of the program, whose largest width is 1.5e-8. (b) `verify_M_tests.cpp` tests the Taylor expansions: for 240 random cells and the orders 1, 3, 8 the values at 6 points of the cell (computed directly) lie in polynomial +- remainder bound; 47520 comparisons, no violation; the largest ratio error/bound is 0.998, so the bounds are not vacuous and the test is sharp. (c) A third implementation (Python, `lmi5.py`) agrees to 1e-11 at 20 random points. (d) The form Q[m] with the same H was computed directly from (2.4) for measures in R^3 (rings of Gaussian blobs, no extension): positive in the azimuthal modes 0 to 3, Q >= 0.022u(e_1)^2. (e) H derived (R10)-(R12), that is (2.4), (3.4), (4.3), independently and compared both sides numerically (`constructor_H_check_R10.md`).
The proof uses the following properties of the machine: IEEE double arithmetic with the rounding mode "upward" for +, -, *, / (compiler options -frounding-math -ffp-contract=off), and errors below 2^{-50} (relative; absolute for sin, cos) of exp, log, sqrt, sin, cos of the standard library.

## 7. Proof of Theorem 1

For s = 7/5 the data of the file satisfy (H1), (H2) (Section 2), (4.1) (6.1), and M(p) > 0, H > 0 (6.4). By Theorem 2 (NR) holds for s = 7/5. The set of all s for which (NR) holds is open: if s_n -> s and mu_n != 0 are nice reflectionless measures for s_n, normalize sup r^{-s_n}mu_n(B(x,r)) = 1 and mu_n(B(0,1)) >= 1/2 by a dilation, a translation and a multiplication; a weak limit is a nonzero nice reflectionless measure for s ([CI], second part of the proof of Theorem thm:zero, with 7/5 in place of 4/3). This proves Theorem 1. QED

*Remark 1.* eps_0 can be made explicit: the scaled matrices depend continuously on s (all scaled exponents that vanish do so identically in s), so the same functions with exponents depending on s, and one changed coefficient of F_b, work near 7/5.
*Remark 2.* The same program verifies other values of s (input file with other parameters).
