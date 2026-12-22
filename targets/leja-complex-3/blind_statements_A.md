Curated by Paata Ivanisvili

# Statements for a blind reconstruction (target `leja-complex-3`, problem N162)

22 December 2026. Statements only.

## Definitions
- K in C is an infinite compact set, ||f||_K = max_K |f|. Its logarithmic capacity is c = cap K > 0; mu is its equilibrium measure; g_K is the Green function with pole at infinity of the
  unbounded component Omega of C \ K, extended by 0 to C \ Omega.
- **(H)**: g_K(z) <= A dist(z,K)^b whenever dist(z,K) <= 1, with constants A >= 1 and 0 < b <= 1. (Every uniformly perfect compact set satisfies (H).)
- Fix tau in (0,1]. A sequence x_0, x_1, ... in K is a *tau-Leja sequence of K* if x_0 in K is arbitrary and |w_m(x_m)| >= tau ||w_m||_K for all m >= 1, where w_0 = 1 and
  w_m(z) = prod_{j<m}(z - x_j). (The points are then pairwise distinct.)
- L_{k,n}(z) = prod_{j<n, j != k} (z - x_j)/(x_k - x_j), k < n, are the fundamental Lagrange polynomials; Lambda_n = max_{z in K} sum_{k<n} |L_{k,n}(z)|.
- M_n = log(||w_n||_K / c^n) for n >= 1, M_0 = 0.
- a_n = (1/n) sum_{k<n} log ||L_{k,n}||_K. (Every term is >= 0, because L_{k,n}(x_k) = 1.)
- For a finite signed Borel measure lambda on K, |lambda| is its total variation and U^lambda(x) = int log|x - t| d lambda(t).

## Theorem D (averages of the fundamental polynomials)
Let K satisfy (H) and let tau in (0,1]. There is a constant C, depending only on A, b, tau, cap K and diam K, such that every tau-Leja sequence of K has the following properties.
1. a_n <= M_n + C log n and a_n <= C log^2 n for all n >= 2. Hence for every n >= 2 and every eps in (0,1), at most eps n of the indices k < n satisfy ||L_{k,n}||_K > exp((C/eps) log^2 n).
2. sum_{n<=N} a_n <= C N log N for all N >= 2.
3. For all eps in (0,1) and N >= 2, at most eps N^2 of the pairs (k,n), 0 <= k < n <= N, satisfy ||L_{k,n}||_K > N^{C/eps}.
4. For every eps in (0,1) there is a set E_eps of positive integers with upper density at most eps such that a_n <= (C/eps) log n for all n >= 2 not in E_eps.
   For such n and every eps' in (0,1), at most eps' n of the indices k < n satisfy ||L_{k,n}||_K > n^{C/(eps eps')}.

## Theorem E (Leja polynomials off K, and equidistribution, with polylogarithmic error)
Let K satisfy (H) and let (x_j) be a tau-Leja sequence of K.
1. For every compact set F in Omega u {infinity} there is C_F (depending on F, K and tau) such that for all n >= 2 and all z in F, z != infinity:
   | log|w_n(z)| - n (g_K(z) + log cap K) | <= C_F log^2 n.
2. For every m >= 1 there is C_m (depending on m, K and tau) such that | sum_{j<n} x_j^m - n int t^m d mu(t) | <= C_m log^2 n for all n >= 2.
3. Let lambda be a finite signed Borel measure on K with |lambda| <= B mu for some constant B. Then U^lambda is finite and continuous on K, and for all 0 <= m < n
   | sum_{m<=j<n} U^lambda(x_j) - (n-m) lambda(K) log cap K | <= 2B (M_m + M_n) (<= C B log^2 n if n >= 2, with C as in Theorem D).

## Proposition F (a necessary condition and a criterion)
Let K satisfy (H) and let (x_j) be a tau-Leja sequence of K.
1. M_n <= log(1 + Lambda_n) + log(diam K) + A + (1/b) log n for all n >= 1. In particular, if Lambda_n <= n^{C_1} for all n >= 2, then ||w_n||_K <= (cap K)^n n^{C_2} for all n >= 2.
2. There is a constant C_1 with Lambda_n <= n^{C_1} for all n >= 2 if and only if there is a constant C_2 with |w_n'(x_k)| >= n^{-C_2} ||w_n||_K for all n >= 2 and all k < n.
