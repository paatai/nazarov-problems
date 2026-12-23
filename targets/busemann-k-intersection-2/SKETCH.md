Curated by Paata Ivanisvili

# SKETCH: N118 (main problem), first open case (n,k) = (5,2)

Started 22:25 PT, 21 December 2026. Main problem of this task: **N118**. N113, N110, N109 only if N118 is blocked.

Notation as in paper/busemann-k-intersection: sigma = normalized measure on S = S^{n-1}; T_k f = Fourier transform of |x|^{-n+k} f(x/|x|)
restricted to S; lambda_n(k) = T_k 1; Lambda_k = T_k/lambda_n(k) has multipliers m_j(k) = (-1)^j (k/2)_j/((n-k)/2)_j on H_{2j}.
Conjecture: ||Lambda_k rho_K^{n-k}||_{n/k} <= ||rho_K^{n-k}||_{n/(n-k)} for 0<k<n/2 whenever T_k rho_K^{n-k} > 0.

## Ideas tried (first hour) and what happened

1. **Dual (reverse) form.** For (5,2) the conjecture is equivalent to: among star bodies L in R^5 for which I_3L exists (all smooth convex
   L with positive curvature), int_{S^4} (-A''_{L,xi}(0))^{5/3} dxi is smallest for ellipsoids at given volume. Quick tests of extreme
   bodies: cylinder B^4 x [-1,1]: ratio to the ball 1.033; cube: 1.099 (Monte Carlo). Both consistent with the conjecture, the cylinder
   surprisingly close to equality.
2. **Direction opposite to the expected one (counterexample).** (a) Corners of the section function: for k=2,
   rho_{I_2K}(xi)^2 = pi^{-2} int_0^infty (A(0)-A(t))t^{-2}dt is infinite if A_xi has a corner at 0. For convex K the singular boundary
   points form a sigma-finite (n-2)-dimensional set, so corners at 0 occur only for a null set of xi and give logarithmic, integrable
   blow-up: no counterexample. (b) Zonal numerics (5,2),(7,2),(7,3),(9,4), real k up to n/2, positive f and also signed f: maximum 1,
   attained only at ellipsoids of revolution.
3. **Complex interpolation with the exact normalization.** Stein interpolation between Re z = n/m and n/(m+2), m even, for the family
   T_z rho_K^{n-z}/lambda_n(z) would give the sharp constant if ||T_z rho_K^{n-z}||_m <= |lambda_n(z)| ||...|| held on these lines. This
   is false: second variation at the ball in the direction H_{2j} is positive for large Im z (checked numerically for all (n,m) tried).
4. **Multilinear forms with an auxiliary body** (k_1=k_2=2, k_3=1 in Theorem 2 of the paper): every version needs an upper bound for an
   auxiliary function in terms of its image under T_{k_3}, i.e. a reversed Busemann inequality; wrong direction. Same for tensor products
   F(x)G(y) (the exponents only match if n/k is unchanged) and for the limit k -> n/2 (gives a true but weaker logarithmic inequality).
5. **Second variation at an extremizer (Frank-Lieb style).** The relevant operator is (1-k)/(n-k)(Lambda_k - Lambda_{k-2}); it is
   spectrally indefinite because of the signs (-1)^j, so the rearrangement-free proof of HLS does not transfer.

## New observation (survives all tests): convexity in k

For a fixed body K put Psi_K(k) = log ||Lambda_k rho_K^{n-k}||_{n/k} - log ||rho_K^{n-k}||_{n/(n-k)}, 0<k<=n/2. Then Psi_K(0+) = 0 and
Psi_K(n/2) = 0 (Parseval). **Numerically Psi_K is convex on (0,n/2]** for every body tested (zonal, n = 3,...,11, large deviations from
the ball, also when T_k rho^{n-k} changes sign). Convexity on (0,n/2) would prove the conjecture for all real k in (0,n/2) at once.
It fails on (n/2,n). The bilinear version (two different bodies) fails. The same convexity in the exponent lambda holds numerically for
the Hardy-Littlewood-Sobolev functional on S^d (d = 1,...,6) and for critical hypercontractivity in Gauss space.
- Exact at k = n/2: Psi''(n/2) is a variance, hence >= 0 (proof by expansion).
- For 0<k<1 (positive kernel) Psi'' = Var_pi(X) + ((n-k)/k) Var_mu(E[X|theta]) - Var_0(X_0), where X = -log|x.y| for x in bd K,
  y in bd I_kK under the coupling pi ~ rho_K^{n-k}rho_{I_kK}^{n-k}|omega.theta|^{-k}, and Var_0 is the value for balls.

## Plan
Prove (or disprove) the convexity, first in the cleanest model (Gauss space / HLS), then for T_k; else use it only near the maximizer.
