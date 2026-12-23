Curated by Paata Ivanisvili

# Statements only (target `leja-complex-2`, problem N162): Lebesgue constants of tau-Leja sequences in the plane

Prove or refute each claim from this file alone. No proof is given here.

## Setting
- K is an infinite compact subset of C. For a sequence x_0, x_1, ... in K put w_0 = 1 and w_m(z) = prod_{j<m} (z - x_j). ||f||_K is the maximum of |f| on K.
- Let 0 < tau <= 1. The sequence is a **tau-Leja sequence** of K if x_0 in K is arbitrary and |w_m(x_m)| >= tau ||w_m||_K for every m >= 1. (tau = 1: Leja sequence.) Because K is
  infinite, ||w_m||_K > 0, so the points are pairwise distinct.
- Fundamental polynomials: L_{k,n}(z) = prod_{j<n, j != k} (z - x_j)/(x_k - x_j), 0 <= k < n. Lebesgue constant: Lambda_n = max_{z in K} sum_{k<n} |L_{k,n}(z)|.
- D = {|z| < 1}, T = {|z| = 1}, D^ = closed unit disc.
- cap K is logarithmic capacity. If cap K > 0, let g_K be the Green function with pole at infinity of the unbounded component of C \ K, extended by 0 to the rest of the plane.
- **Condition (H)** for K: cap K > 0, and there are A >= 1 and 0 < b <= 1 with g_K(z) <= A dist(z,K)^b for all z in C with dist(z,K) <= 1.
- K is **uniformly perfect** if there is gamma in (0,1) such that for all a in K and 0 < r <= diam K the set K contains a point z with gamma r <= |z - a| <= r. (Every uniformly perfect
  compact set satisfies (H); this is known, see the black boxes. Examples: finite unions of nondegenerate continua, Cantor sets of constant ratio.)

## Claims

**Theorem A (the disc, every tau, every starting point).** For every tau in (0,1] there is a number C_tau, depending only on tau, with the following property. Let K be compact with
T in K in D^ (for example K = D^), and let (x_j) be any tau-Leja sequence of K; the starting point x_0 in K is arbitrary, and points may lie in the interior. Then Lambda_n <= n^{C_tau} for all n >= 2.

**Theorem B (an explicit rate on every set with (H)).** Let K satisfy (H) and let 0 < tau <= 1. There is C, depending only on A, b, tau, cap K and diam K, such that every tau-Leja sequence of K satisfies
Lambda_n <= exp(C n^{1/2} log n) for all n >= 2. In particular this holds for every uniformly perfect compact K in C.

**Theorem C (norms of the Leja polynomials).** Under the hypotheses of Theorem B there is C, with the same dependence, such that every tau-Leja sequence of K satisfies
(cap K)^m <= ||w_m||_K <= (cap K)^m exp(C (log m)^2) for all m >= 2.

## Published results that may be used as black boxes
- [AN] V. Andrievskii, F. Nazarov, *A simple upper bound for Lebesgue constants associated with Leja points on the real line*, J. Approx. Theory 275 (2022), 105699; arXiv:2111.04607.
- [P] I. E. Pritsker, *Equidistribution of points via energy*, Ark. Mat. 49 (2011), 149-173; arXiv:1307.6076.
- [CT] L. Carleson, V. Totik, *Hoelder continuity of Green's functions*, Acta Sci. Math. (Szeged) 70 (2004), 557-608 (uniformly perfect sets satisfy (H)); Ch. Pommerenke, *Uniformly perfect sets and the
  Poincare metric*, Arch. Math. (Basel) 32 (1979), 192-199 (capacity density of uniformly perfect sets).
- Standard potential theory and polynomial inequalities (Bernstein, Bernstein-Walsh, Harnack; harmonic measure of arcs in the disc), for example T. Ransford, *Potential Theory in the Complex Plane*, Cambridge Univ. Press, 1995.

## What is NOT claimed
- Polynomial growth of Lambda_n is claimed only for T in K in D^. For general uniformly perfect K only Theorem B is claimed.
- Nothing is claimed for sets of zero capacity.
- Known before: Lambda_n^{1/n} -> 1 for every compact K of positive capacity (V. Totik, J. Approx. Theory 287 (2023), 105863), Lambda_n <= n for Leja sequences (tau = 1) of D^ with |x_0| = 1
  (M. Ounaies, J. Approx. Theory 213 (2017), 70-77), and polynomial growth for many K on the real line [AN].
- No constant or exponent is claimed to be good.

## What to deliver
For each theorem: VALID (with your own complete proof), VALID WITH FIXES, INVALID (counterexample or exact failing step), or NOT RECONSTRUCTED (name the smallest missing step). Order of priority: C, B, A. Numerics are evidence only.
