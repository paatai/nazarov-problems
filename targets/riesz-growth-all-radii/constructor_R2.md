Curated by Paata Ivanisvili

> **Note after the checks (30 December 2026).** Hostile audit: VALID WITH FIXES (`audit_hostile_R2.md`): (1) for 1 < s <= 4/3 there is no measure, and s > 4/3 is assumed in Section 6; (2) credit: for s <= 5 and s >= d-3 the positivity of the form with one centre is a theorem of S. Eilertsen, J. Funct. Anal. 185 (2001), 342-366. Blind reconstruction: PROVED (`blind_reconstruction_R2.md`). Condition (C) holds also for d <= 19 (`paper/reflectionless-growth`, Section 14). The text below is the audited text, unchanged (md5 264b6e9ddf6c841eccaff883733eb34e). The paper `paper/reflectionless-growth-all-radii` contains the proof with all fixes.

# N055: a quadratic estimate around one centre, and all large radii for all non-integer s (constructor R, second report)

30 December 2026. Notation of `targets/riesz-growth-all-radii/constructor_G.md` ([G], audited) and of `constructor_R.md` ([R1]). [Ref] = `targets/reflectionless-square-function/constructor_A.md`.

**Status: complete first version of the proofs of Theorems Q, T, R2 (Sections 2-6), checked only by the author. The integer cases s >= 3 are not claimed here.** Theorem R2 supersedes Theorem R1 of [R1] (whose Sections 3.1, 3.2, 4, 5 are used); Sections 6 and 7 of [R1] are no longer needed.

## 1. Claims

d >= 3, 1 < s < d-1, k = ceil(s); mu is a nonzero nice reflectionless measure for the s-Riesz transform in R^d, normalized: theta(x,r) = mu(B(x,r))r^{-s} <= 1, 0 in supp mu.
(C) s <= 5, or s >= d-3, or d <= 15.   (P) s <= 3, or s >= d-3, or d <= 11.

**Theorem Q (quadratic estimate around one centre).** Let (C) hold; s may be an integer. There is C = C(d,s) such that for all x in R^d and R > 0
 int_0^R(theta(x,r)r)^2dr/r <= C{(D_x(R)R)^2+R^{1-s}int_{B(x,2R)}int_{|y-z|<8R}|y-z|^{1-s}dmu(z)dmu(y)+|Q_{x,R}|^2R^2},
where D_x(R) = sum_j2^{-j}theta(x,2^jR) and Q_{x,R} is the constant vector in the local equation (3.1), formally the field at x of the charges outside B(x,4R).

**Theorem T (potential bound and thinness, all s).** Let (C) hold; s may be an integer. Let 0 in supp mu, M = mu(B(0,T)), a = int_{|y|>=T/8}|y|^{-s-1}dmu, t = (M/a)^{1/(s+1)} < T^{1-eps_0}, T_1 = T^{1-eps_1}, eps_1 = eps_0(s-1)/(2s), 0 < eps_2 <= eps_0/12. Then for all large T and T^{eps_2}t <= r <= T_1: int_{|x-y|<T/8}|x-y|^{1-s}dmu(y) <= T^{-c}a r^2 for all x in supp mu, |x| <= 2r (c = c(eps_2) > 0), and supp mu cap B(0,r) lies within CT^{eps_1-1}r^2 of an affine plane of dimension <= floor(s)+1.

**Theorem R2.** Let s in (1,d-1) be not an integer and let (P) hold. Then lim_{R -> infinity}R^{-g}mu(B(0,R)) = infinity for every g < g_1(s) = [3s+(3s-2k)(s-1)]/[3+2(3s-2k)], and g_1(s) > s/2. So the answer to Question 10.4 is YES for all non-integer s in (1,3) in every dimension, and for all non-integer s in (1,d-1) if d <= 11.

## 2. A positive quadratic form

X(x) = |x|^{1-s}x (x != 0), K(v) = v|v|^{-s-1}. For a finite measure nu with compact support in R^d minus {0} and int int|x-y|^{1-s}dnu dnu < infinity let
B(nu) = (1/2)int int K(x-y).(X(x)-X(y))dnu(x)dnu(y) (the integrand is O(|x-y|^{1-s}) on the support).

**Lemma 2.1.** Put M = (s-1)/2, N = (d-s+1)/2, and for l >= 0, xi real,
G_l(z) = Gam((l+z)/2)Gam((l+s-1-z)/2)/[Gam((l+d-z)/2)Gam((l+d+1-s+z)/2)],  b_l(xi) = Re[-i xi G_l(s-1+i xi)].
Under (C): b_l(xi) > 0 for all l and xi != 0, b_0 is continuous with b_0(0) > 0, and b_0(xi) >= c(1+|xi|)^{s-1-d}.
Proof. With a = l/2, eta = xi/2 (M+N = d/2),
G_l(s-1+i xi) = Gam(a+M+i eta)Gam(a-i eta)/[Gam(a+N-i eta)Gam(a+M+N+i eta)], b_l(xi) = xi Im G_l(s-1+i xi), which is even in xi. Let xi > 0. For x >= 0 the function arg Gam(x+i eta) has the derivative T(x) = Im psi(x+i eta) = sum_{n>=0}eta/((x+n)^2+eta^2), which is positive and decreasing. So G_l(s-1+i xi) has the argument
S_l = int_0^M[T(a+u)-T(a+N+u)]du = int_0^N[T(a+u)-T(a+M+u)]du > 0, and b_l(xi) = xi|G_l|sin S_l.
*S_l < pi.* Let m_1 = min(M,N), m_2 = max(M,N), J an integer >= m_1. Since T(x)-T(x+m_1) <= T(x)-T(x+J) = sum_{n<J}eta/((x+n)^2+eta^2),
(2.1) S_l <= sum_{n=0}^{J-1}[arctan((a+n+m_2)/eta)-arctan((a+n)/eta)] <= sum_{n=0}^{J-1}arctan(m_2eta/(eta^2+n(n+m_2))) (the n-th term decreases in a).
If m_1 <= 2 (that is s <= 5 or s >= d-3), take J = 2: two terms, each < pi/2. Let now m_1 > 2 and d <= 15. The n-th term, n >= 1, is <= arctan(m_2/(2(n(n+m_2))^{1/2})). If m_1 <= 3, then J = 3, m_2 < 5.5, and the terms n = 1, 2 are <= 0.824, 0.618, with sum < pi/2. If 3 < m_1 <= d/4 <= 3.75, then J = 4, m_2 < 4.5. For eta >= 1 the four terms are <= 1.353, 0.765, 0.558, 0.443, with sum 3.119 < pi. For eta < 1 the terms n = 1, 2, 3 are <= arctan(m_2/(1+n(n+m_2))) (monotone in eta), that is <= 0.606, 0.312, 0.190, with sum < pi/2.
*b_0.* Gam(-i eta) = (i/eta)Gam(1-i eta), so b_0(0) = 2Gam(M)/(Gam(N)Gam(M+N)) > 0. For xi -> infinity |Gam(x+i eta)| ~ (2pi)^{1/2}eta^{x-1/2}e^{-pi eta/2}, so |G_0(s-1+i xi)| ~ c xi^{-2N} = c xi^{s-1-d}; and c/eta <= S_0 <= C/eta (keep the term n = 0 in T(u)-T(N+u) for the lower bound, N > 1; |T'| <= C/eta for the upper one). So b_0(xi) >= c xi^{s-1-d} for large xi. QED
(Numerically (C) could be extended to d <= 19; for d = 20, s close to 11, S_0 > pi occurs.)

**Lemma 2.2.** Let (C) hold. There is c = c(d,s) > 0 such that for all nu as at the beginning of this section
 B(nu) >= c int_0^infinity(nu(B(0,r))r^{1-s})^2dr/r.
Proof. *(a) Formula for smooth densities.* Let dnu = f dx, f in C_c^infinity(R^d minus {0}) real, w(x) = int|x-y|^{1-s}f(y)dy. As s < d-1 all integrals converge absolutely, and by symmetry, since K = -(s-1)^{-1}grad|.|^{1-s},
B(nu) = int X.(K*f)f dx = -(s-1)^{-1}int|x|^{1-s}(x.grad w)f dx.
Let (Y_{lm}) be an orthonormal basis of real spherical harmonics on S^{d-1}, f_{lm}(rho) = int f(rho om)Y_{lm}(om)dom, H_{lm}(z) = int_0^infinity f_{lm}(rho)rho^{d-z}drho/rho. H_{lm} is entire and decays rapidly on vertical lines. For 0 < Re z < s-1 (Riesz composition formula and Hecke-Bochner)
int|x-y|^{1-s}|y|^{-d+z}Y_{lm}(y/|y|)dy = c_0G_l(z)|x|^{1-s+z}Y_{lm}(x/|x|), c_0 = pi^{d/2}Gam((d+1-s)/2)/Gam((s-1)/2).
By Mellin inversion f_{lm}(rho) = (2pi i)^{-1}int_{Re z=m}H_{lm}(z)rho^{-d+z}dz. So for 0 < m < s-1 the (l,m')-component of x.grad w at |x| = rho is (2pi i)^{-1}int_{Re z=m}c_0(1-s+z)G_l(z)H_{lm'}(z)rho^{1-s+z}dz. (1-s+z)G_l(z) is holomorphic in 0 < Re z < s (the poles of Gam((l+s-1-z)/2) are z = s-1+l+2n; the pole z = s-1 of G_0 is cancelled) and of polynomial growth on vertical lines. Move the line of integration to Re z = s-1. With int_0^infinity rho^{i xi}rho^{1-s}f_{lm}(rho)rho^ddrho/rho = conj H_{lm}(s-1+i xi) and Parseval on S^{d-1} we get
(2.2) B(nu) = (c_0/(2pi(s-1)))sum_{l,m}int b_l(xi)|H_{lm}(s-1+i xi)|^2dxi.
*(b) Lower bound.* Under (C) all terms are >= 0. H_{00}(s-1+i xi) = |S^{d-1}|^{-1/2}g^(xi), where g is the measure on R with int phi dg = int phi(log|x|)|x|^{1-s}dnu(x). Fix Phi in C_c^infinity(R), Phi >= 0, Phi = 1 on [-1,1]. |Phi^(xi)|^2 <= Cb_0(xi) by 2.1. So B(nu) >= c int|Phi^|^2|g^|^2dxi = c'int(Phi*g)^2dtau.
*(c) General nu.* Let nu_e = nu*phi_e be mollifications, supported in a fixed compact set F_0 in R^d minus {0} for small e. The kernel k(x,y) = (1/2)K(x-y).(X(x)-X(y)) is continuous on F_0 x F_0 off the diagonal, |k| <= C|x-y|^{1-s}, and int int phi_e(u)phi_e(v)|x-y+u-v|^{1-s}dudv <= C|x-y|^{1-s} because s-1 < d. By dominated convergence B(nu_e) -> B(nu); and Phi*g_e -> Phi*g boundedly, with supports in a fixed compact set. So B(nu) >= c'int(Phi*g)^2dtau for all nu.
*(d) From annuli to balls.* Let n_j = nu({2^j <= |x| < 2^{j+1}}). For tau in [j log2,(j+1)log2], (Phi*g)(tau) >= 2^{(j+1)(1-s)}n_j. So sum_j(2^{j(1-s)}n_j)^2 <= CB(nu). For 2^j <= r < 2^{j+1}, nu(B(0,r))r^{1-s} <= sum_{i<=j}2^{(j-i)(1-s)}2^{i(1-s)}n_i, and Young's inequality for this convolution (s > 1) gives the lemma. QED
(Formula (2.2) was compared numerically with direct integration for a radial density, d = 3, s = 1.3, 1.5, 1.8: agreement to 5 digits.)

## 3. Proof of Theorem Q

*Local equation.* [G, (5.4)] holds for every centre x_0 and every radius: for R > 0 there is a vector Q = Q_{x_0,R} with
(3.1) (1/2)int int_{B(x_0,4R)^2}K(x-y).(Y(x)-Y(y))dmu dmu = -int(Q+F_{x_0,R}).Y dmu, F_{x_0,R}(x) = int_{|y-x_0|>=4R}[K(x-y)-K(x_0-y)]dmu(y),
for all Lipschitz fields Y with support in B(x_0,2R). (If mu(B(x_0,2R)) = 0, put Q = 0; otherwise Q is unique, take Y = fe.)
Let x_0 = 0, D = D_0(R), u(r) = theta(0,r)r = mu(B(0,r))r^{1-s}, I = int_0^Ru(r)^2dr/r (finite, since theta <= 1), p_R(y) = int_{|y-z|<8R}|y-z|^{1-s}dmu(z). As u(r) >= 2^{1-s}u(rho) for rho <= r <= 2rho, sum_{j>=1}u(2^{-j}R)^2 <= CI. With dyadic annuli and the Cauchy-Schwarz inequality
(3.2) int_{B(0,2R)}|x|^{2-s}dmu <= C sum_{j>=1}2^{-j}R u(2^{-j}R)+CR^2theta(0,2R) <= C{R I^{1/2}+R^2D}.
*Test field.* chi in C_c^infinity(B(0,2)), 0 <= chi <= 1, chi = 1 on B(0,1), radial. For 0 < del < R/8 let chi_del(x) = chi(x/R)(1-chi(x/del)), Y = chi_del^2X, nu = chi_del mu. From
chi_del(x)chi_del(y)(X(x)-X(y)) = Y(x)-Y(y)-(chi_del(x)-chi_del(y))(chi_del(x)X(x)+chi_del(y)X(y))
and (3.1): B(nu) <= |int(Q+F).Y dmu|+E, E = int int_{B(0,4R)^2}|x-y|^{-s}|chi_del(x)-chi_del(y)|chi_del(x)|x|^{2-s}dmu(x)dmu(y).
*E.* |chi_del(x)-chi_del(y)| <= |chi(x/R)-chi(y/R)|+|chi(x/del)-chi(y/del)|, and x is restricted to del <= |x| < 2R.
 (i) First difference, |x| < R/2: then |y| >= R, |x-y| >= R/2; contribution <= CR^{-s}mu(B(0,4R))int_{B(0,2R)}|x|^{2-s}dmu <= CD{R I^{1/2}+R^2D}.
 (ii) First difference, |x| >= R/2: it is <= C|x-y|/R, |x-y| < 8R; contribution <= CR^{1-s}int_{B(0,2R)}p_Rdmu.
 (iii) Second difference, |x-y| < 4del: |x| < 6del; contribution <= Cdel^{1-s}int_{B(0,6del)}int_{|x-y|<4del}|x-y|^{1-s}dmu dmu <= Cdel^{1-s}del del^s = Cdel^2 (theta <= 1).
 (iv) Second difference, |x-y| >= 4del, |x| < 2del: contribution <= Cdel^{2-s}del^s int_{4del<=|x-y|<8R}|x-y|^{-s}dmu(y) <= Cdel^2(1+log(R/del)).
 (v) Second difference, |x-y| >= 4del, |y| < 2del <= |x|: |x-y| >= c|x|; contribution <= Cdel^sint_{2del<=|x|<2R}|x|^{2-2s}dmu <= Cdel^s(1+log(R/del))(del^{2-s}+R^{2-s}).
So (iii)-(v) tend to 0 for del -> 0.
*Right side of (3.1).* |F(x)| <= C|x|int_{|y|>=4R}|y|^{-s-1}dmu <= C|x|D/R <= CD for |x| < 2R. So |int(Q+F).Y dmu| <= C(|Q|+D){R I^{1/2}+R^2D}.
*End.* By 2.2, c int_0^R(mu(B(0,r) minus B(0,2del))r^{1-s})^2dr/r <= B(nu). Let del -> 0 (mu({0}) = 0):
cI <= C(|Q|+D){R I^{1/2}+R^2D}+CR^{1-s}int_{B(0,2R)}p_Rdmu.
As I < infinity, I <= C{(DR)^2+|Q|^2R^2+R^{1-s}int_{B(0,2R)}p_Rdmu}. QED

## 4. The potential in the cluster

*Scales.* mu != 0 is nice and reflectionless, theta <= 1, 0 in E := supp mu; s in (1,d-1) may be an integer. For T > 0 let
M = mu(B(0,T)), a = int_{|y|>=T/8}|y|^{-s-1}dmu(y) <= C/T, t = (M/a)^{1/(s+1)}.
*a > 0.* Otherwise mu has compact support. In (3.1) with x_0 = 0 and large R we have F = 0, and a field Y that is equal to a constant vector e on E gives Q.e = 0; so Q = 0. Theorem Q gives int_0^R(theta(0,r)r)^2dr/r <= C_mu(R^{2-2s}+R^{1-s}) -> 0, so mu = 0.
We fix eps_0 in (0,1/4) and consider only radii T with t < T^{1-eps_0}. For large T, M >= c, so t^{s+1} >= cT -> infinity, and a = Mt^{-s-1} >= cT^{-s-1}. As in [G, 5.1] eps_1 = eps_0(s-1)/(2s), T_1 = T^{1-eps_1}. q, F, **A** are as in [G, 5.2]; there "s not an integer" was not used. So
(4.1) (1/2)int int_{B(0,T/8)^2}K(x-y).(X(x)-X(y))dmu dmu = -int(q+F).X dmu (supp X in B(0,T/16)), |F(x)| <= Ca|x| for |x| <= T/16.
For |x| <= T/4 and rho <= T/16
(4.2) D_x(rho) <= C(Mrho^{-s}+a rho):
the terms with 2^jrho <= T/2 are <= 2^{-j}M(2^jrho)^{-s}; for the others B(x,2^jrho) lies in B(0,2^{j+1}rho), and they sum up to <= Crho(MT^{-s-1}+int_{|y|>=T}|y|^{-s-1}dmu).
For x in E, |x| < T/8, let p(x) = int_{|x-y|<T/8}|x-y|^{1-s}dmu(y), and pbar(r) = sup{p(x) : x in E, |x| <= 2r}. Trivially p(x) <= Cint_0^{T/4}theta(x,rho)drho <= CT.

**Proposition 4.1.** Let (C) hold and 0 < eps < eps_0. For all large T (T >= T_0(mu,eps,eps_0), t < T^{1-eps_0}) and T^{eps}t <= r <= T_1
(4.3) pbar(r) <= T^{-eps/7}a r^2, and (4.4) |q| <= T^{2eps}a t.
Proof. Put e = eps/2, R = T^{-e}r; so t <= R. Let x in E, |x| <= 2r. We estimate p(x) by Theorem Q with the centre x. Note a r^2 >= a t^2 = Mt^{1-s} >= cT^{1-s}, and a t^2 <= T^{-2eps}a r^2.
(1) theta(x,rho) <= Mrho^{-s} for R <= rho <= T/4, theta <= 1 for rho <= T^{-s-1}. With the Cauchy-Schwarz inequality on [T^{-s-1},R]
(4.5) p(x) <= C{MR^{1-s}+T^{-s-1}+(log T)^{1/2}I_x^{1/2}}, I_x = int_0^R(theta(x,rho)rho)^2drho/rho,
and MR^{1-s} <= Mt^{1-s} = a t^2.
(2) In Theorem Q: D_x(R)R <= C(MR^{1-s}+aR^2) <= C(a t^2+T^{-2e}a r^2) by (4.2); and, as |y| <= 4r for y in B(x,2R), R^{1-s}int_{B(x,2R)}p_Rdmu <= R^{1-s}M pbar(2r) <= a t^2 pbar(2r).
(3) *Q_{x,R}.* Subtract (3.1) (centre x) from (4.1) for the same field Y, supp Y in B(x,2R): Q_{x,R}+F_{x,R}(x') = q+F(x')+int_{B(0,T/8) minus B(x,4R)}K(x'-y)dmu(y) for x' in E cap B(x,2R), since both sides are continuous. At x' = x: |Q_{x,R}| <= |q|+Ca r+MR^{-s}, so
|Q_{x,R}|R <= |q|R+CT^{-e}a r^2+a t^2.
(4) *q.* Let rho_0 = T^{-e/4}r >= t, rho_i = 2^irho_0, and let i be the first index with mu(B(0,2rho_i)) <= T^{e/4}mu(B(0,rho_i)). As c <= mu(B(0,rho_0)) and M <= T^s, i <= C(s,e), so 2rho_i <= r for large T. (4.1) with X = fe, |e| = 1, f = 1 on B(0,rho_i), f = 0 off B(0,2rho_i), with Lipschitz constant 1/rho_i, gives
|q|mu(B(0,rho_i)) <= C{pbar(r)/rho_i+Mrho_i^{-s}+a rho_i}mu(B(0,2rho_i)), Mrho_i^{-s} <= Mt^{-s} = a t,
(4.6) |q| <= CT^{e/4}{T^{e/4}pbar(r)/r+a r}, so |q|R <= CT^{-e/2}{pbar(r)+a r^2}.
(5) Insert (2)-(4) in Theorem Q: I_x <= C{T^{-e}(pbar(2r)+a r^2)^2+T^{-2eps}a r^2pbar(2r)} <= CT^{-e}(pbar(2r)+a r^2)^2. By (4.5), for large T,
(4.7) pbar(r) <= T^{-e/3}(pbar(2r)+a r^2), T^{eps}t <= r <= T/200.
(6) Iterate J times, Je/3 >= s+3 (2^JT_1 <= T/200 for large T): pbar(r) <= sum_{j<J}T^{-(j+1)e/3}4^ja r^2+T^{-s-3}.CT <= 3T^{-e/3}a r^2. This is (4.3). (4.4) is (4.6) with r = T^{eps}t: |q| <= CT^{e/2+eps}a t. QED

## 5. Thinness for all s

k_* := floor(s)+1 (so k_* = ceil(s) if s is not an integer, k_* = s+1 if it is). k_*+1 <= d.
**5.1. Splitting.** As in [G, 6.1], tr_P **A** >= (p-s-1)a for every p-dimensional subspace P. With p = k_*+1 the sum of the k_*+1 smallest eigenvalues of **A** is >= (k_*-s)a > 0, so alpha_{k_*+1} >= c_sa, c_s = (k_*-s)/(k_*+1). With this c_s choose eta <= eta_* as in [G, 6.1]: N = span of the eigenvectors with alpha >= eta a, L_0 = its orthogonal complement (alpha < eta^2a), dim L_0 <= k_*, b in N, **A**b = -q_N, (q+**A**x)_N = **A**(x_N-b).

**Proposition 5.1 (thinness).** Let (C) hold. Let 0 < eps_2 <= eps_0/12 be fixed, t_+ = T^{eps_2}t, Y(r) = sup{|x_N-b| : x in E, |x| <= r}. For all large T with t < T^{1-eps_0}: Y(r) <= CT^{eps_1-1}r^2 for t_+ <= r <= T_1. In particular |b| <= Y(t_+), and E cap B(0,t_+) lies in {|x_N-b| <= w}, w = CT^{eps_1+2eps_2-1}t^2.
Proof. Apply 4.1 with eps = eps_2/4. So for x in E, |x| <= 2r, T^{eps_2/4}t <= r <= T_1
(5.1) int_{|x-y|<T/8}|x-y|^{1-s}dmu(y) <= T^{-c}a r^2 (c = eps_2/28), |q| <= T^{eps_2/2}a t, |b| <= C_eta T^{eps_2/2}t.
The second statement is [G, 5.2] with eps_3 = eps_2/2. The proofs of [G, 6.2, 6.3] now work for all s, with (5.1) in place of [G, (5.3)] and without [G, (5.2)]:
*[G, 6.2]* (|x_N-b| <= eta'r for x in E, |x| <= r, t_+ <= r <= T_1). Notation there: p in E, |p| <= r, |p_N-b| > eta'r, varrho = eta eta'r/8, n.(q+F) >= E_0 = eta eta'a r/4 on B(p,varrho). (i) For x in E cap B(p,varrho), |x| <= 2r, the brace is <= C_I{r^{-1}T^{-c}a r^2+Mr^{-s}} <= C_IT^{-c}a r, because Mr^{-s} = a r(t/r)^{s+1}. So mu(B(p,varrho_{i+1})) <= C_IT^{-c}mu(B(p,varrho_i)), and mu(B(p,varrho/2)) <= T^{-Lam_0} for every Lam_0 and large T. (ii) For x in B(p,varrho/4) the field of the charges in B(0,T/8) outside B(p,varrho/2) is <= C M varrho^{-s} <= C_{eta,eta'}a r(t/r)^{s+1} <= E_0/2 for large T. Lemma 6.1 of [G] (valid for all s) gives mu(B(p,varrho/8)) = 0 (a r >= cT^{-s}, varrho >= 1), a contradiction.
*[G, 6.3].* (5.3) is used there only in part (i), for x in E, |x| < r: the pairs in B(0,2r)^2 contribute >= -CY_2^2r^{-2}int f(x)int_{|x-y|<4r}|x-y|^{1-s}dmu(y)dmu(x) >= -CT^{-c}aY_2^2int f dmu. In (ii), (iii) only masses, theta <= 1, s > 1 and |q|/(a r) <= T^{-eps_2/2} are used. So (6.2) and the iteration (iv) hold as they stand, with constants depending on d, s only. QED
Together with 4.1 this proves Theorem T. (dim L_0 <= k_*; the affine plane is b+L_0. For r in [T^{eps_2'}t,t_+] take a smaller eps_2.)

## 6. Proof of Theorem R2 (s not an integer, condition (P))

(P) implies (C). For 1 < s < 3/2 the answer is YES by the sheet of N055 (1 < s < 1.808); g_1 is defined and the proof below works for s > 2k/3, in particular for s >= 3/2. Let k = ceil(s), kappa_0 in [kappa_0^*,2(k-s)), A = (s-kappa_0)/3, D = D_0.
*Quoted from [R1].* Sections 3.1, 3.2, 4 and 5 of [R1] do not use s >= 1+2k/3 or A >= 1: (3.1) there is [G, 4.1, 4.2] with an arbitrary centre, (3.2) needs only kappa_0 > 0, Proposition 4.1 has no condition on A, and the proof of [R1, 5.1] uses only these and (4.2). So:
(6.1) D(R)^3R^{s-kappa_0} >= c > 0 for R >= R_mu ([G, 4.2(c)]);
(6.2) [R1, Proposition 5.1 with x = 0, r = t] if eps_4, eps_5 > 0, a' in (0,1), T is large (T in a sequence T -> infinity with t < T^{1-eps_0}) and E cap B(0,t) lies within the distance w <= T^{-eps_5}t of an affine k-plane, then D(rho) <= T^{eps_4}a t(t/rho)^{a'} for T^{eps_5}w <= rho <= t.
*Proof of the theorem.* Let g < g_1(s) and suppose that M = mu(B(0,T)) <= C_*T^g for a sequence T -> infinity.
(1) t >= T^{1-eps_0} is impossible for small eps_0 and kappa_0 close to 2(k-s): with rho = T^{1-eps_0}/8, (6.1) and D(rho) <= CMrho^{-s} give M >= cT^{(1-eps_0)(2s+kappa_0)/3}, (2s+kappa_0)/3 -> 2k/3 >= g_1(s) (this inequality is equivalent to 3s <= 4k).
(2) So t < T^{1-eps_0}, and Proposition 5.1 applies (no further condition on s): with eps_2 = eps_0/12, E cap B(0,t) lies within w = CT^{eps_1+2eps_2-1}t^2 of an affine k-plane; w <= T^{-eps_0/4}t since t < T^{1-eps_0} and eps_1+2eps_2 < 2eps_0/3.
(3) By (6.2) with eps_5 < eps_2, D(rho) <= T^{eps_4}a t(t/rho)^{a'} for h_+ := T^{eps_1+3eps_2-1}t^2 <= rho <= t. Let h_1 = max(h_+,R_mu). By (6.1) at h_1
(6.3) c <= CT^{3eps_4}(a t)^3(t/h_1)^{3a'}h_1^{s-kappa_0}.
Here a t <= Ct/T <= CT^{-eps_0}. If h_+ <= R_mu, the right side is <= CT^{3eps_4+3a'-3eps_0} -> 0 (a', eps_4 << eps_0), a contradiction. If h_+ > R_mu, (6.3) is (8.2) of [G]: with M = T^{g'}, t = T^{tau}, a <= C/T, so tau >= (g'+1)/(s+1)-o(1), and s-kappa_0 > 0,
3(g'-s tau)+3a'(1-tau)+(s-kappa_0)(2tau-1) >= -C(eps_0+eps_4)-o(1).
The left side decreases in tau (derivative -3s-3a'+2(s-kappa_0) < 0), so it may be evaluated at tau = (g'+1)/(s+1):
g' >= [3(1-a')s+(s-kappa_0)(s-1)]/[3(1-a')+2(s-kappa_0)]-C(eps_0+eps_4)-o(1).
For a' -> 0, kappa_0 -> 2(k-s) the fraction tends to g_1(s) = [3s+(3s-2k)(s-1)]/[3+2(3s-2k)]. With a suitable choice of the parameters g' > g+c for large T, a contradiction. So lim R^{-g}mu(B(0,R)) = infinity. Finally 2g_1(s)-s = (4k-3s)/(3+6s-4k) > 0. QED

*Order of the choices:* g; kappa_0 close to 2(k-s); eps_0; eps_1, eps_2 (functions of eps_0); eps_5, a', eps_4 << eps_0; then T.

## 7. Remarks

1. *What is new.* In [G] and [R1] the potential int|x-y|^{1-s}dmu(y) was bounded through the cubic estimate (exponent A -> s-2k/3), which costs the condition (P), and which is too weak if A >= 1. Theorem Q is quadratic in mu, has one centre, and its homogeneity (exponent 1) is exactly that of the potential. It is scale invariant and does not see whether s is an integer.
2. *Where (P) is still used:* only in Section 6, through (6.1) and (6.2) (compactness: the cubic estimate; the Liouville theorem on R^k itself needs no condition).
3. *The field.* X = |x|^{1-s}x is the gradient of |x|^{3-s}/(3-s), which is convex for s <= 2; so for s <= 2 the kernel of B is pointwise non-negative (for s = 2 it is (|x|+|y|)(1-cos)|x-y|^{-3}). For s > 2 the field is not monotone, and the positivity is a property of the whole form.

## 8. Steps an auditor should attack

1. Lemma 2.1: the bound S_l < pi (all l >= 0, all eta > 0), and b_0(0) > 0. Lemma 2.2: the shift of the line of integration to Re z = s-1 (the pole of G_0 at z = s-1 is cancelled by 1-s+z).
2. Section 3: the terms (i)-(v), in particular that the inner cut-off costs nothing; the bound (3.2).
3. Proposition 4.1: step (3) (relation of Q_{x,R} and q), step (4) (momentum identity), the absorption in (4.7) and the iteration.
4. Section 5: that [G, 6.2, 6.3] use (5.2), (5.3) only at the places listed.
5. Section 6: that [R1, 3.1, 3.2, 4, 5] do not use A >= 1.
