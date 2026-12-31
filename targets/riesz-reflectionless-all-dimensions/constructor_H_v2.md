Curated by Paata Ivanisvili

# No nonzero nice reflectionless measure for 4/3 <= s <= 1.3712, in EVERY dimension d >= 3

**Version 2** (30 December 2026): the audited text (`constructor_H_audited.md`, md5 e60be8c2382ed6544cd4f7d493f52754) with the fixes of the hostile audit carried out by the integrator; list at the end.

Constructor H, 30 December 2026. Target N052(a) (hence N047) for these s and all d >= 3. One proof for all dimensions: the positivity in R^d is reduced to ONE scalar inequality in TWO real variables that does not depend on d; it is verified by interval arithmetic (program code_H_all_d/verify_A.cpp, certificates cert_a ... cert_d).

> **Theorem H.** Let d >= 3 and 4/3 <= s <= 1.3712. Then every nice reflectionless measure for the s-Riesz transform in R^d is zero.

(For 1 < s < 4/3 this is known, [CI]. "Nice": mu(B(x,r)) <= r^s for all x, r, as in reduction_R9_S3.md.)

> **Corollary.** For every d >= 3 there is eta_d > 0 (not explicit) such that the same is true for 1 < s < 1.3712+eta_d.

(For s < 4/3 by [CI]; the set of the s in (1,2) for which every nice reflectionless measure in R^d is zero is open, [CI], end of the proof of Theorem 1. The maximum principle of Eiderman and Nazarov follows for these s, see problem N047.)

Status: Sections 1 to 7 are complete proofs by hand; Section 8 contains the inequalities verified by the program. Hostile audit: VALID; blind reconstruction: PROVED.

**Plan.** (R10) (constructor R) gives a quadratic form Q_x whose sum over the centres x in E vanishes. Theorem R' (constructor S3) says: Q_x[m] >= omega_0 u(x)^2 for all m >= 0 implies the theorem. New here: (a) only m >= 0 matters, so a CONVEX minorant is enough: Q_x[m] = A[m]-u(x) int g dm with A >= 0 in all dimensions (Lemmas 1, 2: Gamma functions); (b) A[m] >= 2A(m,c sigma)-c^2A[sigma] for every test charge sigma, which may live in arbitrarily many additional orthogonal dimensions; there the cross terms y_perp.z_perp disappear, and everything depends on (y_1,|y_perp|) only; (c) an explicit sigma.

## 1. The form and the reduction

d >= 3, s in [4/3,3/2), k = 2, x = e_1. Numbers s', e with
(1.1)  2 < s' < 4-s,  e > 0,  2s < s'+2e < 2+s.
Notation: p = (s+1)/2, q = (s'-1)/2, n_0 = p-q = 1-(s'-s)/2 in (0,1); phi(v) = |v|^(-2q)/(2q), K(v) = v|v|^(-s-1). For y, z in R^d (or in a larger Euclidean space)
  X = |y-x|^2, T = |z-x|^2, W = |y|^2, D = |y-z|, f_y = X^(-p), f_z = T^(-p).
H is a function
(1.2)  H(y) = sum_i C_i(|y-a_i e_1|^2+tau_i)^(-q),  C_i > 0, a_i real, tau_i > 0  (finite sum).
Put h_1 = n_0 f+H, h_0(y) = |y|^(e-s-1)h_1(y/|y|^2). As |y/|y|^2-x|^2 = X/W,
(1.3)  h_0 = n_0|y|^e f_y+H^*(y),  H^*(y) = |y|^(e-s-1)H(y/|y|^2),   g := h_0-n_0 f = n_0(|y|^e-1)f_y+H^*(y).
For m = rho dy, rho in C_c(R^d minus {0,x}), u = phi*m, c = u(x):
(1.4)  Q_x[m] = int {K(y-x).(-grad u)(y)+h_1(y)u(y)-h_0(y)u(x)}dm(y).

**Reduction (Theorem R' in `theorem_R_prime_all_d.md`, for every d >= 3, for rho >= 0 and for H as in (1.2)).** *If there is omega_0 > 0 with Q_x[m] >= omega_0u(x)^2 for all m = rho dy, 0 <= rho in C_c(R^d minus {0,x}), then every nice reflectionless measure for this s in R^d is zero.*
The conditions (R1), (R2) there are (1.1), (1.2). (H is bounded near 0 and O(|y|^(-m_0)), m_0 = 2q = s'-1, at infinity. This decay is sufficient for all s', e with (1.1), because 2e > 2s-s' and s' > 2 give s'+e > s+1 and 2s'+e > s+2.)

**The convex part.** Symmetrize the first term of (1.4): with (y-x).(y-z) = (X-T+D^2)/2, (z-x).(y-z) = (X-T-D^2)/2 the kernel (1/2)[K(y-x)-K(z-x)].(y-z)D^(-s'-1) is (1/4)[(f_y-f_z)(X-T)D^(-2q-2)+(f_y+f_z)D^(-2q)]. Since c = int T^(-q)/(2q)dm(z), we get
(1.5)  Q_x[m] = A[m]-c int g dm,   A[m] = int int A(y,z)dm(y)dm(z),   A(y,z) = K0(y,z)+(1/4q)(H(y)+H(z))D^(-2q),
(1.6)  K0(y,z) = (1/4)(f_y-f_z)(X-T)D^(-2q-2)+(p/4q)(f_y+f_z)D^(-2q)-(n_0/4q)(f_yT^(-q)+f_zX^(-q)).

## 2. A >= 0 in every dimension

N >= 1 arbitrary; x in R^N. nu denotes a finite signed measure with compact support in R^N minus {x} and int int D^(-2q)d|nu|d|nu| < infinity.

**Lemma 1.** Let 0 < q < p <= 2, p-q < 1. Then int int K0 dnu dnu >= 0.

Proof. Y = y-x, Z = z-x, |Y| = e^v, |Z| = e^v', w = v-v', gamma = angle(Y,Z), t = cos gamma. For 0 <= th < 1 let K_th be K0 with D^2 replaced by D_th^2 = X+T-2 th Y.Z = |Y||Z|(2cosh w-2 th t). Then
 (|Y||Z|)^(p+q)K_th = -sinh(pw)sinh(w)(2cosh w-2 th t)^(-q-1)+(p/2q)cosh(pw)(2cosh w-2 th t)^(-q)-((p-q)/2q)cosh((p-q)w).
Expand in powers of t; (q+1)_j = (q)_j(q+j)/q. The coefficient of t^j is ((q)_j(2 th)^j/(2q j!))G_j(w), where G_j = F_j',
 F_j(w) = sinh(pw)(2cosh w)^(-q-j) (j >= 1),   F_0(w) = sinh(pw)(2cosh w)^(-q)-sinh((p-q)w),
because (d/dw)[sinh(pw)(2cosh w)^(-nu)] = p cosh(pw)(2cosh w)^(-nu)-2nu sinh(w)sinh(pw)(2cosh w)^(-nu-1). F_j is odd and decays exponentially (j >= 1: p < q+1; j = 0: the terms e^((p-q)|w|)/2 cancel, the rest is O(e^(-(p-q)|w|)+e^((p-q-2)|w|))).
*Claim: the Fourier transform of G_j is >= 0.* For xi > 0 it is int F_j'(w)cos(xi w)dw = xi int F_j(w)sin(xi w)dw. For nu > p, by int e^(zw)(2cosh w)^(-nu)dw = Gamma((nu+z)/2)Gamma((nu-z)/2)/(2Gamma(nu)) (|Re z| < nu) with z = p+i xi,
(2.1)  int sinh(pw)(2cosh w)^(-nu)sin(xi w)dw = Im[Gamma((nu+p+i xi)/2)Gamma((nu-p-i xi)/2)]/(2Gamma(nu)).
This gives the case j >= 1, nu = q+j. For j = 0 (nu = q < p) write the left side of (2.1), for nu > p, as int{sinh(pw)(2cosh w)^(-nu)-(1/2)sgn(w)e^((p-nu)|w|)}sin(xi w)dw+xi/((nu-p)^2+xi^2); this is analytic in Re nu > p-2, and for nu = q it equals int F_0 sin(xi w)dw, because (1/2)int sgn(w)e^(-(p-q)|w|)sin(xi w)dw = xi/((p-q)^2+xi^2). So (2.1) holds with F_0 on the left side and nu = q on the right side.
Let theta(r) = arg Gamma(r+i xi/2), continuous in r in R; theta is strictly increasing (theta' = Im psi(r+i xi/2) = sum_n (xi/2)/((r+n)^2+xi^2/4)) and theta(r+1)-theta(r) = arg(r+i xi/2) in (0,pi). The right side of (2.1) is a positive multiple of sin(theta(r+p)-theta(r)), r = (nu-p)/2. Here r >= -(p-q)/2 > -1/2, and p <= 2 gives 0 < theta(r+p)-theta(r) <= theta(r+2)-theta(r) = arg(r+i xi/2)+arg(r+1+i xi/2) < pi, the last step because r+1 > -r. This proves the claim.
By Bochner's theorem G_j(v-v') is a positive semidefinite kernel; so is t^j = (Y.Z)^j/(|Y||Z|)^j, hence (Schur) all terms, and int int K_th dnu dnu >= 0 (for th < 1 the series converges uniformly on compact sets). Let th -> 1. If t >= 0, then D_th >= D; if t < 0, then D_th^2 >= X+T >= D^2/2. On the support |(f_y-f_z)(X-T)| <= C(X-T)^2 <= C'D^2. So |K_th| <= C''D^(-2q)+C'', and dominated convergence gives the lemma (the diagonal has |nu| x |nu| measure 0). QED

**Lemma 2.** Let 0 < q <= 1, a in R^N, tau >= 0 and h(y) = (|y-a|^2+tau)^(-q). Then int int (h(y)+h(z))D^(-2q)dnu dnu >= 0 (for tau = 0 let a be outside the support of nu).

Proof. (y,sqrt(tau)) and (z,sqrt(tau)) lie in R^(N+1) and have the same distance D; so we may assume tau = 0, a = 0. It suffices to prove the claim for h_b = |y|^(-2b), 0 < b < q, and to let b -> q. With |y| = e^v, |z| = e^v', w = v-v' the kernel times (|y||z|)^(b+q)/2 is cosh(bw)(2cosh w-2t)^(-q) with t^j-coefficients ((q)_j2^j/j!)cosh(bw)(2cosh w)^(-nu), nu = q+j > b. As before, the Fourier transform is Re[Gamma((nu+b+i xi)/2)Gamma((nu-b-i xi)/2)]/(2Gamma(nu)), a positive multiple of cos(theta(r+b)-theta(r)), r = (nu-b)/2 > 0, and 0 <= theta(r+b)-theta(r) <= theta(r+1)-theta(r) = arg(r+i xi/2) < pi/2. Conclude as in Lemma 1. QED

So A[nu] >= 0 in every dimension, for H as in (1.2) (with q <= 1).

## 3. Test charges in additional dimensions; the scalar inequality

A *ring* is a point zeta = (z_1,h) with z_1 real, h > 0; it stands for a charge at distance h from the axis R e_1 in directions orthogonal to R^d. We put, for y in R^d and rings zeta = (z_1,h), zeta' = (z_1',h'),
(3.1)  D^2(y,zeta) = (y_1-z_1)^2+|y_perp|^2+h^2,  D^2(zeta,zeta') = (z_1-z_1')^2+h^2+h'^2,  T(zeta) = (z_1-1)^2+h^2,  H(zeta) = sum C_i((z_1-a_i)^2+h^2+tau_i)^(-q),
and define A(y,zeta), A(zeta,zeta') by the formulas (1.5), (1.6). For a signed measure sigma on the set of rings let (A sigma)(y) = int A(y,zeta)dsigma(zeta), A[sigma] = int int A(zeta,zeta')dsigma dsigma.

**Lemma 3.** Let m = rho dy, rho real, bounded, with compact support in R^d minus {0,x}, 2q < d, and let sigma be a finite sum of rings, or a signed measure with continuous density and compact support in {h > 0}. Then A[m]-2 int A sigma dm+A[sigma] >= 0.

Proof. Finite sums first, sigma = sum w_k zeta_k. Let S_k be the uniform probability measure on {z_(1,k)e_1+h_kv: v in R^n, |v| = 1} in R^d x R^n (n > 2q+1), and nu_n = m-sum w_kS_k. Lemmas 1 and 2 in R^(d+n) give A[nu_n] >= 0 (the energies are finite: 2q < d for m; 2q < n-1 for the spheres; D >= h_k for the mixed terms). For y in R^d every point of S_k has the distance D(y,zeta_k) from y, and T, H are constant on S_k; so the mixed terms are exactly -2 int A sigma dm. For two rings |z-z'|^2 = D^2(zeta_k,zeta_l)-2h_kh_l v.v', and the law of v.v' has the density c_n(1-t^2)^((n-3)/2), which concentrates at t = 0 as n -> infinity. The kernel is continuous in t for |t| < 1 and O((1-|t|)^(-q)) (for k = l the term with X-T vanishes; for k != l D is bounded below), so the averages converge to A(zeta_k,zeta_l). Continuous densities: Riemann sums (the kernel is continuous on {h >= h_0}^2). QED

**The class of test charges.** From now on, in Sections 3 to 5, s' = 4-s and e = (3s-4)/2 (limit values; Section 6 goes back to (1.1)), that is
(3.2)  q = (3-s)/2, p+q = 2, n_0 = s-1 = 2(1-q), e-s-1+2q = -s/2.
sigma consists of
 (S1) finitely many rings zeta_k = (z_k,h_k) with real weights w_k;
 (S2) the *tail at 0*: rings (0,h_0r^k), k = 0,1,2,..., 0 < r < 1, with weights w_a(h_0r^k)^(a_0), a_0 = 2q-s/2 = 3-3s/2, w_a > 0;
 (S3) the *tail at x*: rings (1,sqrt(tau)), 0 < tau < T_0, with density w_T dtau, w_T > 0.
Under (3.2) the density dtau is the critical one at x (mass ~ rho^(p+q)); it is needed, because the form is degenerate there.

**Lemma 4.** Lemma 3 holds for such sigma, where the potential and the energy are the (absolutely convergent) sums and iterated integrals; for the part (S3) with itself
(3.3)  int_0^(T_0)( int_0^(T_0)K0(X,tau)dtau )dX = e_0(q) := (3-2^(2-q))/(2q(1-q)),
with K0(X,tau) = (1.6) for D^2 = X+tau.

Proof. (S2): partial sums. For y in supp m the kernel A(y,(0,h)) is bounded for h <= h_0, and sum_k h_k^(a_0) < infinity. In A[sigma] the double series over the tail converges absolutely, since |A(zeta_k,zeta_l)| <= C max(h_k,h_l)^(-2q) and 2a_0-2q = 3-2s > 0; the mixed terms with (S1), (S3) are bounded by C sum h_k^(a_0) (for (S3): D >= 1). (S3): Put tau = T_0e^(-t). By homogeneity (degree -p-q = -2 in (X,tau)) K0(X,tau)X tau = kk(t-t') with an even function kk; from the proof of Lemma 1 (t = 0 there, only j = 0) kk(u) = (1/2q)F_0'(u/2), so kk decays exponentially and int kk = 0. Let eta_L(t) = 1 for 0 < t < L, = 2-t/L for L < t < 2L, = 0 otherwise. For the density w_T eta_L, which is supported in {h >= h_L > 0} (Lemma 3 applies: finitely many jumps do not matter), the energy with K0 is w_T^2 int int kk(t-t')eta_L(t)eta_L(t')dt dt' = -(w_T^2/2)int int kk(t-t')(eta_L(t)-eta_L(t'))^2dt dt'. The jump at t = 0 contributes -int_0^inf u kk(u)du+o(1), the linear part O(L^(-2) L int|kk|u^2du) = O(1/L). And -int_0^inf u kk(u)du = -int_0^inf dt int_t^inf kk = int_0^inf dt int_0^inf kk(t-t')dt', which is the iterated integral (3.3). All other terms (H-part, mixed terms, potential on supp m) converge absolutely: as tau -> 0, for fixed X or fixed ring, K0 = O(tau^(1-p)+tau^(-q)) (the terms tau^(-p) cancel: -1/4+p/4q-n_0/4q = 0), and p < 2, q < 1. The value e_0(q) is computed in Lemma 5. QED

**Proposition A.** Let sigma be as above and kap > 0 such that
(3.4)  S(y) := 2(A sigma)(y)-g(y)-kap phi(y-x) >= 0 for all y in R^d minus {0,x},     (3.5)  kap > A[sigma].
Then Q_x[m] >= (kap-A[sigma])u(x)^2 for all m = rho dy, 0 <= rho in C_c(R^d minus {0,x}).

Proof. c = u(x) = int phi(y-x)dm >= 0. By (1.5) and Lemma 4 (with c sigma) Q_x[m] >= c int(2A sigma-g)dm-c^2A[sigma] = c int S dm+c kap int phi(y-x)dm-c^2A[sigma] >= (kap-A[sigma])c^2. QED

S(y) depends only on (y_1,|y_perp|) and on s; the dimension d does not appear.

## 4. Explicit formulas (p+q = 2)

**Lemma 5.** For X, T_0 > 0: int_0^(T_0)K0(X,tau)dtau = (1/2q){T_0^(q-1)[X^(-q)-(X+T_0)^(-q)]-T_0X^(-p)[T_0^(-q)-(X+T_0)^(-q)]}, and (3.3) holds.

Proof. The right side tends to 0 for T_0 -> 0. Its T_0-derivative, with E = (X+T)^(-q), T = T_0, is (use q-2 = -p, q-1 = 1-p)
(1/2q){-(1-q)T^(-p)X^(-q)-(1-q)X^(-p)T^(-q)+T^(-p)E[(1-q)+qT/(X+T)]+X^(-p)E[1-qT/(X+T)]}.
In (1.6) with D^2 = X+T, n_0/(4q) = (1-q)/(2q), p = 2-q the coefficient of X^(-p)E is (1/4)(X-T)/(X+T)+(2-q)/(4q) = 1/(2q)-T/(2(X+T)), and that of T^(-p)E is -(1/4)(X-T)/(X+T)+(2-q)/(4q) = (1-q)/(2q)+T/(2(X+T)). So the derivative is K0(X,T). For (3.3) we may take T_0 = 1 (homogeneity): int_0^1[X^(-q)-(1+X)^(-q)]dX = (2-2^(1-q))/(1-q); integrating by parts and using (d/dX)(X/(1+X))^q = qX^(q-1)(1+X)^(-q-1), int_0^1X^(-p)[1-(1+X)^(-q)]dX = -(1-2^(-q))/(1-q)+2^(-q)/(1-q) = (2^(1-q)-1)/(1-q). The difference divided by 2q is e_0(q). QED

With X = |y-x|^2, W = |y|^2, D_k = D(y,zeta_k), T_k = T(zeta_k), H_k = H(zeta_k), sums over all rings of (S1), (S2):
(4.1)  S = sum_k w_k{(1/2)(f_y-T_k^(-p))(X-T_k)D_k^(-2q-2)+(p/2q)(f_y+T_k^(-p))D_k^(-2q)-((1-q)/q)(f_yT_k^(-q)+T_k^(-p)X^(-q))+(1/2q)(H(y)+H_k)D_k^(-2q)}
  +(w_T/q){T_0^(q-1)[X^(-q)-(X+T_0)^(-q)]-T_0X^(-p)[T_0^(-q)-(X+T_0)^(-q)]}+(w_T/2q)int_0^(T_0)(H(y)+H(1,sqrt(tau)))(X+tau)^(-q)dtau
  -(s-1)(W^(e/2)-1)X^(-p)-W^(-s/4)sum_iC_i((1-a_iy_1)^2+a_i^2|y_perp|^2+tau_iW)^(-q)-kap X^(-q)/(2q).
In the program the integral is replaced by the smaller number (H(y)+H(1,sqrt(T_0)))int_0^(T_0)(X+tau)^(-q)dtau.
(4.2)  A[sigma] = sum_(k,l)w_kw_lA(zeta_k,zeta_l)+2w_T sum_kw_k{(1/2q){T_0^(q-1)[T_k^(-q)-(T_k+T_0)^(-q)]-T_0T_k^(-p)[T_0^(-q)-(T_k+T_0)^(-q)]}+(1/4q)int_0^(T_0)(H_k+H(1,sqrt(tau)))(T_k+tau)^(-q)dtau}+w_T^2{e_0(q)+(1/4q)int int(H+H')(tau+tau')^(-q)};
upper bounds for the last integrals: H(1,sqrt(tau)) lies between H(1,sqrt(T_0)) and H(1,0), int_0^T int_0^T(tau+tau')^(-q) = T^(2-q)(2^(2-q)-2)/((1-q)(2-q)).

## 5. The three ends

Let S^x = X^qS, S^inf = W^qS, S^0 = W^(s/4)S.
**At x.** Write S^x = K_1+X^(q-p)B(y)+X^qR(y), K_1 = (w_T/q)T_0^(q-1)-((1-q)/q)sum w_kT_k^(-p)-kap/(2q), where B collects the terms with the factor X^(-p) = f_y. B is smooth near x and B(x) = 0: for y = x the bracket of each ring is (-1/2+p/(2q)-(1-q)/q)T_k^(-q) = 0 (p = 2-q), and the parts of the tail and of g vanish, too. R is bounded. X^(q-p) = |y-x|^(-2(s-1)) and s < 3/2, so S^x -> K_1; with bounds for grad B and R on the square max(|y_1-1|,r) <= 2^(-24) one gets S^x > 0 there, if K_1 is large enough (program, mode X).
**At infinity.** S^inf -> K_inf = (1/2q)(sum w_kH_k+w_T int_0^(T_0)H(1,sqrt(tau))dtau-kap); the errors are O(|y|^(-s/2)+|y|^(-1)+|y|^(-2(s-1))) with explicit constants (program, mode I): one uses |D_k^2/W-1| <= 2u+u^2, u = |zeta_k|/|y|, and the same cancellation -1/2+p/(2q)-(1-q)/q = 0.
**At 0.** Let k_0(y,h) = D^(-2q)(p+H(0))/q-2p y_1^2D^(-2q-2), D^2 = W+h^2, and
(5.1)  F_0(y) = w_aW^(s/4)sum_(k in Z)(h_0r^k)^(a_0)k_0(y,h_0r^k)-sum_iC_i.
F_0(ry) = F_0(y) (a_0-2q+s/2 = 0). For |y| <= eps:= sqrt(2)2^(-30): |S^0-F_0| <= eps^(s/2)(C_3+C_5+M)+|...|, where (i) for the rings of the tail |2A(y,(0,h))-k_0(y,h)| <= C_2D^(1-2q)+2.05(1-q)/q, C_2 = 15.1+L_H/q, L_H a Lipschitz constant of H near 0 [X-T = -2y_1+W-h^2, |(X-T)^2-4y_1^2| <= 4.01D^3, f_y-f_z = -p z^(-p-1)(X-T) with |z-1| <= 2.01D]; so C_3 = w_a[C_2h_0^(1-s/2)/(1-r^(1-s/2))+2.05((1-q)/q)h_0^(a_0)/(1-r^(a_0))]; (ii) the rings k < 0, which are missing in S: C_5 = w_a(2p+(p+H(0))/q)h_0^(-s/2)r^(s/2)/(1-r^(s/2)); (iii) M bounds all other terms of S on |y| <= eps; (iv) |...| is the variation of W^(s/4)H^*. The program (mode O) verifies F_0 > error on 1/2 <= max(|y_1|,r)/h_0 <= 1, which contains a full period since r > 1/2 (all four certificates have r = 0.6).
(For s in the first interval slightly below 4/3 the number e is negative and the statement at 0 is not used; the theorem is claimed for s >= 4/3 only, where e >= 0 and 0 <= 1-|y|^e <= 1.)

## 6. From the limit values to (1.1)

**Lemma 6.** Let s in [4/3,3/2) and suppose that for s' = 4-s, e = (3s-4)/2 there are H, sigma, kap as above with S > 0 on R^d minus {0,x}, lim inf S^x > 0 at x, lim inf S^0 > 0 at 0, lim inf S^inf > 0 at infinity, and kap > A[sigma]. Then for all (s',e) close enough to these values there is a test charge with (3.4), (3.5). In particular for
(6.1)  s' = 4-s-dl, e = (3s-4)/2+dl with small dl > 0; these satisfy (1.1): s'+2e = 2s+dl. (dl depends on s and on the certificate. Numerically, for certificate d and s = 1.3712, (3.4) holds with the sigma of the proof for dl = 10^(-4), but not for dl = 10^(-3).)

Proof. For (s',e) near the limit let q = (s'-1)/2, H = sum C_i(...)^(-q) with the same C_i, a_i, tau_i; j_0 = s+1-e-2q (-> s/2); sigma: the same finite rings; tail at 0 with weights w_ah_k^(2q-j_0); tail at x with the density w_T(tau/T_0)^((p+q)/2-1)dtau on (0,T_0). Lemmas 1 to 4 hold with these exponents: K0(X,tau)(X tau)^((p+q)/2) = kk(t-t') is again even, exponentially decaying with integral 0 (Lemma 1 for p, q), and the energy of the tail at x is -w_T^2T_0^(2-p-q)int_0^inf u kk(u)du, continuous in the parameters. We claim that the normalized functions X^qS, |y|^(j_0)S, |y|^(2q)S converge, uniformly on R^d minus {0,x} up to the ends, to those of the limit case.
 *Near x:* since int_0^inf K0(X,tau)tau^((p+q)/2-1)dtau = 0, the potential of the tail is -int_(T_0)^inf of the same integrand, for X < T_0/2 an absolutely convergent expansion: X^(-q)(const+O(X^(1+q-p))), uniformly in the parameters. So X^qS = K_1+O(|y-x|^(1-2n_0)), n_0 = p-q -> s-1 < 1/2, with K_1 continuous in the parameters and uniform O.
 *At 0:* as in Section 5, |y|^(j_0)S = F_0(y)+O(|y|^(j_0)+|y|) with uniform constants, where F_0 is log-periodic (F_0(ry) = F_0(y)) and depends continuously on the parameters, uniformly in y. *At infinity:* the same with K_inf.
 *On compact subsets of R^d minus {0,x}* S is a uniformly convergent sum of functions continuous in (y,s',e). So there are a neighbourhood of the limit parameters and numbers c_0 > 0, eps_0 > 0 such that the normalized functions are >= c_0/2 in the eps_0-neighbourhoods of the ends and S > 0 on the compact rest. kap-A[sigma] is continuous, too. QED

## 7. Proof of Theorem H

Let 4/3 <= s <= 1.3712. By Section 8 there are H, sigma, kap satisfying the assumptions of Lemma 6 for this s. So (1.1) holds for some (s',e) for which (3.4), (3.5) hold; Proposition A gives Q_x[m] >= omega_0u(x)^2 with omega_0 = kap-A[sigma] > 0 for all 0 <= m = rho dy, for every d >= 3 (2q = s'-1 < 2 < d). The reduction in Section 1 (Theorem R') finishes the proof. QED

## 8. The certificates and their verification

**Certificates** (code_H_all_d/cert_a.txt, ..., cert_d.txt), each for all s in an interval [s_m-h_w,s_m+h_w]:
| | interval of s | H (terms C, a, tau) | kap | rings (S1) | verified: kap-A[sigma] >= | X^qS >= near x | W^qS >= near infinity |
|---|---|---|---|---|---|---|---|
| a | [1.3332, 1.3432] | (0.0399, 1, 2.3); (0.0075, 0.6, 0.015) | 0.0462677 | 869 | 0.002795 | 0.003568 | 0.006721 |
| b | [1.3432, 1.3532] | (0.0438, 1, 3); (0.0017, 0.21, 0.0055) | 0.0424316 | 869 | 0.003309 | 0.001346 | 0.006514 |
| c | [1.3532, 1.3632] | (0.0438, 1, 1.75); (0.00085, 0.09, 0.0089) | 0.0409860 | 869 | 0.001774 | 0.000298 | 0.007468 |
| d | [1.3632, 1.3712] | (0.0352, 1, 0.86); (0.0029, 1.17, 0.5) | 0.0371406 | 869 | 0.001308 | 0.000340 | 0.006279 |
The four intervals cover [1.3332,1.3712], which contains [4/3,1.3712].
File format: line 1 comment; s_m h_w; T_0 kap w_T h_0 r w_a; number of terms of H; C a tau for each; number of rings; for each ring: c, dx, b, w: z = c+dx (c = 0 or 1), b = h^2, w = weight for s = s_m. All numbers are decimal numbers. For general s the weight is w for c = 1, w|zeta|^(-3(s-s_m)/2) for c = 0, |zeta|^2 = z^2+b < 1, and w|zeta|^(-(s-s_m)) for c = 0, |zeta| > 1. (S2) and (S3) are given by h_0, r, w_a, T_0, w_T.

**What is verified** (verify_A.cpp, ends.h, iv.h; interval arithmetic with outward rounding, exp and log of the C library with a relative error bound 2^(-50)); each statement for ALL s in the interval (divided into 4 parts):
 (V1) [mode B] S(y) > 0 for 2^(-24) <= max(|y_1-1|,r) <= 1/2 and for 2^(-30) <= max(|y_1|,r) <= 2^(27) outside the square |y_1-1| <= 1/2, r <= 1/2, r = |y_perp|;
 (V2) [modes X, O, I] the statements of Section 5 at the three ends: max(|y_1-1|,r) <= 2^(-24), max(|y_1|,r) <= 2^(-30), max(|y_1|,r) >= 2^(27);
 (V3) [mode E] kap-A[sigma] > 0. (The self energy of the rings k >= 70 of the tail at 0 is at most 2w_a^2h_70^(3-2s)/((1-r^(a_0))(1-r^(3-2s))), because K(zeta_k,zeta_l) <= ((p+H(0))/(2q))max(h_k,h_l)^(-2q) and (p+H(0))/(2q) < 1; the program uses 4 instead of 2.)
*Method for (V1).* y = c e_1+lam(al,sqrt(be)), lam = 2^m, cells in (al,be), be >= 0 (S is an analytic function of y_1 and r^2, D_k^2 = (y_1-z_k)^2+r^2+h_k^2). On a cell and a part |s-s_0| <= eta of the interval of s the normalized function Sn = X^q(W/(1+W))^(s/4)S is written as P_0+(s-s_0)P_1+R, P_0, P_1 Taylor polynomials of order 6 in (al,be) with interval coefficients at the centre, remainder: Taylor coefficients of order 7 on the whole cell, and (s-s_0)^2 times half the second s-derivative on cell x interval (function Sbox, where all cancellations at x, 0 and infinity are carried out by hand before the evaluation). Then a lower bound of P_0 +- eta P_1 on the cell; adaptive bisection. For |y| < 1/16 the rings of the tail at 0 are treated with f_y-f_z = -p(X-T)M^(-p-1)+..., M = (X+T)/2, and an explicit bound for the rest.
*Run:* g++ -O2 -march=native -frounding-math -ffp-contract=off -o verify_A verify_A.cpp; ./runall.sh cert_a.txt log_a.txt 4 7 (84 tasks, about 50 minutes of processor time for each certificate). Result for each of the four certificates: all 84 tasks VERIFIED (log_a.txt, ..., log_d.txt).

**Independent checks.** (1) check_mp.py evaluates formula (4.1) directly from the certificate file with 40 digits (program written separately, no common code) at 30 random points in all regions, |y| from 2^(-30) to 2^(27), |y-x| from 2^(-23), s random in the interval: largest difference to the program 2.3e-8 (near 0, inside the error bound of the program), otherwise < 1e-10; kap-A[sigma] agrees with 9 digits. (2) mk3.py (numpy) gives the same values and derivatives (cmp.py). (3) Lemma 5: numerical quadrature agrees with 13 digits.

**Numerical background** [numerical]: in infinite dimension the best possible value of kap-A[sigma] (all H of the form (1.2), all sigma) is 0.0159 at s = 1.34, 0.0109 at s = 1.36, 0.0033 at s = 1.38 and negative at s = 1.40. So this class of forms ends at about s = 1.385. With one more term (potential |y-z|^(-2q'), q' about 0.6, instead of the H-term) the value is +0.008 at s = 1.40, +0.0007 at s = 1.42 and negative at s = 1.44.

## 9. Remarks

1. The proof does not use any local identity (no extension to R^N, no null Lagrangians) and no restriction of the dimension. For d = 3 constructor R's certificates reach larger s.
2. The same method applies to every mixture of forms which are positive in all dimensions: the Schur product with cos(tau log(|y|/|z|)), several exponents s'_i (Lemma 1 holds for all q in (p-1,p)), other potentials |y-z|^(-2q') with weights |y|^d|z|^d (Lemma 2).
3. s >= 4/3 is used only to have e = (3s-4)/2 >= 0: e > 0 is required in (1.1) for the values (6.1), and 0 <= 1-|y|^e <= 1 is used at the end 0 (mode O). For s < 4/3 one may take e = 0, H = 0 ([CI]).
4. Expansions in powers of the cosine of an angle with nonnegative coefficients are positive definite on spheres of every dimension; this is the setting of Schoenberg's theorem (Duke Math. J. 9 (1942), 96-108). The proof of Lemma 1 uses only that powers of a scalar product are positive definite and that products of positive definite kernels are positive definite.

## 10. Changes against the audited text

| Place | Change | Issue of the audit |
|---|---|---|
| after Theorem H | corollary on slightly larger s added | 8 |
| Section 1, reduction | Theorem R' is quoted from the complete text for every d >= 3, rho >= 0 and H from (1.2); the two remarks on its use, among them the one on m_0, are replaced by one sentence | 1, 2 |
| Section 5, end 0 | constant 2.05(1-q)/q, as in the program, in place of 4.1(1-q)/q (twice; both are true); r = 0.6 named | 5, 7 |
| Section 6, after (6.1) | remark on the size of dl | 4 |
| Section 8, (V3) | reason for the bound of the self energy of the tail at 0 | 6 |
| Section 9, Remark 3 | the wrong sentence "s >= 4/3 is used nowhere" is corrected | 3 |
| Section 9, Remark 4 | credit to Schoenberg | novelty section |

No formula, no certificate and no program was changed.
