Curated by Paata Ivanisvili

# Statements only (target `heat-smoothing-p4`, problem N213, exponents p > 2)

Prove or refute each claim from this file alone. No proof is given here. If you are stuck, a separate file `blind_hints_A.md` contains hints; please say in your report whether you opened it.

## Setting
**Gauss space.** γ_m is the standard Gaussian measure on R^m, ||f||_p = (E|f|^p)^{1/p}. h_n (n >= 0) are the Hermite polynomials of one variable with E h_n(X)^2 = 1, He_n the monic ones; h_alpha(x) = prod_i h_{alpha_i}(x_i), |alpha| = sum alpha_i.
L = -Laplacian + x·grad is the number operator, L h_alpha = |alpha| h_alpha, and S_t = e^{-tL}, t >= 0; S_t is a contraction on L^p(γ_m), 1 <= p <= oo.
P_{[d,D]}(R^m) is the real span of the h_alpha with d <= |alpha| <= D. A *Gaussian tail of level d* is f in L^p(γ_m), p >= 2, with E f h_alpha = 0 whenever |alpha| < d.

**Cube.** Omega_n = {-1,1}^n with the uniform probability, w_S = prod_{i in S} x_i, N w_S = |S| w_S, T_rho w_S = rho^{|S|} w_S (0 <= rho <= 1). P_k: functions of degree <= k; T_D: functions without terms of degree < D (T_D = {0} if D > n). D_i f = (f - f(x^(i)))/2, where x^(i) is x with the sign of x_i changed; Gamma(f) = sum_i (D_i f)^2.
All functions are real unless said otherwise. M_beta(t) = sgn(t)|t|^beta, M_beta(0) = 0. dist_{L^p}(u, V) = inf_{v in V} ||u - v||_p.

**Two properties of an exponent p > 2** (neither is claimed to be true):
- (HS_p) there is c_0 > 0 with ||T_rho f||_p <= rho^{c_0 D} ||f||_p for all n >= D >= 1, f in T_D on Omega_n, 0 < rho <= 1. (Equivalent: E|f|^{p-2} f Nf >= c_0 D E|f|^p for the same f.)
- (1D_p) for all m >= 1, 1 <= d <= D and t > 0:
  sup{ ||S_t f||_p / ||f||_p : 0 != f in P_{[d,D]}(R^m) } = sup{ ||S_t f||_p / ||f||_p : 0 != f in P_{[d,D]}(R) }.

## Claims

**Theorem 1.** Let p > 2 and suppose that (1D_p) holds. Then there is c_p > 0, depending only on p, such that ||S_t f||_p <= e^{-c_p d t} ||f||_p for all m >= 1, d >= 1, t >= 0 and all real Gaussian tails f of level d on R^m.

**Theorem 2.** For every p > 2, (HS_p) holds if and only if
(N_p) there are c in (0,1] and C >= 1 such that for all n >= 1, integers k >= 0, real g in P_k on Omega_n and integers D >= max(1, Ck): dist_{L^p}(M_{2/p}(g), T_D) >= c ||g||_2^{2/p}.
Moreover, (HS_p) with constant c_0 gives (N_p) with c = 5/9 and C = 2^{3p-1}(ln 8)/c_0.

**Proposition 3.** Let f(x,y) = y(6 - x^2 - y^2) on R^2. Then f is in P_{[1,3]}(R^2) and E f^3 Lf / E f^4 = 49/15. For (X,Y) standard Gaussian and every angle theta, E[f(X,Y) | X cos(theta) + Y sin(theta) = t] = sin(theta)(5t - t^3), and
g(t) = 5t - t^3 satisfies E g^3 Lg / E g^4 = 89/27 > 49/15.

**Proposition 4.** (a) For real f on Omega_n: E f^3 Nf = (3/4) E f^2 N(f^2) + sum_i E (D_i f)^4, and E f^2 Gamma(f) <= E f^3 Nf <= 3 E f^2 Gamma(f).
(b) For every polynomial f on R^m and p >= 2: E|f|^{p-2} f Lf = (4(p-1)/p^2) E|grad M_{p/2}(f)|^2.

## Published results that may be used as black boxes
- A. Eskenazis, P. Ivanisvili, *Sharp growth of the Ornstein-Uhlenbeck operator on Gaussian tail spaces*, arXiv:2011.01359, Corollary 2: for 1 < p < oo there is T_p < oo with d||g||_p <= T_p||Lg||_p (norms of L^p(γ_1)) for every d >= 1 and every polynomial g: R -> C with E g(X)X^j = 0 for j < d.
- E. M. Stein, *Topics in Harmonic Analysis Related to the Littlewood-Paley Theory*, Ch. III, Theorem 1 (holomorphic extension of symmetric contraction semigroups on L^p, 1 < p < oo, to a sector |arg z| < omega_p, bounded on closed subsectors).
- Density of polynomials in L^p(γ_m), 1 <= p < oo; Jensen, Hoelder, Cauchy-Schwarz; the two-point inequality (M_{p-1}(s) - M_{p-1}(t))(s - t) >= (4(p-1)/p^2)(M_{p/2}(s) - M_{p/2}(t))^2 for real s, t and p >= 2; Gaussian moments; the addition formula of Hermite polynomials.

## What is NOT claimed
- Not claimed: (1D_p) for any p (it is supported by numerical tests for p = 2.5, 3, 4, 6 in small dimensions and degrees; it fails for p = 4/3 numerically, and it must fail for 1 < p < 2, where the conclusion of Theorem 1 is false by a note of S. Heilman and P. Ivanisvili of 18 November 2026).
- Not claimed: (HS_p) or (N_p) for any p > 2, or that the Gaussian case implies the cube case. No constant is claimed to be good.

## What to deliver
For each claim: VALID (with your own complete proof), VALID WITH FIXES, INVALID (counterexample or exact failing step), or NOT RECONSTRUCTED (name the smallest missing step). Numerics are evidence only.
