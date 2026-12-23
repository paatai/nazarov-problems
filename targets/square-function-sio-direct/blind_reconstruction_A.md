Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) of `square-function-sio-direct` (problem N058)

Written from `blind_statements_A.md` alone. Started Tuesday 22 December 2026, 01:40 PT. First complete version 03:12 PT, final version 03:42 PT. The hints file was not opened.

## 0. Verdict table

| Claim | Range | Verdict | Where |
|---|---|---|---|
| Theorem 1(a), growth | 0 < s <= 1 (the proof works for every s > 0) | VALID, proved | Section 1 |
| Theorem 2 | 0 < s < 1, M = 1 | VALID, proved | Section 2 |
| Theorem 2 | s = 1, M = M(d) | VALID, proved | Section 9 (uses 4-8) |
| Theorem 3 | s = 1, M = M(d) | VALID, proved | Sections 4-8 |
| Theorem 1(b) | 0 < s <= 1 | VALID, proved | Section 3 |
| Theorem 1(c) | 0 < s <= 1 | VALID, by (b) and the non-homogeneous T1 theorem of Nazarov, Treil and Volberg | Section 3 |

Method for s = 1. (1) A monotone cubic functional replaces Plancherel's theorem: the scale derivative of t^{-d-2} int (G_t*nu)(G_{t/A}*nu)^2 dw is, for collinear triples, a quadratic form in derivatives along the line; by rotation invariance the deviation for general triples is quadratic in the angles, hence controlled by the curvature. (2) This gives square function estimates for all kernels with integral 0 along lines. (3) The off-diagonal terms are reduced to these square functions. (4) Spherical harmonics reduce a general K to the kernels c(|X|)X/|X|^2. (5) For Theorem 2, averaging over dilations u in [1,A] gives log A times the curvature, while all other terms are bounded independently of A.
Neither Wolff or Jones energies, beta-numbers, uniform rectifiability, nor a corona decomposition is used. Used from outside: the addition theorem for spherical harmonics, Markov's inequality for polynomials, and the T1 theorem in 1(c).

Conventions. supp(phi) in [0,R_0], R_0 >= 1. C, c > 0 depend only on d, s, phi. In Section 2, for a triple (x,y,z) the side lengths are a <= b <= c, the opposite angles A <= B <= C, and L = c is the longest side; so b >= L/2 and A <= pi/3.

## 1. Growth (Theorem 1(a))

Let mu have no atoms and let S_mu have norm N. Let A_0 >= 10 be a constant with (A_0/4)^s >= 4. Let B = B(x_0,r) be a ball with D := mu(B)/r^s > 0.

*Step 1.* Cover B by at most C_d A_0^d balls of radius r/A_0 centred in B; one of them, B' = B(y_0, r/A_0), has mu(B' n B) >= c A_0^{-d} mu(B). Let F = B' n B and G = B \ B(y_0, 4r/A_0). For x in G, y in F and t in (2r,4r): |x-y| < t, so phi(|x-y|/t) >= 1, and
(x-y).(x-y_0) >= |x-y_0|^2 - |x-y_0| r/A_0 >= (3/4)|x-y_0|^2. As phi >= 0, |R_t(1_F mu)(x)| >= t^{-s-1} (3/4) |x-y_0| mu(F) >= c A_0^{-1} r^{-s} mu(F). Hence S_mu(1_F)(x)^2 >= c A_0^{-2} r^{-2s} mu(F)^2 on G, and
N^2 mu(F) >= c A_0^{-2} r^{-2s} mu(F)^2 mu(G), that is mu(G) <= C A_0^2 N^2 r^{2s}/mu(F) <= C(A_0) N^2 r^{2s}/mu(B) = C(A_0) (N/D)^2 mu(B).

*Step 2.* So B_1 := B(y_0, 4r/A_0) satisfies mu(B_1) >= (1 - C(A_0)(N/D)^2) mu(B), and its radius is r_1 = 4r/A_0. If D >= D_0 := (2 C(A_0))^{1/2} N, then mu(B_1) >= mu(B)/2 and D_1 = mu(B_1)/r_1^s >= 2D.
Iterate: balls B_k of radius r_k -> 0 with D_k >= 2^k D and mu(B_{k+1}) >= (1 - C(A_0) N^2 D^{-2} 4^{-k}) mu(B_k). Hence mu(B_k) >= mu(B) prod_k (1 - 4^{-k}/2) =: c_0 mu(B) > 0 for all k. The centres satisfy |y_{k+1}-y_k| <= r_k, so they converge to a point p, and mu({p}) >= limsup mu(B(p, 3 r_k)) >= c_0 mu(B) > 0 (r_k decreases geometrically). This contradicts the absence of atoms. So D < D_0 = C N. QED

(If N = 0, the argument shows mu = 0. The hypothesis on atoms is needed: for mu = delta_0 one has S_mu = 0.)

## 2. Theorem 2 for 0 < s < 1

**2.1 An averaged function phi.** Let 0 < eta <= (1-s)/2, s' = s + eta in (s,1) and psi(r) = int_1^oo phi(r/u) u^{-s'-1} du/u. With R^psi_t nu(x) = int (x-y) t^{-s-1} psi(|x-y|/t) dnu(y) we have
R^psi_t nu = int_1^oo u^{-eta} R_{tu} nu du/u, so by Minkowski's inequality in L^2(dt/t)
 (int_0^oo |R^psi_t nu(x)|^2 dt/t)^{1/2} <= eta^{-1} S_nu(x).   (2.1)
The substitution v = r/u gives psi(r) = r^{-s'-1} int_0^r phi(v) v^{s'} dv. So psi(r) = c_0 r^{-s'-1} for r >= R_0, c_0 = int phi v^{s'} dv >= 1/2; psi(r) <= C(1+r)^{-s'-1}; and |r psi'(r)| = |phi(r) - (s'+1) psi(r)| <= C(1+r)^{-s'-1} a.e. Let kappa_t(X) = t^{-s-1} X psi(|X|/t). With C independent of eta:
 (k1) kappa_t(X) = c_0 t^{eta} X/|X|^{s'+1} if |X| >= R_0 t;  (k2) |kappa_t(X)| <= C t^{-s-1}|X|;  (k3) |kappa_t(X) - kappa_t(Y)| <= C |X-Y| t^{-s-1} (1 + m/t)^{-s'-1}, m = the distance from 0 to the segment [X,Y].

**2.2 Lemma (Riesz kernels of order sigma < 1).** For 0 < sigma < 1 and a triangle, p_sigma := cos A/(bc)^sigma + cos B/(ac)^sigma + cos C/(ab)^sigma >= c_sigma L^{-2 sigma}, with c_sigma > 0 bounded below on compact subsets of (0,1). (p_sigma is the symmetrization of X/|X|^{sigma+1}.)
*Proof.* cos A >= 1/2. If C <= pi/2, then p_sigma >= (1/2)(bc)^{-sigma}. Let C > pi/2. Then cos C >= -cos A cos B, so (abc)^sigma p_sigma >= a^sigma cos A + b^sigma cos B - c^sigma cos A cos B, and c = p + q with p = a cos B, q = b cos A. For p, q > 0: p^sigma + q^sigma - (p+q)^sigma >= (2-2^sigma) min(p,q)^sigma (the left side increases in max(p,q)). Hence
(abc)^sigma p_sigma >= a^sigma cos A (1 - cos^{1+sigma} B) + b^sigma cos B (1 - cos^{1+sigma} A) + (2-2^sigma) cos A cos B min(p,q)^sigma.
Here A < pi/4. If cos B <= 1/2, the first term is >= c a^sigma. If cos B > 1/2, then min(p,q) >= a/2 and the third term is >= c(2-2^sigma) a^sigma. So p_sigma >= c_sigma (bc)^{-sigma}. QED

**2.3 The integrated kernel.** For t_0 > 0 put F_{t_0}(x,y,z) = int_{t_0}^oo [kappa_t(x-y).kappa_t(x-z) + kappa_t(y-x).kappa_t(y-z) + kappa_t(z-x).kappa_t(z-y)] dt/t. *Claim:* there are eta, c_1 > 0 and A_1, C depending only on d, s, phi with
 F_{t_0} >= c_1 L^{-2s} if L >= A_1 t_0,  |F_{t_0}| <= C t_0^{-2s} if L <= A_1 t_0.
*Proof.* Let x be opposite to the shortest side a = |y-z|, and T = b/R_0. By (k2) the part t >= T is at most C L^2 T^{-2s-2} <= C_2 L^{-2s} in absolute value. Let t < T. The term at x is c_0^2 t^{2 eta} cos A (bc)^{-s'} >= c t^{2 eta} L^{-2s'}. If a >= R_0 t, all three terms are given by (k1) and the sum is c_0^2 t^{2 eta} p_{s'} >= c t^{2 eta} L^{-2s'}.
If a < R_0 t, the other two terms are kappa_t(y-z).[kappa_t(y-x) - kappa_t(z-x)], by (k2), (k3) at most C a^2 t^{-2s-2} (t/b)^{s'+1} in absolute value (the segment has distance >= b/2 from 0 if a <= b/2; for a > b/2 all lengths are comparable with t, and the bound is trivial). The integral over t > a/R_0 of this is C a^{1-s+eta} b^{-s'-1} <= C b^{-2s}. Altogether
F_{t_0} >= c_2 L^{-2s'} int_{t_0}^T t^{2 eta} dt/t - C_3 L^{-2s}, with c_2, C_3 independent of eta. The integral is (T^{2 eta} - t_0^{2 eta})/(2 eta) >= T^{2 eta}/(4 eta) if T >= 2^{1/(2 eta)} t_0. As T >= L/(2R_0), we get F_{t_0} >= (c_2'/eta - C_3) L^{-2s}. Fix eta small. The second bound follows from (k2). QED

**2.4 Consequence.** Let nu be finite with growth Lambda, delta > 0 and t_0 = delta/A_1. The kernels kappa_t are bounded for t >= t_0 (by C t^{-s}), so by Fubini's theorem and symmetrization 3 int int_{t_0}^oo |R^psi_t nu|^2 dt/t dnu = int int int F_{t_0} dnu^3. With (2.1) and the bound of 2.3 on {L <= delta},
 int int int_{L > delta} F_{t_0} dnu^3 <= 3 eta^{-2} int S_nu^2 dnu + C t_0^{-2s} nu^3{L <= delta} <= C(int S_nu^2 dnu + Lambda^2 nu(R^d)),   (2.2)
because nu^3{L <= delta} <= int nu(B(x,2 delta))^2 dnu(x). On {L > delta} we have F_{t_0} >= c_1 L^{-2s} > 0.

**2.5 The symmetrized kernel of T_{K,delta} is dominated pointwise by F_{t_0}.** int |T_{K,delta} nu|^2 dnu is the integral of K(x-y)K(x-z) over D = {|x-y| > delta, |x-z| > delta}, and L > delta on D. Where |y-z| <= delta, both |x-y|, |x-z| are comparable with L, and the integrand is <= C L^{-2s} <= C F_{t_0}. The rest of D is {all sides > delta}, a symmetric set, and there the symmetrized integrand is at most C L^{-2s} <= C F_{t_0}: let a = |y-z| be the shortest side; if a <= b/2, then |K(x-y)K(x-z)| <= C L^{-2s} and
|K(y-z)[K(y-x) - K(z-x)]| <= a^{-s} C a b^{-s-1} <= C b^{-2s}, because s <= 1; if a > b/2 every term is <= C L^{-2s}. Only |K| <= |X|^{-s}, |grad K| <= C|X|^{-s-1} were used. So int |T_{K,delta} nu|^2 dnu <= C int int int_{L > delta} F_{t_0} dnu^3, and Theorem 2 for 0 < s < 1 follows from (2.2), with M = 1. QED

*Disclosure.* The proof compares two symmetrized kernels; no energy and no geometric characterization is used. But the number L^{-2s} between them has an integral, int int int L^{-2s} dnu^3, that is comparable with the Wolff energy of nu. So for s < 1 the argument is close to the known one of Mateu, Prat and Verdera for the Riesz transform; the additional point is the averaging in 2.1.
*Numerics* (`code_blind_A/integrated.py`, phi = 1_[0,1), 4*10^5 triangles including very flat and very short ones): for s = 0.2, 0.5, 0.8, 0.9 the averaged kernel satisfies F_0 L^{2s} > 0, of size about 1/eta, for all tested eta, while the kernel without averaging is negative for some triangles. So the averaging is needed.

## 3. Theorem 1(b), (c) from (a) and Theorem 2

(b) Let nu = 1_Q mu. By (a), nu has growth Lambda = C N, and int S_nu^2 dnu = int_Q |S_mu 1_Q|^2 dmu <= N^2 mu(Q) (mu(Q) < oo). Theorem 2 gives int_Q |T_{K,delta}(1_Q mu)|^2 dmu <= C N^2 mu(Q).
The same proof gives, for every bounded Borel set E, int_E |T_{K,delta}(1_E mu)|^2 dmu <= C N^2 mu(E).   (3.1)
(c) *Imported theorem* (F. Nazarov, S. Treil, A. Volberg, The Tb-theorem on non-homogeneous spaces, Acta Math. 190 (2003), 151-239, Theorem 0.1 with p = 2, and Section 1.1 for BMO; read in the published version). Let mu(B(x,r)) <= r^s for all balls, and let T be a Calderon-Zygmund operator of order s with antisymmetric kernel (|K(x,y)| <= C|x-y|^{-s} and a Hoelder condition in each variable). Its canonical value (Tf,g) = (1/2) int int K(x,y)[f(y)g(x) - f(x)g(y)] dmu dmu extends to a bounded operator on L^2(mu) if and only if T1 is in BMO(mu), and the norm is bounded by a constant that depends only on the dimensions, the constants of the kernel and the BMO-norm of T1. Here one may take BMO = BMO^2_lambda(mu), lambda > 1: for every cube Q there is a number a_Q with int_Q |f-a_Q|^2 dmu <= C mu(lambda Q).
*Verification.* Dividing mu by C N we may assume growth 1 (this multiplies all norms by C N). Replace T_{K,delta} by the operator T with the odd kernel K(X) chi(|X|/delta), chi smooth, chi = 0 on [0,1/2], chi = 1 on [1,oo). These kernels are bounded and satisfy the Calderon-Zygmund conditions uniformly in delta. The difference to T_{K,delta} has a kernel <= C delta^{-s} supported in |X| <= delta; it is bounded on L^2(mu) with norm <= C N (Schur's test) and changes (3.1) only by a constant. Since the kernel of T is bounded and antisymmetric, the canonical value on a finite measure is the usual integral operator. Let mu_B = 1_B mu, B a large ball. For a cube Q, (3.1) with E = 2Q n B gives int_Q |T(1_{2Q} mu_B)|^2 dmu_B <= C N^2 mu_B(2Q), and |T(1_{(2Q)^c} mu_B)(x) - T(1_{(2Q)^c} mu_B)(x')| <= C N for x, x' in Q by the smoothness of K and the growth condition. So T1 is in BMO^2_2(mu_B) with constant C N, uniformly in delta and B. The theorem gives ||T||_{L^2(mu_B)} <= C N; let B increase to R^d. QED
This section is the same for s < 1 and s = 1. So Theorem 1 follows from Section 1 and Theorem 2.

## 4. The case s = 1: notation and three elementary lemmas

In Sections 4-9: s = 1, nu is a finite measure with growth Lambda, |nu| = nu(R^d), delta > 0. C depends only on d (in Section 9 also on phi). nu has no atoms, int exp(-|x-y|^2/(beta t^2)) dnu(y) <= C_beta Lambda t, and int_{|x-y|>=t} |x-y|^{-2} dnu(y) <= C Lambda/t.
kappa(x,y,z) = 1/R is the Menger curvature, R the circumradius; kappa = 2 sin(ang_x(y,z))/|y-z|, where ang_x(y,z) is the angle at x. For vectors X, Y, sin(X,Y) is the sine of the angle of the lines RX, RY (:= 0 if X = 0 or Y = 0); so sin(ang_x(y,z)) = sin(y-x,z-x).
 c_delta := int int int_{all sides > delta} kappa^2 dnu^3 (< oo),  E_delta := c_delta + Lambda^2 |nu|.

**4.1 (Melnikov-Verdera).** The symmetrization of the Riesz kernel is sum_{vertices} cos(angle)/(product of the adjacent sides) = kappa^2/2, and
 |int |R_delta nu|^2 dnu - c_delta/6| <= C Lambda^2 |nu|;   c_{delta/k} <= c_delta + C_k Lambda^2 |nu| (k >= 1).   (4.1)
*Proof.* int |R_delta nu|^2 dnu is the integral of (x-y).(x-z)/(|x-y|^2|x-z|^2) over {|x-y|, |x-z| > delta}. On {|y-z| > delta} symmetrize. On {|y-z| <= delta} one has |x-z| >= |x-y|/2, and the integral is at most int dnu(y) Lambda delta int_{|x-y|>delta} 2|x-y|^{-2} dnu(x) <= C Lambda^2|nu|. For the second claim: a triple with all sides > delta/k and |x-y| <= delta has kappa <= 2/|x-z|, |x-z| > delta/k; integrate. QED

**4.2 Lemma.** For beta >= 1:  int_delta^oo int int int t^{-2} sin^2(x-z,y-z) exp(-(|x-z|^2+|y-z|^2)/(beta t^2)) dnu^3 dt/t <= C_beta E_delta.
*Proof.* If all sides are > delta, the t-integral is <= C_beta sin^2/(|x-z|^2+|y-z|^2), and sin^2 = kappa^2 |x-y|^2/4 <= kappa^2(|x-z|^2+|y-z|^2)/2. The triples with one side <= delta have, for fixed t >= delta, nu^3-integral of the exponential <= C_beta |nu| (Lambda delta)(Lambda t) (integrate first over an endpoint of the short side), and int_delta^oo t^{-2} delta t dt/t = 1. QED

**4.3 Averaged directions.** For beta >= 1, z in R^d, t > 0 let V^beta_t(z) = int exp(-|z-x'|^2/(beta t^2)) dnu(x') and let rho^beta_{z,t}(dx') = V^beta_t(z)^{-1} exp(-|z-x'|^2/(beta t^2)) dnu(x'), a probability measure. For x' != z let u_{zx'} = (x'-z)/|x'-z|. Then
 int_delta^oo dt/t int dnu(z) int rho^beta_{z,t}(dx') int int t^{-2}[sin^2(x-z,u_{zx'}) + sin^2(y-z,u_{zx'})] exp(-(|x-z|^2+|y-z|^2)/(beta t^2)) dnu(x) dnu(y) <= C_beta E_delta.   (4.2)
*Proof.* In the first term the integral over y is V^beta_t(z); it cancels the normalization, and 4.2 applies. The second term is the same. QED
This cancellation is the reason for the choice of rho: no lower bound for the density of nu is ever needed.

**4.4 Lemma (no first order terms).** Let F(x,y,z;e), e a unit vector, be invariant under translations of (x,y,z) and under O(d) acting on x, y, z, e, and even in e. Let o be one of the points x, y, z, and X, Y the other two points minus o. Assume that F is C^2 in (X,Y) and |d^alpha F| <= B t^{-2-|alpha|} exp(-(|X|^2+|Y|^2)/(beta_0 t^2)) for |alpha| <= 2. Put s^2(e) = sin^2(X,e) + sin^2(Y,e) and g = exp(-(|X|^2+|Y|^2)/(2 beta_0 t^2)). Then, with C = C(beta_0):
(i) if F = 0 whenever X and Y are parallel to e, then |F(x,y,z;e)| <= C B t^{-2} s^2(e) g;
(ii) |F(x,y,z;e) - F(x,y,z;e')| <= C B t^{-2} (s^2(e) + s^2(e')) g for all unit vectors e, e'.
*Proof.* If s^2(e) >= 1/4 (or s^2(e') >= 1/4 in (ii)) this is trivial. Otherwise write X = (X.e)e + X_n, Y = (Y.e)e + Y_n. The map which is the identity on Re and -1 on the orthogonal complement is in O(d) and fixes e. So h(r) = F at ((X.e)e + r X_n, (Y.e)e + r Y_n) is an even C^2 function of r, and |h(1)-h(0)| <= max|h''|/2 <= C B t^{-4}(|X_n|^2+|Y_n|^2) exp(-(|X.e|^2+|Y.e|^2)/(beta_0 t^2)). Since |X_n| = |X| sin(X,e) and |X.e|^2 >= (3/4)|X|^2, this is <= C B t^{-2} s^2(e) g. In (i), h(0) = 0.
(ii) Let F0(p,q) = F at X = pe, Y = qe. By O(d)-invariance F0 does not depend on e, and as F is even in e, F0(-p,-q) = F0(p,q). So we may change the signs of e and e' and assume X.e >= 0, X.e' >= 0 (if X = 0, use Y). As s^2(e) < 1, |X_n.Y_n| < |(X.e)(Y.e)| if X, Y != 0, so (X.e)(Y.e) has the sign of X.Y; the same for e'. Hence Y.e and Y.e' have the same sign, and |X.e - X.e'| <= |X|(sin^2(X,e)+sin^2(X,e')), because 0 <= 1 - cos a <= sin^2 a on [0,pi/2]; similarly for Y. By the bound for the gradient, |F0(X.e,Y.e) - F0(X.e',Y.e')| <= C B t^{-3}(|X|+|Y|)(s^2(e)+s^2(e')) exp(-(3/4)(|X|^2+|Y|^2)/(beta_0 t^2)). Together with the first part this proves (ii). QED

## 5. A cubic functional (the substitute for Plancherel's theorem)

G_t(X) = exp(-2|X|^2/t^2), v_t = G_t * nu. For A >= 1, beta >= 4 and u = u_{zx'} put
 E_{A,beta}(t) = t^{-d} int dnu(z) int rho^beta_{z,t}(dx') int_{R^d} G_t(w-z) |d_u v_{t/A}(w)|^2 dw.

**5.1 Proposition.** int_delta^oo E_{A,beta}(t) dt/t <= C_beta A^N E_delta, N = N(d).
*Proof.* Let tau = t/A, VV_t(x,y,z) = t^{-d-2} int G_t(w-z) G_tau(w-x) G_tau(w-y) dw and V(t) = int VV_t dnu^3 = t^{-d-2} int v_t v_tau^2 dw. As G_tau <= G_t,
 0 <= V(t) <= t^{-d-2} int v_t^3 dw = c_d t^{-2} int int int exp(-(2/3)(|x-y|^2+|y-z|^2+|z-x|^2)/t^2) dnu^3 <= C Lambda^2 |nu|.   (5.1)
Let D_t = -t d/dt VV_t, so int_delta^T int D_t dnu^3 dt/t = V(delta) - V(T) <= C Lambda^2|nu|. For a unit vector e let
 T1_e = (1/2) A^{-2} t^{-d} int G_t(w-z) d_e G_tau(w-x) d_e G_tau(w-y) dw,
 T2_e = (1/4)(1+A^{-2}) t^{-d} int d_e G_t(w-z) d_e G_tau(w-x) G_tau(w-y) dw,  T3_e = the same with x and y interchanged.

*(a) If x, y, z lie on a line parallel to e, then D_t = T1_e + T2_e + T3_e.* Let w_1 = w.e. The integral over the d-1 orthogonal directions gives the factor c_A t^{d-1} in each of these quantities. So VV_t = c_A t^{-3} int g_t(w_1-z) g_tau(w_1-x) g_tau(w_1-y) dw_1 with g_t(r) = exp(-2r^2/t^2), and t d_t g_t = (t^2/4) g_t'' + g_t, t d_t g_tau = (t^2/(4A^2)) g_tau'' + g_tau. The terms without derivatives cancel (3 - 3 = 0), and
 D_t = -(c_A/(4t)) int [g_t'' g_tau g_tau + A^{-2} g_t g_tau'' g_tau + A^{-2} g_t g_tau g_tau''] dw_1.
Integrate each second derivative by parts once: D_t = (c_A/(4t)) int [(1+A^{-2}) g_t' g_tau' g_tau + (1+A^{-2}) g_t' g_tau g_tau' + 2A^{-2} g_t g_tau' g_tau'] dw_1. This is T2_e + T3_e + T1_e.

*(b) The general triple.* VV_t = c_A t^{-2} exp(-[4A^2|x-z|^2 + 4A^2|y-z|^2 + 4A^4|x-y|^2]/((2+4A^2)t^2)), and all three coefficients 4A^2/(2+4A^2), 4A^4/(2+4A^2) are >= 2/3. T1, T2, T3 are second derivatives of VV_t in the points, times powers of t and A. So D_t and the Ti_e satisfy the hypotheses of 4.4 for each choice of o, with beta_0 = 2 and B = C A^N; they are even in e. Let e_0 = u_{zx}. Apply 4.4(i) to D_t - T1_e - T2_e - T3_e with e = e_0, o = z, and 4.4(ii), with e = e_0 and e' = u_{o x'}, to T1 with o = z, to T2 with o = y and to T3 with o = x (o is the point whose factor is not differentiated). The sines with e_0 that occur are 0, sin(ang_z(x,y)), sin(ang_x(y,z)). Average over x' with rho^beta_{o,t}(dx'), integrate over dnu^3 and over t in [delta,T]. By 4.2 and (4.2) the errors are <= C_beta A^N E_delta (for the terms with e_0 use exp(-(|x-y|^2+|z-y|^2)/(4t^2)) <= exp(-(|x-y|^2+|x-z|^2)/(12t^2)), and the like). The main terms are
 int dnu^3 int rho^beta_{z,t}(dx') T1_{u_{zx'}} = (1/2) A^{-2} E_{A,beta}(t),
 int dnu^3 int rho^beta_{y,t}(dx') T2_{u_{yx'}} = (1/4)(1+A^{-2}) t^{-d} int dnu(y) int rho^beta_{y,t}(dx') int G_tau(w-y) d_u v_t(w) d_u v_tau(w) dw =: M(t), and the same M(t) for T3.
Since G_tau <= G_t: |2M(t)| <= (1/4)A^{-2} E_{A,beta}(t) + A^2 E_{1,beta}(t); for A = 1, 2M(t) = E_{1,beta}(t). Therefore
 A = 1: (3/2) int_delta^T E_{1,beta} dt/t <= C_beta E_delta;  A >= 1: (1/4)A^{-2} int_delta^T E_{A,beta} dt/t <= A^2 int_delta^T E_{1,beta} dt/t + C_beta A^N E_delta.
(For finite T all integrals are finite.) Let T -> oo. QED

**5.2 Corollary (values on lines).** For A >= 1, beta >= 16 let H_{A,beta}(t) = int dnu(z) int rho^beta_{z,t}(dx') int_R |d_u v_{t/A}(z+su)|^2 exp(-s^2/t^2) ds/t. Then int_delta^oo H_{A,beta}(t) dt/t <= C_beta A^N E_delta.
*Proof.* G_tau = C tau^{-d} G_{tau/2^{1/2}} * G_{tau/2^{1/2}} (Lebesgue measure), so by Cauchy-Schwarz |d_u v_tau(w)|^2 <= C tau^{-d} int G_{tau/2^{1/2}}(w-w') |d_u v_{tau/2^{1/2}}(w')|^2 dw'. For w = z+su: G_{tau/2^{1/2}}(w-w') <= exp(-4|w-w'|^2/t^2), and |z-w'|^2/2 <= (3/4)s^2 + (3/2)|w-w'|^2, so int exp(-s^2/t^2) G_{tau/2^{1/2}}(z+su-w') ds/t <= C G_{2t}(z-w'). As rho^beta_{z,t} = rho^{beta/4}_{z,2t}, H_{A,beta}(t) <= C A^d E_{2^{3/2} A, beta/4}(2t). Use 5.1. QED

## 6. Square functions

g_l(s) = exp(-2*4^l s^2), l = 0, 1, 2, ... (s real).

**6.1 Lemma.** Let p >= 2, E in C^p(R), supp E in [-8,8], ||E||_{C^p} <= 1. Then E = sum_{l>=0} g_l * a_l with |a_l(s)| <= C_p 2^{-l(p-1)} exp(-c_p s^2); a_l depends linearly on E and is even if E is even. The series of the derivatives of order < p converge absolutely.
*Proof.* Let p_sigma be the Gaussian density of variance sigma (p_0 = the unit mass at 0), so p_{sigma_l} = C^{-1} 2^l g_l with sigma_l = 4^{-l-1}. Take J with 2J+2 >= p and numbers c_0,...,c_J with sum c_i = 1, sum c_i 4^{-ij} = 0 for 1 <= j <= J (Vandermonde). Then q_l = sum_i c_i p_{sigma_{l+i}} has integral 1 and vanishing moments of orders 1,...,2J+1, and E = q_0 * E + sum_{l>=0} (q_{l+1}-q_l) * E uniformly. Moreover q_{l+1} - q_l = p_{sigma_{l+J+1}} * m_l, where m_l = sum_i c_i (p_{sigma_{l+1+i}-sigma_{l+J+1}} - p_{sigma_{l+i}-sigma_{l+J+1}}) is an even finite measure, the image of m_0 under s -> 2^{-l}s, with Gaussian tails, and its moments of orders 0,...,2J+1 vanish (compare the moment generating functions). By Taylor's formula |m_l * E| <= C 2^{-lp}; for |s| >= 16, |m_l * E(s)| <= |m_l|({|r| >= |s|/2}) <= C exp(-c 4^l s^2) <= C 2^{-lp} exp(-c's^2). Put a_{l+J+1} = C^{-1} 2^{l+J+1} m_l * E, and distribute the terms of q_0 * E over the indices 0,...,J. QED

**6.2 Proposition.** There is p_0 = p_0(d) such that the following holds. For t >= delta let f_t in C^{p_0}(R), supp f_t in [-8,8], ||f_t||_{C^{p_0}} <= 1, measurable in t, and let either
(i) all f_t be even with int_R f_t = 0, k_t(X) = t^{-1} f_t(|X|/t); or (ii) all f_t be odd, k_t(X) = t^{-1} f_t(|X|/t) X/|X|.
Then int_delta^oo int |k_t*nu|^2 dnu dt/t <= C E_delta.
(Such kernels are called *null kernels at scale t of norm <= 1*. On a line this is Plancherel's theorem together with nu <= Lambda dx.)
*Proof.* F_t(s) = int_{-oo}^s f_t has support in [-8,8] in both cases. Let a_l = a_{l,t} be the functions of 6.1 for F_t with p = p_0+1; so f_t = sum_l g_l' * a_l, |a_l(s)| <= C 2^{-l p_0} exp(-c_0 s^2). For z in R^d and a unit vector e put
 L_t(z,e) = sum_l int_R a_l(r) (d_e v_{2^{-l}t})(z - tre) dr = int P_{t,e}(y-z) dnu(y),  P_{t,e}(Y) = t^{-1} sum_l (g_l' * a_l)(-Y.e/t) exp(-2*4^l |Y_n|^2/t^2),
where Y_n = Y - (Y.e)e; indeed G_{2^{-l}t}(z + he - y) = g_l((h - Y.e)/t) exp(-2*4^l|Y_n|^2/t^2) for Y = y-z.
*Claim:* with some c > 0, |k_t(-Y) - P_{t,e}(Y)| <= C t^{-1} sin^2(Y,e) exp(-c|Y|^2/t^2) in case (i), and |k_t(-Y) - P_{t,e}(Y)e| <= C t^{-1} sin(Y,e) exp(-c|Y|^2/t^2) in case (ii). All terms are <= C t^{-1} exp(-c|Y|^2/t^2), so let sin^2(Y,e) <= 1/2. As |g_l' * a_l|(s) <= C 2^{-l p_0} exp(-c s^2) and 1 - exp(-2*4^l|Y_n|^2/t^2) <= 2*4^l |Y|^2 sin^2(Y,e)/t^2, P_{t,e}(Y) differs from t^{-1} f_t(-Y.e/t) by an admissible term. Moreover |Y| - |Y.e| <= |Y| sin^2(Y,e). In case (i) f_t is even and Lipschitz, and the claim follows. In case (ii) let q = sgn(Y.e); k_t(-Y) = -t^{-1} f_t(|Y|/t) Y/|Y|, |Y/|Y| - qe| <= 2 sin(Y,e), and -q f_t(|Y.e|/t) = f_t(-Y.e/t).
By Cauchy-Schwarz, for every e, |k_t*nu(z)|^2 <= 2|L_t(z,e)|^2 + C t^{-2} V^beta_t(z) int sin^2(y-z,e) exp(-|y-z|^2/(beta t^2)) dnu(y), if beta >= 1/c. Put e = u_{zx'} and average with rho^beta_{z,t}(dx'). The last term becomes C t^{-2} int int sin^2(y-z,x'-z) exp(-(|y-z|^2+|x'-z|^2)/(beta t^2)) dnu(y) dnu(x'), and by 4.2 its integral over dnu(z) dt/t is <= C E_delta. Finally
 |L_t(z,e)|^2 <= C sum_l 2^{-l p_0} int |d_e v_{2^{-l}t}(z+se)|^2 exp(-c_0 s^2/t^2) ds/t,
so with b = max(1, c_0^{-1/2}) and t_1 = bt the integral over dnu(z) and rho is <= C sum_l 2^{-l p_0} H_{b2^l, beta/b^2}(bt). If beta >= 16b^2 and p_0 > N, then 5.2 gives the bound C sum_l 2^{-l p_0}(b2^l)^N E_delta <= C E_delta. QED
By (4.1), the same holds for t >= delta/k, with C = C(k); we use this without comment.

**6.3 Lemma.** c^log_delta := int int int_{all sides > delta} kappa^2 log(longest side/shortest side) dnu^3 <= C E_delta.
*Proof.* Fix zeta in C_c^oo((1/2,2)), zeta >= 0, sum_{i in Z} zeta(2^i r) = 1 for r > 0. Let theta_s(x) = s^{-1} int zeta(|x-y|/s) dnu(y), Q_{s,t}(x) = int int zeta(|x-y|/s) zeta(|x-z|/t) sin^2(y-x,z-x) dnu(y) dnu(z) <= s t theta_s theta_t, and for r >= 1, S(r) = int_{delta/4}^oo (rs)^{-2} int Q_{s,rs} dnu ds/s.
*(a)* By 4.2 (for delta/8), int_1^oo S(r) dr/r <= C int_{s>=delta/4} int_{t>=s} t^{-2} int Q_{s,t} dnu dt/t ds/s <= C E_delta.
*(b)* c^log_delta <= C E_delta + C int_2^oo (1+log r) S(r) dr/r: if the longest side is <= 16 times the shortest, the logarithm is bounded. Otherwise let x be an end point of the shortest side xy; then |y-z| and |x-z| are comparable with the longest side and kappa^2 <= C sin^2(y-x,z-x)/|x-z|^2.
*(c) For r >= 2^8: S(r) <= C r^{-3/8} S(r^{1/2}) + C r^{-1}(log r)^2 E_delta.* Fix x, s, t = rs, u = r^{1/2}s. If theta_u >= r^{-1/8} max(theta_s,theta_t) > 0, integrate sin^2(y-x,z-x) <= 2 sin^2(y-x,y'-x) + 2 sin^2(y'-x,z-x) against zeta(|x-y'|/u) dnu(y'): u theta_u Q_{s,t} <= 2 t theta_t Q_{s,u} + 2 s theta_s Q_{u,t}, hence
t^{-2} Q_{s,t} <= 2 r^{1/8} [(u/t) u^{-2} Q_{s,u} + (s/u) t^{-2} Q_{u,t}] = 2 r^{-3/8} [u^{-2} Q_{s,u} + t^{-2} Q_{u,t}], and both terms lead to S(r^{1/2}).
Otherwise theta_u <= max(theta_s,theta_t)/2. Let n = floor((1/2) log_2 r), q = r^{1/(2n)} in [2,4). Then max(theta_s,theta_t) <= 2 sum_{0<=j<2n} |theta_{q^j s} - theta_{q^{j+1}s}|, so t^{-2} Q_{s,t} <= r^{-1} theta_s theta_t <= C r^{-1} log r sum_j |theta_{q^j s} - theta_{q^{j+1} s}|^2. The kernel of theta_s - theta_{qs} is s^{-1}[zeta(|X|/s) - q^{-1} zeta(|X|/(qs))], a multiple of a null kernel (i) at scale s. By 6.2 the integral over dnu ds/s is <= C r^{-1}(log r)^2 E_delta.
*(d)* By (c) and (a), int_{2^8}^oo (1+log r) S(r) dr/r <= C int_{2^4}^oo S(r') dr'/r' + C E_delta <= C E_delta (r = r'^2, and (1+2 log r') r'^{-3/4} <= C). For r <= 2^8 use (a). QED

## 7. The main bilinear estimate

**7.1 Proposition.** There is p_1 = p_1(d) such that the following holds. For t >= delta let h_t, h'_t in C_c^{p_1}((1/2,2)) have C^{p_1}-norm <= 1 (measurable in t), k_t(X) = h_t(|X|/t) X/|X|^2, k'_t(X) = h'_t(|X|/t) X/|X|^2. Let w(s,t), delta <= s < t, be measurable, |w(s,t)| <= 1 + log(t/s). Then
 | int int_{delta<=s<t} w(s,t) [int (k_s*nu).(k'_t*nu) dnu] ds/s dt/t | <= C E_delta.
*Remark.* The double integral converges absolutely: since k_s is odd, int (k_s*nu).(k'_t*nu) dnu = (1/2) int int k_s(x-y).[k'_t*nu(x) - k'_t*nu(y)] dnu dnu, so for s <= t
 |int (k_s*nu).(k'_t*nu) dnu| <= C (s/t) Lambda |nu| min(Lambda, |nu|/t).   (7.1)
*Proof.* Let W_t(X) = int_delta^t w(s,t) k_s(X) ds/s = w_t(|X|) X/|X|^2. The function w_t vanishes outside (delta/2, 2t), and |(r d_r)^i w_t(r)| <= C lambda_t(r) for i <= p_1, lambda_t(r) := 1 + log^+(t/r). Let I be the double integral. By the oddness of W_t,
 2I = int_delta^oo dt/t int int int Phi_t(x-y, x-z) dnu^3,  Phi_t(X,Y) = W_t(X).[k'_t(Y) - k'_t(Y-X)].

*Step 1: flattening.* Let j_t(b) = h'_t(|b|/t)/b, an odd function in C^{p_1}(R) supported in t/2 <= |b| <= 2t, |j_t^{(i)}| <= C t^{-1-i}; k'_t(bf) = j_t(b) f for unit vectors f. For a > 0 let Phi0_t(a,b) = w_t(a) int_0^1 j_t'(b - ha) dh. *Claim:* with q = sgn(X.Y),
 |Phi_t(X,Y) - Phi0_t(|X|, q|Y|)| <= C lambda_t(|X|) t^{-2} sin^2(X,Y), and both functions vanish unless delta/2 < |X| < 2t, |Y| <= 4t.   (7.2)
Let f = X/|X| and U(Y) = f.(d_f k'_t)(Y). Then Phi_t(X,Y) = w_t(|X|) int_0^1 U(Y - hX) dh. As k'_t(OY) = O k'_t(Y) for O in O(d), U(OY) = U(Y) if O fixes f; in particular U is even in the component Y_n of Y orthogonal to f, so U(Y-hX) = U((Y.f - h|X|)f) + O(t^{-4}|Y_n|^2), and U(bf) = j_t'(b). So Phi_t(X,Y) = Phi0_t(|X|,Y.f) + O(lambda_t t^{-2} sin^2(X,Y)) for |Y| <= 4t. Finally | |Y.f| - |Y| | <= |Y| sin^2(X,Y) and |j_t''| <= C t^{-3}.
*The error.* int_delta^oo dt/t int int int lambda_t(|x-y|) t^{-2} sin^2(x-y,x-z) 1(delta/2 < |x-y| <= 2t, |x-z| <= 5t) dnu^3 <= C E_delta.   (7.3)
If all sides are > delta, let m = max(|x-y|,|x-z|). The t-integral is <= C m^{-2}(1+log(m/|x-y|)) sin^2(x-y,x-z), and sin^2 = kappa^2|y-z|^2/4 <= kappa^2 m^2; so this part is <= C(c_delta + c^log_delta) <= C E_delta by 6.3. The triples with a side <= delta contribute for fixed t at most C|nu|(Lambda delta)(Lambda t) t^{-2}(1+log(t/delta)); integrate over t >= delta.

*Step 2: separation of variables.* Let S_t(a,b) = t^2 int_0^1 j_t'(t(b-ha)) dh for real a, b. It is bounded in C^{p_1-1}(R^2), S_t(-a,-b) = S_t(a,b), int S_t(a,b) db = 0, and S_t(a,.) is supported in [-5,5] if |a| <= 3; Phi0_t(ta,tb) = w_t(ta) t^{-2} S_t(a,b) for a > 0. Let chi in C_c^oo((-3,3)) be even, chi = 1 on [-2,2]. The Fourier series in a (period 6) gives, for |a| <= 2,
 S_t(a,b) = sum_{n>=0} [cos(pi n a/3) A_{t,n}(b) + sin(pi n a/3) B_{t,n}(b)],
with A_{t,n} even, int A_{t,n} = 0, B_{t,n} odd, supports in [-5,5], C^{p_0}-norms <= C(1+n)^{-p_0-3}, if p_1 >= 2p_0+4. In (7.2) we have |X| < 2t, and |q - (X/|X|).(Y/|Y|)| <= sin^2(X,Y). So by (7.2), (7.3)
 2I = sum_n int_delta^oo dt/t [ int (P_{t,n}*nu)(A^_{t,n}*nu) dnu + int (Q_{t,n}*nu).(B^_{t,n}*nu) dnu ] + O(E_delta),
 P_{t,n}(X) = t^{-1} w_t(|X|) cos(pi n|X|/(3t)), A^_{t,n}(X) = t^{-1} A_{t,n}(|X|/t), Q_{t,n}(X) = t^{-1} w_t(|X|) sin(pi n|X|/(3t)) X/|X|, B^_{t,n}(X) = t^{-1} B_{t,n}(|X|/t) X/|X|.
A^_{t,n} and B^_{t,n} are null kernels at scale t of norm <= C(1+n)^{-p_0-3}.

*Step 3: P and Q.* Let t_i = 2^{-i}t. On (0,2t), 1 = sum_{i>=-1} zeta(r/t_i), and w_t(r) zeta(r/t_i) = 0 unless t_i > delta/4. The functions r -> w_t(t_i r) zeta(r) sin(pi n 2^{-i} r/3) have C^{p_0}-norm <= C(1+|i|)(1+n)^{p_0+1} 2^{-i}; since t^{-1} = 2^{-i} t_i^{-1}, the corresponding piece of Q_{t,n} is a null kernel (ii) at scale t_i of norm <= C(1+|i|)(1+n)^{p_0+1}4^{-i}. By Cauchy-Schwarz and 6.2 (for t_i and for t), the terms with Q are <= C sum_{i,n} (1+|i|) 4^{-i}(1+n)^{-2} E_delta <= C E_delta.
For P let w^i(r) = w_t(t_i r) zeta(r) cos(pi n 2^{-i} r/3), r > 0, extended to an even function; b_i = int_R w^i, |b_i| <= C(1+|i|). Fix an even psi in C_c^oo((-2,2)) with int_R psi = 1, and let M(r) = psi(2r) - psi(r)/2, so int_R M = 0. From psi(r/t_m) = 2^{-(m+1)} psi(r/(2t)) + sum_{-1<=i<m} 2^{-(m-1-i)} M(r/t_i) we get
 w_t(r) cos(pi n r/(3t)) = b_{t,n} psi(r/(2t)) + sum_{i>=-1} n^i(r/t_i),  n^i = w^i - b_i psi + b~_i M,  b~_i = sum_{m>i} 2^{-(m-1-i)} b_m,  b_{t,n} = sum_{m>=-1} 2^{-(m+1)} b_m.
Here |b_{t,n}| <= C, |b~_i| <= C(1+|i|), n^i is even with integral 0, and n^i = 0 unless t_i > delta/4. So t^{-1} n^i(|X|/t_i) is a null kernel (i) at scale t_i of norm <= C 2^{-i}(1+|i|)(1+n)^{p_0}, and by 6.2 these terms contribute at most C sum_{i,n} 2^{-i}(1+|i|)(1+n)^{-3} E_delta. There remains
 Theta = int_delta^oo dt/t int int int T_t(x,y,z) dnu^3,  T_t(x,y,z) = t^{-2} psi(|x-y|/(2t)) f_t(|x-z|/t),  f_t = sum_n b_{t,n} A_{t,n},
where f_t is even, int f_t = 0, supp f_t in [-5,5], and its C^{p_0}-norm is <= C.

*Step 4: |Theta| <= C E_delta.* Let E_t'' = f_t, E_t compactly supported in [-5,5] and even (possible because int f_t = int r f_t(r) dr = 0). By 6.1, E_t = sum_l g_l * a_l with a_l even, |a_l(r)| <= C 2^{-l(p_0+1)} exp(-c r^2); similarly psi_2(r) := psi(r/2) = sum_m g_m * a'_m, |a'_m(r)| <= C 2^{-m(p_0+1)} exp(-c r^2). Let g~_l(r) = exp(-4*4^l r^2); then g_l = C 2^l g~_l * g~_l and f_t = sum_l C 2^l g~_l' * g~_l' * a_l. For real x, y, z write psi_2(x-y) = psi_2(h-y) + [psi_2(x-y) - psi_2(h-y)] in
 psi_2(x-y) f_t(x-z) = sum_l C 2^l int int a_l(r) psi_2(x-y) g~_l'(x-h) g~_l'(h-r-z) dh dr.
In the first part put h = y+k, in the second part h = x+k and psi_2(x-y) - psi_2(x+k-y) = -k int_0^1 psi_2'(x+jk-y) dj. This gives psi_2(x-y) f_t(x-z) = F1 + F2,
 F1 = -sum_l C 2^l int int a_l(r) psi_2(k) g~_l'(y+k-x) g~_l'(y+k-r-z) dk dr,
 F2 = sum_{l,m} C 2^l int int int int_0^1 a_l(r) a'_m(r') k g~_l'(k) g_m'(x+jk-r'-y) g~_l'(x+k-r-z) dj dk dr dr'.
In each term two factors are derivatives, and the third point (y in F1, x in F2) occurs in no derivative. Now let x, y, z in R^d and let e be a unit vector. With tau_l = 2^{-l}t/2^{1/2}, so that G_{tau_l}(X) = exp(-4*4^l|X|^2/t^2), define
 F1_t(x,y,z;e) = -t^{-2} sum_l C 2^l int int a_l(r) psi_2(k) [t d_e G_{tau_l}](y+tke-x) [t d_e G_{tau_l}](y+t(k-r)e-z) dk dr,
 F2_t(x,y,z;e) = t^{-2} sum_{l,m} C 2^l int int int int_0^1 a_l(r) a'_m(r') k g~_l'(k) [t d_e G_{2^{-m}t}](x+t(jk-r')e-y) [t d_e G_{tau_l}](x+t(k-r)e-z) dj dk dr dr'.
These functions are invariant under translations and O(d), and even in e (substitute (k,r,r') -> -(k,r,r'); a_l, a'_m, psi_2 and k g~_l'(k) are even). If x, y, z lie on a line parallel to e, then T_t = F1_t + F2_t. If p_0 is large enough, T_t, F1_t, F2_t satisfy the hypotheses of 4.4 with B = C and some beta_0 = beta_0(d), for each choice of o (a derivative costs a factor 2^l or 2^m; for T_t use that psi and f_t are even and C^4). As in 5.1(b), with e_0 = u_{yx}, 4.4(i) for T_t - F1_t - F2_t and 4.4(ii) for F1_t with o = y and F2_t with o = x, 4.2 and (4.2) give, for beta large,
 |Theta| <= int_delta^oo (|M1(t)| + |M2(t)|) dt/t + C E_delta,
 M1(t) = -sum_l C 2^l int dnu(y) int rho^beta_{y,t}(dx') int int a_l(r) psi_2(k) d_u v_{tau_l}(y+tku) d_u v_{tau_l}(y+t(k-r)u) dk dr, u = u_{yx'},
 M2(t) = sum_{l,m} C 2^l int dnu(x) int rho^beta_{x,t}(dx') int int int int_0^1 a_l(r) a'_m(r') k g~_l'(k) d_u v_{2^{-m}t}(x+t(jk-r')u) d_u v_{tau_l}(x+t(k-r)u) dj dk dr dr', u = u_{xx'}.
Use |ab| <= (a^2+b^2)/2 and integrate the coefficients over all variables but the position k, k-r or jk-r' on the line; the resulting densities are <= C 2^{-(l+m)(p_0-1)} exp(-c(.)^2) (m = 0 for M1). Hence |M1(t)| + |M2(t)| is at most a sum of terms C 2^{-(l+m)(p_0-1)} [H_{C2^l,beta'}(Ct) + H_{C2^m,beta'}(Ct)], and 5.2 gives |Theta| <= C E_delta, if p_0 > N+1 and beta is large. QED

## 8. Theorem 3

**8.1 Radial factors.** Let c : (0,oo) -> R be 0 on (0,delta/2] and near oo, with |(r d_r)^i c| <= 1 for i <= p_1, and K_c(X) = c(|X|) X/|X|^2. Then int |K_c*nu|^2 dnu <= C E_delta.
*Proof.* Let eta in C_c^oo((1/2,2)), int eta(r) dr/r = 1. Then K_c = int_{delta/4}^oo k_t dt/t with k_t(X) = c(|X|) eta(|X|/t) X/|X|^2 = h_t(|X|/t) X/|X|^2, h_t(r) = c(tr) eta(r), and int |K_c*nu|^2 dnu = 2 int int_{s<t} int (k_s*nu).(k_t*nu) dnu ds/s dt/t. Use 7.1 with w = 1 (for delta/4) and (4.1). QED

**8.2 Spherical harmonics.** For m odd let Y_{m,1},...,Y_{m,h_m} be an orthonormal basis of the real spherical harmonics of degree m in L^2(S^{d-1}); h_m <= C m^{d-2}. The addition theorem is sum_j Y_{m,j}(w) Y_{m,j}(w') = (h_m/|S^{d-1}|) P_m(w.w'), where the polynomial P_m has degree m, is odd, P_m(1) = 1 and |P_m| <= 1 on [-1,1]; so |P_m'| <= m^2 there (Markov). Let c be as in 8.1 and K_{m,j}(X) = c(|X|) Y_{m,j}(X/|X|)/|X|. *Claim:*
 sum_j int |K_{m,j}*nu|^2 dnu <= C h_m m^2 E_delta.   (8.1)
*Proof.* The left side is (h_m/|S^{d-1}|) times int int int [c(|x-y|) c(|x-z|)/(|x-y||x-z|)] P_m(cos ang_x(y,z)) dnu^3. Write P_m(u) = u + e_m(u). The part with u is int |K_c*nu|^2 dnu <= C E_delta. The polynomial e_m is odd, e_m(1) = e_m(-1) = 0, |e_m'| <= 1+m^2, so |e_m(u)| <= 2m^2(1-u^2) up to a constant. Let S(x,y,z) be the sum over the three vertices of c c e_m(cos)/(product of the adjacent sides). *For every triangle |S| <= C m^2 kappa^2.* Let a = |x-y| be the shortest side, b = |x-z|, b' = |y-z|, and alpha, alpha', gamma the angles at x, y, z; b/2 <= b' <= 2b, sin alpha = b' kappa/2, sin alpha' = b kappa/2, sin gamma = a kappa/2, gamma <= pi/3, so gamma <= C a kappa.
At z: |e_m(cos gamma)|/(bb') <= C m^2 a^2 kappa^2/(bb') <= C m^2 kappa^2. At x and y together: since cos alpha' = -cos(alpha+gamma) and e_m is odd, the sum is
 (c(a)/a) { [c(b)/b - c(b')/b'] e_m(cos alpha) + [c(b')/b'] [e_m(cos alpha) - e_m(cos(alpha+gamma))] }.
|c(b)/b - c(b')/b'| <= C a/b^2 and |e_m(cos alpha)| <= C m^2 b'^2 kappa^2. The function h -> e_m(cos h) has derivative at most C m^2 |sin h| <= C m^2 (sin alpha + gamma) <= C m^2 b kappa on [alpha,alpha+gamma], so the second difference is <= C m^2 a b kappa^2. Altogether <= C m^2 kappa^2.
S = 0 if two sides are <= delta/2. If one side is <= delta and the two others are > delta/2, then kappa <= 2/|x-z| with |x-z| > delta/2 (x the end point of that side), and the integral over such triples is <= C Lambda^2 |nu|. So int |S| dnu^3 <= C m^2 E_delta. QED

**8.3 Theorem 3 (all K in K(1,M), M = M(d) := p_1 + 2d).** Let chi in C^oo(R), chi = 0 on (-oo,1/2], chi = 1 on [1,oo), and K^R(X) = K(X) chi(|X|/delta) chi(2R/|X|). As |K| <= 1/|X|, |T_{K,delta}nu - K^R*nu| <= 2 Lambda + |nu|/(2R). Expand r K^R(rw) = sum_{m odd} sum_j c_{m,j}(r) Y_{m,j}(w) (K is odd; the series converges uniformly). For i <= p_1 the function w -> (r d_r)^i [r K^R(rw)] has C^{2d}(S^{d-1})-norm <= C, uniformly in r, delta, R, so by Green's formula |(r d_r)^i c_{m,j}| <= C (m(m+d-2))^{-d} <= C m^{-2d}. By (8.1), applied to C^{-1}m^{2d} c_{m,j}, ||K_{m,j}*nu||_{L^2(nu)} <= C m^{-2d} m^{(d-2)/2} m E_delta^{1/2}. Sum over j <= C m^{d-2} and m (the exponent is -2d + 1 + 3(d-2)/2 < -1), and let R -> oo:
 int |T_{K,delta} nu|^2 dnu <= C E_delta = C (c_delta + Lambda^2 |nu|).   (8.2)
By (4.1), c_delta <= 6 int |R_delta nu|^2 dnu + C Lambda^2|nu|. This is Theorem 3. QED

## 9. Theorem 2 for s = 1

Let supp phi in [0,R_0], and let w_0 in C^oo(R) be nondecreasing, 0 on (-oo,1/2], 1 on [1,oo). Put Om(r) = int_0^{R_0} phi(v) v w_0(r/v) dv, m_0 = int_0^{R_0} phi(v) v dv >= 1/2. Only v <= 2r contributes, so Om = m_0 on [R_0,oo) and |(r d_r)^i Om(r)| <= C_i min(1,r^2).

**9.1 Averaging.** Let A >= 2 and R^A_t nu = int_0^oo [w_0(u) - w_0(u/A)] R_{tu} nu du/u. The bracket is in [0,1] and supported in [1/2,A], so by Minkowski's inequality (int_0^oo |R^A_t nu(x)|^2 dt/t)^{1/2} <= log(2A) S_nu(x). With v = |X|/(tu) the kernel of R^A_t is X|X|^{-2}[Om(|X|/t) - Om(|X|/(At))] = int_t^{At} r_s(X) ds/s, r_s(X) = eta_0(|X|/s) X/|X|^2, eta_0(r) = r Om'(r), and |(r d_r)^i eta_0| <= C_i min(1,r^2), supp eta_0 in [0,R_0].
Let U_s = r_s*nu and G(s,s') = int U_s.U_{s'} dnu. As in (7.1), |G(s,s')| <= C (s/s') Lambda|nu| min(Lambda,|nu|/s') for s <= s' (|r_s| <= C/s, |grad r_{s'}| <= C/s'^2). Integrating int |R^A_t nu|^2 dnu = 2 int int_{t<s<s'<At} G ds/s ds'/s' over t >= delta we get
 2 int int_{delta<s<s'} l_A(s,s') G(s,s') ds/s ds'/s' <= log^2(2A) int S_nu^2 dnu,  l_A(s,s') = min(log(s/delta), log^+(As/s')).
For s >= A delta, l_A = log A - w_A with w_A(s,s') := min(log A, log(s'/s)). For delta < s < A delta the two sides differ by at most log A, and int_delta^{A delta} ds/s int_s^oo ds'/s' |G| <= C (log A) Lambda^2|nu|. So
 2 log A int int_{delta<s<s'} G - 2 int int_{delta<s<s'} w_A G <= log^2(2A) int S_nu^2 dnu + C (log A)^2 Lambda^2 |nu|.   (9.1)

**9.2 The main term.** 2 int int_{delta<s<s'} G = int |int_delta^oo U_s ds/s|^2 dnu = int |rho_delta|^2 dnu, where rho_delta(x) = int (x-y)|x-y|^{-2} Om(|x-y|/delta) dnu(y). The kernel of rho_delta - m_0 R_delta nu is supported in |X| <= R_0 delta and bounded by C/delta, so |rho_delta - m_0 R_delta nu| <= C Lambda, and by (4.1) int |rho_delta|^2 dnu >= (m_0^2/2) int |R_delta nu|^2 dnu - C Lambda^2|nu| >= c_delta/48 - C Lambda^2|nu|.

**9.3 The other term:** |int int_{delta<s<s'} w_A G ds/s ds'/s'| <= C E_delta with C independent of A.
*Proof.* Let zeta be as in 6.3 and 2^{i_0} >= 4R_0. Then eta_0(r) = C sum_{i>=-i_0} 4^{-i} h^i(2^i r) with h^i(r) = C^{-1} 4^i eta_0(2^{-i}r) zeta(r) in C_c^oo((1/2,2)) of C^{p_1}-norm <= 1. So U_s = C sum_i 4^{-i} (k^i_{2^{-i}s}*nu), k^i_s(X) = h^i(|X|/s) X/|X|^2, and the integral is C^2 sum_{i,j} 4^{-i-j} times
 J_{ij} = int int w_A(2^i s, 2^j s') G_{ij}(s,s') ds/s ds'/s' over {2^i s > delta, 2^j s' > 2^i s},  G_{ij}(s,s') = int (k^i_s*nu).(k^j_{s'}*nu) dnu.
On the domain 0 <= w_A <= log(2^{j-i}s'/s). *Part s, s' >= delta, s < s':* w_A <= (1+|i-j|)(1+log(s'/s)), and 7.1 gives C(1+|i-j|) E_delta. *Part s, s' >= delta, s > s':* w_A <= |i-j|, and 7.1 (with the roles of the two families exchanged) gives C(1+|i-j|)E_delta. *Part s < delta or s' < delta:* since 2^i s > delta and 2^j s' > delta, s in (2^{-i}delta,delta) or s' in (2^{-j}delta,delta); by (7.1), |G_{ij}(s,s')| <= C min(s/s',s'/s) Lambda^2|nu|, so this part is <= C(1+|i|+|j|)^2 Lambda^2|nu|. Sum over i, j >= -i_0. QED

**9.4 Conclusion.** (9.1), 9.2 and 9.3 give (log A) c_delta/48 <= log^2(2A) int S_nu^2 dnu + C(log A)^2 Lambda^2|nu| + C_1 (c_delta + Lambda^2|nu|), C_1 independent of A. Choose A with log A = 96 C_1 + 1. As c_delta < oo,
 c_delta <= C (int S_nu^2 dnu + Lambda^2 |nu|),  C = C(d,phi), for all delta > 0.   (9.2)
With (8.2) this proves Theorem 2 for s = 1 and M = M(d) as in 8.3. By Section 3, Theorem 1(b), (c) for s = 1 follow. QED

## 10. Remarks

**10.1 Smaller M for homogeneous kernels.** If K is homogeneous of degree -1, then |p_K| <= C kappa^2 pointwise for the symmetrization p_K, already for K in K(1,2). (Restrict K to the plane of the triangle; with the x_1-axis along the line of two vertices, K(X) = v.X/|X|^2 + E(X), |E(X)| <= C X_2^2/|X|^3, and the symmetrization of v.X/|X|^2 is |v|^2 kappa^2/4.) So Theorem 3 has a short proof with M = 2 for such K, and by Minkowski's inequality for K(X) = h(|X|)K_0(X), h of bounded variation, K_0 homogeneous.
**10.2 No pointwise comparison in general.** For K(X) = X|X|^{-2}(1 + eps sin log|X|) one has p_K = eps sin(log 2) != 0 at x, y, z = 0, 1, 2, where kappa = 0. There is no inequality p_K <= C kappa^2 + E with E >= 0 and int E dnu^3 <= C Lambda^2|nu| for all nu: for nu = dx on [0,1], p_K >= c l^{-2} on a set of triples of measure >= c l^2 near the triple (0,l,2l), for all l = e^{2 pi j}, j <= -1. Contributions of different scales must cancel; this is what Sections 5-7 do.
**10.3 The method of Section 2 does not extend to s = 1.** For s = 1 the integrated symmetrized kernel of the square function is G(log 2) - G(0) < 0 at x, y, z = 0, 1, 2 for every phi and every average over dilations, G(v) = int_0^oo g(e^v r) g(r) dr/r, g(r) = r^2 phi(r) (Cauchy-Schwarz). So some cancellation between scales is needed for Theorem 2 as well.
**10.4** The constant M(d) of the proof is not explicit, and no attempt was made to make it small.

## 11. Numerical checks, sources, times

`code_blind_A/check_cubic.py` (output `out_check_cubic.txt`): the identity 5.1(a) holds to 1e-8 for d = 2, 3, 5 and A = 1, 2, 8; |D_t - T1_e - T2_e - T3_e| t^2/(sin^2+sin^2), with the Gaussian factor, stays bounded for 2*10^5 random triples and directions, also for very small angles; |S| <= 0.25 (1+q) m^2 kappa^2 in 8.2 for d = 3, m = 3, 5, 9, 15 and c(r) = cos(q log r), q = 0, 1, 5.
`code_blind_A/kernels.py`, `integrated.py`: the kernel inequalities of Section 2, and the signs in 10.2, 10.3.
`code_blind_A/search_s1.py`: a search for violations of Theorems 2 and 3 for s = 1 (segments, circles, bent curves, combs, random perturbations; up to 1152 points) found none: int |R_delta nu|^2 dnu / (int S_nu^2 dnu + Lambda^2|nu|) stayed below 0.8 and int |T_{K,delta} nu|^2 dnu / (int |R_delta nu|^2 dnu + Lambda^2|nu|) below 0.41 for K = X|X|^{-2+iq}, q = 1, 2, 4. On segments and circles the ratios level off when the number of scales increases.
`code_blind_A/check_null_square.py`: for the null kernels of 6.2 the ratio int int |k_t*nu|^2 dnu dt/t / (int |R_delta nu|^2 dnu + Lambda^2|nu|) shows no systematic growth with the number of scales for segments, bent curves and Cantor sets (up to 1024 points), nor in a random search with up to 256 points. For the four corners set it rises slowly for the kernel (ii) (0.029, 0.032, 0.034 for generations 3 to 5); there both sides grow linearly, and the quotient of the increments is about 0.05. The largest ratios seen were 0.007 for the kernel (i) and 0.034 for the kernel (ii). For a kernel with nonzero integral the ratio grows on the segment, as it must.
`code_blind_A/check_bilinear.py`: since w in 7.1 is arbitrary, 7.1 bounds the absolute sums int int_{s<=t} (1+log(t/s)) |int (k_s*nu).(k'_t*nu) dnu| ds/s dt/t by C(int |R_delta nu|^2 dnu + Lambda^2|nu|). For nine families with up to 2730 points the ratio is <= 0.045 and shows no systematic growth with the number of scales, except for the four corners set, where it rises from 0.031 to 0.045 for generations 3 to 5; there both sides grow linearly, and the quotient of the increments per generation is 0.074, 0.079, 0.081. With the even kernel 1/|X| in place of X/|X|^2 the ratio grows on segments, as it must.
`code_blind_A/check_step4.py`: the splitting F1 + F2 and the telescoping sum in the proof of 7.1, and the decomposition 6.1, hold to machine precision in examples.
These computations are evidence only; no step of the proof depends on them.

**Literature check** (after the proofs were written down, 03:14-03:23 PT; no result from a copy of this repository appeared).
- B. Jaye, F. Nazarov, X. Tolsa, The measures with an associated square function operator bounded in L^2, Adv. Math. 339 (2018), 60-112 (arXiv:1612.04754, read there). Theorem 1.3: for non-atomic mu the following are equivalent: (i) all operators with smooth odd kernels are bounded on L^2(mu); (ii) those with kernels x|x|^{-s-1} psi(|x|) are; (iii) S_mu is; (iv) the Wolff energy condition (s not an integer) or the Jones energy condition (s an integer). The remark after it: "Proving that (iii) implies (ii) or (ii) implies (i) without going through (iv) appears to be non-trivial. (At least we do not know how to do that.)" As (ii) => (iii) is the standard randomization argument given there, Theorem 1(c), that is (iii) => (i), answers this for 0 < s <= 1, with the reservation for s < 1 in the disclosure after 2.5. For s > 1 nothing is proved here.
- I found no paper that answers the question. The search was short (six web searches, two of them directly on the question); the list of papers that cite the article was not checked completely.
- X. Tolsa, L^2 boundedness of the Cauchy transform implies L^2 boundedness of all Calderon-Zygmund operators associated to odd kernels, Publ. Mat. 48 (2004), 445-479: the operator form of Theorem 3 in the plane, proved with a corona decomposition. The introduction mentions a simple argument of J. Verdera for homogeneous kernels; 10.1 is of this type and should not be called new. For R^d see D. Girela-Sarrion (Theorem D in the paper of Jaye, Nazarov and Tolsa; there described as a combination of methods of Azzam-Tolsa and Tolsa). I did not read that paper.
