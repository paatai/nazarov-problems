Curated by Paata Ivanisvili

# FD-Q3 (core of N141 and N142): the case where the dual norm has type 2, and related results

**Problem ids:** N141, N142, FD-Q3.
**Status: PARTIAL.** A positive answer without any loss in the dimension under a new natural hypothesis (type 2 of the dual norm), with complete proof, also for infinite systems. FD-Q3 for all bodies remains OPEN.
Working log with everything that was tried: log.md in this folder (not part of the report).

## 1. Claims (self-contained)

> **Setting.** X is a real Banach space, J a finite or countable set, x_j in X* (j in J), 0 < c <= 1, and
>   (B)   sum_j |x_j(f)|^2 <= ||f||^2 for all f in X;
>   (D_c) sup_{||f||<=1} sum_j b_j|x_j(f)| >= c(sum b_j^2)^{1/2} for all finitely supported b_j >= 0.
> *The coefficient problem is solvable with the bound L* if for all a_j >= 0 with sum a_j^2 <= 1 and all real z_j there is F in X with ||F|| <= L and |z_j + x_j(F)| >= a_j for ALL j in J.
> For a compact convex symmetric K in the Euclidean unit ball B_2^m: h_K(y) = max_{v in K}<v,y>, d(K) = min_b max_{v in K} sum b_j|v_j|, L(K) = max_a min{lam: some v in lam K has |v_j| >= a_j for all j}, where a, b >= 0 are unit vectors.
> *Type 2 constant* tau(N) of a seminorm N on a real vector space: the least tau with E N(sum_k g_kw_k) <= tau (sum_k N(w_k)^2)^{1/2} for all finite sequences w_k (g_k independent standard Gaussian variables).

> **Theorem 1 (type 2).** (a) Let J be finite, let (B), (D_c) hold and let tau be the type 2 constant of the norm of X* on span{x_j}. Then the coefficient problem is solvable with the bound 6724 tau c^{-4}. In particular, for every m and every K in B_2^m with d(K) > 0,
>       L(K) <= 6724 tau(h_K) d(K)^{-4}.
> (b) Let J be countable, let (B), (D_c) hold and let X* have type 2 with the constant tau. Then the coefficient problem for the whole system is solvable (with F in X) with the bound 9000 tau c^{-4}. So N141 and N142 have positive answers for every real Banach space X whose dual has type 2.

> **Theorem 2 (nonsymmetric Bang lemma with weights and shifts).** Let A be a real n x n matrix with A_ii >= 1 for all i, a_i >= 0, z_i real. There is y in R^n with |y|_2 <= |a|_2 and |z_i + (Ay)_i| >= a_i for ALL i. **[Note of 30 December 2026, audit issue 1: this is Theorem 8 of K. Ball, The plank problem for symmetric bodies, Invent. Math. 104 (1991), in another normalisation; the proof below is a variant of his; so it is not new]**

> **Theorem 3 (a diagonal operator from Hilbert space).** Let X_0 be a finite-dimensional real normed space, x_1,...,x_n in X_0*, 0 < c_1 <= 1, with ||sum y_jx_j|| <= |y|_2 and E||sum g_jy_jx_j|| >= c_1|y|_2 for all y in R^n, and let tau be the type 2 constant of X_0*. Then there is a linear T: l_2^n -> X_0 with
>       ||T|| <= 4 tau/c_1^2 and x_j(Te_j) >= 1 for all j.

> **Corollary 4.** Let K in B_2^m, d(K) >= c > 0.
> (a) If h_K(y) = ||sum y_jphi_j||_{L^p(mu)} with some phi_j in L^p(mu), 2 <= p < infinity, then L(K) <= 6724 p^{1/2} c^{-4}. (b) If K is the convex hull of N pairs of points +-u_k, then L(K) <= 6724 (2 ln 2N)^{1/2} c^{-4}.

> **Theorem 5 (lifts with bounded influences).** Let a_j > 0, lam > 0, and let F: {-1,1}^m -> lam K satisfy F(s)_j = a_js_j + h_j(s) with h_j(s) independent of s_j (K convex). For s in {-1,1}^m let s^j be s with the j-th sign changed, and I_ij = max_s|F(s)_i - F(s^j)_i|/(2a_i).
> (a) If sum_{j != i} I_ij <= r for all i, then some v in lam K has |v_i| >= e^{-r}a_i for all i. (b) If sum_i |F(s)_i - F(s^j)_i|/a_i <= Gamma for all s, j (so Gamma >= 2), then some v in lam K has |v_i| >= a_i/(6 Gamma) for all i. **[Note of 30 December 2026, blind reconstruction: even |v_i| >= 2a_i/Gamma, with a shorter proof; see `blind_reconstruction_1.md`, Section 5]**

> **Theorem 6 (one coordinate at a time).** Let lambda_j^sigma > 0 for sigma in V = {-1,1}^n, 1 <= j <= n. There are numbers g_j(s) > 0 (s in V), g_j(s) = g_j(s^j), such that for every s in V and every j there is a measure kappa >= 0 on V with
>   s_j sum_sigma kappa(sigma)sigma_jlambda_j^sigma = g_j(s),  and for all i: |sum_sigma kappa(sigma)sigma_ilambda_i^sigma| <= g_i(s),  sum_sigma kappa(sigma)lambda_i^sigma <= 3g_i(s). **[Note of 30 December 2026, blind reconstruction: a stronger statement is true and elementary. The g_j need not depend on s, kappa is one point mass, and 3 can be replaced by 1; see `blind_reconstruction_2.md`, Section 8. The proof in 4.3 is correct, but it is not needed]**

*Comparison with what was known in the project.* Positive answers without a loss were known if the span Z of the x_j in X* is 2-uniformly PL-convex (complex scalars), a subspace of L^1 or 2-uniformly convex (real scalars) (sheet of N141), or if Z is a UMD space (Theorem A of target 7, bound C beta^2c^{-4}), a subspace of L^1(nu;E) with E UMD, of a real lattice of cotype 2, or of the dual of a C*-algebra. For all bodies L(K) <= C d(K)^{-6} ln(em). Theorem 1 is a different class: there are non-reflexive spaces of type 2 (R. C. James, Israel J. Math. 30 (1978)); 2-uniformly convex spaces and UMD spaces are superreflexive, and a non-reflexive space of type 2 does not embed into L^1 or into any space of cotype 2 (it would be a Hilbert space by Kwapien's theorem). Whether such spaces can embed into L^1(nu;E) with E UMD was not examined. **[Note of 30 December 2026, audit issue 3: they cannot. A non-reflexive closed subspace of L^1(nu;E), E reflexive, contains l^1, and spaces of type 2 do not; proof in the paper, Remark 1.1]** For L^p, p >= 2, the constant improves from the order p^2 to p^{1/2}. **[Note of 30 December 2026, audit issue 6(a): here the DUAL norm h_K is an L^p norm, p >= 2, so X is a quotient of L^{p'}. For X = L^p itself, p >= 2, the bound 5d^{-2} is known, and Theorem 1 does not apply]** For flat weights a_j = n^{-1/2} and x_j with biorthogonal functionals of norm one a bound by the type 2 constant of the dual is in a remark of W. B. Johnson (MathOverflow 22587). **[Note of 30 December 2026, audit issue 2: wrong comparison. Johnson uses the type 2 constant of X itself, the space in which the solution is sought; Theorem 1 assumes type 2 of X*, a different hypothesis]** Theorem 2 with a = (1,...,1), z = 0 was found independently today in EX/targets/fdq3-counterexample; related lemmas (l^1 bounds instead of l^2 bounds) are in K. Ball's paper on the plank problem (Invent. Math. 104 (1991)). **[Note of 30 December 2026, audit issue 1: wrong; his Theorem 8 has the l^2 bound and is equivalent to Theorem 2. The minimisation of the trace norm in his Lemma 4 is replaced here by the minimisation of ||Theta A||_1 - (1-eps) sum theta_i, so that his Lemma 5 is not needed]** Novelty of Theorems 1-3 outside of the project was checked only by a short search; a referee for the literature should look at Theorem 3 (diagonals of operators from l_2 into a space whose dual has type 2; trace duality and Gaussian processes are standard tools).

## 2. Claim ledger

| no. | claim | status | where |
|---|---|---|---|
| L1 | (B), (D_c) imply E||sum g_jy_jx_j|| >= (c^2/40.2)|y| | proved (Lemma 1 of target 7; proof repeated) | 3.1 |
| T2 | nonsymmetric Bang lemma, weights, shifts, constant 1 | proved; tested numerically | 3.2 |
| T3 | operator l_2^n -> X_0 with diagonal >= 1 and norm <= 4tau/c_1^2 | proved | 3.3 |
| T1(a) | type 2, finite systems, FD-Q3 | proved | 3.4 |
| T1(b) | type 2, countable systems, F in X (no reflexivity) | proved | 3.4 |
| C4 | L^p, 2 <= p < infinity; polytopes with 2N vertices | proved | 3.5 |
| L7 | ordering lemma (sharp constant (1+r/(n-1))^{n-1}) | proved; tested numerically | 4.1 |
| T5 | lifts with influences bounded in l^1 by rows or by columns | proved | 4.2 |
| T6 | one coordinate at a time, constant 3 | proved (cited: KKM lemma, Farkas' lemma) | 4.3 |
| R | reduction of FD-Q3 to a statement on signals; numerical evidence | conditional statement and numerics only | 5 |
| - | FD-Q3 for all K without a loss | OPEN | 7 |

## 3. Proof of Theorems 1-3 and of Corollary 4

Notation: |.| is the Euclidean norm, g, g', G_l are independent standard Gaussian vectors or variables, e_j the unit vectors, D_d = diag(d_1,...,d_n). All spaces are real. "E" is the expectation.

### 3.1 From absolute values to Gaussian signs

**Lemma 1** (target 7, 4.1). (B) and (D_c) imply E||sum_j g_jy_jx_j|| >= c_1|y|, c_1 = c^2/40.2, for all finitely supported y.

*Proof.* As E|g_j| = (2/pi)^{1/2}, Jensen's inequality gives E||sum g_jy_jx_j|| >= (2/pi)^{1/2}R, R = E||sum eps_jy_jx_j||, eps_j random signs, and (2/pi)^{1/2}/32 > 1/40.2; so it suffices to show R >= c^2/32 for y_j >= 0, |y| = 1. Put delta = c^2/8. (D_c) for a unit vector b gives ||x_j|| >= c. If y_j > delta^{1/2} for some j, then R >= y_j||x_j|| >= delta^{1/2}c > c^2/32. Let y_j^2 <= delta for all j. Let eta_j be independent, P(eta_j=1) = delta = 1-P(eta_j=0), S = sum eta_jy_j^2. Then ES = delta, ES^2 <= delta^2 + delta sum y_j^4 <= 2delta^2, and ES <= (ES^{1/2})^{2/3}(ES^2)^{1/3} gives ES^{1/2} >= (delta/2)^{1/2} = c/4. By (D_c) for b = (eta_jy_j),
  c^2/4 <= E sup_{||f||<=1} sum eta_jy_j|x_j(f)| <= delta sup_f sum y_j|x_j(f)| + E sup_f |sum (eta_j-delta)y_j|x_j(f)||.
The first term is <= delta by (B). The second one is, by symmetrization and the contraction principle of Ledoux and Talagrand (Probability in Banach spaces, Theorem 4.12, for t -> |t|), at most 2E sup_f|sum eps_jeta_jy_j|x_j(f)|| <= 4E||sum eps_jeta_jy_jx_j|| <= 4R. So 4R >= c^2/4 - c^2/8. QED

### 3.2 Proof of Theorem 2

||.||_1 denotes the trace norm (sum of the singular values) of a matrix.

*Step 0 (reduction).* It suffices to find for every eps in (0,1) a vector y with |y| <= |a| and |z_i+(Ay)_i| >= (1-eps)a_i for all i (then let eps -> 0; the y stay in a ball). For the same reason we may replace A by A + eta I with small eta > 0, for which A_ii >= 1 remains true; so let A be invertible.

*Step 1 (scaling of the rows).* For theta in (0,infinity)^n let Theta = diag(theta_i) and Phi(theta) = ||Theta A||_1 - (1-eps)sum theta_i. As ||M||_1 >= tr M, we have ||Theta A||_1 >= sum theta_iA_ii >= sum theta_i, so Phi(theta) >= eps sum theta_i. Hence Phi attains its minimum on the closed set {theta > 0: prod theta_i = 1}: on it, if theta leaves every compact subset, then max theta_i -> infinity. Let theta be a minimum point and Theta A = HW the polar decomposition, H = (Theta AA^TTheta)^{1/2} positive definite, W orthogonal; put U = W^T, so Theta AU = H. The trace norm is differentiable at invertible matrices, with the differential dM -> tr(U dM) at M = Theta A. For dM = dtheta_i E_iiA this is (AU)_ii dtheta_i. By Lagrange's rule there is a real number w with
  (AU)_ii - (1-eps) = w/theta_i for all i.
Multiply by theta_i and sum: since sum theta_i(AU)_ii = tr H = ||Theta A||_1, we get nw = Phi(theta) > 0. So w > 0 and
  (1)  (AU)_ii >= 1-eps for all i, where Theta AU = H is symmetric and U is orthogonal.

*Step 2 (Bang's choice of signs).* Let e in {-1,1}^n be a maximum point of
  Psi(e) = (1/2) sum_{i != j} H_ija_ia_je_ie_j + sum_i theta_iz_ia_ie_i.
Changing the sign of e_i changes Psi by -2e_ia_i(sum_{j != i}H_ija_je_j + theta_iz_i) <= 0. So for a_i > 0 the number e_i(sum_{j != i}H_ija_je_j + theta_iz_i) is >= 0, and
  e_i((H(a o e))_i + theta_iz_i) >= H_iia_i = theta_i(AU)_iia_i >= (1-eps)theta_ia_i,   a o e = (a_ie_i)_i.
Put y = U(a o e). Then |y| = |a| and (Theta Ay)_i = (H(a o e))_i, so |(Ay)_i + z_i| >= (1-eps)a_i. For a_i = 0 there is nothing to prove. QED

### 3.3 Proof of Theorem 3

Let h(y) = ||sum y_jx_j||, y in R^n: a seminorm with h(y) <= |y| and E h(D_dg) >= c_1|d| for all d in R^n.

*Step 1 (duality).* For beta in the simplex Delta_n = {beta_j >= 0, sum beta_j = 1} put
  nu(beta) = max{ sum_j beta_jx_j(Te_j) : T: l_2^n -> X_0 linear, ||T|| <= 1 }.
**Claim:** nu(beta) >= c_1^2/(4tau) for all beta in Delta_n.
The claim implies Theorem 3: put Lam = 4tau/c_1^2. The set of all T with ||T|| <= Lam is convex and compact, Delta_n is convex and compact, the form sum beta_jx_j(Te_j) is bilinear; by the minimax theorem max_T min_j x_j(Te_j) = min_beta max_T sum beta_jx_j(Te_j) = min_beta Lam nu(beta) >= 1.
nu is continuous (a maximum of linear functions with bounded coefficients), so we may assume beta_j > 0 for all j. Let nu = nu(beta).
Let u = sum_j beta_je_j (x) x_j in R^n (x) X_0*, paired with T by <xi (x) w, T> = w(T xi). Let C be the convex hull of {xi (x) w: |xi| <= 1, ||w|| <= 1}. It is convex and compact, and max_{C}<.,T> = ||T||. If u were not in nu C, a separating T would satisfy <u,T> > nu||T||, contrary to the definition of nu (note that nu > 0, since otherwise u = 0, but h(e_j) >= (pi/2)^{1/2}c_1 > 0). So
  (2)  beta_jx_j = nu sum_l alpha_l(xi_l)_jw_l for all j;   alpha_l > 0, sum_l alpha_l = 1 (finite sum), |xi_l| <= 1, ||w_l|| <= 1.

*Step 2 (a Gaussian pair).* Let 0 < delta <= 1 and
  S = sum_l alpha_l^{1/2}G_lw_l in X_0*,   Z = sum_l alpha_l^{1/2}G_l xi_l + (delta/n)^{1/2}g' in R^n.
By the definition of tau, E||S|| <= tau(sum alpha_l||w_l||^2)^{1/2} <= tau. The covariance matrix M = E ZZ^T is positive definite and tr M <= 1+delta. By (2) E Z_jS = sum_l alpha_l(xi_l)_jw_l = nu^{-1}beta_jx_j. As (S,Z) is Gaussian,
  E[S|Z] = sum_j (M^{-1}Z)_j E(Z_jS) = nu^{-1} sum_j beta_j(M^{-1}Z)_jx_j.
By Jensen's inequality
  (3)  nu tau >= nu E||S|| >= E h(D_beta M^{-1}Z),   and D_beta M^{-1}Z is Gaussian with the covariance D_beta M^{-1}D_beta.

*Step 3 (spectral cut).* Let mu_j = M_jj > 0, N = D_mu^{-1/2}MD_mu^{-1/2} (positive definite, N_jj = 1) and d_j = beta_jmu_j^{-1/2}. Then D_betaM^{-1}D_beta = D_dN^{-1}D_d. Let lam = 4/c_1^2 >= 1 and let P be the orthogonal projection onto the span of the eigenvectors of N with eigenvalues > lam. Since P commutes with N, P <= lam^{-1}PN <= lam^{-1}N, and therefore
  (4)  P_jj <= N_jj/lam = 1/lam for all j.
On the range of I-P we have N <= lam, so N^{-1} >= lam^{-1}(I-P) and D_dN^{-1}D_d >= lam^{-1}D_d(I-P)D_d.
If V, V' are centred Gaussian vectors in R^n with covariances C >= C', then E h(V) >= E h(V') (V has the law of V'+V'' with V'' independent of V', centred; Jensen). Hence
  E h(D_betaM^{-1}Z) >= lam^{-1/2}E h(D_d(I-P)g) >= lam^{-1/2}(E h(D_dg) - E|D_dPg|) >= lam^{-1/2}(c_1|d| - (sum_j d_j^2P_jj)^{1/2}) >= lam^{-1/2}(c_1 - lam^{-1/2})|d| = (c_1^2/4)|d|;
here h <= |.|, E|D_dPg|^2 = tr(D_dPD_d) and (4) were used. By the Cauchy-Schwarz inequality
  1 = sum beta_j = sum d_jmu_j^{1/2} <= |d|(sum mu_j)^{1/2} = |d|(tr M)^{1/2} <= |d|(1+delta)^{1/2}.
With (3): nu tau >= (c_1^2/4)(1+delta)^{-1/2} for every delta in (0,1]. So nu >= c_1^2/(4tau). QED

### 3.4 Proof of Theorem 1

**(a)** Let J = {1,...,n}, E_0 = span{x_j} with the norm of X*, X_0 = E_0* (finite-dimensional), so X_0* = E_0. With the common kernel N of the x_j we have X_0 = X/N, and the map f -> (x -> x(f)) sends the open unit ball of X onto the open unit ball of X_0. So (B) and (D_c) hold for the x_j as functionals on X_0. By (B) ||sum y_jx_j|| <= |y|, and by Lemma 1 E||sum g_jy_jx_j|| >= c_1|y|, c_1 = c^2/40.2. Theorem 3 gives T: l_2^n -> X_0 with ||T|| <= Lam_0 = 4tau/c_1^2 <= 6465 tau c^{-4} and A_jj >= 1 for the matrix A_ij = x_i(Te_j). By Theorem 2 there is y in R^n, |y| <= |a| <= 1, with |z_i+(Ay)_i| >= a_i for all i. F_0 = Ty has ||F_0|| <= Lam_0 and x_i(F_0) = (Ay)_i. Since ||F_0|| < 6724 tau c^{-4}, some F in X with ||F|| < 6724 tau c^{-4} has x_i(F) = x_i(F_0) for all i. (tau > 0, because E|g| > 0 and x_j != 0.)
For K in B_2^m let X = span K with the unit ball K, x_j(v) = v_j. Then (B) is K in B_2^m, (D_c) holds with c = d(K), ||sum y_jx_j|| = h_K(y), and the F found for the finite-dimensional space X lies in Lam K. So L(K) <= Lam.

**(b)** Let J = {1,2,...}, sum a_j^2 <= 1. Let X* have the type 2 constant tau.
*Operators into X.* Let B be a finite subset of J and delta > 0. **Claim:** there is T: l_2(B) -> X linear, ||T|| <= Lam_1 = 6724 tau c^{-4}, with x_j(Te_j) >= 1 for all j in B. Indeed, the set {x in span{x_j: j in B}: ||x|| = 1} is compact, so there is a finite-dimensional subspace X_1 of X with sup{x(f): f in X_1, ||f|| <= 1} >= (1-delta)||x|| for all x in this span. Consider the restrictions x_j|X_1 in X_1*. Then ||sum y_jx_j|X_1|| <= |y| and E||sum g_jy_jx_j|X_1|| >= (1-delta)(c^2/40.2)|y|. X_1* is a quotient of X* (Hahn-Banach), so its type 2 constant is <= tau (lift the w_k with norms <= (1+eta)||w_k||, eta -> 0). Theorem 3 for X_1 gives T: l_2(B) -> X_1 with x_j(Te_j) >= 1 and ||T|| <= 4tau(40.2)^2(1-delta)^{-2}c^{-4} <= Lam_1 if delta is small.
*Blocks.* Choose 0 = n_0 < n_1 < n_2 < ... with sum_{j>n_k}a_j^2 <= 16^{-k} (k >= 1), B_k = {n_{k-1}+1,...,n_k}, k(j) = the index k with j in B_k, a_{B_k} = (a_j)_{j in B_k}. So |a_{B_1}| <= 1 and |a_{B_k}|^2 <= 16^{-(k-1)}. Let T_k: l_2(B_k) -> X be operators as in the claim for B = B_k. For i, j in J put A_ij = x_i(T_{k(j)}e_j); so A_jj >= 1. Let nu_j = 4^{k(j)}. Then
  sum_j nu_ja_j^2 <= 4 + sum_{k>=2} 4^k16^{-(k-1)} = 4 + 4/3 = 16/3.
*Finite sections.* Fix K >= 1 and n = n_K. Theorem 2 for the n x n matrix (nu_i^{1/2}A_ijnu_j^{-1/2})_{i,j<=n} (diagonal entries A_jj >= 1), the numbers nu_i^{1/2}a_i and the shifts nu_i^{1/2}z_i gives a vector (nu_j^{1/2}y_j)_{j<=n} with
  sum_{j<=n} nu_jy_j^2 <= 16/3 and |z_i + sum_{j<=n}A_ijy_j| >= a_i for all i <= n.
Call it y^{(K)} and put F_K = sum_{k<=K} T_ky^{(K)}_{B_k} in X. Then x_i(F_K) = sum_{j<=n}A_ijy_j, so |z_i+x_i(F_K)| >= a_i for i <= n_K; and |y^{(K)}_{B_k}| <= (16/3)^{1/2}2^{-k}. Moreover ||F_K|| <= Lam_1 sum_k|y^{(K)}_{B_k}| <= Lam_1(sum_k4^k|y^{(K)}_{B_k}|^2)^{1/2}(sum_k4^{-k})^{1/2} <= Lam_1(16/3)^{1/2}(1/3)^{1/2} = (4/3)Lam_1.
*Limit.* For a subsequence y^{(K)}_{B_k} converges to some y_{B_k} for every k (finite-dimensional spaces). Since ||T_ky^{(K)}_{B_k}|| <= Lam_1(16/3)^{1/2}2^{-k} for all K >= k, F_K converges along this subsequence in the norm of X to F = sum_kT_ky_{B_k} **[Note of 30 December 2026, audit issue 1: the idea to make the tails uniformly small, so that the limit is strong, is in Section 3 of Ball's paper]**, ||F|| <= (4/3)Lam_1 <= 9000 tau c^{-4} (as (4/3)*6724 < 9000), and |z_i+x_i(F)| >= a_i for every i in J. QED

*Remark (only the span has type 2).* Part (a) uses only the type 2 constant of the span of the x_j. If only the closed span Z of all x_j in X* has type 2 and X is reflexive, then (a) for {1,...,n} and a weak limit n -> infinity give the coefficient problem for the whole system with the bound 6724 tau c^{-4}.

*N141, N142.* For a Banach space X in L^2 with ||f||_2 <= ||f||_X and a Bessel (for example orthonormal) system psi_j put x_j = (.,psi_j). If X* has type 2, then (D) implies that X is large (N141), and the passage from finite subsystems to the whole system costs nothing (N142), because finite largeness implies (D_c): if every unit vector a >= 0 with finite support has F with ||F|| <= L and |x_j(F)| >= a_j for all j, take a = b to get sup_{||f||<=1} sum b_j|x_j(f)| >= 1/L.

### 3.5 Proof of Corollary 4

(a) Let f_k = sum_j(w_k)_jphi_j. For almost every point sum_k g_kf_k is Gaussian with the variance sum_k f_k^2, so
  E h_K(sum_k g_kw_k) <= (E||sum_k g_kf_k||_p^p)^{1/p} = (E|g|^p)^{1/p} ||(sum_k f_k^2)^{1/2}||_p <= (E|g|^p)^{1/p}(sum_k ||f_k||_p^2)^{1/2},
by the triangle inequality in L^{p/2}, p >= 2; and (E|g|^p)^{1/p} <= p^{1/2} for p >= 2. So tau(h_K) <= p^{1/2}. Theorem 1(a).
(b) h_K(y) = max_{k<=N}|<u_k,y>|. The maximum of the absolute values of N centred Gaussian variables with variances <= s^2 has expectation <= s(2 ln 2N)^{1/2}; for sum_l g_lw_l the variances are sum_l<u_k,w_l>^2 <= sum_l h_K(w_l)^2. So tau(h_K) <= (2 ln 2N)^{1/2}. QED

*Remarks.* 1. The hypothesis "type 2" is used once, for the inequality E||S|| <= tau. 2. For h_K(y) = ||sum y_jphi_j||_p with 1 < p <= 2 a bounded L(K) follows from potentials (sheet of N141, item (ii)) **[Note of 30 December 2026, audit issue 6(b): for general phi_j in L^p(mu), 1 < p <= 2, the reference is item (ix)(b) of that sheet; item (ii) is for Bessel systems on a probability space]**; there h_K has only type p. 3. Let X = R^m with the unit ball K. If X has cotype 2 with the constant q, then tau(h_K) <= Cq ln(em) (Pisier's bound of the K-convexity constant), so Theorem 1 gives L(K) <= Cq d(K)^{-4}ln(em); this is not better than the known bounds in m. 4. *Theorem 3 needs the hypothesis.* Let m = 2N, let psi_j be the functions 2^{1/2}cos(kt), 2^{1/2}sin(kt), 1 <= k <= N, on the circle with the normalised measure, and K = {(int f psi_j)_j : ||f||_infinity <= 1}, h_K(y) = ||sum y_jpsi_j||_1. Then d(K) >= 0.6 (Khinchine's inequality), and L(K) <= C by Nazarov's theorem for bounded functions. But every T: l_2^m -> X_0 = (R^m, unit ball K) with x_j(Te_j) >= 1 for all j has ||T|| >= m^{1/2}/4: averaging T over the translations and the reflection of the circle (they act as isometries on l_2^m and on X_0) we may assume that T is diagonal with the entries p_k >= 1 for cos(kt) and sin(kt); let y have the coordinates N^{-1/2} at the cosines and 0 at the sines and let F be the Fejer kernel of order N, ||F||_1 = 1; F-1 is in the span of the psi_j and ||F-1||_1 <= 2; so 2||Ty|| >= sum_k p_kN^{-1/2}2^{1/2}(1-k/(N+1)) >= (N/2)^{1/2} = m^{1/2}/2. So for general K one linear operator T does not suffice, and the choice of F has to depend on a in a nonlinear way. **[Note of 30 December 2026, audit issue 5: proved here only for operators with diagonal >= 1. Stronger and true: no ellipsoid inside CK, C < m^{1/2}/4, contains solutions for all a; see the paper, Proposition 5]** 5. *Position of Theorem 1.* For the classical spaces X = C(T), L^q (q > 2) the dual has cotype 2 and not type 2; they belong to the classes known before. Theorem 1 treats the opposite side.

## 4. Two results without a hypothesis on the type

### 4.1 An ordering lemma

**Lemma 7.** Let n >= 2, w_ij >= 0 (i != j), r = max_i sum_{j != i}w_ij. The set {1,...,n} can be ordered such that the numbers defined (from the top to the bottom) by u_i = 1 + sum_{j above i}w_iju_j satisfy u_i <= (1+r/(n-1))^{n-1} < e^r (r > 0) for ALL i.

*Proof.* Build the order from the top. If the set U is already placed (with its numbers u_j), place next an i outside U for which 1+sum_{j in U}w_iju_j is minimal; this number is then u_i. Let i_0, i_1, ..., i_{n-1} be the order and u^{(k)} = u_{i_k}. The sums do not decrease when U grows and the set of candidates shrinks, so 1 = u^{(0)} <= u^{(1)} <= ... . Let b = i_{n-1}, w_l = w_{b,i_l}, y_k = 1+sum_{l<k}w_lu^{(l)}. Since b was a candidate in every step, u^{(k)} <= y_k. Hence y_{k+1} = y_k+w_ku^{(k)} <= y_k(1+w_k), and u_b = y_{n-1} <= prod_{l<=n-2}(1+w_l) <= (1+r/(n-1))^{n-1} by the inequality between the means. QED
(For w_ij = r/(n-1) every order gives equality for the last element.) For a Markov kernel w without holding the lemma says: the states can be ordered such that from every state the expected length of the first increasing run of the chain is < e-1.

### 4.2 Proof of Theorem 5

For x in [-1,1]^m let mu_x be the product measure on {-1,1}^m with the mean vector x and F~(x) = int F dmu_x in lam K. Then F~(x)_i = a_ix_i + h~_i(x), where h~_i is affine in every variable and does not depend on x_i, and |dh~_i/dx_j| = |(1/2) int (h_i(s with s_j=1) - h_i(s with s_j=-1)) dmu_x(s)| <= a_iI_ij for j != i.
(a) Let m >= 2 (m = 1 is clear) and take the order and the numbers u_i of Lemma 7 for w_ij = I_ij; U = max u_i <= e^r. Choose signs chi_i from the bottom to the top such that chi_ih~_i(x^{(i)}) >= 0, where x^{(i)}_j = chi_ju_j/U for j below i and x^{(i)}_j = 0 for all other j. Let x_j = chi_ju_j/U for all j. Then |h~_i(x)-h~_i(x^{(i)})| <= a_i sum_{j above i}I_iju_j/U = a_i(u_i-1)/U, so
  chi_iF~(x)_i >= a_iu_i/U - a_i(u_i-1)/U = a_i/U >= e^{-r}a_i. So v = F~(x) has the property.
(b) Put G_i = F_i/a_i, eta = 1/Gamma, and for tau in {-1,1}^m let Z(tau) = sum_s exp(eta<G(s),tau>). Let tau be a maximum point of Z and let nu be the probability measure on {-1,1}^m with density proportional to exp(eta<G(s),tau>). Z(tau^j) <= Z(tau) means int exp(-X_j)dnu <= 1, X_j = 2eta tau_jG_j. With psi(x) = e^{-x}-1+x >= 0 this gives int X_jdnu >= int psi(X_j)dnu. For every pair {s,s^j} we have |G_j(s)-G_j(s^j)| = 2, so |G_j| >= 1 at s or at s^j; and nu(s)/nu(s^j) <= exp(eta sum_i|G_i(s)-G_i(s^j)|) <= e. So nu(|G_j| >= 1) >= 1/(1+e). psi decreases on (-inf,0], increases on [0,inf), and psi(-x) >= psi(x) for x >= 0; so psi(X_j) >= psi(2eta) where |G_j| >= 1. Since 2eta <= 1 and psi(x) >= x^2/2-x^3/6 >= x^2/3 on [0,1],
  2eta tau_j int G_jdnu >= (2eta)^2/(3(1+e)), i.e. tau_j int G_jdnu >= 2/(3(1+e)Gamma) >= 1/(6Gamma).
v = int F dnu lies in lam K and |v_j| >= a_j/(6Gamma). QED

### 4.3 Proof of Theorem 6

An edge e of type j is a pair {s,s^j}; E is the set of the n2^{n-1} edges, e_j(s) the edge of type j at s; a function g: E -> R gives the numbers g_j(s) = g(e_j(s)). Let Delta be the simplex {g: E -> [0,inf), sum g(e) = 1}.

*The dual condition.* Fix g in Delta, s and j. Call (s,j) *good for g* if there are kappa >= 0 on V and mu_i >= 0 (i != j), mu_j = 0, with
  s_i sum kappa sigma_ilambda_i^sigma = g_i(s)-mu_i,   sum kappa lambda_i^sigma <= 3g_i(s)-mu_i   for all i.
By Farkas' lemma (s,j) is not good if and only if there are D in R^n, v in [0,inf)^n with
  (5) s_iD_i <= v_i for i != j;  (6) sum_i g_i(s)z_i > 0, z_i = s_iD_i-3v_i;  (7) sum_i lambda_i^sigma(sigma_iD_i-v_i) <= 0 for all sigma in V.
If (s,j) is good for g > 0, then kappa has the properties claimed in the theorem: let g_i' = g_i(s)-mu_i be the aligned flow and R_i = sum kappa lambda_i. Then g_j' = g_j, R_j <= 3g_j, and for i != j: g_i' <= g_i, R_i <= 2g_i+g_i' <= 3g_i, and |g_i'| <= R_i gives g_i' >= -2g_i-g_i', i.e. g_i' >= -g_i.
So it suffices to find g > 0 for which all (s,j) are good. Suppose that there is no such g.

*KKM.* For e in E let C_e be the set of the g in Delta for which some (s,j) with e = e_j(s) and some (D,v) satisfy (5), (6), (7). C_e is relatively open. If g is in C_e, then g(e) > 0: by (5) z_i <= -2v_i <= 0 for i != j, so (6) gives g_j(s)z_j > 0. Every g in Delta lies in some C_e: for g > 0 this is the assumption. If g(e') = 0 for some e', then (the graph of the cube is connected and g is not 0) some s has g_i(s) = 0 < g_j(s) for some i, j; if (s,j) were good, then sum kappa lambda_i <= 3g_i(s)-mu_i <= 0, so kappa = 0, contrary to s_j sum kappa sigma_jlambda_j = g_j(s) > 0. So every face {g: g = 0 off A} of Delta is covered by the C_e, e in A. By the KKM lemma (for relatively open sets) the intersection of all C_e is not empty; **[Note of 30 December 2026, audit issue 6(c): the version for relatively open sets follows from the closed one, if one shrinks the sets a little]** it is relatively open, so it contains some g > 0. Fix it.

*Contradiction.* For every j let e_j be an edge of type j with the smallest value m_j > 0 of g among the edges of type j. As g is in C_{e_j}, there are an endpoint s^{(j)} of e_j and (D^j,v^j) with (5), (6), (7) for s = s^{(j)} and this j; z_i^j denotes the numbers of (6). Then g_j(s^{(j)}) = m_j, g_i(s^{(j)}) >= m_i, z_i^j <= 0 for i != j, so
  (8) m_jz_j^j > sum_{i != j}g_i(s^{(j)})|z_i^j| >= sum_{i != j}m_i|z_i^j|.
Let sigma in V be given by sigma_j = s^{(j)}_j for all j, and Z_ij = sigma_iD_i^j-v_i^j. Then Z_jj >= z_j^j, and Z_ij >= z_i^j for i != j: if sigma_i = s_i^{(j)}, this is s_iD_i-v_i >= s_iD_i-3v_i; if sigma_i = -s_i^{(j)}, it is -s_iD_i-v_i >= s_iD_i-3v_i, i.e. s_iD_i <= v_i, which is (5). Let Z'_jj = m_jZ_jj and Z'_ij = m_i min(Z_ij,0) for i != j. By (8) Z'_jj > sum_{i != j}|Z'_ij|: Z' has a positive diagonal, non-positive other entries, and is strictly diagonally dominant with respect to the columns; so Z' is invertible with non-negative inverse, and omega = Z'^{-1}(1,...,1)^T has omega_j >= 0, sum_j Z'_ijomega_j = 1 for all i. Hence sum_j Z_ijomega_j >= 1/m_i > 0 for all i. But (7) for the vector sigma, multiplied by omega_j and summed over j, gives 0 >= sum_i lambda_i^sigma sum_j omega_jZ_ij > 0, a contradiction. QED

*Meaning for FD-Q3.* If no v in Lam K has |v_j| >= m^{-1/2} for all j, separation gives for every sigma in V = {-1,1}^m a vector p^sigma >= 0 with sum_j p_j^sigma = 1 and h_K(sigma o p^sigma) < 1/(Lam m^{1/2}). Theorem 6 (for lambda = p^sigma + small positive numbers) shows that every single coordinate j of every sign vector s can be produced from the vectors sigma o p^sigma with weights g_j(s) that do not depend on s_j. For FD-Q3 one would need one measure kappa for all j at the same time (condition (T) below).

## 5. A sufficient condition for FD-Q3 and its numerical status (NOT a theorem about all K)

(T) with the constant w > 0: for every n and every F: {-1,1}^n -> R^n with F(s)_j = s_j+h_j(s), h_j independent of s_j, some probability nu on {-1,1}^n has |int F_jdnu| >= w for all j. (Players j see the signs s_i, i != j, and announce -h_j as a guess of s_j; the claim is that some law of the signs makes the mean error of EVERY player at least w.)
* Let L_a(K) = min{lam: some v in lam K has |v_j| >= a_j for all j}. If (T) holds with some absolute w, then L_a(K) <= lam/w whenever F as in Theorem 5 exists for this a (take v = int F dnu). That such F with lam <= C(c) exist for flat a is step R1-R2 in LOG_A of target 7 (a sketch that uses the theorem of Mendelson and Vershynin on the combinatorial dimension); it is not claimed here.
* Sharper statement (E_n), found numerically: for all rates lambda_j^sigma > 0 there are probabilities kappa_s (s in V) on V such that for every edge {s,s^j}, with A_j(s), B_j(s) = the total rates sum kappa_slambda_j over sigma_j = s_j and over sigma_j = -s_j: A_j(s)-B_j(s) = A_j(s^j)-B_j(s^j) >= B_j(s)+B_j(s^j). (E_n) for all n implies (T) with w = 1/2 (proof below). Alternating linear programs for n = 1,...,5 always gave the constant of the case n = 1: if all rates of type j lie in [rho c_j,c_j], the smallest ratio 2(A_j(s)-B_j(s))/(A_j(s)+B_j(s)+A_j(s^j)+B_j(s^j)) found was (1+rho)/2 (rho = .1 and .01; n <= 5); (E_n) says that the ratio 1/2 is always possible. **[Note of 30 December 2026, integrator: another constructor found an exact certificate that this is FALSE for n = 4, see `remarks_other_line.md`. So the numerical evidence stated here was misleading, and (E_n) cannot be used. The form (S_n) is not affected by it]**
* Proved in the direction of (T): Theorem 5 (bounded influences), Theorem 6; (S_1) is elementary, so (T) holds for n = 2 with w = 1/2; a tropical limit of (E_n) (rates M^{-l}, M -> infinity) holds for all n (log.md, N29(b)).
*Proof of "(E_n) for all n implies (T) with w = 1/2".* (i) Let (S_n) be the statement: for every F as in (T) the uniform law on {-1,1}^n is a finite mixture of laws nu with |int F_jdnu| >= 1/2 for all j. (E_n) implies (S_n): otherwise there are by separation (one closed convex cone for every sign vector sigma) numbers lambda_j^sigma > 0 with sum_s max_sigma sum_j lambda_j^sigma(sigma_jF_j(s)-1/2) < 0. Insert the kappa_s of (E_n) for the maximum: the terms with h_j cancel on every edge because A_j-B_j takes the same value g at s and s^j, and an edge contributes 2g-(1/2)(2g+2B_j(s)+2B_j(s^j)) >= 0, a contradiction. (ii) (S_n) implies (T) for n+1: apply (S_n) to F_1,...,F_n with s_{n+1} = 1 and with s_{n+1} = -1. If no law of the two mixtures is good for the coordinate n+1, then int h_{n+1}dnu < -1/2 for all laws of the first mixture and > 1/2 for all laws of the second one; but both mixtures have the uniform mean of h_{n+1}.

## 6. Points that an auditor should attack

1. Section 3.2, Step 1: existence of the minimum, differentiability of the trace norm at invertible matrices, sign of the Lagrange multiplier (w > 0 because nw = Phi(theta) > 0).
2. Section 3.3, (2): the duality between the operator norm l_2^n -> X_0 and the convex hull of the xi (x) w (finite-dimensional); linear dependence of the x_j is allowed (the term (delta/n)^{1/2}g' makes M invertible).
3. Section 3.3, Step 3: P <= lam^{-1}N and (4); the comparison of Gaussian vectors with ordered covariances for the seminorm h; use of h <= |.| (this is (B)).
4. The minimax theorem in 3.3, Step 1 (bilinear form, compact convex sets).
5. 3.4 (b): the subspace X_1, the type 2 constant of the quotient X_1*; the weights 4^k; norm convergence of F_K.
6. Lemma 1 is quoted with its proof from target 7 (contraction principle of Ledoux and Talagrand).
7. Theorem 6: the KKM condition on the boundary of the simplex; (5) is used twice.
Sanity checks. K = B_2^m intersected with a subspace: tau = 1. K = m^{-1/2}[-1,1]^m: d(K) = m^{-1/2}, L(K) = m^{1/2}, tau ~ m^{1/2}, consistent. Theorem 2 with A = the all-ones matrix and n equidistant shifts: |y| <= n^{1/2} is the right order (n parallel planks).
Numerical tests: Theorem 2 (3000 random matrices, n <= 8, minimisation of Phi and choice of signs): |z_i+(Ay)_i|/a_i >= 0.9996 with eps = 0.001. Lemma 7 and Theorem 5(a) for linear F (n <= 200): all inequalities hold.

## 7. What is not proved

FD-Q3 for all K; it is open even if d(K) >= 1-eps_0 or if h_K is K-convex (then L(K) <= C kappa d^{-4}(ln em)^{1/2}, Theorem C of target 7). (T), (S_n), (E_n) for general n. Complex scalars are not treated here (Theorem 2 has a complex version with the same proof, with unimodular numbers instead of signs; the rest was not written out). **[Note of 30 December 2026, audit issue 4: they follow from the real case for Re x_j, with 2c/pi in place of c; see the paper, Section 5.2]**
