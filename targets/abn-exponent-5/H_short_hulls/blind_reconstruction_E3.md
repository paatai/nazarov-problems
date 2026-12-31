Curated by Paata Ivanisvili

# N131, line E (night statements): blind reconstruction

Inputs: `EX/blind_inputs/n131_night_E1.md` (md5 ea2dbee76a9e29315143de46eb5ff092), after step 2 `n131_night_E2_level2.md`, `n131_night_E3_level2.md`.
Started 2026-12-30 18:20 PT. Status: COMPLETE (level 1 and level 2), 2026-12-30 19:45 PT.

## 0. Verdict table

| statement | verdict | level | remarks |
|---|---|---|---|
| E1, 1 (levels as functions of the gaps) | PROVED | 1 | 1.1-1.2 |
| E1, 2 (segment to the boundary) | PROVED | 1 | 1.3 |
| E1, 3 (at most m intervals) | PROVED | 1 | 1.4 |
| main statement (hulls <= 1.08) | own plan; partial result (dominating component) proved | 1 | section 2 |
| E2, 1 (T is failing) | PROVED | 2 | 3.2 |
| E2, 2 (first bound for G) | PROVED | 2 | 3.3 |
| E2, 3 (table Phi bounds all windows) | PROVED with my own closure condition (C0), (C1) instead of (Q0)-(Q2) | 2 | 3.4 (by hand), 3.5 (table, ball arithmetic) |
| E2, 4 (R(m_1)+L(m_2), middle block) | PROVED | 2 | 3.6 |
| E2, 5 (computer part, levels-only theorem) | PROVED for (M,H) = (.89,1.08), rigorous ball arithmetic; other pairs not treated | 2 | 3.7 |
| E3, 1, 2, 3 | PROVED | 2 | 4.1-4.3 (2 uses Corollary W1) |
| E3, 4: e > 0; 1-M_S >= Psi(e) | PROVED | 2 | 4.4 (i), (ii) |
| E3, 4: 1-M_T < e+2G*(m,e)+Phi(m) | PROVED in the form needed for 5 ((4.3), (4.4)); literally for all m, e NOT PROVED (numerically true) | 2 | 4.4 (iii); the natural inequality (Sigma) behind it is REFUTED for tiny gaps |
| E3, 5 and **main statement: hulls <= 1.08 imply A(S,T) <= |S||T|/2** | **PROVED** from Lemma 13 and Corollary W1, computer assisted (ball arithmetic) | 2 | 4.5 |

Two warnings for the original texts (I have not seen them): 1. levels are not monotone in the length of a middle block with fixed gaps: other levels can decrease, and for its own level I have only numerical evidence (use the scaling rule (M'), 3.1); 2. two outer blocks m_2, m_1 at gap g can help the long block MORE than one outer block m_1+m_2 at gap g, if g is tiny (4.4).

## 1. The three statements of n131_night_E1.md (level 1)

k(r) = 1/(pi r^2). For an interval K let G_K >= 0 be the Green operator of Lambda on K (killed outside K), kernel G_K(x,y) > 0 for x, y in int K. u_T(x) = E_x(exit time of the Cauchy process from int T). Points are polar.

**1.1 Expansion.** Let u_i be u_T restricted to K_i. For x in int K_i Lambda u_T = 1 reads Lambda(u_i1_{K_i})(x) = 1+sum_{j not i}int_{K_j}k(x-y)u_j(y)dy, so u_i = G_{K_i}[1+sum_{j not i}A_{ij}u_j], A_{ij}f(x) = int_{K_j}k(x-y)f(y)dy. Iteration (all terms are >= 0; the partial sums are E_x of the time spent before the N-th jump between components, and increase to u_T):

    u_i = sum_{m>=0} sum_{i=i_0,i_1,...,i_m; i_{r} not i_{r+1}} G_{K_{i_0}}A_{i_0i_1}G_{K_{i_1}}A_{i_1i_2}...A_{i_{m-1}i_m}G_{K_{i_m}}1.          (1.1)

**1.2 Statement 1.** Use in every K_i the coordinate s = distance from its left end point. The operators G_{K_i} do not depend on g. For i < j and points x in K_i, y in K_j with coordinates s, s' we have |x-y| = g_i+...+g_{j-1}+c, c = c(s,s') >= 0 independent of g, and

    k(x-y) = (1/pi)int_0^infinity theta e^{-theta c} e^{-theta(g_i+...+g_{j-1})}dtheta,                    (1.2)

the Laplace transform of a positive measure on the ray R_+ e_{ij}, e_{ij} = e_i+...+e_{j-1}. Products (convolution of the measures), positive superpositions and increasing limits of Laplace transforms of positive measures on [0,infinity)^{n-1} are of the same kind, as long as they are finite. So for the inner point p of K_i by (1.1)

    u_{T(g)}(Y_p(g)) = int e^{-g.theta}dnu_p(theta),   nu_p >= 0 on [0,infinity)^{n-1},   for all g in (0,infinity)^{n-1}.

The term m = 1 of (1.1) contributes for every j not i a non-zero measure on the open ray through e_{ij} (e_{ji} if j < i), since the kernels are strictly positive. These vectors span R^{n-1}: the differences give e_i,...,e_{n-1} (j > i) and e_{i-1},...,e_1 (j < i). One may differentiate under the integral in the open orthant. Therefore d/dg_m = -int theta_m e^{-g.theta}dnu_p < 0 for every m (some e_{ij} has a positive m-th coordinate), and the Hessian int theta theta^T e^{-g.theta}dnu_p is positive definite (for w not 0 some w.e_{ij} is not 0). Log-convexity in g is Hoelder's inequality. (For the end points of K_i u = 0 for all g; strict monotonicity is meant for inner points.)
*Levels.* max over p of log-convex functions is log-convex. If g' >= g, g'_m > g_m and the maximum for g' is attained at the inner point p', then max_p u_{T(g')} = u_{T(g')}(Y_{p'}(g')) < u_{T(g)}(Y_{p'}(g)) <= max_p u_{T(g)}. QED   **PROVED.**

**1.3 Statement 2.** Psi_j is convex and finite on the open orthant O = (0,infinity)^{n-1}; let xi_j be a subgradient of Psi_j at g^0. So Psi_j(g^0+tau w) >= Psi_j(g^0)+tau xi_j.w. *All components of xi_1 are negative:* Psi_1(g^0)+tau xi_{1,m} <= Psi_1(g^0+tau e_m) < Psi_1(g^0) for tau > 0. *There is w not 0 with xi_j.w >= 0 for j = 1,...,k:* if xi_1,...,xi_k are linearly independent, solve xi_j.w = 1 for all j (possible, k <= n-1); if they are dependent, their span has dimension <= k-1 <= n-2, and we take w not 0 in its orthogonal complement. Since xi_1.w >= 0, w not 0, and all components of xi_1 are < 0, w has a negative component. So the ray g^0+tau w, tau >= 0, leaves O at a finite tau_* > 0, at a boundary point with at least one gap 0, and Psi_j(g^0+tau w) >= Psi_j(g^0) >= c_j for 0 <= tau < tau_*. At the end point the inequalities hold for the limits along the segment (they exist by convexity, possibly +infinity); for the levels these limits are the levels of the set in which the intervals with gap 0 are united (1.4). QED   **PROVED.**

**1.4 Statement 3.** *Remark (gap 0).* If a gap tends to 0, u_{T(g)}(Y_p(g)) increases to the value for the set in which the two intervals are united: the exit times increase to the exit time from the union without the common point, and points are polar.
Let T be a finite union, |T| <= tau, and suppose that a component K of T contains none of the y_j. Let K move, K_sigma = K+sigma, while T\K is fixed, and let sigma run through the largest interval [sigma_-,sigma_+] around 0 such that int K_sigma meets neither T\K nor {y_1,...,y_m}. For y_j in T\K the value u_{T_sigma}(y_j) is, by (1.1), an increasing limit of sums of products of kernels k(x-y); if x is in K_sigma and y in a component to the right (left) of it, the distance is an affine function of sigma, |x-y| = c -+ sigma > 0, and sigma -> (c-+sigma)^{-2} is log-convex; the other kernels and all operators G do not depend on sigma. So sigma -> f(sigma) = sum lambda_ju_{T_sigma}(y_j) is convex on (sigma_-,sigma_+) (u_{T_sigma}(y_j) = 0 for y_j not in T_sigma), and by the remark it is continuous up to the end points. Hence f(0) <= max{f(sigma_-),f(sigma_+)}; if sigma_+ = infinity (nothing on the right side), f is nonincreasing in sigma, and f(0) <= f(sigma_-); similarly for sigma_- = -infinity (both are infinite only if T = K and all y_j are outside; then the sum is 0). At the better end point K_sigma touches another component, and we unite the two (the number of components drops by one, the value does not decrease, |T| is unchanged), or K_sigma contains a point y_j as an end point (the number of components containing no y_j drops by one). The pair (number of components, number of components without a y_j) decreases lexicographically or in its second entry, so after finitely many steps every component contains some y_j, and there are at most m components. QED   **PROVED.**

## 2. Main statement (short hulls): own plan, written before the level 2 files were opened

Statement: |S| = |T| = 1, |hull S|, |hull T| <= 1.08 imply A(S,T) <= 1/2. Tools: one interval (A_x(I,S) <= |S|u_I(x) for an interval I, every S; A_x(T,I) <= |I|u_T(x)); monotonicity; symmetry A(S,T) = A(T,S); Theorem P (reflection to one point, report on POINT_REFLECTION); (A) A_y(T,S) <= |hull S|u_T(y).
Let hull T = [L,R], |hull T| = 1+k_T, centre c_T, U_T = u_{hull T}.
1. *Points far from the centre are harmless for every S:* A_x(T,S) <= U_T(x) = ((1+k_T)^2/4-(x-c_T)^2)^{1/2} <= 1/2 if |x-c_T| >= D_0 := (k_T(2+k_T))^{1/2}/2 (= .204 for k_T = .08).
2. *A dominating component is harmless for every S.* Let K = [a,b] be a component, p = a-L, q = R-b, m = max(p,q). If x is in [a+m,b-m], every y outside T is carried to x by at most two admissible steps with weight 0 (y in (b,2b-x]: mirror (x+y)/2, whose image of T is in K, since x >= a+q; y > 2b-x >= R: first the mirror (y+2b-x)/2 >= R, then the mirror b; the same on the left). So Theorem P gives A_x(T,S) <= u_T(x) <= 1/2. With 1.: *if |q-p|+2m+2D_0 <= |K|, then A(T,S) <= |S|/2 for every S* (|K| >= .744 for p = q, |K| >= .912 for p = 0, k_T = .08; more steps improve this).
3. *Both sets without a dominating component.* Then T has gaps near the centre, and u_T has a loss: U_T(x)-u_T(x) = E_x[U_T(X); X hits a gap first], of the order 1/log(1/gap) even for very small gaps. If (1+k_S)2m(T) <= 1 or (1+k_T)2m(S) <= 1, (A) gives the claim. Otherwise all central gaps are extremely small (of the order 10^{-6} for a loss < .08) and k_S, k_T come from gaps near the ends of the hulls with short end pieces.
4. *Remaining case.* Fix the component K of T that contains (or is next to) the point x, treat the other components K_i as weights beta_i = |hull S| max_{K_i}u_T (J+ or transplantation: A_x <= u_K(x)+E_xl(X)); the needed inequality only contains the lengths and the levels max_{K_i}u_T. The levels are convex and decreasing in the gaps (section 1, Statement 1); by Statement 2 one can close gaps while all needed inequalities between levels remain violated, so an extremal counterexample has few components; Statement 3 bounds sums of levels by few intervals. This leaves finitely many low dimensional inequalities, to be checked by interval arithmetic.
5. *Expected difficulty:* tiny gaps (log-singular levels) and end pieces; the estimate must be uniform for gaps -> 0. A filling argument (A_x(T,S) <= A_x(T with tiny gaps filled,S)) costs only the length of the filled gaps, the loss is 1/log.

## 3. Level 2, file E2 (levels only)

Inputs opened after section 2: `n131_night_E2_level2.md` (md5 a116f902...), `n131_night_E3_level2.md` (md5 b5a6c2f9...), Lemma 13 of `energy/near_intervals.md` ((S1), (S3)) and Corollary W1 of `energy/weighted_reflection.md`. The closure conditions (Q0)-(Q2) are not contained in the statement file (they are in a file that I must not open); **I use my own closure conditions (C0), (C1) and my own table Phi (3.4, 3.5).** The pairs (M,H) other than (.89,1.08) are not listed there; I treat (.89,1.08), the only one that file E3 needs.
Notation: M_T = 2max u_T, w_T(K) = 2max_K u_T, H_T = |hull T|, omega(J), Gamma(J), mu(J) = largest level, total gap length, mass of T OUTSIDE the window J. |T| = 1, so |J| = H_T-Gamma(J)-mu(J). [a|g|b|h|c] = union of blocks of lengths a, b, c with gaps g, h; lev_first, lev_mid, lev_last = level of the first, middle, last block. V_1(y;g) = lev_first[1-y|g|y].

**3.1 Tools.** *(M) Monotonicity:* levels do not decrease if T is replaced by a larger set (for instance: an outer block is prolonged outwards) or if a gap is shortened (Statement 1 of section 1). *Warning:* prolonging a MIDDLE block with fixed gaps is neither of the two. It can lower the levels of the other blocks (level of the first block of [1|.1|b|.1|1]: 1.1374 for b = 10^{-5}, 1.1191 for b = .1); its own level increases in all my tests (derivative >= 1 in 60,000 random configurations), but I have no proof. For the middle block itself I use the *scaling rule (M')*: for 0 < b <= b_2 and q = b_2/b
    lev_mid[a|r|b|h|c] = q^{-1}lev_mid[qa|qr|b_2|qh|qc] <= lev_mid[qa|r|b_2|h|qc].
*(J) Joining.* Let K be a component, h_1,...,h_p the gaps on the right of K (from K outwards), 1 <= q <= p. Then w_T(K) <= the level of the block that contains K in a set in which K's block is followed by ONE gap of length h_1+...+h_q and one block on the right, whose mass is at least the mass of T beyond h_q; the components between K and h_q are joined to one of these two blocks, the gaps h_{q+1},... are closed. The same on the left, and for components between two given blocks. *Proof.* Close h_{q+1},...; levels increase. A component P between K and the right block is moved with everything else fixed: by section 1.4 the values u(y), y in K, are log-convex functions of its position, so the level of K is convex and at most the larger one of its values when P touches a neighbour; the sum of the gaps does not change. Repeat. QED
*(P) Polarization.* Let c_0 in R, x' = 2c_0-x, T a finite union, and T^s the set with: x in T^s (x <= c_0) iff x or x' is in T; x' in T^s iff x and x' are in T. *Then u_T(x), u_T(x') <= u_{T^s}(x) for x <= c_0.* Proof. Let p >= 0 be an even decreasing kernel, f_0 = F_0 = 1, f_{n+1} = 1_T(p*f_n), F_{n+1} = 1_{T^s}(p*F_n). Claim: for x <= c_0 max(f_n(x),f_n(x')) <= F_n(x) and f_n(x)+f_n(x') <= F_n(x)+F_n(x'). Induction: for y <= c_0 put alpha = f_n(y), beta = f_n(y'), A = F_n(y), B = F_n(y'), a = p(x-y) >= b = p(x-y'). Then a alpha+b beta = (a-b)alpha+b(alpha+beta) <= aA+bB, the same for a beta+b alpha, and (a+b)(alpha+beta) <= (a+b)(A+B). Integrate over y <= c_0: the claim holds for p*f_n, p*F_n; multiply by the indicator functions (both points in T; exactly one; none). With p = the density of X_{s/n}, f_n(x) = P_x(X stays in T at the times s/n,...,s); let n -> infinity and integrate over s. QED
*(P1)* Let T_1 = M' u [b+rho,b+rho+delta] u Z, M' to the left of b, Z in [b+rho+delta,b+rho+delta+s], and [b-s,b] in M'. Moving the piece of length delta across the gap, T_2 = M' u [b,b+delta] u Z, does not decrease u at the points x <= b. (T_2 = T_1^s for c_0 = b+(rho+delta)/2.) *Consequences:* V_1(y;g) <= V_1(y_0;g) if y >= y_0 and 1-y >= y_0; and lev_mid[y_2|L|x|R|y_1] <= lev_mid[m_2|L|1-m_1-m_2|R|m_1] if y_i >= m_i, x >= max(m_1,m_2), total mass 1 (move y_1-m_1, then y_2-m_2). The same with another total mass.

**3.2 Statement 1.** Let |S| = |T| = 1, M_S <= M, H_S <= H, 2A(S,T) > 1. (S3): A(S,T) = A(T,S) <= H_S m(T), so 1 < H M_T. Let J be a window of T. By (S3) A_eta(T,S) <= H_S u_T(eta) <= H omega(J)/2 for eta in T\J; so (S1) gives A_y(S,T) <= |J|u_S(y)+H omega(J)/2, and 1 < 2A(S,T) <= |J|M+H omega(J). With |J| = H_T-Gamma(J)-mu(J) and eta = H_T-1/M this is omega(J) > (1-M|J|)/H = (M/H)(Gamma(J)-eta+mu(J)). For J = hull T: 0 > -(M/H)eta, so eta > 0. QED   **PROVED.**
*"T is failing for (M,H)"* means from now on: |T| = 1, M_T > 1/H and omega(J) > lambda(G(J)+mu(J)) for all windows J, where lambda = M/H, G(J) := Gamma(J)-eta, eta = H_T-1/M > 0.

**3.3 Statement 2.** Let 0 < a < 1/2 (a = 1/4 in the statement), G = G(J) > 0, and let J' be the hull of J and of all components whose gap distance from J (total length of the gaps between) is < aG. On each side J' contains less than aG of gaps outside J, so G(J') > (1-2a)G > 0 and omega(J') > lambda(1-2a)G. So there is a component K outside J' with this level, say on the right of J; its gap distance from J is >= aG. By (J) and (M) (J and everything to its left are joined to the left block) w_T(K) <= lev_last[1-m|aG|m] for some m <= mu(J). With a = 1/4: (M/H)G/2 < V_2(m;G/4). QED   **PROVED.** In particular, for every m >= mu(J),

    lambda(1-2a)G(J) < lev_last[1|aG(J)|m].                                                            (3.1)

**3.4 The table (replaces (Q0)-(Q2) and Statement 3).** Let lambda_0 = .89/1.08. Let Phi be a continuous, nondecreasing, piecewise linear function on (0,mubar], Phi(0) = 0 (Phi may jump at 0), and 0 < m_* < mubar.
*(C0)* For mu <= m_*: every G > 0 with lambda_0(1-2a)G < lev_last[1|aG|mu] is <= Phi(mu) (a = 1/6).
*(C1)* For mu in [m_*,mubar] put l = lambda_0(Phi(mu)+mu). For every r > 0 at least one of the following holds:
  (i) lev_last[1|r|mu] <= l;
  (ii) there is S' in [0,mu) with h := Phi(mu)-r-Phi(S') > 0 and lev_mid[1|r|b|h|mu-b] <= l for all b in (0,mu-S'];
  (iii) 2u(x) <= l for all x at distance <= kappa_*(r) from the left end of the last block of [1|r|mu], u = the function of this set, kappa_*(r) = sup{kappa in [0,mu) : Phi(mu)-Phi(mu-kappa) < r}.
**Theorem 3.** *If (C0) and (C1) hold, then G(J) <= Phi(mu(J)) for every T that is failing for a pair (M,H) with M/H >= lambda_0, with any number of components, and for every window J with mu(J) <= mubar.*
Proof. Induction on the number of components outside J. If there is none, G(J) = -eta < 0. Let the claim hold for all windows with fewer components outside, mu = mu(J), and suppose G := G(J) > Phi(mu). By (3.1) and (C0) mu > m_*. Let l be as in (C1). Since G+mu > 0, omega(J) > lambda(G+mu) >= lambda_0(G+mu) > l. Let K be a component outside J with w_T(K) = omega(J), on the right of J say. Let rho' and rho be the masses of T to the left and to the right of J, rho+rho' = mu; r > 0 the total length of the gaps between J and K; kappa the mass between J and K together with |K|.
*Windows on the right.* For 0 <= s < rho let J_s be J together with the first components on its right, as few as possible such that the mass beyond is <= s, and R(s) = the total length of the gaps between J and the end of J_s = the total length of the gaps right of J with more than s mass beyond them. By induction G-R(s) = G(J_s) <= Phi(mu(J_s)) <= Phi(rho'+s). (3.2)
In the same way, for the window from J to K: G-r <= Phi(mu-kappa). As G > Phi(mu), Phi(mu)-Phi(mu-kappa) < r, so kappa <= kappa_*(r). (3.3)
*Case (i).* Join J, everything on its left and the components between J and K suitably, and close all gaps beyond K: by (J), (M) w_T(K) <= lev_last[1|r|mu] <= l, a contradiction.
*Case (iii).* Do the same. In the resulting set the block after the gap r consists of [a part of the components between J and K | K | the rest], so K lies at distance <= kappa <= kappa_*(r) from its left end, and by (M) w_T(K) <= 2sup u over this part of [1|r|mu], <= l, a contradiction.
*Case (ii).* If S' < rho', then lev_last[1|r|rho] <= lev_last[1|r|mu-S'] <= lev_mid[1|r|mu-S'|h|S'] <= l by (M) (for S' = 0 read this without the last block), and we argue as in case (i) with rho instead of mu (all gaps left of J and beyond K closed). Let S' >= rho', s = S'-rho' < rho. By (3.2) R(s) >= G-Phi(S') > Phi(mu)-Phi(S') = r+h > r. If the mass beyond K were < s or K were not in J_s, the gaps with more than s mass beyond would all lie before K, so R(s) <= r, a contradiction. So K is in J_s, and the gaps beyond K with more than s mass beyond them have total length R(s)-r > h. By (J) and (M) w_T(K) <= lev_mid[1|r|b|h|y], where y > s is the mass of the right block, b the mass of the block of K, b+y <= rho; so b <= rho-s = mu-S' and y <= mu-b, and by (M) w_T(K) <= lev_mid[1|r|b|h|mu-b] <= l, a contradiction. QED

**3.5 The table for lambda_0 = .89/1.08.** `table2.py` constructs Phi: m_* = 10^{-4}; below m_* the nodes m_i have ratio 1.12, Phi(m_i) = the bound of (C0) for m_{i+1} (so (C0) holds between the nodes; Phi is constant on (0,m_1]); above m_* 1651 nodes up to mubar = .36 with Phi(m) = c(m)G_1(m), G_1(m) = the solution of lev_last[1-m|G_1|m] = lambda_0(G_1+m) (one component outside), c = 2.64, 1.53, 1.22, 1.16, 1.18, 1.25, 1.37 at m = 10^{-4}, 10^{-3}, .01, .04, .1, .2, .35. Some values:

    m      .015   .03    .045   .06    .08    .1     .12    .136   .2     .35
    Phi    .0394  .0566  .0699  .0814  .0948  .1067  .1175  .1255  .1536  .2053
*Check of (C1) on a cell mu in [m_{j-1},m_j].* By (M), (M') finitely many levels suffice. Let l_j = lambda_0(Phi(m_{j-1})+m_{j-1}) <= l.
(i) r >= r_0: lev_last[1|r_0|m_j] <= l_j.
(ii) r in (r_a,r_b]: a node S' = m_i with h = Phi(m_{j-1})-r_b-Phi(m_i) > 0. For every mu in the cell and b <= mu-m_i: Phi(mu)-r-Phi(m_i) >= h, b <= B = m_j-m_i. The interval (0,B] is covered by cells [b_2/q,b_2] with lev_mid[q|r_a|b_2|h|qm_j-b_2] <= l_j (by (M'), because (b_2/b)(mu-b) <= qm_j-b_2) and a last cell (0,b_2], b_2 < h, with lev_mid[1|r_a|b_2|h-b_2|m_j] <= l_j (inclusion).
(iii) r in (r_a,r_b]: 2sup u <= l_j on the first kappa of the last block of [1|r_a|m_j], kappa = min{m_j-m_{i_0}, r_b/sigma}, m_{i_0} the last node with Phi < Phi(m_{j-1})-r_b, sigma the smallest slope of Phi on [m_{i_0},m_j]; this kappa bounds kappa_*(r) for all r <= r_b and all mu in the cell.
The r-cells (27 on average, from r_0 down to r = 10^{-60}, for all 1651 mu-cells) were found with floating point programs; they are stored in `certificate.npz` (44,107 cells) and `bcells.npz` (112,916 cells in b). **All levels in (C0) (121), (i) (1651), (ii) (112,916), (iii) (34,209) were then bounded from above rigorously in ball arithmetic (`verify_ball.py`, section 5): no failure; largest quotient level/l_j: .999983, .999948, .999998, .999887.**
*r <= 10^{-60}, by hand.* Let I = (-1,r+mu), U = u_I, x in the first r/sigma of the last block. By the hitting estimate T3 of section 5.3 of my report on file E2 (Q = [0,r(1+1/sigma)], K = the gap) P_x(X hits the gap before leaving I) >= 1-q, q = log(50(1+1/sigma))/log(50D/r) with D >= mu/2 >= 5*10^{-5}; sigma >= .299 gives q <= .042. As mu^{1/2} <= U on the gap and U(x) <= mu^{1/2}(1+10^{-50}), 2u(x) <= 2mu^{1/2}(q+10^{-50}) <= .085mu^{1/2}, and l_j >= .28 m_j^{1/2} for all cells (min l_j/(2m_j^{1/2}) = .140).
So **(C0), (C1) hold for this Phi** (computer assisted, ball arithmetic).
This is my version of **Statement 3: PROVED with my closure condition (C0), (C1) in place of (Q0)-(Q2)** (Theorem 3: complete proof by hand; table: rigorous computation).

**3.6 Statement 4.** Let T be failing for (M,H) = (.89,1.08) or, more generally, M/H >= lambda_0; a = a component of maximal level; R(m), L(m) as in the statement. Let J be a together with the first components on its right (left) such that the mass beyond is <= m_1 (<= m_2), as few as possible. The gaps in J are the gaps right of a with more than m_1 beyond and the gaps left of a with more than m_2 beyond. So R(m_1)+L(m_2) = H_T-1-Gamma(J) and Gamma(J) <= eta+Phi(mu(J)) <= H_T-1/M+Phi(m_1+m_2):

    R(m_1)+L(m_2) >= 1/M-1-Phi(m_1+m_2)   (m_1+m_2 <= mubar).                                          (3.4)

By (J) on both sides of a 1/H < M_T = w_T(a) <= lev_mid[y_2|L(m_2)|1-y_1-y_2|R(m_1)|y_1], where y_1 is at least the mass beyond the outermost gap counted in R(m_1), so y_1 > m_1 (if R(m_1) = 0 the right gap is absent and y_1 = m_1 may be taken), and the same for y_2. QED   **PROVED.**

**3.7 Statement 5 (only for (.89,1.08)).** Let T be failing for (.89,1.08), a, R, L as in 3.6, c(s) = 1/.89-1-Phi(s), and g_0 = 3.3*10^{-5}, V_1(.2;g_0) <= 1/1.08.
*For m_1,m_2 in [0,.11] either 1/1.08 < lev_mid[m_2|L(m_2)|1-m_1-m_2|R(m_1)|m_1] or R(m_1)+L(m_2) < g_0.* (3.5)
Proof. In 3.6 let x = 1-y_1-y_2 be the length of the middle block. If x >= .11, use (P1). If x < .11, let e_+ and e_- be the masses on the two sides of a maximum point of u_T in a. Closing all gaps gives u_T <= (e_+e_-)^{1/2} there, so 2(e_+e_-)^{1/2} > 1/1.08, e_+, e_- > .311, y_i > .2. Now move the middle block with everything else fixed (convexity as in (J)) and use (P1): 1/1.08 < max_i V_1(y_i;R+L) <= V_1(.2;R+L), so R+L < g_0. QED
Put m_i = i/100, i = 0..11. All conditions are symmetric in R and L. Starting from 0 <= R, L one gets bounds r_i^- <= R(m_i), L(m_i) <= r_i^+ by the rules
(A) R(m_i) >= c(m_i+m_k)-r_k^+ if m_i+m_k <= .13 (from (3.4));
(B) R(m_i) <= the root of V_1(m_i;R) = 1/1.08 (from (3.5): the first alternative with L >= 0; in the second one R < g_0, which is smaller than the root);
(C) if r_k^- > g_0: R(m_i) <= the root R of lev_mid[m_k|r_k^-|1-m_i-m_k|R|m_i] = 1/1.08 (the second alternative is impossible);
(D) R and L are nonincreasing.
Upper bounds > .124 give nothing in (A). Bounds after the rounds 1, 2, 4, 6, 8 (`final_ball.py`: the numbers are found in floating point and rounded to the safe side; every inequality lev <= 1/1.08 behind an upper bound is verified in ball arithmetic, 118 levels; (*) = no information):

    m        0      .01    .02    .03    .04    .05    .06    .07    .08    .09    .10    .11
    c(m)   .1236  .0918  .0778  .0670  .0580  .0497  .0422  .0352  .0287  .0226  .0169  .0114
    1  r+    *      *      *      *      *      *      *      *    .0833  .0241  .0109  .0056
    2  r-  .0060  .0005    0
       r+    *      *      *      *      *      *      *    .1651  .0273  .0109  .0052  .0027
    4  r-  .0176  .0119  .0064  .0011    0
       r+    *      *      *      *      *      *    .0560  .0129  .0050  .0022  .0011  .0005
    6  r-  .0297  .0232  .0171  .0113  .0058  .0006    0
       r+    *      *      *      *      *    .0255  .0060  .0021  .0008  .0003  .0001  .0001
    8  r-  .0435  .0359  .0290  .0225  .0164  .0106  .0051    0
       r+    *      *      *      *    .0073  .0016  .0004  .0001    0      0      0      0

In round 8: .0164 <= R(.04) <= .0073, a contradiction. So no T is failing for (.89,1.08), and with 3.2 (and scaling in T):
**Theorem L. If |S| = 1, M_S <= .89, |hull S| <= 1.08, then A(S,T) <= |T|/2 for all finite unions T.**   **PROVED** (computer assisted, finite part in ball arithmetic; other pairs (M,H): not treated).

## 4. Level 2, file E3 (short hulls)

|S| = |T| = 1, H_S, H_T <= 1.08, 2A(S,T) > 1. By Theorem L (used for (S,T) and for (T,S)) M_S > .89 and M_T > .89. m_# = .136. V_1(y;g|e) = level of the first block of [1+e-y|g|y] (total mass 1+e); G*(m,e) = the smallest g with V_1(m;g|e) <= 1 (infinity if there is none). By (P1) G*(m,e) is nonincreasing in m.

**4.1 Statement 1.** By 3.2 with exchanged roles S is failing for (M,H) = (M_T,1.08), and M_T/1.08 > lambda_0. So Theorem 3 gives Gamma(J)-H_S+1/M_T <= Phi(mu) for a window J of S with mass mu <= .35 outside. If e_J is the gap length of S inside J, then |J| = 1-mu+e_J and Gamma(J) = H_S-1-e_J. Hence

    1/M_T-1 <= e_J+Phi(mu).                                                                          (4.1)

M_T < 1 (if T is an interval, A(S,T) <= 1/2 by (S3)), so 1-M_T < 1/M_T-1. QED   **PROVED.**

**4.2 Statement 2.** J is a component of S u J, and S u J reaches at most |J|/3 beyond J. By Corollary W1 A(S,T) <= A(S u J,T) <= max u_{S u J}, so 2max u_{S u J} > 1. The maximum lies in J: let b be the right end of J. The points of S u J on the right of b have distance <= |J|/3 from b, so their mirror images about b lie in J; the polarization of S u J about b (favoured side: left) is S u J itself, and (P) gives u(x') <= u(x), x' > b. The same at the left end. QED   **PROVED.**

**4.3 Statement 3.** Start with J_0 = a component a of maximal level. If S reaches at most |J_k|/3 beyond J_k on both sides, stop: J° = J_k. Otherwise add to J_k the next gap and the next component on the side where S reaches farther. Suppose this is the right side, with reach e_R >= e_L and e_R > |J_k|/3. Then H_S = |J_k|+e_R+e_L < 5e_R, and the mass of S beyond the added gap is >= e_R-(H_S-1) > H_S/5-(H_S-1) = 1/5-(4/5)(H_S-1). The procedure stops, since for J = hull S the reach is 0. QED   **PROVED.** For H_S <= 1.08 this mass is > .136 = m_#.

**4.4 Statement 4.** Let e be the gap length of S inside J°; e <= H_S-1 <= .08.
*(i) e > 0:* otherwise J° is a component of S, and its level in S = S u J° is > 1 by Statement 2; but u_S <= |S|/2. **PROVED.**
*(ii) 1-M_S >= Psi(e) = 1-V_1(m_#;e|0).* Let e = e_L+e_R be the gap lengths of J° on the left and on the right of a. By (J) M_S = w_S(a) <= lev_mid[y_2|e_L|1-y_1-y_2|e_R|y_1] with y_i > m_# (4.3). If e_L, e_R > 0, move the middle block with e_L+e_R fixed; by convexity M_S <= max_i V_1(y_i;e|0), and 1-y_1 >= y_2 > m_#, 1-y_2 > m_#, so (P1) gives M_S <= V_1(m_#;e|0). If e_L = 0, then M_S <= V_1(y_1;e|0); here 1-y_1 >= m_#, since otherwise M_S <= 2(m_#(1-m_#))^{1/2} < .69; again (P1). QED **PROVED.**
*(iii) Bounds for 1-M_T.* Let P = S u J°, |P| = 1+e. J° is a component of P with level > 1 (Statement 2). For m >= 0 let R(m), L(m) be the total lengths of the gaps of S on the right, left of J° with more than m of the mass of S beyond them.
(4.2) *R(m)+L(m) < G*(m,e) for 0 < m <= m_#.*
Proof. (J) gives 1 < w_P(J°) <= lev_mid[y_2|L(m)|1+e-y_1-y_2|R(m)|y_1] with y_i >= m. Move the middle block with L+R fixed: 1 < max_i V_1(y_i;R(m)+L(m)|e) <= V_1(m;R(m)+L(m)|e) by (P1), because 1+e-y_1 >= y_2 >= m. If one of the two gaps is absent, say L(m) = 0, then 1 < V_1(y_1;R(m)|e), and 1+e-y_1 >= m: at the maximum point (e_+e_-)^{1/2} > 1/2, e_++e_- = 1+e <= 1.08, so e_+, e_- > .336. QED
The window that contains J° and has at most m' of mass outside on each side (the smallest one) has gap length e+R(m')+L(m') inside. So Statement 1 gives

    1/M_T-1 < e+G*(m',e)+Phi(2m')   (0 < m' <= m_#).                                                 (4.3)

(4.4) *Let 0 < m <= m_#, g >= G*(m,e), and let lev_mid[m_2|g|1+e-m|g|m_1] <= 1 for all m_1,m_2 > 0 with m_1+m_2 = m. Then 1/M_T-1 <= e+2g+Phi(m), so 1-M_T < e+2g+Phi(m).*
Proof. Claim: R(m_1)+L(m-m_1) <= 2g for some m_1 in [0,m]; then use the window with at most m_1 (m-m_1) outside on the right (left). Suppose not. R and L are nonincreasing right-continuous step functions with finitely many values. By (4.2) R(m) < g and L(m) < g. Let m_1* = min{m_1 : R(m_1) <= g}. If m_1* = 0, then L(m) > g, a contradiction. So m_1* > 0, there is delta > 0 with R(m_1) >= g+delta for m_1 < m_1*, and L(m-m_1*) >= g+delta, (m_1* = m is possible; then this reads L(0) >= g+delta). For m_1 < m_1* close to m_1* use w_P(J°) <= lev_mid[y_2|g+delta|x|g+delta|y_1], y_1 >= m_1, y_2 >= m-m_1*. If x >= m_#, (P1) gives 1 < lev_mid[m-m_1*|g+delta|1+e-m_1-m+m_1*|g+delta|m_1]. If x < m_#, then y_i > .336-.136 = .2, and moving the middle block gives R+L < G*(.2,e) <= G*(m,e) <= g, a contradiction. Let m_1 -> m_1*: 1 <= lev_mid[m-m_1*|g+delta|1+e-m|g+delta|m_1*]. Levels are strictly decreasing in the gaps, so this level is < the level with g instead of g+delta, which is <= 1 (for m_1* = m by g >= G*(m,e)). Contradiction. QED

**The third claim of Statement 4 is (4.4) for g = G*(m,e).** The hypothesis of (4.4) for g = G* is the inequality

    (Sigma)   lev_mid[m_2|g|X|g|m_1] <= lev_first[X|g|m_1+m_2]   for g = G*(m,e), X = 1+e-m.

**(Sigma) is not true for all g:** for X = .864, m_1 = m_2 = .068 the two sides are .979927 and .979887 for g = 10^{-12}, .986592 and .986436 for g = 10^{-18} (asymptotically for g -> 0: the loss caused by a tiny hole at distance m from the end is proportional to w artanh(w), w^2 = 4m(1-m), and this function is superadditive in m); for g >= 10^{-9} (Sigma) holds in this example. So a text that uses (Sigma) in general has a gap here; it is harmless, because one may take g slightly larger than G*. For Statement 5 only (4.3) and finitely many cases of (4.4) with g = 1.5G* are needed, and there the hypothesis is checked directly (4.5).

**4.5 Statement 5 and the main statement.** Claim: *1-M_T < Psi(e) for the number e = e_S of 4.4.* (4.5)
Psi is nondecreasing in e. By 4.4(ii) Psi(e_S) <= 1-M_S < .11.
*(a) e >= e_1 = .02935:* Psi(e) >= Psi(e_1) = .1101 > .11, impossible. So e < e_1.
*(b) 10^{-7} <= e <= .02138:* 84 cells [e_a,e_b], for each one an m' with Psi(e_a) > e_b+G*(m',e_b)+Phi(2m') (smallest difference .0017, at e = .021); use (4.3). (G* is nondecreasing in e.)
*(c) .02138 <= e <= e_1:* 16 cells, for each one an m and g = 1.5G*(m,e_b) with Psi(e_a) > e_b+2g+Phi(m) (smallest difference .0045) and lev_mid[m_2|g|1+e_b-m|g|m-m_2] < 1 for all m_2 in (0,m/2] (40 cells [x,y] in m_2 with the blocks y, 1+e_b-m, m-x; prolonging the middle block at fixed gaps from 1+e-m to 1+e_b-m does not lower its level by (M) and (P1), since it is longer than the outer blocks; largest level .99882); use (4.4). In (b) and (c) all inequalities were verified in ball arithmetic (`final_ball.py`, 959 levels).
*(d) e < 10^{-7}, by hand.* In (3.1) (a = 1/6, c = aG) let mu <= 6.4*10^{-4}. For mu <= c let z be a point of the first block at distance D >= c from the last block: u(z) <= (D-c+mu)^{1/2} <= D^{1/2} by u <= (e_+e_-)^{1/2}, and the Poisson kernel of the last block gives lev_last[1|c|mu] <= mu(1+(1/pi)int_c^infinity D^{-3/2}dD) = mu(1+(2/pi)c^{-1/2}). So .5493G < mu(1+1.5594G^{-1/2}), and G >= 2.2mu^{2/3} would give G^{3/2}(1-1.8204mu^{1/3}/2.2) < 2.839mu, G < 2.11mu^{2/3}, a contradiction; for mu > c, G < 6mu < 2.2mu^{2/3}. Hence G(J) <= 2.2mu(J)^{2/3} for windows with mu(J) <= 6.4*10^{-4}; this is used instead of Phi.
G*(e^{1/2},e) <= e: let I be the hull of [1+e-m|e|m], m = e^{1/2}, N = |I| = 1+2e. A point x of the first block with 2u_I(x) >= 1 has |x-N/2| <= (1.01e)^{1/2}. With the Green function (1/pi)log((1-XY+((1-X^2)(1-Y^2))^{1/2})/|X-Y|) of (-1,1), P_x(X hits the gap before leaving I) >= int_gap G_I(x,.)/sup_z int_gap G_I(z,.) >= 1.98m^{1/2}/log(6/e); u_I >= .999m^{1/2} on the gap. So 2u(x) <= 1+2e-3.9e^{1/2}/log(6/e) < 1.
Psi(e) >= .34/log(3/e)-e: let I be the hull of [1-m_#|e|m_#], N = 1+e. If |x-N/2| >= .1, then 2u(x) <= (N^2-.04)^{1/2} <= 1+e-.0199 and .34/log(3/e) <= .0198. If |x-N/2| < .1, then P_x(hit the gap) >= .67/log(6/e), u_I >= .342 on the gap, and 2u(x) <= 1+e-.458/log(6/e).
So by (4.1) and (4.2) with m' = e^{1/2}: 1/M_T-1 <= 2e+2.2(2e^{1/2})^{2/3} <= 2e+3.5e^{1/3} < .34/log(3/e)-e <= Psi(e); at e = 10^{-7} the two sides are .01625+e and .01975, and e^{1/3}log(3/e) is increasing. This proves (4.5).
Now 1-M_T < Psi(e_S) <= 1-M_S by (4.5) and 4.4(ii). A(S,T) = A(T,S), so in the same way 1-M_S < Psi(e_T) <= 1-M_T. Contradiction.
**Theorem M. If |hull S| <= 1.08|S| and |hull T| <= 1.08|T|, S, T finite unions of intervals, then A(S,T) <= |S||T|/2.**   **PROVED** from Lemma 13 and Corollary W1 (computer assisted, finite part in ball arithmetic).

## 5. Computations

**5.1 Closed formula.** Let T be the union of N blocks [a_i,b_i], Pi(z) = prod(z-a_i)(z-b_i), P monic of degree N with real coefficients, f(z) = -iP(z)/Pi(z)^{1/2} in the upper half plane (Pi^{1/2} ~ z^N). Then V = Re int f dz satisfies dV/dy = 0 on T, V is constant on every component of the complement, and V-y is bounded. If int_{block j}P/|Pi|^{1/2} = 0 for all j, V-y is the harmonic extension of u_T; so u_T' = +-P/|Pi|^{1/2}, P has exactly one zero in every block, and the level of block j is 2|int_{end}^{zero}P/|Pi|^{1/2}|. `exact.py` solves the N linear equations; at an end with neighbouring gap g the substitution t = g sinh^2 s makes the integrand smooth, so gaps 10^{-60} are no problem.
**5.2 Rigorous upper bound (`ball.py`).** Take ANY monic P with floating point coefficients and put rho_i = int_{block i}+-P/|Pi|^{1/2}. The boundary values of V on the complement are partial sums of the rho_i, so by the maximum principle |V-u_T| <= sum|rho_i| on T. If P changes sign on every block (checked), it has exactly one zero z_j in block j, and

    level of block j <= 2|int_{end}^{z_j}P/|Pi|^{1/2}|+4 sum_i|rho_i|.                                    (5.1)

The integrals are computed in ball arithmetic (python-flint, 90 bits): Gauss-Legendre with 24 points on panels of half length eta <= .6 in s; the error is <= (64/15)M rho^{-46}/(1-rho^{-2})eta, M = sup of the integrand on the Bernstein ellipse with rho = 2.2 (semi-axes 1.3273eta, .8728eta <= .53). On this ellipse, with t = g sinh^2 s, s = sigma+i tau: |t| <= g cosh^2 sigma, Re t <= g sinh^2 sigma, and |t+A| >= cos(2tau)(g sinh^2 sigma+A) for A >= g/2, cos(2tau) >= .48; this bounds M from the ball data (no sampling). (5.1) exceeds the floating point value by about 10^{-13}.
**5.3 Programs** (folder `n131_E3_blind_code`). `two.py`, `lev3.py`, `multi.py`, `table.py`, `table2.py`: exploration and search of the table (floating point, elliptic integrals and collocation; not used in the proof). `repair.py`, `verify.py`, `bcells.py`: final cells, floating point with `exact.py`. `certificate.npz`, `bcells.npz`: the data. **`verify_ball.py`: (C0), (C1), rigorous (about 6 minutes). `final_ball.py`: 3.7 and 4.5(a)-(c), rigorous (about 6 minutes).** `final_checks.py`: the same as `final_ball.py` in floating point with larger margins. `sigma_test.py`: failure of (Sigma), and a grid test (448 pairs (m,e)) in which the third claim of Statement 4 holds literally, because (1/M_T-1)-(1-M_T) leaves room for a gap slightly larger than G*; numerical evidence only.
Comparison: elliptic formulas and `exact.py` agree to 12 digits (N = 2), collocation and `exact.py` to 5-6 digits (N = 3, gaps not small); the ball bound was above the floating point level, by at most 2*10^{-9} (relative), in 2100 random cases; the tools (J) for the middle block, (M'), (P1) were tested in 40,000 random configurations each, no violation.
**5.4 Errors that I found in my own first version.** (a) Collocation levels are too small for tiny second gaps (22 wrong cells, up to 6 percent): repaired. (b) The levels were taken as monotone in the length of a middle block with fixed gaps; this is not contained in Statement 1; replaced by the scaling rule (M'). Both points are worth checking in LEVELS_ONLY_E.md. (c) (Sigma) is false in general; see 4.4.
**5.5 Independence.** Not opened: LEVELS_ONLY_E.md, SHORT_HULLS_E.md, FEW_COMPONENTS_E.md, the folders one_set_D, one_set_E, abn-exponent-5, audit versions and audits. Read: the three input files, Lemma 13 with its proof, Theorem W and Corollary W1 (statements), my own earlier reports (tool T3 in 5.3 of `n131_E2_blind_reconstruction.md`). Used without own proof: Lemma 13 (S1), (S3), Corollary W1, A(S,T) = A(T,S).
**5.6 Not done.** (Q0)-(Q2) themselves (unknown to me); pairs (M,H) other than (.89,1.08); the literal third claim of Statement 4 in E3 for all m, e.
