Curated by Paata Ivanisvili

# N162, fresh attack: Leja sequences on polygons and on general sets with corners — sketch

Constructor. Started 06:58 PT, Tuesday 22 December 2026; this version 07:32 PT. Schedule: decision 08:45 PT, result or note 11:45 PT.

**Numerical test (once, `code_A/leja_square.py`).** Boundary of the square, tau = 1, n <= 1000, two starting points: max_k log(||w_n||/|w_n'(x_k)|) <= 1.4 for all n <= 1000, and M_n = log(||w_n||/c^n) <= 4.9 (growth like 0.7 log n). So polynomial growth is plausible.

**Notation.** V_t = log|w_t| - t log c, M_t = max_K V_t, g the Green function, mu the equilibrium measure, h_t = M_t + t g - V_t >= 0 on C ("deficit"). L = C log n. delta = n^{-C}, much smaller than the separation of the nodes.

## Main idea (screening by all later nodes)
Fix a point y (near K, or a node x_k) and a time m. Go down in the index j = m-1, ..., 0. The reference is not a point but the harmonic measure nu_j seen from y on the union E_j of the tiny discs B(x_l, delta), j <= l <= m. Adding the disc of x_j to E_{j+1} moves mass only onto B(x_j, delta), where V_j is maximal up to O(1). The exact cost of the node x_j is g_{E_{j+1}}(y,x_j) - g_{E_{j+1}}(y,infinity). Hence
 (I) M_m - V_m(y) <= sum_{j<m} [g_j - g_{E_{j+1}}(y,infinity)] + small, g_j := g_{E_{j+1}}(y,x_j).
 (II) sum_j g_j^2 <= C log^2 n, for EVERY compact K with separated nodes: the Robin constant of y in the complement of E_j drops by at least c g_j^2 / log n at step j, and it can drop by O(log n) in total.
(I) and (II) give at once the known bound exp(C n^{1/2} log n).

## Bootstrap
Lambda := maximal deficit, smoothed at scale n^{-C}, over all points and all times t <= n. Then for every time window I of length q the smoothed potential of sum_{i in I} delta_{x_i} - q mu is bounded by 2 Lambda. So
 (III) the number of nodes of the window in D(y,r) is q mu(D(y,r)) up to factors 2 in r and an error C Lambda (window law).
So the q last nodes screen y from everything farther than polylog * ell_q, q mu(D(y,ell_q)) = C Lambda, if mu is doubling; the number of nodes of the next q times that are not screened is at most polylog * Lambda. By (II) and Cauchy-Schwarz they cost at most Lambda^{1/2} polylog. Hence Lambda <= Lambda/4 + Lambda^{1/2} polylog, so Lambda <= polylog(n).
**Expected theorem:** K uniformly perfect with doubling equilibrium measure (all polygons, squares, crosses, quasicircles, self-similar Cantor sets): Lambda_n <= exp(C log^C n).

## Decision (09:55 PT; late, the 08:45 PT decision slipped)
**Theorem.** Target: K whose outer boundary Gamma is uniformly perfect and whose equilibrium measure is doubling on Gamma (every K with a Jordan polygon as outer boundary, in particular the square); tau-Leja nodes on Gamma. Claims: |w_n'(x_k)| >= ||w_n|| exp(-C log^C n), Lambda_n <= exp(C log^C n), and a local law for the nodes in time windows with a polylogarithmic error. Not claimed: polynomial growth, general uniformly perfect sets, the exponent 2.
All steps are checked on paper: (I), (II), window law from the bound of the smoothed deficit, absorption by the discs of the last q nodes (doubling + reverse doubling, capacity of a net), closing inequality Lambda <= Lambda/8 + polylog * sqrt(Lambda + log n) + C.
Refinements of the plan: the bound of Lambda directly bounds |w_n'(x_k)| (subharmonicity of the deficit away from the nodes), so no separate final step; references are harmonic measures of nested sets; the far part of Gamma is added to the reference set at the end of every dyadic block, at the price Lambda times a small escape probability.

## Points to settle
 (a) complete proof with all smoothing details; exponent; tau < 1;
 (b) uniformly perfect K without doubling (narrow inlets): the harmonic measure seen from y may spread over very many clusters;
 (c) from polylog to log n (polynomial growth), first for the square: two references as in [AN] now have a window law with a polylogarithmic error.

## Opposite direction
No mechanism for large deficits found; for tau = 1 the numerics are flat.

## Result (10:06 PT)
`constructor_A.md`: Theorem A (quasi-polynomial bounds and a local law for K with uniformly perfect outer boundary and doubling equilibrium measure) and Corollary B (all K whose outer boundary is a Jordan polygon). Statements for a blind check: `blind_statements_A.md`. Polynomial growth for the square stays open; the loss is explained in Section 9 of the report.
