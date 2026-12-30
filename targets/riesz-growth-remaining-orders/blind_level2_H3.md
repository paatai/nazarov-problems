Curated by Paata Ivanisvili

# N055, third report (H3): level 2. Key lemmas in the order of use, statements only

Nothing is proved here. Prove what you use; you may change constants, order and lemmas. If a statement is false or imprecise, say so and repair it.

**Setting.** d >= 5, 3 < s < d-1, and (C): s <= 5, or s >= d-3, or d <= 15. K(v) = v|v|^{-s-1}. B(x,r) open balls, th_nu(x,r) = r^{-s}nu(B(x,r)). R = set of all measures mu != 0 on R^d with sup th_mu < infinity that are reflectionless: for every n > 0 there is q_n in R^d with
(1/2)int int_{B(0,n)^2}K(x-y).(X(x)-X(y))dmu dmu = -int(q_n+F_n).X dmu, F_n(x) = int_{|y|>=n}[K(x-y)-K(-y)]dmu(y),
for all Lipschitz fields X with compact support in B(0,n/2). *Zero field* (for nu): (1/2)int int K(x-y).(X(x)-X(y))dnu dnu = 0 for all Lipschitz X with compact support.
D_p(r) = sum_{j>=0}2^{-j}th(p,2^jr). h_kap(nu) = int int_0^inf th_nu(x,r)^2r^{-kap}(dr/r)dnu(x). chi: Lipschitz, 0 <= chi <= 1, chi = 1 on B(0,1), supp in B(0,2); chi_{p,R}(x) = chi((x-p)/R), chi_R = chi_{0,R}.

**L1.** There are b in (3/2,2), be in (0,1/4], C (depending on d, s) with: for mu in R, p in R^d, 0 < r <= R
th(p,r) <= C D_p(R)(R/r)^{1-be}, h_{-b}(chi_{p,R}mu) <= C D_p(R)^3R^{s+b}.
Moreover s-b/2 is not an integer, and s-b/2 < floor(s) if s is not an integer.
**L1a (weak limits).** Let mu_j in R, al > 0, limsup_j th(0,R) <= C1R^{-al} for mu_j and every R >= 1, and lim_{n->inf}limsup_j int_{|y|>=n}|y|^{-s-1}dmu_j = 0. Then a subsequence converges weakly to some nu with zero field, nu(B(p,r)) <= C rho^{-al}(rho/r)^{1-be}r^s (|p| <= rho, 0 < r <= rho, rho >= 1), h_{-b}(chi_rho nu) <= C rho^{s+b-3al} (rho >= 1).

## A. s not an integer: m = floor(s), k = m+1, g = s-m, al1 = g/4, al2 = g/2, al4 = g/8

H_P = m-dimensional Hausdorff measure on an m-dimensional subspace P, x_perp = component of x orthogonal to P, om_m = volume of the unit ball of R^m. lam, lam' are *de-close* if |int f dlam-int f dlam'| <= de for all f with supp f in B(0,1/de), |f| <= 1, Lip(f) <= 1. mu^{x,r,c}(F) = c^{-1}r^{-m}mu(x+rF).

**Definition.** Let A >= 1, de, om in (0,1). mu in R with 0 in supp mu is *(de,om)-planar along P* if
(a) mu is de-close to H_P; (b) |x_perp| <= om 2^{i(1+al2)} for x in supp mu, |x| <= 2^i, i = 0,1,2,...;
(c) for some I with 2^{I al2} >= 1/om: mu(B(0,2^i)) <= A 2^{i(m+al4)} (0 <= i <= I) and int_{|y|>=2^I}|y|^{-s-1}dmu <= om^2.
The pair (x,r) is (de,om)-planar for mu if x in supp mu and mu^{x,r,c} is (de,om)-planar along some P for some c > 0.

**L1b (no small masses off the plane).** If in L1a mu_j -> cH_P weakly, c > 0, then sup{|x_perp| : x in supp mu_j, |x| <= R} -> 0 for every R > 0.

**L2 (6.1).** There are de0, om1 in (0,1), C (depending on d, s, A): if mu in R is (de0,om)-planar along P, 0 < om <= om1, then there is an m-dimensional subspace P', |P'-P| <= C om (projections), with, for perp' belonging to P',
|x_{perp'}| <= (1/2)2^{-al1}om 2^{i(1+al2)} for x in supp mu, |x| <= 2^{i-1}, i = 0,1,2,....

Let M_A be the set of all weak limits nu of sequences mu_j in R that are (de*,om_j)-planar along the same P, om_j -> 0 (de* = de*(m) > 0 a fixed small number). nu lives on P = R^m. nu_t = p_t*nu, p_t(x) = (4 pi t)^{-m/2}exp(-|x|^2/4t).

**L3 (7.1).** For eps in (0,eps_0(d,s)), nu in M_A, 0 < r <= 1: int_{B(0,3)}(r^{-m}nu(B(y,r)))^2dnu(y) <= C(eps,d,s,A)r^{-eps}.
**L4 (7.2).** For 0 < t_0 < 1: int_{t_0}^1int_{B(0,5/4)}|grad nu_t|^2nu_t^{-1}dxdt <= C(eps,d,s,A)+C(d,s,A)eps log(1/t_0).
**L5 (7.3).** For de in (0,1), A1 >= 1 there are K0 >= 1, eta3 > 0 (depending on m, de, A1): if nu is a measure on R^m, 0 < nu(B(y,r)), nu(B(y,2^lr)) <= A1 2^{l(m+1)}nu(B(y,r)) for all l >= 0, and int_{r^2/K0}^{K0r^2}int_{B(y,K0r)}|grad nu_t|^2nu_t^{-1}dxdt <= eta3 nu(B(y,r)), then nu^{y,r,c}, c = nu(B(y,r))/(om_mr^m), is de-close to Lebesgue measure on R^m.
**L6 (7.4).** Let eta, de in (0,1). There are A1 >= 1, lam0 in (0,1), depending only on m, g, eta, and N0(d,s,A,de,eta), such that for nu in M_A, N >= N0: sum_{i=0}^N nu(B(0,1) minus G_i) <= eta N, where G_i is the set of y in supp nu, |y| < 1, with
(G1) nu(closed ball(y,2^{l-i})) <= A1 2^{l(m+al4)}nu(B(y,2^{-i})), 0 <= l <= i; (G2) nu(B(y,2^{-i})) >= lam0 2^{-im};
(G3) nu^{y,2^{-i},c} is de-close to Lebesgue measure, c = 2^{im}nu(B(y,2^{-i}))/om_m.

**L7 (8.1).** For a suitable A = A(d,s), and de1 := de0(d,s,A) from L2, there are N, om0 (depending on d, s): if 0 < om <= om0 and mu in R is (de1,om)-planar, then there are x in supp mu, |x| <= 1, and 1 <= i <= N such that (x,2^{-i}) is (de1,om)-planar for mu and th(x,2^{-i}) >= 2 th(0,1).

**L8 (Theorem H4).** With these de1, om0: no mu in R has a (de1,om0)-planar pair.

**L9 (9.2, 9.3).** Let a' in (0,1), mu_j in R, limsup_jD_0(rho) <= C1rho^{-a'} for mu_j and every rho >= 1, mu_j -> nu weakly, supp nu in a k-dimensional subspace. Then for every kap in (-b,2(k-s)) there is C with h_kap(chi_rho nu) <= C rho^{s-kap-3a'} for all rho >= 1; and nu = 0.

## B. s = k >= 5 an integer

**L10.** Let nu be a measure on R^k with zero field, a' in (0,1), and for rho >= 1: nu(B(p,r)) <= C rho^{-a'}(rho/r)^{1-be}r^s (|p| <= rho, 0 < r <= rho), h_{-b}(chi_rho nu) <= C rho^{s+b-3a'}. Then nu = 0.

## C. Conclude

*May be used without proof (thinness; separate reports).* Let mu in R, th <= 1, 0 in supp mu, T large, M = mu(B(0,T)), a = int_{|y|>=T/8}|y|^{-s-1}dmu, t = (M/a)^{1/(s+1)} <= T^{1-eps_0}. (i) For every eps > 0 and T >= T_0 all x in supp mu with |x| <= t lie within T^{eps-1}t^2 of an affine plane of dimension <= floor(s)+1. (ii) For integers s: the second level, n055_R4b_blind_statements.md.
Conclude: for every nice reflectionless mu != 0, R^{-g}mu(B(0,R)) -> infinity for every g < (2s-1)/3 (s not an integer), respectively for every g < 2(s-1)/3 (s >= 5 an integer). Conclude also: if s is not an integer, mu_j in R and sup_jsup_{R>=1}R^{-m}mu_j(B(0,R)) < infinity, then mu_j does not converge weakly to cH_P, c > 0.
