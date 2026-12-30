Curated by Paata Ivanisvili

# FD-Q3, type 2 case: the statements alone (for a blind reading)

All Banach spaces are real; |.| is the Euclidean norm; g_1, g_2, ... are independent standard Gaussian variables; e_j are the unit vectors.

**Setting.** X is a Banach space, J a finite or countable set, x_j in X* (j in J), 0 < c <= 1, and
  (B)   sum_j |x_j(f)|^2 <= ||f||^2 for all f in X;
  (D_c) sup_{||f||<=1} sum_j b_j|x_j(f)| >= c(sum b_j^2)^{1/2} for all finitely supported b_j >= 0.
"The coefficient problem is solvable with the bound L" means: for all a_j >= 0 with sum a_j^2 <= 1 and all real z_j there is F in X with ||F|| <= L and |z_j + x_j(F)| >= a_j for ALL j in J.
For a compact convex symmetric K in the Euclidean unit ball B_2^m: h_K(y) = max_{v in K}<v,y>, d(K) = min_b max_{v in K} sum b_j|v_j|, L(K) = max_a min{lam: some v in lam K has |v_j| >= a_j for all j}; a, b >= 0 are unit vectors.
Type 2 constant tau(N) of a seminorm N: the least tau with E N(sum_k g_kw_k) <= tau(sum_k N(w_k)^2)^{1/2} for all finite sequences w_k.

**Statement 1.** (a) Let J be finite, let (B), (D_c) hold and let tau be the type 2 constant of the norm of X* on span{x_j}. Then the coefficient problem is solvable with the bound 6724 tau c^{-4}. In particular L(K) <= 6724 tau(h_K) d(K)^{-4} for every m and every K in B_2^m with d(K) > 0.
(b) Let J be countable, let (B), (D_c) hold and let X* have type 2 with the constant tau. Then the coefficient problem for the whole system is solvable (F in X) with the bound 9000 tau c^{-4}.

**Statement 2.** Let A be a real n x n matrix with A_ii >= 1 for all i, a_i >= 0, z_i real. There is y in R^n with |y| <= |a| and |z_i + (Ay)_i| >= a_i for all i.

**Statement 3.** Let X_0 be a finite-dimensional normed space, x_1,...,x_n in X_0*, 0 < c_1 <= 1, with ||sum y_jx_j|| <= |y| and E||sum g_jy_jx_j|| >= c_1|y| for all y in R^n; let tau be the type 2 constant of X_0*. There is a linear T: l_2^n -> X_0 with ||T|| <= 4tau/c_1^2 and x_j(Te_j) >= 1 for all j.

**Statement 4.** Let K in B_2^m, d(K) >= c > 0. (a) If h_K(y) = ||sum y_jphi_j||_{L^p(mu)}, 2 <= p < infinity, then L(K) <= 6724 p^{1/2}c^{-4}. (b) If K is the convex hull of N pairs +-u_k, then L(K) <= 6724(2 ln 2N)^{1/2}c^{-4}.

**Statement 5.** Let K in R^m be convex, a_j > 0, lam > 0, F: {-1,1}^m -> lam K, F(s)_j = a_js_j + h_j(s) with h_j(s) independent of s_j. s^j is s with the j-th sign changed, I_ij = max_s|F(s)_i-F(s^j)_i|/(2a_i).
(a) If sum_{j != i}I_ij <= r for all i, then some v in lam K has |v_i| >= e^{-r}a_i for all i. (b) If sum_i|F(s)_i-F(s^j)_i|/a_i <= Gamma for all s, j, then some v in lam K has |v_i| >= a_i/(6Gamma) for all i.

**Statement 6.** Let lambda_j^sigma > 0 for sigma in V = {-1,1}^n, 1 <= j <= n. There are g_j(s) > 0 (s in V), g_j(s) = g_j(s^j), such that for every s in V and every j there is a measure kappa >= 0 on V with s_j sum_sigma kappa(sigma)sigma_jlambda_j^sigma = g_j(s) and, for all i, |sum_sigma kappa(sigma)sigma_ilambda_i^sigma| <= g_i(s), sum_sigma kappa(sigma)lambda_i^sigma <= 3g_i(s).

**Statement 7 (ordering lemma).** Let n >= 2, w_ij >= 0 (i != j), r = max_i sum_{j != i}w_ij > 0. The set {1,...,n} can be ordered such that the numbers u_i = 1 + sum_{j above i}w_iju_j are <= (1+r/(n-1))^{n-1} < e^r for all i.

**Statement 8 (the hypothesis in 3 is needed).** For m = 2N there is K in B_2^m with d(K) >= 0.6 and L(K) <= C (absolute constant) such that every linear T from l_2^m to R^m with the unit ball K and with <Te_j,e_j> >= 1 for all j has the norm >= m^{1/2}/4. (Uses Nazarov's theorem on bounded functions for L(K) <= C.)
