Curated by Paata Ivanisvili

# FD-Q3, type 2 case: the statements alone (first file for a blind reader)

All Banach spaces are real; |.| is the Euclidean norm; g_1, g_2, ... are independent standard Gaussian variables; e_j are the unit vectors.

**Setting.** X is a Banach space, J a finite or countable set, x_j in X* (j in J), 0 < c <= 1, and
  (B)   sum_j |x_j(f)|^2 <= ||f||^2 for all f in X;
  (D_c) sup_{||f||<=1} sum_j b_j|x_j(f)| >= c(sum b_j^2)^{1/2} for all finitely supported b_j >= 0.
"The coefficient problem is solvable with the bound L" means: for all a_j >= 0 with sum a_j^2 <= 1 and all real z_j there is F in X with ||F|| <= L and |z_j + x_j(F)| >= a_j for ALL j in J.
For a compact convex symmetric K in the Euclidean unit ball B_2^m: h_K(y) = max_{v in K}<v,y>, d(K) = min_b max_{v in K} sum b_j|v_j|, L(K) = max_a min{lam: some v in lam K has |v_j| >= a_j for all j}; a, b >= 0 are unit vectors.
Type 2 constant tau(N) of a seminorm N: the least tau with E N(sum_k g_kw_k) <= tau(sum_k N(w_k)^2)^{1/2} for all finite sequences w_k.

**Statement 1.** (a) Let J be finite, let (B), (D_c) hold and let tau be the type 2 constant of the norm of X* on span{x_j}. Then the coefficient problem is solvable with the bound 6724 tau c^{-4}. In particular L(K) <= 6724 tau(h_K) d(K)^{-4} for every m and every K in B_2^m with d(K) > 0.
(b) Let J be countable, let (B), (D_c) hold and let X* have type 2 with the constant tau. Then the coefficient problem for the whole system is solvable (F in X) with the bound 9000 tau c^{-4}.

**Statement 4.** Let K in B_2^m, d(K) >= c > 0. (a) If h_K(y) = ||sum y_jphi_j||_{L^p(mu)}, 2 <= p < infinity, then L(K) <= 6724 p^{1/2}c^{-4}. (b) If K is the convex hull of N pairs +-u_k, then L(K) <= 6724(2 ln 2N)^{1/2}c^{-4}.

**Statement 5.** Let K in R^m be convex, a_j > 0, lam > 0, F: {-1,1}^m -> lam K, F(s)_j = a_js_j + h_j(s) with h_j(s) independent of s_j. s^j is s with the j-th sign changed, I_ij = max_s|F(s)_i-F(s^j)_i|/(2a_i).
(a) If sum_{j != i}I_ij <= r for all i, then some v in lam K has |v_i| >= e^{-r}a_i for all i. (b) If sum_i|F(s)_i-F(s^j)_i|/a_i <= Gamma for all s, j, then some v in lam K has |v_i| >= a_i/(6Gamma) for all i.
