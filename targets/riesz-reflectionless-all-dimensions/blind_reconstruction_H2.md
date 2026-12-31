Curated by Paata Ivanisvili

# N047, text H2: blind reconstruction of (K1)-(K5)

Source: `blind_inputs/n047_H2.md` (md5 685de88403f3801d8c24225721dbd4df), the eight data files in `blind_inputs/n047_H2_data`, and my own report and programs on text H (`n047_H_blind_reconstruction.md`, cited as [H]). No other file on the problem was opened. Level 1.

## Table of verdicts

| claim | verdict | remarks |
|---|---|---|
| (K1) positivity in every dimension | PROVED | Section 1; direct from the allowed facts (H1), (H2) |
| (K2) the reduction with the second potential | PROVED | Section 2; explicit antisymmetric function Phi_1, admissible for all s', e with (1.1) near the limit values; s >= 4/3 is used exactly once (2Q <= s) |
| (K3) the criterion with two constants | PROVED | Section 3 |
| (K4) the data | PROVED (computer-assisted, rigorous) | Section 4; own interval program, all regions, limits at 0, x and infinity; all claimed lower bounds for the limits and for the diagonal entries confirmed |
| (K5) the theorem | PROVED | Section 5; from (K1)-(K4) and the allowed facts (i)-(iv), which I did not check |

## Main ideas

(K2). Phi_1(x,y;z) = |z|^(dl-e){P(x,y)|y-z|^(-2Q)-P(y,x)|x-z|^(-2Q)} with P(x,y) = |x|^(s'-s-2)|y|^(dl-e)sum C_i(|y-a_ix|^2+tau_i|x|^2)^(-Q) is homogeneous of the right degree -A_0, rotation invariant and antisymmetric, and for x = e_1 it gives exactly the terms with k and k# of Q_x. Both terms separately are bounded by MM in all four regimes: no cancellation is needed. At the limit values the exponents at small points are 5s/2-3 and 2s-2 (< s), the decay exponents 2 and 1+s/2 (> s), and the singularity |y-z|^(-2Q) is admissible because 2Q = 4-2s <= s.

(K3). (c,c') = alpha g^i+beta g^j in one of three cones; A[m-alpha sigma_i-beta sigma_j] >= 0 and S_i, S_j > 0 leave the quadratic form with the matrix (3.2), which is positive on alpha, beta >= 0. The limit values are approached by s' = 4-s-delta, e = (3s-4)/2+delta, weights h^(2-s/2-2delta), density tau^(-delta/4); k# does not depend on delta.

(K4). 9 501 652 boxes in (log r,theta,s), no failure; three asymptotic zones by explicit estimates; matrices (3.2) and limits by second-order mean value forms in s.

---

# 0. The identity Q_x[m] = A[m]-c int G_0dm-c' int k# dm: checked

The first line of (1.2) is the form of text H with H = 0: symmetrization gives int int K0 dm dm-c int(n_0|y|^e f_y-n_0f_y)dm (report on text H, Section 0). Symmetrizing k(y) in the double integral of (1.2) gives (1/2)(k(y)+k(z)). All integrals converge absolutely (2q+1 = s' < 3 <= d, 2Q < d, supp rho avoids 0 and x). ∎

# 1. (K1): PROVED

0 < q = (s'-1)/2 < p = (s+1)/2 < 2, p-q = n_0 in (0,1), so int int K0 dnu dnu >= 0 by (H1). For the second term let dnu~ = |y|^dl dnu, a finite signed measure with compact support in R^N minus {0,x}; then
 int int(1/2)(k(y)+k(z))|y|^dl|z|^dl D^(-2Q)dnu dnu = (1/2)sum_i C_i int int(h_i(y)+h_i(z))D^(-2Q)dnu~dnu~ >= 0, h_i(y) = (|y-a_ie_1|^2+tau_i)^(-Q),
by (H2) with the exponent Q = 2-s in (0,1) in the place of q (tau_i > 0; the energy is finite by hypothesis). ∎

---

# 2. (K2): PROVED

**2.1 The additional function.** Let s in [4/3,3/2) and
 P(x,y) = |x|^(s'-s-2)|y|^(dl-e) sum_i C_i(|y-a_ix|^2+tau_i|x|^2)^(-Q), Phi_1(x,y;z) = |z|^(dl-e){P(x,y)|y-z|^(-2Q)-P(y,x)|x-z|^(-2Q)}.
Phi_1 is continuous for three different points of R^d minus {0} (|y-a_ix|^2+tau_i|x|^2 > 0) and Phi_1(y,x;z) = -Phi_1(x,y;z). P is homogeneous of degree s'-s-2+dl-e-2Q = -(s+1+e) in (x,y) and invariant under rotations applied to both points; so Phi_1 is rotation invariant and homogeneous of degree dl-e-(s+1+e)-2Q = -(s+s'+2e) = -A_0.
*Values at x = e_1.* P(e_1,y) = |y|^(dl-e)k(y). Since |e_1-a_iy|^2+tau_i|y|^2 = |y|^2(|y/|y|^2-a_ie_1|^2+tau_i), P(y,e_1) = |y|^(s'-s-2-2Q)k(y/|y|^2) = |y|^(-al)k(y/|y|^2) = |y|^(-e)k#(y).

**2.2 Admissibility.** Put a_1 = e-dl = e+s'+2s-5, a_2 = s+2-s'. Then dl-e = -a_1, s'-s-2 = -a_2, and
 a_2+2Q = al, a_1+2Q = s'+e-1, 2a_1+a_2+4Q = A_0. (2.1)
At the limit values s' = 4-s, e = (3s-4)/2: a_1 = 5s/2-3 in [1/3,3/4), a_2 = 2s-2 in [2/3,1), A_0-2s = s, al = 2, s'+e-1 = 1+s/2, sg = 2, 2Q = 4-2s. So at the limit values, and hence for |s'-(4-s)| < eps, |e-(3s-4)/2| < eps with some eps = eps(s) > 0,
 0 < a_1, a_2 < A_0-2s; min(al,s'+e-1) > s; sg > 2Q; s' > s. (2.2)
From now on let (1.1) and (2.2) hold. Choose tau = max(a_1,a_2) in (0,A_0-2s), theta = min(al,s'+e-1) > s, e_0 = s < (s+s')/2 = sg, eta = sg-2Q in (0,sg). *Here s >= 4/3 enters: 2Q = 4-2s <= s = e_0.*
The quadratic form |y-a_ix|^2+tau_i|x|^2 is positive definite in (x,y), so P(x,y) <= C|x|^(-a_2)|y|^(-a_1)(|x|+|y|)^(-2Q), and the first term of Phi_1 is at most C t(x,y,z),
 t(x,y,z) = |x|^(-a_2)|y|^(-a_1)|z|^(-a_1)(|x|+|y|)^(-2Q)|y-z|^(-2Q);
the second term is at most C t(y,x,z). MM is symmetric in the three points, so it is enough to show t <= C MM for every assignment of (x,y,z) to (x_1,x_2,x_3). t is homogeneous of degree -A_0 by (2.1).
 *(A) |x_2| >= R/8, |x_1| >= R/16.* All norms are comparable to R and |y-z| >= r_1: t <= C R^(-A_0)(R/r_1)^(2Q). And MM = R^(-b)r_1^(-(sg-eta))r_2^(-(sg+eta)) >= c R^(-A_0)(R/r_1)^(2Q), because r_2 <= 2R, sg-eta = 2Q, b+2sg = A_0.
 *(B) |x_2| >= R/8, |x_1| < R/16.* |x_2|, |x_3| are comparable to R, |x_1-x_2|, |x_1-x_3| >= R/16. If x = x_1: t <= C R^(-A_0)(R/|x_1|)^(a_2)(R/|x_2-x_3|)^(2Q). If y = x_1 or z = x_1: t <= C R^(-A_0)(R/|x_1|)^(a_1). Both are <= C MM, since a_1, a_2 <= tau, 2Q <= e_0 and |x_2-x_3| <= 2R.
 *(C) |x_2| < R/8, |x_1| >= |x_2|/8.* Let v = |x_2|. If x = x_3: t <= C R^(-a_2-2Q)v^(-2a_1)|x_1-x_2|^(-2Q) = C R^(-al)v^(al-A_0)(v/|x_1-x_2|)^(2Q). If y = x_3: t <= C R^(-a_1-4Q)v^(-a_1-a_2). If z = x_3: t <= C R^(-a_1-2Q)v^(-a_1-a_2-2Q). The exponents al, a_1+4Q, a_1+2Q = s'+e-1 of 1/R are all >= theta, v < R, |x_1-x_2| <= 2v and 2Q <= e_0; so t <= C R^(-theta)v^(theta-A_0)(v/|x_1-x_2|)^(e_0) = C MM.
 *(D) |x_2| < R/8, |x_1| < |x_2|/8.* Let v = |x_2|. Every distance and every sum |x|+|y| is comparable to the larger of the two norms. So the power of |x_1| in t is -a_2 (if x = x_1) or -a_1 (otherwise), and the power of 1/R is al, a_1+4Q, a_1+2Q for x, y, z = x_3 as in (C). By homogeneity t <= C R^(-theta')v^(theta'-A_0)(v/|x_1|)^a with theta' >= theta, a <= tau; hence t <= C MM.
So Phi_1 is admissible, and by fact (ii) Phi = Phi_0+Phi_1 is a finite sum of admissible functions.

**2.3 The form of Theorem R.** Let 0 <= rho in C_c(R^d minus {0,e_1}), dm = |y|^(-e)rho dy, x = e_1. By symmetry in (y,z), int int b(x;y,z)rho rho dydz is the sum of
 int int (y-z)|y-z|^(-s'-1).K(y-x)dm(y)dm(z) = int K(y-x).(-grad u)dm (as -grad phi(v) = v|v|^(-s'-1)),
 int int Phi_0(e_1,y;z)rho(y)rho(z)dydz = n_0 int f_y u(y)dm(y)-n_0 u(x)int |y|^e f_y dm(y),
 int int Phi_1(e_1,y;z)rho(y)rho(z)dydz = int int |z|^dl{|y|^dl k(y)|y-z|^(-2Q)-|y|^e P(y,e_1)|e_1-z|^(-2Q)}dm(y)dm(z) = int int k(y)|y|^dl|z|^dl|y-z|^(-2Q)dm dm-c' int k# dm,
using rho dy = |y|^e dm and 2.1. By (1.2) the sum is Q_x[m]. So the hypothesis gives int int b(e_1;y,z)rho rho >= omega_0u(x)^2 = (int h(e_1,y)rho(y)dy)^2 with h(e_1,y) = omega_0^(1/2)phi(e_1-y)|y|^(-e).
*Other points x.* Let x = lambda U e_1, lambda > 0, U orthogonal. b(lambda U x;lambda U y,lambda U z) = lambda^(-A_0)b(x;y,z) (the first term has degree -2e-s'-s, Phi_0 degree -(s+1)-2e-2q = -A_0, Phi_1 by 2.1). Substituting y = lambda U y' one gets int int b(x;y,z)rho rho >= (int h(x,y)rho(y)dy)^2 with
 h(x,y) = |x|^(-A_0/2)omega_0^(1/2)(1/2q)(|x-y|/|x|)^(-2q)(|y|/|x|)^(-e),
a continuous positive function for x, y nonzero, x different from y. Theorem R gives the claim. ∎
(eps depends only on s; the constants C depend on s', e, k.)
*Numerical test (not used in the proof):* sup|Phi_1|/MM over 400 000 random triples with norms and distances over eight decades, s = 4/3, 1.3712, 1.4012, 1.49, s' = 4-s-delta, e = (3s-4)/2+delta, delta = 0.02 and 0.002: at most 2.1, 3.0, 0.5, 0.1 in the regimes (A), (B), (C), (D), stable as delta decreases (`n047_H2_blind_code/test_K2.py`).

---

# 3. (K3): PROVED

"[H, 3.x]" is Section 3.x of my report on text H; those parts are used only for K0, which is the same kernel there.

**3.0 Perturbed parameters.** s in [4/3,3/2) and the data are fixed, 0 <= delta <= delta_0 (small). Put
 s'_delta = 4-s-delta, e_delta = (3s-4)/2+delta, q_delta = q-delta/2, n_delta = s-1+delta/2, dl_delta = 1-s+delta, al_delta = 2+delta, Q = 2-s.
For delta > 0, (1.1) holds (s'_delta+2e_delta = 2s+delta), and |s'_delta-(4-s)|, |e_delta-(3s-4)/2| <= delta. Note dl_delta = 2Q-2q_delta and e_delta-al_delta+2Q = -s/2 for every delta, so
 k#(y) = |y|^(-s/2)P_k(y), P_k(y) = sum C_i(1-2a_iy_1+(a_i^2+tau_i)|y|^2)^(-Q)
does not depend on delta. Let phi_delta, psi_delta = |y|^(dl_delta)|y-x|^(-2Q), G_(0,delta), A_delta = K0^delta+B_delta, B_delta(y,z) = (1/2)(k(y)+k(z))|y|^(dl_delta)|z|^(dl_delta)D^(-2Q) be the objects with these values, and let sigma_(j,delta) be sigma_j with the weights w_ah_n^(gamma_delta), gamma_delta = 2-s/2-2delta, h_n = h_0r^n in (S2) and the density w_T tau^(-delta/4) in (S3).
 S_(j,delta) = 2A_delta sigma_(j,delta)-g_1^jG_(0,delta)-g_2^jk#-kp_1^jphi_delta(y-x)-kp_2^jpsi_delta.
Exponents used below (for small delta): mu_delta := gamma_delta+dl_delta = 3-3s/2-delta > 0; gamma_delta-q_delta = 1/2-3delta/2 > 0; mu_delta-Q = 1-s/2-delta > 0; q-Q = (s-1)/2 > 0; s/2 < q_delta (s < 3/2).

**3.1 Near x.** (delta,y) -> (0,x). By [H, 3.1] X^(q_delta)(K0^delta sigma_(j,delta))(y) -> -((s-1)/4q)int_{(S1)+(S2)}T^(-p)dsigma_j+w_T^jT_0^(q-1)/(2q), and G_(0,delta) = O(X^(1/2-p)) = o(X^(-q_delta)). The B-part is bounded: pairs with T(zeta) >= k_0 contribute at most C sum|w||zeta|^(dl_delta), in (S2) C sum_n h_n^(mu_delta); (S3) gives C int_0^(T_0)tau^(-Q-delta/4)dtau. psi_delta = O(X^(-Q)) = o(X^(-q_delta)); k# is bounded. So
 X^(q_delta)S_(j,delta)(y) -> L_x^j := -((s-1)/2q)int_{(S1)+(S2)}T^(-p)dsigma_j+w_T^jT_0^(q-1)/q-kp_1^j/(2q) = lim|y-x|^(2q)S_j(y) > 0. (3.1)

**3.2 At infinity.** delta -> 0, |y| -> oo. The K0-part times X^(q_delta) tends to 0 [H, 3.2]. As |y|^(dl_delta)D^(-2Q)X^(q_delta) -> 1 and k(y) -> 0, the B-part times X^(q_delta) tends to (1/2)int k(zeta)|zeta|^dl dsigma_j (dominated by C sum h_n^(mu_delta) in (S2)). X^(q_delta)psi_delta -> 1, X^(q_delta)phi_delta -> 1/(2q), X^(q_delta)G_(0,delta) = O(|y|^(e_delta-s-1+2q_delta)) = O(|y|^(-s/2)), X^(q_delta)k# = O(|y|^(2q_delta-s/2-2Q)) = O(|y|^(s/2-1)). So
 X^(q_delta)S_(j,delta)(y) -> L_oo^j := int k(zeta)|zeta|^dl dsigma_j-kp_1^j/(2q)-kp_2^j = lim|y|^(2q)S_j(y) > 0. (3.2)

**3.3 Near 0, j = 1,2,3.** (delta,y) -> (0,0). The parts (S1), (S3) of A_delta sigma, G_(0,delta), phi_delta, psi_delta are O(1+|y|^(dl_delta)), and |y|^(s/2+dl_delta) = |y|^(1-s/2+delta) -> 0. (S2), K0-part: |K0^delta(y,(0,h))| <= C(|y|+h)^(-2q_delta)+C [H, 3.3], and |y|^(s/2)sum_n h_n^(gamma_delta)(|y|+h_n)^(-2q_delta) <= C|y|^(s/2)|y|^(gamma_delta-2q_delta) = C|y|^(s-1-delta) -> 0 (gamma_delta-2q_delta = s/2-1-delta < 0). (S2), B-part: with v = h_n/|y|, Psi_delta(v) = v^(mu_delta)(1+v^2)^(-Q),
 |y|^(s/2)·2h_n^(gamma_delta)B_delta(y,(0,h_n)) = (k(y)+k((0,h_n)))Psi_delta(v) (the powers of |y| cancel: s/2+gamma_delta+2dl_delta-2Q = 0),
and k(y)+k((0,h_n)) = 2k(0)+O(|y|+h_n). Psi_delta(v) <= C min(v^(mu_(delta_0)),v^(-(1-s/2))), so the error terms give C|y|+C sum_{h_n>|y|}h_n(|y|/h_n)^(1-s/2) -> 0, and sum_n|Psi_delta-Psi_0|(h_n/|y|) -> 0 uniformly in y (geometric progression, dominated convergence). Since |y|^(s/2)k# = P_k does not depend on delta,
 |y|^(s/2)(S_(j,delta)(y)-S_j(y)) -> 0. (3.3)

**3.4 Near 0, j = 0.** Here w_a = 0, g_2^0 = 0. All terms except the B-part and psi_delta are bounded, and |y|^(-dl_delta) = |y|^(s-1-delta) -> 0. So
 |y|^(-dl_delta)S_(0,delta)(y) -> L_0 := int(k(0)+k(zeta))|zeta|^(dl-2Q)dsigma_0-kp_2^0 = lim|y|^(s-1)S_0(y) > 0. (3.4)

**3.5 S_(j,delta) > 0 for small delta.** On compact subsets of R^d minus {0,x}, S_(j,delta) -> S_j uniformly (dominated convergence in (S2), (S3)). If S_(j,delta_i)(y_i) <= 0 for some delta_i -> 0, pass to a subsequence with y_i -> y_oo not in {0,x} (then S_j(y_oo) <= 0), or y_i -> x, 0, or |y_i| -> oo (then (3.1), (3.3)/(3.4), (3.2) and the hypotheses are violated). So there is delta_1 with S_(j,delta) > 0 on R^d minus {0,x} for 0 < delta < delta_1, j = 0,...,3.

**3.6 Energies.** A_delta[sigma_(i,delta),sigma_(j,delta)] is defined as in the statement; the K0-part of (S3) with (S3) is w_T^iw_T^jI_delta with the iterated integral I_delta of [H, (3.7)], I_delta -> I_0 = (3-2^(2-q))/(2q(1-q)). All other parts converge absolutely and, as delta -> 0, to those of A[sigma_i,sigma_j]. For the K0-parts see [H, 3.5]; in (S2)-(S2) one needs sum_(m,n)(h_mh_n)^(gamma_delta-q_delta) < oo, true since gamma_delta-q_delta > 0. For the B-parts: (S2)-(S2): C sum(h_mh_n)^(mu_delta)(h_m^2+h_n^2)^(-Q) <= C sum(h_mh_n)^(mu_delta-Q) < oo; (S2) with (S1), (S3): C sum h_n^(mu_delta) < oo; (S1) with (S3) bounded; (S3)-(S3): int int(tau+tau')^(-Q)(tau tau')^(-delta/4)dtau dtau' < oo. So the matrices M^delta formed with A_delta converge to the matrices (3.2) of the statement.

**3.7 Positivity.** *Claim: for 0 < delta < delta_1, m = rho dy, rho in C_c(R^d minus {0,x}), and sigma' = alpha sigma_(i,delta)+beta sigma_(j,delta), alpha, beta real:*
  (3.5) A_delta[m]-2int(A_delta sigma')dm+A_delta[sigma'] >= 0.
sigma' is a measure of the same type (one signed density in (S3)). The proof is [H, 3.6] with (K1) instead of (H1), (H2). (a) For a finite signed measure sigma'' on a compact set {|z_1| <= 1/c, c <= h <= 1/c} of pairs replace each pair by the uniform measure on the sphere {(z_1,0,h omega) : omega in S^(n-1)} in R^(d+n), n >= 4. On it |z|^2 = |zeta|^2 >= c^2, |z-x|^2 = T(zeta) >= c^2, k(z) = k(zeta), and |y-z|^2 = D^2(y,zeta) for y in R^d. So m minus this measure has compact support in R^(d+n) minus {0,x}; its energies are finite because |z-z'|^2 >= 2c^2(1-v), v = omega.omega', and E(1-v)^(-1) <= 2. (K1) in R^(d+n) gives nonnegativity, and as n -> oo, v -> 0 in probability, while |A_delta(z,z')| <= C(1+(1-v)^(-q_delta)+(1-v)^(-Q)) is uniformly integrable (q_delta, Q < 1). (b) Truncate (S2) at n <= 1/eps and multiply the density of (S3) by the logarithmic cut-off chi_eps of [H, 3.6]. All parts converge absolutely, except the K0-part of (S3) with itself, which tends to (w_T')^2I_delta by [H, 3.6 (b)] (w_T' = the constant of sigma'). This gives (3.5).

**3.8 Conclusion.** Let eps > 0. By hypothesis the three matrices (3.2) satisfy M_11 > 0, M_22 > 0, M_12 > -(M_11M_22)^(1/2); this is an open condition, equivalent to alpha^2M_11+2alpha beta M_12+beta^2M_22 > 0 for alpha, beta >= 0, (alpha,beta) nonzero. By 3.5, 3.6 there are delta in (0,min(delta_1,eps)) and mu > 0 with
  alpha^2M^delta_11+2alpha beta M^delta_12+beta^2M^delta_22 >= mu(alpha+beta)^2, alpha, beta >= 0,
for the three pairs (i,j). Fix this delta, s' = s'_delta, e = e_delta. Let 0 <= rho in C_c(R^d minus {0,x}), m = rho dy nonzero, c = u(x) = int phi_delta(y-x)dm, c' = int psi_delta dm; both are positive. The vector (c,c') is in the first quadrant, which is the union of the cones spanned by (g^0,g^1), (g^1,g^2), (g^2,g^3) (c'/c in [0,lam_a], [lam_a,lam_b], [lam_b,oo)). So (c,c') = alpha g^i+beta g^j with alpha, beta >= 0 for one of the pairs. Take sigma' = alpha sigma_(i,delta)+beta sigma_(j,delta) in (3.5). By the definition of S_(j,delta), with (kp^i,g^j) = kp_1^ig_1^j+kp_2^ig_2^j,
 2int(A_delta sigma')dm = int(alpha S_(i,delta)+beta S_(j,delta))dm+c int G_(0,delta)dm+c' int k# dm+alpha(kp^i,(c,c'))+beta(kp^j,(c,c')),
 alpha(kp^i,(c,c'))+beta(kp^j,(c,c')) = alpha^2(kp^i,g^i)+alpha beta((kp^i,g^j)+(kp^j,g^i))+beta^2(kp^j,g^j).
With Section 0, (3.5) and S_(i,delta), S_(j,delta) > 0,
 Q_x[m] = A_delta[m]-c int G_(0,delta)dm-c' int k# dm >= alpha^2M^delta_11+2alpha beta M^delta_12+beta^2M^delta_22 >= mu(alpha+beta)^2 >= mu c^2,
since c = alpha g_1^i+beta g_1^j <= alpha+beta. So omega_0 = mu. ∎

*Remark.* Q_x is quadratic in m and c, c' are linear, so one test charge per direction of (c,c') is needed; the four charges and linear interpolation inside the three cones do this.

---

# 4. (K4): PROVED (computer-assisted, rigorous; own program)

**4.0 Method.** The ball arithmetic of text H ([H, 4.0]: every rounding error goes into the radius, own exp, log, expm1, log1p, sin, cos with proved error bounds, all input decimals are balls, second-order mean value form with jets in (u,theta,s), adaptive halving) was extended by the second potential; programs and logs in `n047_H2_blind_code/`. The s-intervals are divided into 8 (B2) and 4 (B3) parts. For each j
 F = N S_j^-, S_j^- <= S_j,
where in the B-part of (S3) the factor (1/2)(k(y)+k(1,tau))(1+tau)^(dl/2) is replaced by a constant bound (lower bound if w_T > 0, upper bound if w_T < 0; relative change < 2T_0), the K0-part of (S3) is the closed form of [H, 4.1], and int_0^(T_0)(X+tau)^(-Q)dtau = X^(s-1)expm1((s-1)log1p(T_0/X))/(s-1). The K0-terms use the cancellation-free forms of [H, 4.1]. Regions: (R0) y = x+e^u(cos,sin), -100 <= u <= -0.6875, N = |y-x|^(2q); (R1) y = e^u(cos,sin), -40 <= u <= -0.6875, N = |y|^(s/2) (j = 1,2,3), |y|^(s-1) (j = 0); (R2) y = e^u(cos,sin), -0.75 <= u <= 40, N = |y|^(2q), boxes inside |y-x| < 1/2 omitted.
Tests: 1200 random points against a quadruple precision evaluation of (3.1) from the definition (B-part of (S3) by quadrature): all inside the enclosures; 8640 random points of random boxes: no violation; an independent double precision program (3e-7); finite differences.
*Omitted pairs of (S2)* (n >= 99, in (R1) n >= 131). |K0(y,(0,h))| <= 62|y|^(-2q)+1.1 if |y-x| >= 1/2 [H, 4.1; the constants cover p <= 1.21]; for |y-x| <= 0.51, |X^qK0| <= 6X^(1-s) and, for X <= 1e-10, |X^qK0| <= 1.6X^((3-2s)/2)+1 <= 3. The B-part is <= 0.034|y|^dl h^dl|y|^(-2Q). With sum_{n>=n_0}h_n^a <= h_(n_0)^a/(1-r^a), h_99 < 1.1e-25, h_131 < 1e-32, mu = 3-3s/2 >= 0.898 the omitted part of F is < 1e-11 in every region (critical: (R1), B-part, 0.034·2w_a sum(h_n/|y|)^mu with |y| >= 4.2e-18).

**4.1 Box computation.** F >= 1e-7 on every box, for all eight files, all s-parts and all three regions: 24 runs, 9 501 652 boxes, no failure (log_K4.txt). Smallest values of F at box centres:

| file | (R0) | (R1) | (R2) |
|---|---|---|---|
| B2_0 | 0.537 | 1.25 | 0.507 |
| B2_a | 0.00239 | 0.00117 | 0.000596 |
| B2_b | 0.00231 | 0.00125 | 0.000616 |
| B2_i | 0.869 | 0.347 | 0.179 |
| B3_0 | 0.547 | 1.37 | 0.571 |
| B3_a | 0.000405 | 0.000831 | 0.000440 |
| B3_b | 0.00160 | 0.000870 | 0.000439 |
| B3_i | 0.842 | 0.336 | 0.175 |

**4.2 Matrices and limits** (log_limits2.txt, 32 and 16 s-parts; second-order mean value form in s for all entries; the double sums over the 968 pairs are evaluated directly). For all s of the interval:

| group | M_11, M_22 of (0,1) >= | of (1,2) >= | of (2,3) >= |
|---|---|---|---|
| B2 | 0.000721 | 0.000721 | 0.001215 |
| B3 | 0.000729 | 0.000729 | 0.000901 |

and M_12 >= 0.000094 > 0 for all three pairs in every s-part, so M_12 > -(M_11M_22)^(1/2). Contributions bounded by absolute values: B-part of (S3) with (S3) (< 1e-8), the 2T_0-variation in (S3) with the pairs, pairs n >= 99 of (S2) (< 1e-12).
Lower bounds for the limits (3.1), (3.2), (3.4):

| file | L_x-E_x | L_oo | near 0 |
|---|---|---|---|
| B2_0 | 0.5877 | 1.6173 | L_0 >= 3.0385 |
| B2_a | 0.00323 | 0.01458 | 0.00198 (certified on a period, see (Z4)) |
| B2_b | 0.01546 | 0.02142 | 0.0303 |
| B2_i | 5.5147 | 0.8045 | 0.720 |
| B3_0 | 0.6111 | 1.6681 | L_0 >= 3.2063 |
| B3_a | 0.04297 | 0.01571 | 0.00313 |
| B3_b | 0.00530 | 0.02351 | 0.0415 |
| B3_i | 5.1061 | 0.8057 | 0.736 |

All claimed lower bounds of the statement are confirmed: L_x, L_oo, L_0 are larger than the claimed values for all files, and near 0 (files _a, _b, _i) the certified values minus 2E_0 of (Z4) are larger than 0.0004, 0.0262, 0.70, 0.0019, 0.0384, 0.72.

**4.3 The remaining zones.** Constants for all files and s: sum|w|T^(-q-1/2) <= 221, sum|w|(T^(-p)(1+T^(1/2))+T^(-q)) <= 121, sum|w|k(zeta)|zeta|^dl(1+T^(1/2)) <= 10; k <= 0.034; |kp_2| <= 5.4; n_0/(4q) <= 0.13.
*(Z1) 0 < |y-x| <= r_1 = e^(-100).* As in [H, 4.4 (Z1)]: the f_y-parts of the pairs give at most 3.21 r_1^(3-2s)sum|w|T^(-q-1/2), X^q|G_0| <= 0.05 r_1^(3-2s); for (S3) F_3 <= 1 and F_3 >= 1-v^q-qv^(2q-1) (both signs of w_T are covered); the B-parts, k#, psi are O(X^(q-Q)) or smaller, X^((s-1)/2) <= 1e-16. So X^qS_j >= L_x^j-E_x, E_x <= 1.7e-6, > 0.
*(Z2) |y| >= e^40 > 2.3e17.* K0-parts: <= 3.3·121·X^(-1/2)+0.26·121·X^(1-s) < 1e-11; the factor (|y|^2/X)^(dl/2)(X/D^2)^Q of the B-parts is 1+O(3(1+T^(1/2))/|y|); k(y) <= 0.08|y|^(-2Q); (S3): < 3e-7; X^q|G_0| <= 2|y|^(-s/2) < 1e-11; X^q|g_2k#| <= 0.07|y|^(-(1-s/2)) <= 5e-7. So X^qS_j >= L_oo^j-1e-6 > 0.014.
*(Z3) 0 < |y| <= r_0 = e^(-40) < 4.3e-18, j = 0.* |y|^(s-1)S_0 >= L_0-C_K|y|^(s-1)-1e-6 with C_K <= 22 (K0-parts, G_0, phi; natural enclosure), |y|^(s-1) <= 3.6e-7: > 3.03.
*(Z4) 0 < |y| <= r_0, j = 1,2,3.* Let M_oo(y) = 2w_ak(0)sum_{n in Z}Psi_0(h_0r^n/|y|)-g_2 sum C_i, invariant under y -> ry. For |y| <= 1e-17 = v_0, ||y|^(s/2)S_j(y)-M_oo(y)| <= E_0, the sum of: the terms n < 0 (2w_ak(0)·6.1(v_0/h_0)^(1-s/2)), the K0-part of (S2) (18.4w_a v_0^(s-1), from |K0| <= D^(-2q)+0.3), the B-parts of (S1), (S3) and psi ((C_B+|kp_2|+0.1)·1.01 v_0^(1-s/2), C_B <= 0.6, 1.1, 8.1), the K0-parts of (S1), phi, G_0 (106 v_0^(s/2)), |k(y)+k(0,h)-2k(0)| <= 0.03|y|+0.01h^2 (< 1e-9). With v_0^(1-s/2) <= 8.2e-6, v_0^(s-1) <= 5e-7, (v_0/h_0)^(1-s/2) <= 6.7e-5 and w_a <= 0.17, 0.44, 1.92: E_0 <= 2e-5, 3e-5, 2e-4 for the files _a, _b, _i. For |y| in [r_0,e^(-39.4375)], which contains a full period (r = 0.6), F is certified >= 0.00198, 0.0303, 0.720 (B2, 64 s-parts), 0.00313, 0.0415, 0.736 (B3, 32 s-parts) (log_period2.txt). As in [H, 4.4 (Z3)], |y|^(s/2)S_j(y) >= these margins-2E_0 > 0 for all 0 < |y| <= r_0.
The regions cover R^d minus {0,x}. So for every s in [1.3712,1.4012] the hypotheses of (K3) hold (lam_a = 0.9, lam_b = 2, w_a = 0 for sigma_0, w_a > 0 for the others). ∎

---

# 5. (K5): PROVED (from the allowed facts (i)-(iv), (K1)-(K4))

For 1 < s <= 1.3712 this is fact (iv). Let 1.3712 <= s <= 1.4012 (< 3/2) and k(y) = 0.075(|y-e_1|^2+4)^(-(2-s)). (K2) gives eps > 0 for this s and k. By (K4) the hypotheses of (K3) hold for this s (group B2 for s <= 1.3912, group B3 for s >= 1.3912), with the same k. (K3) with this eps gives s', e with (1.1), |s'-(4-s)| < eps, |e-(3s-4)/2| < eps and omega_0 > 0 with Q_x[m] >= omega_0u(x)^2 for all m = rho dy, 0 <= rho in C_c(R^d minus {0,x}). So the hypothesis of (K2) holds, and the only nice reflectionless measure for this s in R^d, d >= 3, is 0. ∎
