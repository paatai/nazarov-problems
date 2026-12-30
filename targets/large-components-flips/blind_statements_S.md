Curated by Paata Ivanisvili

# Blind statements, N091 constructor S, version 2 (setting and claims only)

**Setting.** f = f_n is the random spherical harmonic of degree n (Gaussian, isotropic, E f(x)^2 = 1) on the sphere S of radius n; d is the geodesic distance. N_R is the number of connected components of {f = 0} of diameter >= R. For a point o let f° have the Gaussian law of f conditioned on f(o) = 0, grad f(o) = 0, with the additional density |det Hess f(o)| (normalized). Almost surely o is a nondegenerate saddle of f°, with four sectors (two where f° > 0, two where f° < 0). Let A_R be the event that no two of the four sectors are joined by a path in {f° > 0} ∩ B(o,R) or in {f° < 0} ∩ B(o,R), and π_4^{(n)}(R) = P(f° ∈ A_R).

**Theorem B.** There are absolute constants c > 0, R_0, n_0 such that for all n >= n_0 (even or odd) and R_0 <= R <= n^{0.4}

  E N_{R/4} >= c n^{0.01} π_4^{(n)}(R) − 3.

(The exponent 0.01 has no meaning; any fixed positive exponent would do.)

**Theorem C.** There are absolute constants c, C > 0 and R_0 such that for all n and R_0 <= R <= cn, with θ = π_4^{(n)}(4R)/R,

  E N_R >= c n^2 θ^C − C.

**Corollary B'.** Suppose that π_4^{(n)}(R) >= c R^{−C_2} for all 1 <= R <= n^{c_2} with absolute constants c, c_2, C_2 > 0. Then for every α < 1 close enough to 1 the mean number of nodal components of f_n of diameter >= n^{1−α} (on the sphere of radius n) tends to infinity, and is at least c n^{0.005} for large n.

**Deterministic lemma used.** If m nodal domains of a function without critical zeros on S have diameter >= d, d <= n/4, then at least m−1 components of its nodal set have diameter >= d/2.

**Question for the reader.** Prove or refute Theorem B and Theorem C (they are independent of each other; Theorem C is the stronger one for π_4^{(n)}(4R) >= R^{−C_2}, R = n^{β} with small β: then E N_R >= c n^2R^{−C'}). (No crossing estimate, no positive association and no upper bound for π_4^{(n)} is available.)
