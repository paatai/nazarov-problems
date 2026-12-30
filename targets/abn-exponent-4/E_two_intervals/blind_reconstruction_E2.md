Curated by Paata Ivanisvili

# N131, file E2: blind reconstruction (Theorems 15, 17, 12, Corollaries 16, 14, Proposition 13(b))

Input: only `EX/blind_inputs/n131_E2_blind_statements.md` (md5 7d7bf04eec139fb1346a3e9043a515dc) and the briefs; for section 10 also the two level 2 files `n131_E2_cor14_level2.md`, `n131_E1_main_level2.md` (statements only). No other text on the subject was opened.
Started 2026-12-30 11:10 PST. Finished 2026-12-30 12:33 PST. LEVEL 2 part (section 10) finished 2026-12-30 13:35 PST. Status: complete; Corollary 14 at level 2 (after the level 2 files n131_E2_cor14_level2.md and n131_E1_main_level2.md were opened), everything else at level 1.

## 0. Verdict table

| statement | verdict | level | remarks |
|---|---|---|---|
| Theorem 15 | PROVED | 1 | section 2; exactly the stated inequality |
| Corollary 16 | PROVED | 1 | section 3; own transfer and decoupling lemmas (uses the Turan-Nazarov lemma), Theorem 5 of round 3 is not used |
| Theorem 17 | PROVED | 1 | section 4 |
| Theorem 12 | PROVED | 1 | sections 5 and 6; kap_1 is absolute but not computed; second statement even with kap_1 instead of kap_1/2; uses Theorem 4 of round 3 and (N) |
| Proposition 13(b) | PROVED | 1 | section 7 |
| Corollary 14 | PROVED AT LEVEL 2 | 2 | section 10; from the facts T3, T7, K4-K7 of the level 2 file (not proved here). Level 1: NOT PROVED, reduced in section 8 to the strict inequality (ST) |
| (ST), "margin" | PROVED AT LEVEL 2 | 2 | section 10.7; new tool: Theorem 18, A <= sigma_1 m(S)+H/2 |

## 1. Preliminaries: limits of (1/t)log|F|

Notation: z = x+iy, P_y = Poisson kernel y/(pi(x^2+y^2)) and convolution with it, Lam = |d/dx| = -d/dy P_y at y = 0. "Weakly on an open set J: (P_y-1)f >= c y" means: for every chi in C_c^infinity(J), chi >= 0: int chi (P_y f - f) dx >= c y int chi - o(y) as y -> 0+. All f here are continuous with int |f|/(1+x^2) < infinity.

**1.1 The sequence.** Let S, Sigma be finite unions, A = A(S,Sigma) > 0. Take t_k -> infinity realising the limsup and F_k in PW_{t_k Sigma} with int_{R\S}|F_k|^2 = 1, ||F_k||^2 = 1/delta(S,t_k Sigma). By (N) ||F_k|| <= e^{Ct_k}. Let Sigma_1..Sigma_N be the components, [l_j,r_j] = Sigma_j, c_j its centre, sigma_j its length. F_k = sum_j F_{k,j}, F_{k,j} in PW_{t_k Sigma_j}. For a set M of indices let F_{k,M} = sum_{j in M}F_{k,j}. By Fourier inversion and Cauchy-Schwarz, with l_M = min_M l_j, r_M = max_M r_j,

    (1/t_k) log|F_{k,M}(z)| <= C_1 - 2 pi l_M y (y >= 0),   <= C_1 + 2 pi r_M |y| (y <= 0),       (1.1)

C_1 independent of k. These functions are subharmonic and locally uniformly bounded above. So (Hoermander, Notions of Convexity, Thm 3.2.12-3.2.13) for a subsequence, for each M, they converge either to -infinity locally uniformly (then put v_M = -infinity) or in L^1_loc(C) and almost everywhere to a subharmonic function v_M; and limsup sup_K (1/t_k)log|F_{k,M}| <= sup_K v_M for compact K. v_M satisfies (1.1). Write V = v_{all}, v_j = v_{{j}}.

**1.2 Relations.** (a) V <= 0 on R\S, and near every point of R\S V(z) <= C|y|. *Proof.* Let D = D(x_0,rho), D cap R in R\S, |z-x_0| < rho/2, y > 0; let omega be the harmonic measure of the upper half disc at z. On the diameter omega <= dx/(pi y), so by Jensen int_{diam} log|F_k|d omega <= (1/2)(1/e + log^+(1/(pi y))), because int_{R\S}|F_k|^2 = 1; on the arc log|F_k| <= C t_k and omega(arc) <= C y/rho. Divide by t_k, k -> infinity: V(z) <= Cy/rho for a.e. z, so for all z not real, and on R by the mean value property over small discs.
(b) If M is the disjoint union of M' and M'', then

    max(v_{M'},v_M) = max(v_{M''},v_M)   and   v_M <= max(v_{M'},v_{M''})   on C.                   (1.2)

*Proof.* F_M = F_{M'}+F_{M''}. At a.e. z where the limits exist and v_{M'}(z) is not v_{M''}(z), v_M(z) is the larger one; this gives both relations a.e., and both sides are subharmonic (or -infinity), so they hold everywhere.
(c) sup_S V >= pi A, because sup_S|F_k|^2 >= (1/delta(S,t_kSigma)-1)/|S|.

**1.3 Regularisation.** For r > 0 let v^r(z) = max_{|s|<=r} v(z+s) (s real), S_r = S+[-r,r].
*Lemma 1. If v is subharmonic in C (not -infinity), v^r is real-valued, continuous and subharmonic.* Proof. v is usc, so the maximum exists and v^r is usc; as a usc supremum of subharmonic functions it is subharmonic; it is > -infinity, since a segment is not polar. Lower semicontinuity at z_0: let v^r(z_0) = v(p), p = z_0+s_0. For z near z_0 the segment E_z = z+[-r,r] contains the point p+(z-z_0) and leaves the disc D(p,r). So the harmonic measure of dD(p,r) in D(p,r)\E_z at p tends to 0 as z -> z_0 (Beurling's estimate: it is <= C(|z-z_0|/r)^{1/2}), and v(p) <= (1-eta)max_{E_z}v + eta max_{D(p,r)}v, eta -> 0. So liminf v^r(z) >= v(p). QED
The functions v_M^r satisfy (1.1) and (1.2) (take the maximum over the shifts s), V^r <= 0 on R\S_r and V^r <= C|y| near every point of R\S_r, sup_S V^r >= pi A. *From now on r > 0 is fixed and v_M, V, S stand for v_M^r, V^r, S_r*; at the end r -> 0. Functions that are -infinity are omitted from all maxima.

**1.4 Lemma 2 (type).** Let v be continuous and subharmonic in C, v <= C_1-2 pi l y for y >= 0, v <= C_1+2 pi r|y| for y <= 0. Then for all real x and y > 0

    v(x+iy) <= P_y v(x) - 2 pi l y,   v(x-iy) <= P_y v(x) + 2 pi r y,   P_y v(x) - v(x) >= -pi(r-l)y.      (1.3)

Proof. The first two are Phragmen-Lindelof in the half planes (applied first to max(v,-n); this also gives int v^-/(1+x^2) < infinity). Let s = r-l, v0(z) = v(z)+pi(l+r)y and Q(z) = P_{|y|}v(x)+pi s|y|. Then v0 <= Q with equality on R. Q is continuous, harmonic off R, and at real points Q(x) = v0(x) <= mean of v0 <= mean of Q over small circles. So Q is subharmonic, its Laplacian on R is >= 0, that is int (pi s chi - v Lam chi) dx >= 0 for 0 <= chi in C_c^infinity. By approximation this holds for the Poisson kernels chi = P_y(x-.) (cut off at distance n; Lam of the cut-off kernels is O(1/(1+x^2)) uniformly in n). So d/dy(P_y v(x)+pi s y) = pi s - (Lam P_y v)(x) >= 0. Integrate from 0 to y. QED

**1.5 Lemma 3 (maxima).** *Let J be open, f_1..f_q, f continuous, integrable against 1/(1+x^2), (P_y-1)f_i >= c y weakly on J for all i, f >= f_i on R and f = max f_i on J. Then (P_y-1)f >= c y weakly on J.* Proof. H_i(z) = P_{|y|}f_i(x)-c|y| is continuous, harmonic off R, and its Laplacian on J, 2(-Lam f_i-c), is >= 0. So H = max H_i is subharmonic in C\(R\J), even in y, and H = f on J. For chi as above let m(y) = int chi(x)H(x+iy)dx. Then m'' >= -int |chi''||H| >= -C near 0, m is even, so m(y) >= m(0)-Cy^2/2. As P_y f-cy >= H(x+iy), we get int chi(P_yf-cy-f) >= -Cy^2/2. QED
The property "weakly" is local (partition of unity), so it is enough to have the hypothesis near every point of J, for the indices i with f_i = f at this point.

**1.6 Lemma 4 (balance).** *Let psi >= 0 be continuous with compact support, P = {psi > 0}, U_1, U_2 disjoint open sets with |P\(U_1 u U_2)| = 0, (P_y-1)psi >= -c_1 y weakly on U_1 cap P, >= c_2 y weakly on U_2 cap P, and (P_y-1)psi(x) >= -k(x)y for x in P, 0 < y < 1, with k in L^1(P). Then c_2|U_2 cap P| <= c_1|U_1 cap P|.* Proof. int (P_y psi-psi)dx = 0, and P_y psi-psi >= 0 where psi = 0. So int_P (P_y-1)psi <= 0. Take chi_i in C_c^infinity(U_i cap P), 0 <= chi_i <= 1, with |P\{chi_1+chi_2 = 1}| < eta. Then 0 >= -c_1 y int chi_1 + c_2 y int chi_2 - o(y) - y int_{chi_1+chi_2<1} k. Divide by y, let y -> 0, then eta -> 0. QED

**1.7 The functions u_G.** u_G - |y| is bounded and harmonic in the half planes, so u_G(z) = |y|+P_{|y|}u_G(x). u_G is harmonic across G and even in y, so (P_y-1)u_G = -y+O(y^2) uniformly on compact subsets of G. Near an end point e of G |grad u_G| <= C|z-e|^{-1/2}; so (P_y-1)u_G(x) <= u_G(x+iy)-u_G(x) <= y k(x), k(x) = C(1+sum_e |x-e|^{-1/2}), for x in a bounded set and 0 < y < 1.

## 2. Theorem 15

Number the components by length, sigma_1 >= ... >= sigma_N > 0 = sigma_{N+1}. w := max_j v_j on R (continuous), phi := max_{i != j}(v_i+v_j) on R. We may assume A > 0.

**2.1 Lemma 5 (cancellation gives a gap).** *Let 2 <= m <= N, let M be the set of the m longest components and beta: R -> R a continuous function with beta >= max_{j>m}v_j and beta >= 0 on R. Let Omega = {x in R\S: w(x) > beta(x)} (open). Then phi = 2w on Omega and (P_y-1)phi >= 2 pi g_m y weakly on Omega. For m = 1 the set Omega is empty.*
Proof. Let the elements of M be Sigma^1 < ... < Sigma^m from left to right, L_k = v_{first k of them}, R_k = v_{the last m-k}, V_M = v_M. By (1.2) V_M <= max(V, max_{j>m}v_j) <= max(V,beta), and V <= 0 <= beta on Omega.
Let x_0 in Omega. There is j in M with v_j(x_0) = w(x_0). If m = 1, then V_M = v_j > beta at x_0, a contradiction; so Omega is empty. Let m >= 2. The function of the k-th interval is the difference of the partial sums k and k-1, so v_j <= max(L_k,L_{k-1}) for some k (L_0 = -infinity, L_m = V_M). As V_M(x_0) < w(x_0), there is k in {1..m-1} with L_k(x_0) >= w(x_0). By (1.2), max(L_k,V_M) = max(R_k,V_M), so R_k(x_0) = L_k(x_0). But L_k <= max_{i<=k} and R_k <= max_{i>k} of the v's; so both maxima are = w(x_0), phi(x_0) = 2w(x_0) = (L_k+R_k)(x_0), and phi >= L_k+R_k on R. By Lemma 3 and the remark after it, it is enough to prove (P_y-1)(L_k+R_k) >= 2 pi g_m y weakly near x_0 for every k in {1..m-1} with (L_k+R_k)(x_0) = phi(x_0); for such k (as L_k, R_k <= w) L_k(x_0) = R_k(x_0) = w(x_0) > max(V_M,0).
Fix such a k. By continuity there are an open interval J containing x_0 and y_0 > 0 with L_k > V_M on J+i[-y_0,y_0]. By (1.2) L_k = R_k there. Let 0 <= chi in C_c^infinity(J), m(y) = int chi(x)L_k(x+iy)dx. L_k is subharmonic, so m'' >= -int |chi''||L_k| >= -C on (-y_0,y_0) in the sense of distributions, and m(y)+m(-y) >= 2m(0)-Cy^2. Let r be the right end point of Sigma^k and l the left end point of Sigma^{k+1}; l-r >= g_m. By (1.3), used for R_k in the upper and for L_k in the lower half plane,

    int chi (L_k+R_k) dx - Cy^2 = 2m(0)-Cy^2 <= int chi(x)[R_k(x+iy)+L_k(x-iy)]dx <= int chi P_y(L_k+R_k) dx - 2 pi (l-r) y int chi.

This is the claim. QED

**2.2 Two consequences.** (a) For all x in R, y > 0: (P_y-1)phi(x) >= -2 pi sbar y.                      (2.1)
Indeed, if phi(x) = v_i(x)+v_j(x), then P_y phi(x) >= P_y(v_i+v_j)(x) >= phi(x)-pi(sigma_i+sigma_j)y by (1.3), and sigma_i+sigma_j <= 2 sbar.
(b) *Omega_0 = {x in R\S: w(x) > 0} is bounded.* Lemma 5 with m = N, beta = 0 gives phi = 2w and (P_y-1)phi >= 2 pi g_N y weakly on Omega_0. Let C_2 > 0 be an upper bound of phi on R; let b_0 be smooth, 0 <= b_0 <= 1, b_0(0) = 0, b_0(x) = 1 for |x| >= 1; |(P_y-1)b_0| <= c_1 y. Let D >= C_2c_1/(pi g_N), dist(x_0,S) > D, b(x) = C_2b_0((x-x_0)/D); so |(P_y-1)b| <= pi g_N y. psi = (phi-b)^+ is 0 for |x-x_0| >= D, and where psi > 0 we have phi > 0, so w > 0; hence P = {psi > 0} is in Omega_0. As psi >= phi-b with equality on P, (P_y-1)psi >= pi g_N y weakly on P, and >= -(2 pi sbar+pi g_N)y on P. Lemma 4 (U_1 empty) gives |P| = 0, so P is empty, phi(x_0) <= b(x_0) = 0, and x_0 is not in Omega_0 (there phi = 2w > 0).

**2.3 The sets R_m.** Fix eps > 0. Write u_R for u_{int R}. For m = N, N-1, ..., 1 define recursively

    B_{m+1} = sum_{k>m} (sigma_k-sigma_{k+1})u_{R_k} (B_{N+1} = 0),   beta_m = pi B_{m+1}+(N-m)eps,   Omega_m = {x in R\S: w(x) > beta_m(x)},

and, if m >= 2, a finite union T_m of closed intervals with

    {x in R\int S: w(x) >= beta_m(x)+eps} contained in T_m contained in {x in R: w(x) > beta_m(x)+eps/2},   R_m = S u T_m;   R_1 = S.

(T_m exists: the first set is closed and, by 2.2(b), bounded, the last one is open.) For k > m we have beta_m >= beta_k+eps, because u_{R_i} >= 0. So Omega_m is contained in T_k; it is open, so Omega_m is contained in int R_k for all k > m. As T_m\S is contained in Omega_m, R_m is contained in R_k for k > m.

**2.4 Growth.** *(I_m): v_j <= beta_m on R for all j > m (m = N,...,0), where beta_0 := pi B_1+N eps.* (I_N) is empty. Let (I_m) be true, m >= 1. Lemma 5 may be used with beta = beta_m; for m = 1 it says that Omega_1 is empty. So off R_m we have w <= beta_m+eps. The centred function v_m(z)+2 pi c_m y is subharmonic, <= C+pi sigma_m|y| and equal to v_m on R. (F3) with G = int R_m and then (F2) for the pairs R_m in R_k, k > m, give on R

    v_m <= E_z[beta_m(X_tau)]+eps+pi sigma_m u_{R_m} = pi sum_{k>m}(sigma_k-sigma_{k+1})(u_{R_k}-u_{R_m}) + (N-m+1)eps + pi sigma_m u_{R_m} = pi B_m+(N-m+1)eps = beta_{m-1},

because sum_{k>m}(sigma_k-sigma_{k+1}) = sigma_{m+1}. For j > m: v_j <= beta_m <= beta_{m-1}. So (I_{m-1}) holds.

**2.5 Measure.** *For 2 <= m <= N: |Omega_m| <= |S|(sbar-sigma_{m+1})/(g_m+sigma_{m+1}).* Let Omega_m be non-empty (so phi is not -infinity) and psi = (phi-2beta_m)^+. Where psi > 0 we have 2w >= phi > 2beta_m; so P = {psi > 0} is contained in S u Omega_m, and P is bounded by 2.2(b). On Omega_m psi > 0, since phi = 2w there. By 1.7 and since int S and Omega_m are contained in int R_k for k > m,

    (P_y-1)(2beta_m) = -2 pi sigma_{m+1} y + O(y^2)   locally uniformly on int S and on Omega_m.

As psi >= phi-2beta_m with equality on P: on P cap int S (P_y-1)psi >= -2 pi(sbar-sigma_{m+1})y-O(y^2) by (2.1); on Omega_m (P_y-1)psi >= 2 pi(g_m+sigma_{m+1})y weakly by Lemma 5; on P (P_y-1)psi >= -y k(x) with k in L^1(P) by (2.1) and 1.7. The boundary of S is finite. Lemma 4 gives (g_m+sigma_{m+1})|Omega_m| <= (sbar-sigma_{m+1})|S| (note sbar >= sigma_2 >= sigma_{m+1}).

**2.6 Conclusion.** By 2.5, |R_m| <= |S|+|Omega_m| <= |S|(g_m+sbar)/(g_m+sigma_{m+1}), m = 2..N. By (1.2) V <= w on R, so by 1.2(c), (I_0) and (F1)

    pi A <= sup_R w <= pi sum_{k=1}^N (sigma_k-sigma_{k+1}) m(R_k)+N eps <= (pi/2) sum_{m=2}^N (sigma_m-sigma_{m+1})|R_m| + pi(sigma_1-sigma_2)m(S)+N eps.

Here S is S_r. Let eps -> 0, then r -> 0 (m(S_r) -> m(S) by (F4)). This is Theorem 15. **PROVED (level 1).** QED

## 3. Uniformity and Corollary 16

This section reduces measurable S and varying Sigma to fixed finite unions. It is self-contained (Theorem 5 of round 3 is not used).

**3.1 Lemma 6 (traces).** *If v_k are subharmonic in C, locally uniformly bounded above, and v_k -> v in L^1_loc(C), then v_k -> v in L^1([-R,R]) for every R.* Proof. The Riesz measures mu_k converge weakly, with bounded masses on compact sets. Let chi be a cut-off function, 1 on D(0,2R), and p_k(z) = int log|z-zeta| chi(zeta) d mu_k(zeta). The maps zeta -> log|.-zeta| into L^1([-R,R]) and into L^1(D(0,2R)) are continuous, so p_k converges in both spaces. v_k-p_k is harmonic in D(0,2R) and converges in L^1, so locally uniformly. QED

**3.2 Lemma 7 (transfer).** *Let t_k -> infinity, Sigma_k in [-L,L] and S_k be measurable, |S_k| <= 1, 1_{S_k} -> theta weakly* in L^infinity(R), F_k in PW_{t_kSigma_k}, ||F_k||_2 <= e^{C_1t_k}, |F_k(0)| >= e^{at_k}, and (1/t_k)log|F_k| -> v in L^1_loc(C) with*

    v <= 0 almost everywhere on {theta < 1}.                                                       (3.1)

*Then for every eta in (0,1) there is a finite union S with |S| <= 1+eta, and (1/t_k)log(1/delta(S,t_k(Sigma_k+[-eta,eta]))) >= 2a-2eta for all large k. Condition (3.1) holds if int_{R\S_k}|F_k|^2 <= 1.*
Proof. The last sentence: on a bounded interval I, int_{I\S_k} log^+|F_k| <= (1/2)int_{I\S_k}|F_k|^2 <= 1/2. So int_I v^+ 1_{R\S_k} <= int_I|v-(1/t_k)log|F_k|| + 1/(2t_k) -> 0 by Lemma 6, and the left side tends to int_I v^+(1-theta).
Let R = exp(C_1/eta), E = {x in [-R,R]: v(x) >= eta/8}. E is compact (v is usc), and by (3.1) |E| <= |{theta = 1}| <= sup_I int_I theta <= 1. So E is contained in the interior of a finite union S of closed intervals with |S| <= 1+eta. On the compact set K = [-R,R]\int S we have v < eta/8, so by Hartogs' lemma |F_k| <= e^{eta t_k/4} on K for large k. Let M = [2 pi eta t_k] (integer part), G_k(x) = (sin x/x)^M, F_k' = F_kG_k. G_k has spectrum in [-M/(2pi),M/(2pi)], so F_k' is in PW_{t_k(Sigma_k+[-eta,eta])}; |G_k| <= 1, G_k(0) = 1, |G_k(x)| <= R^{-M} for |x| > R. So
int_{R\S}|F_k'|^2 <= 2R e^{eta t_k/2}+e^{2C_1t_k}R^{-2M} <= e^{eta t_k} for large k. And |F_k'(0)|^2 <= t_k(2L+2)||F_k'||^2. So 1/delta >= e^{(2a-eta)t_k}/(t_k(2L+2)). QED

*Remark (3.1').* In the proof (3.1) is used only through |{x in R: v(x) > 0}| <= 1. So if we only know |{v > 0}| <= s for some s > 0, we get the same conclusion with |S| <= s+eta (the hypotheses on S_k are then not needed).

(In 1.1 the bound sup|F_k| <= (t_k|Sigma_k|)^{1/2}||F_k||_2 was used; so the functions (1/t_k)log|F_k| are locally uniformly bounded above, and a subsequence converges; the limit is not -infinity, because |F_k(0)| >= e^{at_k}.)

**3.3 Lemma 8 (decoupling of distant clusters).** *Let t_k -> infinity, Sigma_k = K_{k,1} u...u K_{k,P} measurable, the hulls of the K_{k,i} have length <= L and mutual distances >= D_k -> infinity. Let |S_k| <= 1, 1_{S_k} -> theta weakly*, F_k in PW_{t_kSigma_k}, ||F_k||_2 <= e^{C_1t_k}, int_{R\S_k}|F_k|^2 <= 1; F_{k,i} = the part of F_k with spectrum t_kK_{k,i}, c_{k,i} = centre of the hull, and (1/t_k)log|F_{k,i}(z)e(-t_kc_{k,i}z)| -> v_i in L^1_loc(C) (or -> -infinity locally uniformly). Then v_i <= 0 a.e. on {theta < 1}.*
Proof. We may assume D_k <= t_k (otherwise replace D_k by t_k). C denotes constants that do not depend on k.
(a) *Filter.* There is K = K_{k,i} with K^ = 1 on t_k hull(K_{k,i}), K^ = 0 on t_kK_{k,i'} (i' not i), int|K| <= Ct_k and int_{|u|>l}|K| <= e^{-2C_1t_k}, where l = C_3/D_k and C_3 = C_3(C_1) is large. (Take K^ = the indicator function of an interval convolved with M = [At_k] normalised indicator functions of intervals of length D_k/(2A): |K(u)| <= Ct_k(L+D_k) min(1, 2A/(pi D_k|u|))^M; let A, then C_3 be large.) As F_{k,i} = F_k*K,

    |F_{k,i}(x)| <= Ct_k sup_{|u|<=l}|F_k(x-u)| + 1   for large k.                                  (3.2)

(b) *Taylor polynomials.* Let J be an interval of length l and 3J the concentric interval of length 3l. By Bernstein's inequality the n-th derivative of F_{k,i}e(-t_kc_{k,i}x) is <= (pi t_kL)^n e^{2C_1t_k}. Its Taylor polynomial q_i of degree < n_0 = [t_k/(log D_k)^{1/2}] at the centre of J has on 3J an error <= (Ct_k/(D_kn_0))^{n_0}e^{2C_1t_k} <= exp(-(1/3)t_k(log D_k)^{1/2}+2C_1t_k) <= 1/P for large k. So |F_k-Q| <= 1 on 3J, Q = sum_i q_i(x)e(t_kc_{k,i}x), an exponential polynomial of order Pn_0 = o(t_k).
(c) *Turan-Nazarov lemma* (Nazarov 1993: sup_I|Q| <= (C|I|/|E|)^{n-1}sup_E|Q| for exponential polynomials of order n with real frequencies and measurable E in I; polynomial coefficients by passing to the limit). Let 0 < eta < 1/6 and |J\S_k| >= eta l. As int_{J\S_k}|F_k|^2 <= 1, |F_k| <= (2/(eta l))^{1/2} on a set E in J\S_k with |E| >= eta l/2. With I = 3J: sup_{3J}|F_k| <= 1+(6C/eta)^{Pn_0}(1+(2/(eta l))^{1/2}) = e^{o(t_k)}, because l >= C_3/t_k. By (3.2)

    |F_{k,i}| <= e^{o(t_k)} on J, uniformly for all J with |J\S_k| >= eta|J|.                        (3.3)

(d) Suppose |{v_i > eta} cap {theta < 1}| > 0. Making eta smaller, A = {v_i > eta} cap {theta < 1-3eta} has positive measure. Let I be a small interval about a density point of A with |I\A| <= eta|I|. Cut I into intervals J of length l; let U_k be the union of those with |J\S_k| >= eta|J|. Then |U_k| >= |I\S_k|-eta|I|, and |I\S_k| -> int_I(1-theta) >= 3eta(1-eta)|I| >= (5/2)eta|I|. So |U_k cap A| >= (1/4)eta|I| for large k. There (1/t_k)log|F_{k,i}| <= o(1) by (3.3) and v_i > eta; this contradicts the convergence in L^1(I) (Lemma 6). QED

**3.4 Corollary 16.** For N components (N >= 2) put Theta(Sigma) = sigma_1 + sum_{m=2}^N (sigma_m-sigma_{m+1})(sbar-sigma_{m+1})/(g_m+sigma_{m+1}); Theta = |Sigma| for one interval. Since (g+sbar)/(g+sigma) = 1+(sbar-sigma)/(g+sigma) and sum_{m>=2}(sigma_m-sigma_{m+1}) = sigma_2, Theorem 15 and m(S) <= |S|/2 give

    2A(S,Sigma) <= |S| Theta(Sigma)   for all finite unions S                                       (3.4)

(for N = 1 this is the theorem for one interval). The condition of Corollary 16 is Theta(Sigma) <= |Sigma|. If g_m >= sbar/(m-1), it holds: sum_{m>=2}(sigma_m-sigma_{m+1})(m-1) = sigma_2+...+sigma_N.

*Uniform constant.* Suppose the corollary is false for some N, eps. After scaling and passing to a subsequence there are measurable S_k, |S_k| = 1, sets Sigma_k with N components, |Sigma_k| = 1, Theta(Sigma_k) <= 1, and t_k > 0 with C(S_k,t_kSigma_k) >= k e^{(pi+eps)t_k}. By (N) t_k -> infinity. As 1/C <= delta <= 2/C, there are F_k in PW_{t_kSigma_k} with int_{R\S_k}|F_k|^2 = 1, e^{2C_1t_k} >= ||F_k||^2 >= (k/2)e^{(pi+eps)t_k}, and then a point x_k in S_k with |F_k(x_k)|^2 >= ||F_k||^2/2. Translate: x_k = 0. For a subsequence: the lengths sigma_j^(k) (decreasing in j) converge to sigma_j, the order on the line is constant, the gaps between neighbours converge in [0,infinity]; 1_{S_k} -> theta. The gaps with limit infinity cut Sigma_k into clusters K_{k,1..P}, whose hulls are bounded and have mutual distances D_k -> infinity; the centred clusters converge to finite unions of intervals and points K_i. For some i (constant for a subsequence) |F_{k,i}(0)| >= |F_k(0)|/P. By Lemma 8 (3.1) holds for F_{k,i}(z)e(-t_kc_{k,i}z), so Lemma 7 applies with 2a = pi+eps/2: for every eta there is S with |S| <= 1+eta and

    2A(S, K_i+[-2eta,2eta]) >= (1/pi)(pi+eps/2-2eta).                                              (3.5)

Let Sigma_{eta,D} be the union of all K_{i'}+[-2eta,2eta], placed in the original order with distance D between neighbouring clusters. By monotonicity and (3.4) the left side of (3.5) is <= (1+eta)Theta(Sigma_{eta,D}). *Claim: limsup_{D->infinity} limsup_{eta->0} Theta(Sigma_{eta,D}) <= 1.* This contradicts (3.5).
Proof of the claim. Let sigma_1..sigma_q > 0 = sigma_{q+1} = ... = sigma_N. Let g_m^(k) belong to Sigma_k. If q >= 2, the term m = q in Theta(Sigma_k) <= 1 has a numerator with limit sigma_q sbar > 0, so g_q^(k) stays away from 0; hence g_m := lim g_m^(k) is in (0,infinity] for m <= q. For small eta the components of Sigma_{eta,D} are q intervals of length sigma_j+4eta (they contain the fattened limit points that touch them) and at most N-q intervals of length 4eta; all distances are >= c(D) > 0, and the m longest have distances >= min(g_m,D)-4eta for m <= q. For eta -> 0 the terms m > q of Theta(Sigma_{eta,D}) tend to 0, and limsup Theta(Sigma_{eta,D}) <= sigma_1+sum_{m=2}^q (sigma_m-sigma_{m+1})(sbar-sigma_{m+1})/(min(g_m,D)+sigma_{m+1}). For D -> infinity this tends to the limit of the terms m <= q of Theta(Sigma_k); the other terms are >= 0, so it is <= 1. QED

**Corollary 16: PROVED (level 1).**

## 4. Theorem 17

A*(K) <= |hull K|/2 is finite by the theorem for one interval, A*(K) increases with K, so A*_+(K) exists; A(S,K) <= |S|A*(K) by scaling.

**4.1 Lemma 9.** *Let Sigma = K_1 u...u K_P, P >= 2, with disjoint hulls [l_i,r_i] of lengths H_i, mutual distances >= g > 0, and let sbar be the mean of the two longest hulls. Let S be a finite union, and let F_k (from 1.1), F_{k,i} = the part with spectrum t_kK_i, v_i = lim (1/t_k)log|F_{k,i}|, w = max_i v_i on R. Then |{x in R: w(x) > 0}| <= (1+sbar/g)|S|.*
Proof. Fix r > 0 and use the regularised functions v^r of 1.3 (and S_r). Sections 1.2-1.5 and Lemma 5 for m = N, beta = 0 use only the bounds (1.1) with the end points l_i, r_i of the spectra and the gaps between neighbours; so they hold for the parts F_{k,i} in place of the F_{k,j}, with N replaced by P, sigma_i by H_i and g_N by g. (The partial sums are now sums of the first k clusters from the left.) The same is true for (2.1), (P_y-1)phi >= -2 pi sbar y on R, for 2.2(b), and for 2.5 with m = N, beta_N = 0, sigma_{N+1} = 0: Omega^r = {x not in S_r: w^r(x) > 0} satisfies g|Omega^r| <= sbar|S_r|. As w <= w^r, {w > 0} is contained in S_r u Omega^r, so |{w > 0}| <= (1+sbar/g)|S_r|. Let r -> 0. QED

**4.2 Proof of Theorem 17.** Let S be a finite union, |S| = 1, A = A(S,Sigma) > 0, F_k as in 1.1. There are x_k in S with |F_k(x_k)|^2 >= (1/delta(S,t_kSigma)-1)/|S|, and i (constant for a subsequence) with |F_{k,i}(x_k)| >= |F_k(x_k)|/P; let x_k -> x_0. Apply Lemma 7 with Remark (3.1') to the functions F_{k,i}(x+x_k)e(-t_kc_i x) in PW_{t_k(K_i-c_i)} (c_i = centre of hull K_i): their logarithms divided by t_k converge to v_i(.+x_0) up to a term linear in y, |{v_i(.+x_0) > 0}| <= s := 1+sbar/g by Lemma 9, and a may be any number < pi A. So for every eta in (0,1) there is a finite union S' with |S'| <= 1+sbar/g+eta and 2 pi A(S',K_i+[-eta,eta]) >= 2a-2eta. Hence

    A(S,Sigma) <= (1+sbar/g+eta) A*(K_i+[-eta,eta]) + eta/pi,  and with eta -> 0:   A*(Sigma) <= (1+sbar/g) max_i A*_+(K_i).      (4.1)

Now apply (4.1) to Sigma+[-h,h] = union of the K_i+[-h,h], 0 < 2h < g: the hulls have the lengths H_i+2h and distances >= g-2h, and A*_+(K_i+[-h,h]) <= A*(K_i+[-2h,2h]). So

    A*(Sigma+[-h,h]) <= (1+(sbar+2h)/(g-2h)) max_i A*(K_i+[-2h,2h]).

Let h -> 0. QED   **Theorem 17: PROVED (level 1).**

## 5. The potential theoretic lemma behind Theorem 12

k(t) = 1/(pi t^2); X = Cauchy process with generator -Lam, P_y, E_y; tau_G = exit time; G_G(y,w) = Green function; T_K = hitting time. By 1.7 Lam u_G = 1 on G, so u_G(y) = E_y tau_G. For I = (a,b): u_I(x) = ((b-x)(x-a))^{1/2}, the law of X_{tau_I} under P_y has the density P_I(y,x) = (1/pi)((b-y)(y-a)/((x-b)(x-a)))^{1/2}/|x-y|, and for x outside I

    a_I(x) := 1+int_I u_I(z)k(x-z)dz = |x-c_I|/((x-a)(x-b))^{1/2}   (normal derivative of u_I at x, c_I = centre).      (5.0)

C, c > 0 are absolute constants that may change from line to line. For a function f and an interval J: f*_J(x) = sup_{x'>=x} f to the right of J, sup_{x'<=x} f to the left of J.

**Proposition P.** *There is an absolute kap_1 > 0 with the following property. Let 0 <= kap <= kap_1, S a finite union of bounded open intervals, f >= 0 bounded and usc on R, f = 0 off S, and*

    (B1) f <= (1+kap)u_S;     (B2) f(y) <= u_J(y)+E_y f*_J(X_{tau_J})  for every bounded interval J and y in J.

*Then sup f <= |S|/2.*

By scaling (f(lambda x)/lambda) let |S| = 1. For x in R put e_+(x) = |S cap (x,infinity)|, e_-(x) = |S cap (-infinity,x)|.

**5.1 Tool T1 (closing holes).** Let N be a union of some of the bounded components of R\S; phi: S -> R increasing with phi(x)-phi(w) = x-w-|(w,x) cap N| (w < x); S' = phi(S) up to finitely many points. Put u~ = u_{S'}(phi(x)) on S, u~ = 0 off S. *Then*

    u_S(x) = u~(x) - int_S G_S(x,w)g(w)dw,   g(x) = int_S u~(w)[k(phi(x)-phi(w))-k(x-w)]dw >= 0.                      (5.1)

*In particular u_S(x) <= u_{S'}(phi(x)); if all holes are closed: u_S(x) <= (e_+(x)e_-(x))^{1/2} <= min(1/2, e_+(x)^{1/2}). In the same way int_A G_S(x,w)dw <= int_{phi(A)}G_{S'}(phi(x),y)dy for A in S.*
Proof. Let (x-eps,x+eps) be in S; phi is a translation there. Then int_{|x-w|>eps}(u~(x)-u~(w))k(x-w)dw = 2u~(x)/(pi eps) - int_{S,|x-w|>eps}u~(w)k(x-w)dw, and with y = phi(w) the same expression for u_{S'} at phi(x) is 2u~(x)/(pi eps) - int_{S,|x-w|>eps}u~(w)k(phi(x)-phi(w))dw; it tends to Lam u_{S'}(phi(x)) = 1. So Lam u~ = 1+g on S. The process leaves S by a jump out of S, u~ is bounded and 0 off S; Dynkin's formula on an exhaustion of S gives u~(x) = E_x int_0^{tau_S}(1+g(X_s))ds. This is (5.1). For the last claim replace u_{S'} by G_{S'}1_{phi(A)}. QED

**5.2 Tool T2 (small sets).** *Let y in S, r > 0, mu = |S cap (y-r,y+r)|, sigma = exit time from S cap (y-r,y+r). Then E_y sigma <= mu/2 and P_y(|X_sigma-y| >= r) <= C mu/r.* Proof. The first is T1. Let psi = psi_0((.-y)/r), psi_0 smooth, 0 <= psi_0 <= 1, psi_0(0) = 0, psi_0(x) = 1 for |x| >= 1. |Lam psi| <= C/r, so P_y(|X_sigma-y| >= r) <= E_y psi(X_sigma) <= (C/r)E_y sigma. QED

**5.3 Tool T3 (holes are hit).** *Let I be a bounded interval, Q in I an interval of length rho, D = dist(Q,R\I) >= rho, K in Q compact, |K| > 0. Then P_x(T_K < tau_I) >= log(D/rho)/log(50D/|K|) for x in Q.*
Proof. For x,w in Q: G_I(x,w) >= G_{(x-D,x+D)}(x,w) = (1/pi)log((D+(D^2-(x-w)^2)^{1/2})/|x-w|) >= (1/pi)log(D/rho). For x in I, w in Q, and I = (-1,1) after scaling, G_I = (1/pi)log((1-xw+((1-x^2)(1-w^2))^{1/2})/|x-w|), the numerator is <= 2(1-xw) <= 4dist(w,R\I)+2|x-w|; so G_I(x,w) <= (1/pi)log(2+8D/|x-w|) (dist(w,R\I) <= D+rho <= 2D). For the function V = int_K G_I(.,w)dw/|K| this gives V >= (1/pi)log(D/rho) on Q and V <= (1/pi)(log(2+16D/|K|)+1) <= (1/pi)log(50D/|K|) on I (the integrand decreases in |x-w|; |K| <= D). By the strong Markov property V(x) <= P_x(T_K < tau_I) sup V. QED

**5.4 Tool T4 (outer pieces).** u_S*(x) := sup_{x'>=x}u_S.
*(a) Let 0 < h <= 1, |S cap (b,infinity)| <= 3h. Then int_b^infinity u_S*(x)dx/((x-b)^{1/2}(1+x-b)) <= Ch.*
Proof. Let y = b+Y in S, Y >= 4h, W = (y-Y/4,y+Y/4), mu(y) = |S cap W|, sigma = exit time from S cap W. By T2 E_y sigma <= mu/2, P_y(|X_sigma-y| >= Y/4) <= C mu/Y. u_S <= (3h)^{1/2} on (b,infinity), u_S(z) <= min(1/2,(b-z+3h)^{1/2}) for z < b (T1). So

    u_S(y) = E_y sigma+E_y u_S(X_sigma) <= (mu/2)(1+sup_{w in W}int_{-infinity}^b u_S(z)k(w-z)dz) + (C mu/Y)(3h)^{1/2} <= C mu(y)(1+Y^{-1/2}).

For x-b <= 4h use u_S* <= (3h)^{1/2}: this part of the integral is <= Ch. For x-b >= 4h: u_S*(x) <= sum of C mu_j(1+2^{-j/2}) over the dyadic shells 2^j <= Y < 2^{j+1} with 2^{j+1} >= x-b, mu_j = measure of S in the shell enlarged by the factor 2; the integral of (x-b)^{-1/2}(1+x-b)^{-1} over x-b <= 2^{j+1} is <= C min(2^{j/2},1); so this part is <= C sum mu_j <= Ch. QED

*(b) For theta in (0,1/100) there is K_theta such that the following is true. Let S = (-l,b) u E', E' in (b,infinity), |E'| <= 2R_1, 1/4 <= l,b <= 1, |b-l|+R_1 <= theta, 1/8 <= p <= b, J_0 = (-l,p), K >= K_theta, x_1 = b+K R_1 <= b+1, m = |S cap (b+K R_1/2,infinity)|. Then int_{x_1}^infinity u_S*(x)P_{J_0}(0,x)dx <= (1/4)(1+C theta^{1/2})m.*
Proof. K_theta = 2theta^{-4}. Let y = b+Y in S, Y >= K_theta R_1/2, W = (y-theta Y,y+theta Y), mu(y) = |S cap W|. As in (a), now with u_S(z) <= u_{(-l,b+2R_1)}(z) for z in (-l,b) (T1), with (5.0) and u_S <= (2R_1)^{1/2} on (b,infinity),

    u_S(y) <= (mu(y)/2)(sup_{w in W}a_{(-l,b+2R_1)}(w) + C R_1^{1/2}/(theta Y)) <= (mu(y)/2)(1+C theta)a(y),   a := a_{(-l,b)}.      (5.2)

(a >= c(1+Y^{-1/2}) and R_1^{1/2}/(theta Y) <= theta Y^{-1/2}.) Let N(y) = int_b^y P_{J_0}(0,x)dx. Since p <= b, N(y) <= int_b^y P_{(-l,b)}(0,x)dx; with c' = (b-l)/2, r = (b+l)/2, 1/x <= (1+C theta)/(x-c'), (bl)^{1/2} <= r this is <= (1+C theta)(1/pi)arccos(r/(y-c')) =: (1+C theta)alpha/pi, and a(y) = 1/sin(alpha), 0 < alpha < pi/2. So N(y)a(y) <= (1+C theta)/2.
Let y(lambda) = sup{y >= x_1: u_S(y) >= lambda}. The integral in question is <= int N(y(lambda))dlambda <= (1/2)(1+C theta) int dlambda/a(y(lambda)). Divide the half line Y > 0 into V_i = {(1+theta^{1/2})^{i+s} <= Y < (1+theta^{1/2})^{i+1+s}}. The lambda with y(lambda) in V_i form an interval of length <= sup_{V_i}u_S <= (1/2)(1+C theta)sup_{V_i}a * |S cap V_i^+|, V_i^+ = V_i enlarged by the factors 1-theta, 1+theta; a changes at most by the factor 1+C theta^{1/2} on V_i. So the integral is <= (1/4)(1+C theta^{1/2})sum_i |S cap V_i^+|. The mean over s in (0,1) of sum_i |S cap (V_i^+\V_i)| is <= C theta^{1/2}m. Choose a good s. QED

**5.5 Beginning of the proof of Proposition P.** Suppose M = sup f > 1/2, |S| = 1. f is usc with compact support, so M is attained, w.l.o.g. at 0 in S. Put l_R = e_+(0), l_L = e_-(0), c_0 = (l_R-l_L)/2, T = u_{(-l_L,l_R)}, J' = (-l_L,l_R), h_R = |S cap (l_R,infinity)| = |(0,l_R)\S|, h_L = |S cap (-infinity,-l_L)| = |(-l_L,0)\S|. T(0) = (1/4-c_0^2)^{1/2} <= 1/2-c_0^2.

*Step 0 (everything is small).* By (B1), T1: 1/2 < (1+kap)u_S(0) <= (1+kap)T(0). So c_0^2 <= kap and Delta := T(0)-u_S(0) <= kap. In (5.1) (all holes closed) let w in S, w < 0. For x in S, x > l_R we have phi(x)-phi(w) <= min(1,x-w-h_R), so k(phi(x)-phi(w))-k(x-w) >= k(1)-k(1+h_R) >= ch_R; and int_{S cap(l_R,infinity)}u~ = int_{l_R-h_R}^{l_R}T >= ch_R^{3/2}. So g(w) >= ch_R^{5/2} on S cap (-infinity,0). By the last claim of T1, int_{S cap (-infinity,0)}G_S(0,w)dw >= u_S(0)-int_0^{l_R}G_{J'}(0,y)dy = int_{-l_L}^0 G_{J'}(0,y)dy-Delta >= c. So kap >= Delta >= ch_R^{5/2}. The same holds for h_L. Hence

    |c_0| <= kap^{1/2},   h_R, h_L <= C kap^{2/5}.                                                    (5.3)

*Step 1 (reduction to one-sided integrals).* f*(x) := sup_{x'>=x}f for x > 0, sup_{x'<=x}f for x < 0. For 0 < p <= l_R, 0 < q <= l_L, J = (-q,p): (B2) at y = 0 and T(0) = u_J(0)+E_0T(X_{tau_J}) give

    M <= T(0)+I_R(p,q)+I_L(p,q),   I_R(p,q) = int_p^infinity (f*-T)(x)P_J(0,x)dx,  I_L(p,q) = int_{-infinity}^{-q}(f*-T)(x)P_J(0,x)dx.      (5.4)

*Step 2 (filled bound).* For 0 < y < l_R:

    f(y) <= T(y)+C(h_R+h_L)(l_R-y)^{-1/2},   and   u_{S u J'}(y) <= T(y)+C(h_R+h_L)(l_R-y)^{-1/2}.            (5.5)

Proof. (B2) with J': f(y) <= T(y)+2int_{l_R}^infinity u_S*(x)P_{J'}(y,x)dx + (the same on the left of -l_L). For x > l_R P_{J'}(y,x) <= C(l_R-y)^{-1/2}(x-l_R)^{-1/2}(1+x-l_R)^{-1}; for x < -l_L P_{J'}(y,x) <= C|x+l_L|^{-1/2}(1+|x+l_L|)^{-1}. T4(a) (with b = l_R, and its mirror image) gives the first claim. The second is F2 for J' in S u J' and T4(a) for S u J' (measure <= 2; this changes only constants). QED
If h_R = h_L = 0, then S = J' up to a finite set and M <= T(0) <= 1/2 by (B2) with J'. If c_0^2 >= C_3(h_R+h_L) with a large C_3, then (B2) with J' at 0 gives M <= T(0)+C(h_R+h_L) <= 1/2. Both contradict M > 1/2. So from now on

    c_0^2 < C_3(h_R+h_L),   h_R+h_L > 0.                                                             (5.6)

**5.6 Lemma 10 (one side).** *For every A >= 1 there are kap(A) > 0 and c(A) > 0 such that the following holds if kap <= kap(A). Assume M > 1/2, (5.6), h := h_R > 0 and h_L <= A h_R. Then there is p in (0,l_R] with*

    I_R(p,q) <= 0 for all q in (0,l_L],   and   I_R(p,l_L) <= -c(A)h_R.                                  (5.7)

*The mirror image holds for I_L if h_L > 0, h_R <= A h_L.*

Constants C_A depend only on A. H(D) := |(0,l_R-D)\S|. Let B = B(A) be large and c_* = c_*(A,B) in (0,1/2], both fixed below. There are two cases.

**5.7 Case (ii): H(Bh) >= c_* h** (many holes far from the end). By (5.6) and (5.3) |c_0| <= C_A h^{1/2} < h^{1/4} if kap is small.
*Upper bound for f*.* There is K' = K'(A) such that for h^{1/4} <= p < x:

    f*(x) <= T(x)+C_A h(l_R-x)^{-1/2} if x <= l_R-K'h;    f*(x) <= C_A h^{1/2} if x >= l_R-K'h.              (5.8)

Proof. T decreases on [c_0,l_R]. Let y >= x, r = l_R-x. If l_R-y >= r/2, use (5.5) and T(y) <= T(x). If Kh <= l_R-y < r/2, then T(y) <= T((x+l_R)/2) <= (3/4)^{1/2}T(x), and C_Ah(l_R-y)^{-1/2} <= C_A(h/K)^{1/2} is smaller than T(x)/10 for large K. If l_R-y < Kh, then f(y) <= 2e_+(y)^{1/2} <= 2((K+1)h)^{1/2} <= T(x) if r >= K'h; this also gives the second claim. QED
*Cost.* For p in [1/4,l_R-Bh], B >= 4K', put w_q = (q/(p+q))^{1/2}; then P_J(0,x) <= Cw_q(x-p)^{-1/2}(1+x-p)^{-1} for x > p, and P_J(0,x) >= cw_q(x-p)^{-1/2} for p < x < p+1/4. By (5.8) and T4(a) (for x >= l_R+4h, where f* <= 2u_S*, T = 0)

    int_p^infinity (f*-T)^+(x)P_J(0,x)dx <= C_A h w_q.                                               (5.9)

(ii.0) *|(0,h^{1/4})\S| >= c_*h/4 is impossible.* Let K_0 be this set (closed up), Q = [0,h^{1/4}]. T3 with I = J' gives P_0(T_{K_0} < tau_{J'}) >= ((1/4)log(1/h)-C)/(log(1/h)+C+log(1/c_*)) >= 1/8 for small h. u_S <= u_{(S u J')\K_0}, so by (5.5) u_S(0) <= u_{S u J'}(0)-(1/8)min_Q T <= 1/2+C_Ah-1/20, and M <= (1+kap)u_S(0) < 1/2, a contradiction.

(ii.1) *General estimate near a hole.* Let Bh/2 <= D_0 <= 1/4; let Q = [p,p+rho] in [h^{1/4},l_R), with dist(Q,R\J') between D_0/2 and 4D_0, and K a compact subset of Q\S with |K| >= rho s/(8D_0), where 0 < s <= D_0, Lg := log(D_0/s),

    rho = c_5 D_0 min(e^{-8kap Lg}, 1/(1+Lg)).                                                         (5.10)

*Then f* <= T(p+rho)+C_AhD_0^{-1/2} on [p,p+rho], if c_5 is a small absolute constant.* Proof. For x in Q let chi = P_x(T_K < tau_{J'}). By T3 chi >= log(D_0/(2rho))/log(1600(D_0/rho)(D_0/s)) >= Z/(2Z+Lg) with Z = log(D_0/(2rho)) >= 10 (c_5 small), Z >= log(1/(2c_5))+8kap Lg. As above, by (5.5)
u_S(x) <= u_{S u J'}(x)-chi min_Q T <= T(p)-chi T(p+rho)+C_AhD_0^{-1/2}, and T(p) <= (1+C_6rho/D_0)T(p+rho). If Lg <= Z, chi >= 1/3. If Lg > Z, chi >= Z/(3Lg) >= (8/3)kap+log(1/(2c_5))/(3Lg). In both cases (1+kap)(1+C_6rho/D_0-chi) <= 1 for small c_5, kap, because rho/D_0 <= c_5/(1+Lg). So f <= (1+kap)u_S <= T(p+rho)+C_AhD_0^{-1/2} on Q; for y > p+rho use (5.8). QED

(ii.2) *Bulk: s := |(h^{1/4},1/4)\S| >= c_*h/4.* Let D_0 = 1/4, rho as in (5.10). Choose p in [h^{1/4},1/4] such that K = [p,p+rho]\int S has |K| >= rho s (possible: cover by at most 1/rho intervals; then the hypothesis of (ii.1) holds). For p <= x <= p+rho/2: T(x)-T(p+rho) >= c((p+rho-c_0)^2-(x-c_0)^2) >= c rho^2. With P_J(0,x) = (pq)^{1/2}/(pi x((x-p)(x+q))^{1/2}):

    int_p^{p+rho}(T-T(p+rho))P_J(0,x)dx >= c(pq)^{1/2}rho^{5/2}/(p+q+rho)^{1/2},
    cost := int_p^infinity C_A h[(l_R-x)^{-1/2} or the terms for x > l_R-K'h]P_J(0,x)dx <= C_A h (pq)^{1/2}/(p^{1/2}(p+q)^{1/2}).

The quotient (first)/(second) is >= c rho^{5/2}p^{1/2}(p+q)^{1/2}/(C_A h (p+q+rho)^{1/2}) >= c rho^{5/2}p/(C_A h) >= h^{-1/2}, because p >= h^{1/4} and rho^{5/2} >= h^{1/8} if kap, h are small (s >= c_*h/4). By (ii.1) I_R(p,q) <= cost - (first) < 0, and for q = l_L the first integral is >= ch^{1/8+1/8}, so I_R(p,l_L) <= -h.

(ii.3) *Otherwise |(1/4,l_R-Bh)\S| >= c_*h/2.* Let D_j = 2^{-j}, j >= 2, K_j = {x: D_j < l_R-x <= 2D_j, x > 1/4, l_R-x > Bh}\int S, L_j = log(D_j/|K_j|). If K_j has positive measure, define rho_j by (5.10) with D_0 = D_j, s = |K_j|, and choose p_j with [p_j,p_j+rho_j] in {D_j/2 <= l_R-x <= 2D_j}, |K_j cap [p_j,p_j+rho_j]| >= rho_j|K_j|/(8D_j). On (p_j,p_j+rho_j/2) T-T(p_j+rho_j) >= c rho_jD_j^{-1/2} (since T' = (c_0-x)/T <= -cD_j^{-1/2}). By (ii.1), (5.8), (5.9), for p = p_j

    I_R(p_j,q) <= w_q (C_7 h - c_7 rho_j^{3/2}D_j^{-1/2}),   C_7 = C_7(A).                              (5.11)

If c_7rho_j^{3/2}D_j^{-1/2} >= (C_7+1)h for one j, we are done (w_q >= c for q = l_L). Suppose not. With eta_j = C_8h/D_j, C_8 = (C_7+1)/(c_7c_5^{3/2}): min(e^{-8kap L_j},1/(1+L_j)) < eta_j^{2/3}, so L_j > log(1/eta_j)/(12kap) or L_j > eta_j^{-2/3}-1, and

    |K_j| = D_je^{-L_j} <= C_8 h eta_j^{-1}(eta_j^{1/(12kap)}+3exp(-eta_j^{-2/3})).

The eta_j are dyadic multiples and <= eta_0 := 2C_8/B < 1/2. Summation gives sum|K_j| <= C_8h(4eta_0^{1/(12kap)-1}+C exp(-(1/2)eta_0^{-2/3})). *Choice of constants:* c_* will be chosen in 5.8 as c_* = c_9 B^{-3/2} with an absolute c_9. Choose B = B(A) so large that C_8C exp(-(1/2)(B/(2C_8))^{2/3}) < c_9B^{-3/2}/8 (and B >= 4K'), then kap so small that the first term is < c_*h/8. Then sum|K_j| < c_*h/2, a contradiction. This settles Case (ii).

**5.8 Case (i): a := H(Bh) < c_*h.** Put R_1 = Bh, b = l_R-R_1. Fix theta_0 with (1/4)(1+C theta_0^{1/2}) <= 0.26 in T4(b); K_0 = K_0(B) >= 4K_{theta_0} and F = F(B,K_0) are large, fixed below; R_2 = K_0R_1, p = l_R-Fh, J_0 = (-l_L,p). The numbers h, Fh are as small as we want (kap small).
*The comparison set.* S0 := (-l_L,b) u E', E' = S cap (b,infinity). It arises from S by filling the holes in (0,b) and closing the holes in (-infinity,0). So u_S <= u := u_{S0} on (0,infinity) (T1), f* <= (1+kap)u* on (p,infinity). |E'| = R_1+a <= 2R_1, |S0| = 1+a; b,l_L are close to 1/2.

(i.1) *u* = u on (p,b-CR_1).* On J_1 = (-l_L,b) u = u_{J_1}+v, v(x) = int_b^infinity u(y)P_{J_1}(x,y)dy. Let r = b-x. By T1 u(x) <= ((x+l_L)(r+2R_1))^{1/2}, so v <= R_1r^{-1/2}. The factor ((b-x)(x+l_L))^{1/2} of P_{J_1} decreases for x > p and d/dx(y-x)^{-1} <= r^{-1}(y-x)^{-1}; so v' <= v/r, and u' <= -cr^{-1/2}+R_1r^{-3/2} < 0 for r >= CR_1. If x' >= b-CR_1, then u(x') <= e_+(x')^{1/2} <= CR_1^{1/2} <= u_{J_1}(x) for r >= C'R_1. This proves the claim. For all other x < b+R_2 u*(x) <= CR_1^{1/2}. So, with P_{J_0}(0,x) <= C(x-p)^{-1/2} and F >= CK_0B,

    int_p^{b+R_2/2}(u*-u)P_{J_0}(0,x)dx <= C R_1^{1/2}R_2(Fh)^{-1/2} = C B^{3/2}K_0F^{-1/2}h.                          (5.12)

(i.2) *The value u(0).* Let O_1 = S cap (b+R_2/4,infinity), m_1 = |O_1| <= h, S1 = S0\O_1. Then u(0) = u_{S1}(0)+E_0[u(X_{tau_{S1}}); X in O_1]. By (5.2) u <= CmuY^{-1/2} <= ChR_2^{-1/2} on O_1. To reach O_1 before leaving S0 the process must land in S when it leaves (-l_L,b+R_2/8) to the right; |S cap (b+R_2/8,infinity)| <= h, so this has probability <= Ch^{1/2}. So u(0) <= u_{S1}(0)+C(K_0B)^{-1/2}h.
By T1 (all holes closed) u_{S1}(0) = (l_L(l_R+a-m_1))^{1/2}-Delta_1 <= (l_Ll_R)^{1/2}+a-0.4m_1-Delta_1, Delta_1 >= 0. *If m_1 <= h/4, then Delta_1 >= c_1h, c_1 = c_{10}B^{-3/2} <= 0.03.* Proof. l'' = l_R+a-m_1 is the end of the closed-up set, O'' = S1 cap (l'',infinity), |O''| = |(b,l'')\S| >= (h-a)-m_1 >= h/4. For w in (b-R_1,b), x in O'': phi(w) = w, phi(x)-w <= 3R_1, x-w >= phi(x)-w+h/4; so k(phi(x)-w)-k(x-w) >= chR_1^{-3}, int_{O''}u~ >= ch^{3/2}, g(w) >= ch^{5/2}R_1^{-3}. As G_{S1}(0,w) >= G_{J_1}(0,w) >= c(b-w)^{1/2}, Delta_1 >= int_{b-R_1}^b G_{S1}(0,w)g(w)dw >= ch^{5/2}R_1^{-3/2}. QED

(i.3) *Sum.* F2 for J_0 in S0 gives int_p^infinity uP_{J_0}(0,x)dx = u(0)-(l_Lp)^{1/2}, and int_p^infinity TP_{J_0}(0,x)dx = (l_Ll_R)^{1/2}-(l_Lp)^{1/2}. By T4(b) (K = K_0/2) int_{b+R_2/2}^infinity u*P_{J_0}(0,x)dx <= 0.26m_1. So

    int_p^infinity(u*-T)P_{J_0}(0,x)dx <= a-0.14m_1-Delta_1+C(K_0B)^{-1/2}h+CB^{3/2}K_0F^{-1/2}h.
Put c_* = c_1/4 (so c_9 = c_{10}/4 in (ii.3)), choose K_0(B), then F(B,K_0) so large that each of the last two terms is <= (c_1/8)h. If m_1 <= h/4, the sum is <= (c_1/4-c_1+c_1/4)h = -(c_1/2)h; if m_1 > h/4, it is <= (c_1/4-0.035+c_1/4)h <= -(c_1/2)h, since c_1 <= 0.03. Moreover kap int_p^infinity u*P_{J_0}(0,x)dx <= C kap Fh <= (c_1/4)h for small kap. As f* <= (1+kap)u*, I_R(p,l_L) <= -(c_1/4)h.
*Other q.* For q <= l_L, J = (-q,p): P_J(0,x) = rr(x)P_{J_0}(0,x), rr(x) = (q(x+l_L)/(l_L(x+q)))^{1/2} decreases in x, rr(x) = rr(p)(1-vt(x)), 0 <= vt(x) <= C(x-p). As f*-T >= -T,

    I_R(p,q) <= rr(p)(I_R(p,l_L)+int_p^{l_R}T vt P_{J_0}(0,x)dx) <= rr(p)(-(c_1/4)h+C(Fh)^2) < 0  for small h.

This proves Lemma 10 (order of the constants: A, then C_A, K', C_7, C_8; B(A); c_1, c_* = c_1/4; K_0; F; kap(A)). QED

**5.9 End of the proof of Proposition P.** For p = l_R and all q in (0,l_L]: I_R(l_R,q) <= 2int_{l_R}^infinity u_S*(x)P_{(-q,l_R)}(0,x)dx <= C_4h_R by T4(a), and the same on the left. By reflection let h_R <= h_L; h_L > 0 by (5.6). Let c(1) be the constant of Lemma 10 for A = 1 and A := max(1,2C_4/c(1)).
If h_R <= h_L/A: the mirror image of Lemma 10 (constant 1) gives q with I_L(l_R,q) <= -c(1)h_L, and (5.4) with p = l_R gives M <= T(0)+C_4h_R-c(1)h_L <= 1/2.
If h_R > h_L/A: Lemma 10 with the constant A gives p with I_R(p,q') <= 0 for all q'; its mirror image gives q with I_L(p',q) <= 0 for all p'. By (5.4) M <= T(0) <= 1/2.
Both contradict M > 1/2. So Proposition P holds, if kap_1 is smaller than kap(1), kap(A) and the absolute bounds needed in Steps 0 to 2. QED

**5.10 Corollary (pieces at infinity).** *Let kap <= kap_1, S a finite union, m_+, m_- >= 0, |S|+m_++m_- = 1; f >= 0 bounded, usc, f = 0 off S, f <= (1+kap)u_S, 0 <= s_+ <= (1+kap)m_+/2, 0 <= s_- <= (1+kap)m_-/2. Let f attain its supremum at 0, sup f >= s_+, s_-, and let (B2) be true for y in J, J in (-2,2), where now f*_J(x) = max(s_+, sup_{x'>=x}f) to the right of J and = max(s_-, sup_{x'<=x}f) to the left of J. Then sup f <= 1/2.*
Proof. For large Y put S_Y = S u (Y,Y+m_+) u (-Y-m_-,-Y), f_Y = f on S, f_Y = min(s_+,(1+kap)u_{(Y,Y+m_+)}) on the right interval, the same on the left. Then |S_Y| = 1, f_Y <= (1+kap)u_{S_Y}, sup f_Y = f(0), and sup_{x'>=x}f_Y = f*_J(x) for J < x < Y. So f_Y satisfies (B2) for y in J in (-2,2) with an additional error eps_Y <= C/Y on the right side. In the proof of Proposition P (B2) was used only for intervals J in J' in (-1,1) and points y in J: at y = 0 in (5.4), and in (5.5). The error adds eps_Y to M and Ceps_Y to the costs. The numbers l_R, l_L, h_R, h_L do not depend on Y. If m_+ = m_- = 0 there is no error. If m_++m_- > 0, then h_R+h_L > 0, and all inequalities by which M > 1/2 was refuted hold with a positive margin that depends only on l_R, l_L, h_R, h_L (in 5.9 the margin is c(1)h_L/2 in the first case; in the second case it is -I_R(p,q) or -I_L(p,q) > 0, and p, q are bounded below by (h_R)^{1/4}, (h_L)^{1/4} or 1/4). For Y -> infinity we get a contradiction to f(0) > 1/2. QED

## 6. Theorem 12

**6.1 Set-up for both statements.** *Let 0 <= kap <= kap_1 and t_k -> infinity. Let S_k, Sigma_k be measurable, |S_k| = |Sigma_k| = 1, |hull Sigma_k| <= 1+kap, F_k in PW_{t_kSigma_k}, int_{R\S_k}|F_k|^2 <= 1, ||F_k||_2 <= e^{C_1t_k}. Then limsup_k (1/t_k)log sup_{S_k}|F_k| <= pi/2.*                                        (6.1)
Proof. We prove it with sup over R instead of S_k. Translate the spectrum: hull Sigma_k in [-(1+kap)/2,(1+kap)/2]. v_k := (1/t_k)log|F_k| is <= C_1'+pi(1+kap)|y|. Pass to a subsequence so that sup_R v_k -> pi M_0, and suppose M_0 > 0. Choose x_k with v_k(x_k) -> pi M_0 and translate: x_k = 0. For a further subsequence: 1_{S_k} -> theta weakly*, v_k -> v in L^1_loc(C) and L^1_loc(R) (Lemma 6), the limits m_+(R) = lim_k|S_k cap (R,infinity)|, m_-(R) = lim_k|S_k cap (-infinity,-R)| and s_+(R) = lim_k sup_{x>R}v_k^+/pi, s_-(R) exist for R = 1,2,...; all four decrease in R; m_+, m_-, s_+, s_- denote their limits for R -> infinity. Put f = v^+/pi on R. Then f is usc, f(0) = M_0 = sup f, and as in Lemma 7 f = 0 a.e. on {theta < 1}. For every R, |{|x| <= R, f > 0}| <= int_{-R}^R theta = 1-m_+(R)-m_-(R) <= 1-m_+-m_-.

*(a) s_+ <= (1+kap)m_+/2, s_- <= (1+kap)m_-/2.* Choose R_j -> infinity, k_j -> infinity, x_j > R_j with v_{k_j}(x_j) -> pi s_+. For the functions translated by x_j we get (subsequence) limits v', theta', v'(0) >= pi s_+, v' <= C+pi(1+kap)|y|, |{v' > 0} cap R| <= int theta' <= m_+ (since |S_{k_j} cap (R,infinity)| -> at most m_+(R) for every fixed R). Let eta > 0, R' large, G a finite union of open intervals, G containing {|x| <= R', v' >= eta} (compact), |G| <= m_++eta. (F3) gives v'(0) <= pi(1+kap)u_G(0)+eta+C P_0(|X_{tau_G}| > R'), and by T2 the last term is <= C/R'. So pi s_+ <= pi(1+kap)(m_++eta)/2+eta+C/R'. Let R' -> infinity, eta -> 0.

*(b)* Let 0 < eta < 1, R >= 4 large, G a finite union of open intervals that contains {|x| <= 2R, f >= eta}, |G| <= 1-m_+-m_-+eta. As in (a), for |x| <= R: f(x) <= (1+kap)u_G(x)+eta+C/R <= (1+kap)u_G(x)+2eta.                       (6.2)

*(c) (B2) in the limit.* Let J be an interval in (-2,2), y in J. For x to the right of J let f*_J(x) = max(s_+(R), sup_{x<=x'<=R}f), similarly on the left. *Then f(y) <= u_J(y)+E_y f*_J(X_{tau_J}).* Proof. Let Psi be a step function off J (finitely many steps in [-R,R], constant = s_+(R)+eta for x > R and = s_-(R)+eta for x < -R), nonincreasing to the right of J, nondecreasing to the left, with Psi >= eta+sup of f*_J over the closed step. By Hartogs' lemma v_k <= pi Psi on [-R,R]\J for large k, and also v_k <= pi Psi for |x| > R. The weight w_k = 0 on J, w_k = exp(-2 pi t_kPsi) off J is monotone on both sides of y. int|F_k|^2w_k <= 2R + |S_k| + int_{R\S_k}|F_k|^2 <= 2R+2. By the transplantation theorem |F_k(y)|^2 <= (2R+2)K_k, where K_k is the best constant in |g(y)|^2 <= K int|g|^2w_k for g in PW_{[-t_k/2,t_k/2]} (|Sigma_k| = 1). Let g_k be extremal, int|g_k|^2w_k = 1. Since w_k >= e^{-Ct_k} off J, (N) gives ||g_k||^2 <= e^{C't_k}; so (1/t_k)log|g_k| has (subsequence) a subharmonic limit w <= C+pi|y|, and w <= pi Psi+0 on R\J up to the finitely many jumps (1.2(a) on each step). (F3) gives w(y) <= pi u_J(y)+pi E_yPsi(X_{tau_J}). So limsup v_k(y) <= pi u_J(y)+pi E_yPsi(X_{tau_J}) for every y in J; by Lemma 6 v is <= the right side a.e. on J, and then everywhere on J, because v(y) <= limsup v(x) for x -> y outside a null set of R (v subharmonic, such sets are not thin at y). Let the steps be refined and eta -> 0. QED

*(d) End.* Let f_1 = (f-2eta)^+ on [-R,R], f_1 = 0 elsewhere. By (b) f_1 = 0 off G, f_1 <= (1+kap)u_G. The numbers s_+' = (s_+(R)-2eta)^+, s_-' = (s_-(R)-2eta)^+ are <= (1+kap)m_+/2, (1+kap)m_-/2 for large R, by (a). By (c), f_1 satisfies (B2) with s_+', s_-' (subtract 2eta). f_1 attains its supremum at 0. The total mass |G|+m_++m_- is <= 1+eta. So Corollary 5.10 (after scaling, and after adding small intervals to G if the mass is smaller) gives M_0-2eta <= (1+eta)/2. eta -> 0: M_0 <= 1/2. QED

**6.2 Proof of Theorem 12.** kap_1 is the constant of Proposition P.
*First statement.* By scaling let |S| = |Sigma| = 1, |hull Sigma| <= 1+kap_1, A = A(S,Sigma) > 0. Take F_k from 1.1. By 1.2 and 1.1 (1/t_k)log sup_S|F_k| -> pi A, so (6.1) (with S_k = S, Sigma_k = Sigma) gives A <= 1/2 = |S||Sigma|/2. The roles can be exchanged, since A(S,Sigma) = A(Sigma,S).
*Second statement* (even with kap_1 instead of kap_1/2). If it is false for some eps, there are measurable S_k, Sigma_k, |hull Sigma_k| <= (1+kap_1)|Sigma_k|, C(S_k,Sigma_k) >= k e^{(pi+eps)|S_k||Sigma_k|}. By scaling |S_k| = 1, and we write t_kSigma_k with |Sigma_k| = 1 instead of Sigma_k. By (N) t_k -> infinity. As delta <= 2/C, there are F_k in PW_{t_kSigma_k}, int_{R\S_k}|F_k|^2 = 1, ||F_k||^2 >= (k/2)e^{(pi+eps)t_k}, and ||F_k||^2 <= e^{Ct_k} by (N). Then sup_{S_k}|F_k|^2 >= ||F_k||^2-1, so limsup (1/t_k)log sup_{S_k}|F_k| >= (pi+eps)/2. This contradicts (6.1). QED   **Theorem 12: PROVED (level 1).**

## 7. Proposition 13(b)

Hypothesis (H): A(S,Sigma) <= |S||Sigma|/2 for all pairs of finite unions. Suppose the conclusion is false for some K, eps in (0,1). As in 6.2 we get t_k -> infinity, measurable S_k, Sigma_k, |S_k| = |Sigma_k| = 1, Sigma_k contained in K intervals of length <= K, F_k in PW_{t_kSigma_k}, int_{R\S_k}|F_k|^2 = 1, ||F_k||_2 <= e^{C_1t_k}, and (after a translation) |F_k(0)|^2 >= e^{(pi+eps/2)t_k}. For a subsequence the K intervals form P <= K clusters with hulls of length <= L and mutual distances D_k -> infinity; F_{k,i} = the part of F_k in the i-th cluster, c_{k,i} = its centre. Fix i with |F_{k,i}(0)| >= |F_k(0)|/P for infinitely many k; c_k := c_{k,i}. Let 0 < eta < 1/10.

**7.1 Few windows.** *There are R, k_0 (depending on eta) such that |F_k(y)| >= e^{eta t_k}, k >= k_0, implies |S_k cap (y-R,y+R)| >= c_eta := eta/(8 pi L).* Proof. If not, there are k_j -> infinity and y_j with |F_{k_j}(y_j)| >= e^{eta t}, |S_{k_j} cap (y_j-j,y_j+j)| < c_eta. For some i' (subsequence) |F_{k_j,i'}(y_j)| >= e^{eta t}/P. By Lemma 8 (after translation by y_j; if P = 1 by the last sentence of Lemma 7) the limit v' of (1/t)log|F_{k_j,i'}(.+y_j)e(-tc.)| satisfies v'(0) >= eta, |{v' > 0} cap R| <= int theta' <= c_eta, v' <= C+pi L|y|. As in part (a) of 6.1, v'(0) <= eta/4+C/R'+pi L(2c_eta)/2 < eta for large R', a contradiction.
Let (y_j-R,y_j+R) be a maximal disjoint family with |F_k(y_j)| >= e^{eta t_k}; it has at most 1/c_eta members, and W_k = union of the (y_j-2R,y_j+2R) contains {|F_k| >= e^{eta t_k}}, in particular 0. Put f_k = F_k1_{W_k}. Then

    ||F_k-f_k||_2^2 <= int_{S_k\W_k}|F_k|^2+int_{R\S_k}|F_k|^2 <= e^{2 eta t_k}+1.                                   (7.1)

For a subsequence W_k splits into a constant number of clusters W^1 (which contains 0), W^2, ... with bounded hulls and mutual distances -> infinity. f_{k,1} := F_k1_{W^1}.

**7.2 The Fourier side.** Psi_k(xi) := (f_k)^(t_kxi) is a function whose spectrum lies in -t_kW_k, that is in finitely many clusters with bounded hulls and distances -> infinity. Since F_k^ = 0 off t_kSigma_k, (7.1) gives int_{R\Sigma_k}|Psi_k|^2 dxi <= (e^{2 eta t_k}+1)/t_k. So Lemma 8, with the roles of space and frequency exchanged (Sigma_k instead of S_k), applies to e^{-eta t_k}Psi_k/2, also after the translation by c_k: for a subsequence 1_{Sigma_k-c_k} -> theta_1 weakly*, and

    h := lim (1/t_k)log|(f_{k,1})^(t_k(c_k+.))| <= eta   a.e. on {theta_1 < 1}.                                      (7.2)

**7.3 The new function.** As in Lemma 8(a) choose Q = Q_k with Q^ = 1 on t_k(c_k+[-L-1/2,L+1/2]), Q^ = 0 outside t_k(c_k+[-L-1,L+1]), 0 <= Q^ <= 1, int|Q| <= Ct_k, int_{|u|>C_5}|Q| <= e^{-2C_1t_k}. For large k F_{k,i} = F_k*Q. Let f' = f_{k,1}*Q. Then f' is in PW_{t_k(c_k+[-L-1,L+1])} and |f'^| <= |(f_{k,1})^|. Let [-R_5,R_5] contain W^1+[-C_5,C_5] for all k.
*Comparison.* F_{k,i}-f' = (F_k1_{R\W^1})*Q; |F_k| < e^{eta t_k} off W_k, and the other clusters W^2,... are far away. So |F_{k,i}-f'| <= Ct_ke^{eta t_k}+1 on [-R_5,R_5]; and int_{|x|>R_5}|f'|^2 <= (||F_k||_2 int_{|u|>C_5}|Q|)^2 <= 1.
*Space side.* Let v_i = lim(1/t_k)log|F_{k,i}(.)e(-t_kc_k.)| (subsequence). By Lemma 8 v_i <= 0 a.e. on {theta < 1}, so E = {|x| <= R_5, v_i >= eta} is compact with |E| <= 1. Let S be a finite union with E in int S, |S| <= 1+eta. By Hartogs' lemma |F_{k,i}| <= e^{2 eta t_k} on [-R_5,R_5]\S. Hence int_{R\S}|f'|^2 <= e^{5 eta t_k} for large k.
*Frequency side.* By (7.2) {|xi| <= L+1, h >= 2eta} is compact of measure <= int theta_1 <= 1; let Sigma' be a finite union that contains it in its interior, |Sigma'| <= 1+eta. By Hartogs' lemma |f'^(t_k(c_k+xi))| <= e^{3 eta t_k} for |xi| <= L+1, xi not in Sigma'. Let F'' be the function with F''^ = f'^ 1_{t_k(c_k+Sigma')}. Then ||F''-f'||_2 <= e^{4 eta t_k}, and sup|F''-f'| <= e^{5 eta t_k} for large k.
*Conclusion.* F'' is in PW_{t_k(c_k+Sigma')}, int_{R\S}|F''|^2 <= e^{9 eta t_k}, |F''(0)| >= |F_{k,i}(0)|-e^{6 eta t_k} >= e^{(pi/2+eps/5)t_k} (0 is in W^1, eta < eps/100). As |F''(0)|^2 <= Ct_k||F''||^2, we get 2 pi A(S,Sigma') >= pi+2eps/5-9eta. By (H) 2 pi A(S,Sigma') <= pi(1+eta)^2. For eta small compared with eps this is a contradiction. QED   **Proposition 13(b): PROVED (level 1).**

**7.4 Remark (localised form).** The proof gives more. *Let Cl be a class of pairs and suppose that the uniform estimate fails for pairs (S_k,Sigma_k) with |S_k| = |Sigma_k| = 1, Sigma_k in K intervals of length <= K, for some eps > 0. Then for every small eta there are finite unions S, Sigma' with |S|,|Sigma'| <= 1+eta, 2 pi A(S,Sigma') >= pi+eps/3, and Sigma'+c_k in the eta-neighbourhood of hull(K_{k,i}), where K_{k,i} is one of the clusters of the K intervals; moreover |Sigma'\(Sigma_k-c_k)| <= 2eta for infinitely many k.* (For the last statement choose Sigma' so that |Sigma'\{theta_1 = 1}| <= eta; on {theta_1 = 1} the sets Sigma_k-c_k have asymptotically full measure.)

## 8. Corollary 14 at level 1: reduction to one missing step (the step is proved at level 2 in section 10)

**8.1 The missing step.** (ST) *For all q_0 in (0,1/2] and g_0 > 0 there is c = c(q_0,g_0) > 0 such that 2A(S,J_1 u J_2) <= (1-c)|S|(|J_1|+|J_2|) for all finite unions S and all intervals J_1, J_2 with |J_2| >= q_0(|J_1|+|J_2|), |J_2| <= |J_1|, dist(J_1,J_2) >= g_0(|J_1|+|J_2|).*
The Main Theorem gives this only with c = 0. By Theorem 15 (N = 2) 2A(S,J_1 u J_2) <= |S|(|J_1|+|J_2|sbar/g), g = dist(J_1,J_2), sbar = (|J_1|+|J_2|)/2; so (ST) is true if g_0 > 1/2, with c = q_0(1-1/(2g_0)).

**8.2 (ST) implies Corollary 14.** Put g_0 = kap_1/4, c = c(q_0,g_0), kap = min(kap_1/4, q_0/2, c/2). Suppose the uniform estimate fails for some eps. By scaling |S_k| = |Sigma_k| = 1, Sigma_k in J_1^k u J_2^k. By 7.4 (K = 2) there are for every small eta finite unions S, Sigma' of measure <= 1+eta with 2 pi A(S,Sigma') >= pi+eps/3, and Sigma' lies in the eta-neighbourhood of (a translate of) J_1^k u J_2^k, or of one of the two intervals if their distance tends to infinity.
(a) Distance -> infinity: Sigma' is in an interval of length <= (1+kap)(1-q_0)+2eta < 1-eta, so 2A(S,Sigma') < 1 by the theorem for one interval. Contradiction.
(b) Limit distance g <= kap_1/4: adding pieces of the neighbourhood we may assume |Sigma'| >= 1; |hull Sigma'| <= 1+kap+g+2eta <= (1+kap_1)|Sigma'|; Theorem 12 gives 2A(S,Sigma') <= (1+eta)^2. Contradiction for small eta.
(c) Limit distance g > kap_1/4: by monotonicity and (ST) for the eta-neighbourhoods of J_1^k, J_2^k: 2A(S,Sigma') <= (1-c)(1+eta)(1+kap+4eta) < 1 for small eta. Contradiction.

**8.3 What is proved without (ST)** (level 1). *The statement of Corollary 14 holds, with kap = kap_1/4 and without a condition on q_0, if dist(J_1,J_2) <= (kap_1/4)|Sigma|; and it holds, with kap = min(q_0/2, q_0(1-1/(2g_0))/2), if dist(J_1,J_2) >= g_0(|J_1|+|J_2|), g_0 > 1/2.* What is missing is (ST) for kap_1/4 <= g/(|J_1|+|J_2|) <= 1/2.
Attempts for (ST): (1) first order conditions at a hypothetical extremal pair (all derivatives with respect to the end points of Sigma equal |S|/2) are consistent, so the Main Theorem alone gives no formal contradiction; (2) a proof that sup_S A(S,J_1 u J_2) decreases strictly in the gap would be enough, I have none; (3) the sharper form of section 2, w <= pi E int(sbar 1_S-g 1_T)ds with the Cauchy process stopped outside S u T, gives strict inequality for |J_1| = |J_2| down to about g = 0.06 sbar (heuristic numerics), but not down to kap_1.
(At this point level 2 was requested; see section 10.)

## 9. Numerical checks (folder EX/n131_E2_blind_code), and what is used from outside

* `u1.py`: u_G for finite unions by a Chebyshev method. (a) For S = an interval A(S,Sigma) = |S|m(Sigma) (one-interval theorem with the roles exchanged); for 3000 random Sigma with 2 to 5 components 2m(Sigma)/(right side of Theorem 15 for |S| = 1) is at most 0.998. (b) T4(b): 400 random configurations, the quotient (integral)/(outer measure) is at most 0.2484 (bound 1/4).
* `lemma10.py`: Lemma 10 with kap = 0, f = u_S: 600 random sets S; there is always a cut p with I_R(p,l_L) <= -0.45 h_R.
* Used from outside: (N); the one-interval theorem; (F1)-(F4); Theorem 4 of round 3 (only in 6.1(c)); the Turan-Nazarov lemma (only in Lemma 8); Hartogs' lemma and compactness of subharmonic functions; Beurling's estimate; standard facts on the Cauchy process. The Main Theorem is used only in section 8 (as motivation for (ST)).
* Level 2 (section 10): the facts T3, T7, K4, K5, K6 and (K7) of the level 2 file. Programs: `k7.py` and `level2_check2.py`, `level2_check4.py` (test of (K7)), `level2_check3.py` (loss bound of Lemma 12; Theorem 18 for q = 1/2), `expo.py`, `testC.py`, `searchC.py` (numerical exponents A(S,Sigma)).

## 10. LEVEL 2: proof of (ST) and end of the proof of Corollary 14

**10.0 Inputs.** `EX/blind_inputs/n131_E2_cor14_level2.md` (md5 e2fa6973...) and `EX/blind_inputs/n131_E1_main_level2.md` (md5 9838918e...). Used as facts from the second file: T3, T7, K4, K5, K6 and the final numerical statement K7 (quoted in 10.6). Not used: T2 and K1; own proofs of what is needed from them are given here, in a form that is linear in the data and therefore stable. Notation: |S| = |Sigma| = 1, Sigma = Sigma_1 u Sigma_2 with gap k, sigma_1 = 1-q >= sigma_2 = q, B = 1+k, d = 1-2m(S), n = max_{Sigma_2}u_Sigma, H(S) = min_I(|I|n+B max_{S\I}u_S).

**10.1 Lemma 11 (vertical second differences).** *Let v be continuous and subharmonic in C and e_v(x,y) = max(0, 2v(x)-v(x+iy)-v(x-iy)). Then int_K e_v(x,y)dx = o(y) (y -> 0+) for every compact K in R.*
Proof. Near K v = h + int log|.-zeta|dmu(zeta), h harmonic, mu >= 0 finite. h contributes O(y^2). For zeta = xi+i eta let Q(x) = log|x+iy-zeta|+log|x-iy-zeta|-2log|x-zeta|. If eta = 0, Q >= 0. If eta is not 0: int_R|Q|dx <= C min(y, y^2/|eta|). (For y <= |eta|/2 use |d^2/ds^2 log|x-xi+is|| <= 1/((x-xi)^2+s^2); otherwise int|log|x+ia|-log|x+ib||dx = pi||a|-|b||.) So int_K e_v dx <= O(y^2)+C y int_{eta not 0} min(1,y/|eta|)dmu(zeta) = o(y) by dominated convergence. QED

**10.2 Theorem 18 (two intervals, any gap).** *Let Sigma = Sigma_1 u Sigma_2 be two disjoint intervals of lengths sigma_1 >= sigma_2 and S a finite union. If A_eta(Sigma,S) <= H for all eta in Sigma_2, then*

    A(S,Sigma) <= sigma_1 m(S) + H/2.                                                              (10.1)

*In particular A(S,Sigma) <= 2 sigma_1 m(S); for sigma_1 = sigma_2 this is A(S,Sigma) <= |Sigma| m(S).*
Proof. We may assume A = A(S,Sigma) > 0 and that Sigma_1 = [l_1,r_1] is to the left of Sigma_2 = [l_2,r_2] (complex conjugation). Take F_k, V, v_1, v_2 from section 1, regularised as in 1.3 (S stands for S_r), w = max(v_1,v_2). By (1.2), applied to F = F_1+F_2, each of V, v_1, v_2 is <= the maximum of the other two on C. So at every z the maximum M(z) of the three numbers is attained at least twice; M = max(v_1,v_2), V <= w on R.
*Step 1.* For x real, y > 0, z = x+iy, z' = x-iy put

    k(z) = max{V(z)+v_1(z'), V(z')+v_2(z)},   J(z) = max_j (v_j(z)+v_j(z')).

*Claim: k(z) >= min{J(z), (V(z)+V(z')+J(z))/2}.* Case 1: V(z) = M(z) and v_1(z') = M(z'), or V(z') = M(z') and v_2(z) = M(z): then k(z) >= M(z)+M(z') >= J(z). Case 2: V(z) < M(z) and V(z') < M(z'): then v_1 = v_2 = M at z and at z', so k(z) >= (V(z)+M(z')+V(z')+M(z))/2, and J(z) = M(z)+M(z'). Case 3 (the rest): if V(z) < M(z), then V(z') = M(z') and v_2(z) = M(z), which is Case 1. So V(z) = M(z), v_1(z') < M(z'), hence V(z') = v_2(z') = M(z'), and v_2(z) < M(z), hence V(z) = v_1(z). So k(z) = max{v_1(z)+v_1(z'), v_2(z')+v_2(z)} = J(z).
(If v_1 or v_2 is -infinity, then V = w is the other one and the claim is trivial.)
*Step 2.* By Lemma 11 and V <= w on R: k(z) >= V(x)+w(x)-e(x,y), e = e_V+e_{v_1}+e_{v_2}, int_K e dx = o(y). By (1.3), used for V (spectrum [l_1,r_2]), v_1, v_2,

    V(z)+v_1(z') <= P_y(V+v_1)(x)+2pi(r_1-l_1)y,    V(z')+v_2(z) <= P_y(V+v_2)(x)+2pi(r_2-l_2)y,

so k(z) <= P_y(V+w)(x)+2 pi sigma_1 y. Hence **(P_y-1)(V+w) >= -2 pi sigma_1 y weakly on R**, that is int (V+w)Lam chi dx <= 2 pi sigma_1 int chi dx for 0 <= chi in C_c^infinity(R).
*Step 3.* So Q(z) = P_{|y|}(V+w)(x)+2 pi sigma_1|y| is subharmonic in C (as in 1.4). Q <= C+2 pi sigma_1|y|, and on R\S Q = V+w <= w^+, since V <= 0 there. (F3) gives

    V(x)+w(x) <= 2 pi sigma_1 u_S(x)+E_x w^+(X_{tau_S})   for x in S.                                  (10.2)

*Step 4.* Let V(x_0) = max_S V >= pi A (1.2(c)). As w >= V, 2 pi A <= V(x_0)+w(x_0) <= 2 pi sigma_1 m(S)+sup_{R\S}w^+. If x is not in S and w(x) > 0, then V(x) <= 0 < w(x), so v_1(x) = v_2(x) = w(x). So sup_{R\S}w^+ <= sup_R v_2^+. *v_2 <= pi H on R:* let G_k(eta) = conj((F_k1_S)^(t_k eta)) (S not regularised). G_k is in PW_{t_kS}, and (F_k1_S)^ = -(F_k1_{R\S})^ off t_kSigma, so int_{R\Sigma}|G_k|^2 <= 1/t_k. So |G_k|^2 <= C e^{2 pi t_k(H+eps)}/t_k on Sigma_2 (H >= 0 always), ||F_{k,2}||_2 <= (t_k int_{Sigma_2}|G_k|^2)^{1/2}+1, sup|F_{k,2}| <= (t_k sigma_2)^{1/2}||F_{k,2}||_2, and the regularisation keeps constant upper bounds. So 2 pi A <= 2 pi sigma_1 m(S_r)+pi H; r -> 0 (F4) gives (10.1). For the last statement: ||F_{k,2}||_2 <= ||F_k||_2, so v_2 <= pi A, and we may put A in place of H. QED

**10.3 Corollary 19.** *If |S| = |Sigma| = 1, then A(S,Sigma) <= 1/2 - (q/2)(1-1/(4k)) - (2-3q)d/4.*
Proof. In (10.2) w^+ = v_2^+ on R\S. By section 2 with N = 2 (beta_2 = 0, (I_1), 2.5, 2.6): v_2 <= pi q u_{R_2}+eps, |R_2| <= |S_r|(1+1/(2k)) (sbar = 1/2, g_2 = k). By (F2) E_x u_{R_2}(X_{tau_S}) = u_{R_2}(x)-u_S(x). So 2 pi A <= 2 pi(1-q)u_S(x_0)+pi q(u_{R_2}-u_S)(x_0)+eps <= pi(2-3q)m(S_r)+pi q|R_2|/2+eps. Let eps, r -> 0 and insert m(S) = (1-d)/2. QED

So A <= 1/2-d/8 for k >= 1/4, and, for every d_0 in (0,1),

    A(S,Sigma) <= 1/2-d_0/16   if d >= d_0 and k >= 1/(4+d_0).                                        (10.4)

(Indeed (q/2)(1/(4k)-1) <= d_0/16 and (2-3q)d/4 >= d_0/8.)

**10.4 Small d.** Let Pi in (0,1/2] x (0,1] be compact, u_S(x_0) = m(S), g(y) = total length of the gaps of S between x_0 and y. For 0 < D <= 1/10 let I be the hull of the components of S with g < D. Then |I| <= 1+2D, and by K5 d >= 8D u_S(y)^2 for y in S\I. So T7 gives

    A_eta(Sigma,S) <= (1+2D)u_Sigma(eta)+B(d/(8D))^{1/2}   for eta in Sigma, 0 < D <= 1/10.               (10.5)

By (5.1), applied to Sigma (closing the gap, g > 0 there), u_Sigma < 1/2; m(Sigma) is continuous in (q,k) by (F4). So m(Sigma) <= 1/2-c_1 on Pi, c_1 = c_1(Pi) > 0. With D = min(c_1/4,1/10) and d_0 = d_0(Pi) so small that 2(d_0/(8D))^{1/2} <= c_1/4: *A(S,Sigma) <= 1/2-c_1/2 if (q,k) in Pi and d <= d_0.*

**10.5 Lemma 12 (q much larger than k).** *Let r := q/k >= 10^6 and d <= 1.01k. (a) If q < 1/10, then A(S,Sigma) <= 1/2-min(.0098, .04q/log(37.5r+50)). (b) If q >= 1/10, then A(S,Sigma) <= 1/2-min(.002, .02/log(21.8r)).*
Put Sigma_1 = (0,1-q), gap (1-q,1-q+k), Sigma_2 = (1-q+k,B), U = u_{(0,B)}, s = eta-(1-q); U^2 = (1-q+s)(q+k-s). K = [1-q,1-q+k] is the gap. U-u_Sigma = E[U(X_{T_K}); T_K < tau_{(0,B)}] on Sigma, and U >= (q(1-q))^{1/2} on K.
*(a)* U decreases for s >= 0 (2q+k < 1). In (10.5) let D = .2r^{-1/3}; since k = q/r and u_Sigma <= U <= (B(q+k))^{1/2} on Sigma_2: A_eta <= u_Sigma(eta)+e_0 on Sigma_2, e_0 = 1.2 q^{1/2}r^{-1/3}. T3 of 5.3 with Q = {0 <= s <= q/4}, dist(Q,R\(0,B)) = .75q+k gives for s <= q/4

    U-u_Sigma >= (q(1-q))^{1/2} log 3/log(50(.75q+k)/k) >= 1.042 q^{1/2}/L,   L = log(37.5r+50).

For s <= q/8: U(s)^2-U(q/4)^2 = (q/4-s)(1-2q-k+s+q/4) >= .103q, so U(s)-U(q/4) >= .0515q^{1/2}. Hence the monotone majorant l(s) = e_0+sup{u_Sigma: distance >= max(s,k)} on 0 < s < q+k (l = 0 on the rest of R\Sigma_1) satisfies U-l >= q^{1/2}min(1.042/L,.0515)-e_0 for s <= q/8 and U-l >= -e_0 for s <= q+k. The transplantation bound T3 of the level 2 file gives for xi in Sigma_1

    A_xi <= u_{Sigma_1}(xi)+E_xi l(X_tau) = U(xi)-E_xi[(U-l)(X_tau); 0 < s < q+k].

The density of X_tau in s is s^{-1/2}h(s), h(s) = (1/pi)((1-q-xi)xi/(1-q+s))^{1/2}/(1-q-xi+s), decreasing. So the last expectation is >= 2q h(q/8)[.3535 min(1.042/L,.0515)-1.2002r^{-1/3}] >= 2q h(q/8)(.1/L) (r = 10^6: .0182-.0120 >= .0058; for larger r the left side divided by 1/L increases). For |xi-B/2| <= 1/10 h(q/8) >= .22, so A_xi <= B/2-.044q/L <= 1/2-.04q/L (k/2 = q/(2r)). For |xi-B/2| > 1/10 A_xi <= U(xi) <= .4902. On Sigma_2 A_eta <= U+e_0 <= .34. This is (a).

*(b)* Now k <= 5*10^{-7}. (10.5) with D = .32k^{1/3} gives A <= m(Sigma)+BD+B(1.01k/(8D))^{1/2} <= m(Sigma)+.949k^{1/3} <= m(Sigma)+.7535r^{-1/3} (k = q/r <= .5/r). For w in K, as in the proof of T3 in 5.3, G_{(0,B)}(x,w) <= (1/pi)log(2+4(q+k)/|x-w|), so the mean of G_{(0,B)}(x,.) over K is <= (1/pi)(log((8q+10k)/k)+1) <= (1/pi)log(21.8r), and P_xi(T_K < tau_{(0,B)}) >= pi min_K G_{(0,B)}(xi,.)/log(21.8r). With x = (2xi-B)/B, y = (2w-B)/B in [-k,.8+k]: pi G = arcosh((1-xy)/|x-y|) >= .558 for |x| <= 1/5 (the minimum is at x = -1/5, y = .8). As U >= .3 on K: u_Sigma <= B/2-.1674/log(21.8r) for |x| <= 1/5, and u_Sigma <= U <= .48991 for |x| > 1/5. So A <= max{1/2+k/2-.1674/log(21.8r), .48991}+.7535r^{-1/3}. At r = 10^6 .1674/log(21.8r) = .00990, .7535r^{-1/3} = .00754, and r^{-1/3}log(21.8r) decreases. This gives (b). QED

**10.6 The remaining region, one numerical fact.** Let a_0 = (1-q)/2, omega(phi) = (2/pi)arctan(((q+k)/(1+k))^{1/2}cot(phi/2)), H_N = min_{0<phi<pi}(1/2-a_0 sin phi)/omega(phi), a(D) as in the level 2 file, M(d) = max{H_N, q+(1-q)d}. For c >= 0, D > 0 put lambda_c(D) = (M(d)-Cc-(1+D)n)/B (C = C(Pi) below), and

    R_1 = max_{D>=1/5} 2 lambda_c(D)^+ a(D-1/10),     R_5 = max_{D>0} 8 min(D/2,1/10)(lambda_c(D)^+)^2,
    R_2 = 2(1-2.6d-20d^2) max min{lambda_c(D_1)^+a(D_1-.24)+lambda_c(D_2)^+a(D_2-D_1-.24), lambda_c(D_1)^+a(D_2-.48)},

the last maximum over .24 <= D_1 <= D_2-.24 <= 2.76 with lambda_c(D_2) >= 0 (R_2 = 0 if there is no such pair). They are continuous in (q,k,d,c).

**(K7)** *For c = 0, 0 < k <= 1/4, 0 < q <= min(1/2,10^6k), 0 < d <= k/(1+k): d < max(R_1,R_5) if k >= 1/20, and d < max(R_1,R_2,R_5) if k < 1/20.*

This is the final statement K7 of the level 2 file (there verified with ball arithmetic, with bounds for n and H_N; the R_i decrease in n and increase in H_N). I use it as a fact. My own test (`k7.py`, 11383 grid points and 6000 random points, 10^{-9} <= k <= 1/4) gives max(R_i)/d >= 1.072 everywhere; this is a test, not a proof. *A point to check in the ball arithmetic:* in the one level bound D must be >= 1/5 (for 1/10 < D < 1/5 both r and l can be < 1/10, and K4 cannot be used). In my test the best D for 1/20 <= k <= 1/4 is always >= .245, so this costs nothing.

*Lemma 13.* Let (q,k) in Pi, k <= 1/4, 0 < c <= 1/8 and A(S,Sigma) > 1/2-c. Then d < (k+2c)/B, d >= R_1 and d >= R_5 (with this c), and d >= R_2 if d <= 1/21.
Proof. (i) A(S,Sigma) <= A(S,hull Sigma) <= B m(S) = B(1-d)/2, so d < (k+2c)/B.
(ii) T7 gives A_eta(Sigma,S) <= H(S) on Sigma_2. So (10.1) gives 1-2c < (1-q)(1-d)+H(S), that is **H(S) > q+(1-q)d-2c**.
(iii) Let Sigma_1 = (-a_0,a_0) after a translation, Sigma_2 on the right, xi = a_0 cos phi. T3 of the level 2 file with l = H(S) on the gap and on Sigma_2, l = 0 elsewhere, gives A_xi <= a_0 sin phi+H(S)omega(phi), because omega(phi) is the probability that X leaves Sigma_1 into (a_0,a_0+k+q). Choose phi_1 in (pi/2,pi) with (sin phi_1+omega(phi_1))/2 <= 3/8 for all (q,k) in Pi and let omega_1 = min_Pi omega(phi_1) > 0. If H(S) <= H_N-c/omega_1, then A_xi <= 1/2-c for phi <= phi_1 (definition of H_N; omega decreases), A_xi <= 3/8 for phi >= phi_1 (H_N <= 1/2), and A_eta <= H(S) <= 1/2-c on Sigma_2; so A(S,Sigma) <= 1/2-c, a contradiction. So **H(S) > H_N-c/omega_1**. With C = max(2,1/omega_1): H(S) > M(d)-Cc.
(iv) Let D > 0 and lambda = lambda_c(D) > 0. Let r, l be the maxima of g over the points of S with u_S >= lambda to the right and to the left of x_0 (0 if there are none). Then r+l > D: otherwise the hull I of the component of x_0 and of all components with such points has |I| <= 1+D and max_{S\I}u_S < lambda, so H(S) < (1+D)n+B lambda = M(d)-Cc.
R_1: let D >= 1/5. If r, l >= 1/10, K4 gives d >= 2 lambda(a(r)+a(l)) >= 2 lambda a(D) (a is concave, a(0) = 0). If l < 1/10, then r > D-1/10 >= 1/10, and K4 without y_L gives d >= 2 lambda a(D-1/10); the same if r < 1/10. R_5: one of r, l is > D/2; use K5 for this point. R_2: K6 with lambda_i = lambda_c(D_i); the case lambda_2 = 0 by continuity. QED

**10.7 Proof of (ST).** Let Pi be compact in (0,1/2] x (0,1] and suppose that there are S_j, Sigma_j with (q_j,k_j) in Pi and A(S_j,Sigma_j) > 1/2-c_j, c_j -> 0. Pass to a subsequence: (q_j,k_j) -> (q,k) in Pi, d_j -> d. By 10.4 d_j > d_0(Pi). By (10.4) k_j < 1/(4+d_0) for large j. By (i) d_j < (k_j+2c_j)/(1+k_j) <= 1.01k_j for large j, so by Lemma 12 q_j < 10^6k_j for large j. Hence k < 1/4, q <= 10^6k, d_0 <= d <= k/(1+k). Lemma 13 and the continuity of R_1, R_5 give d >= max(R_1,R_5) at (q,k,d,0). If k < 1/20, then d <= k/(1+k) < 1/21, so d_j < 1/21 for large j and also d >= R_2. This contradicts (K7). QED   **(ST): PROVED (level 2, with T3, T7, K4, K5, K6, K7 as facts).**

For gaps >= |J_1|+|J_2| (k >= 1) 8.1 gives (ST) with c = q_0/2. So (ST) holds in the form 8.1: for |J_2| >= q_0(|J_1|+|J_2|) and all gaps >= g_0(|J_1|+|J_2|), with some c = c(q_0,g_0) > 0.

**10.8 End of the proof of Corollary 14.** (This replaces 8.2; the constants there were a little too large.) Let q_0 in (0,1/2], c = c(q_0/2, kap_1/16) from (ST) and

    kap = min(kap_1/4, q_0/2, c/2).

Suppose that for this kap and some eps > 0 there is no constant C(eps,q_0). As in section 7 (K = 2) there are measurable S_k, Sigma_k with |S_k| = |Sigma_k| = 1, Sigma_k in J_1^k u J_2^k, |J_1^k|+|J_2^k| <= 1+kap, q_0(|J_1^k|+|J_2^k|) <= |J_2^k| <= |J_1^k|, for which the estimate with eps fails. By 7.3, for every small eta there are finite unions S, Sigma' with |S|, |Sigma'| <= 1+eta and

    2 pi A(S,Sigma') >= pi+eps/3.                                                                    (10.6)

*Position of Sigma'.* Let J_i be the limits of the intervals J_i^k-c_k of the cluster in question (one or two intervals). theta_1 = 0 a.e. off their union, so h <= eta a.e. there by (7.2), and then everywhere off the closed set u J_i, because h(y) <= limsup h(x), x -> y outside a null set of R. So {h >= 2eta} is in u J_i, and in 7.3 Sigma' can be chosen in the eta-neighbourhood of u J_i.
(a) *The distance of J_1^k and J_2^k tends to infinity.* Then Sigma' is in an interval of length <= (1+kap)(1-q_0)+2eta, and (1+q_0/2)(1-q_0) < 1-q_0/2. So 2A(S,Sigma') < 1 for small eta by the theorem for one interval. This contradicts (10.6).
(b) *Limit distance <= kap_1/4.* |J_1|+|J_2| >= 1, so we may enlarge Sigma' inside the eta-neighbourhood such that 1 <= |Sigma'| <= 1+eta. |hull Sigma'| <= 1+kap+kap_1/4+2eta <= (1+kap_1)|Sigma'| for small eta, and Theorem 12 gives 2A(S,Sigma') <= (1+eta)^2, a contradiction for small eta.
(c) *Limit distance g > kap_1/4.* Sigma' is contained in the two intervals J_i+[-eta,eta]. Their total length is L' <= 1+kap+4eta <= 2, the shorter one has length >= (q_0/2)L', their distance is >= kap_1/4-2eta >= (kap_1/16)L' for small eta. By (ST) 2A(S,Sigma') <= (1-c)(1+eta)L', and (1-c)(1+kap) <= (1-c)(1+c/2) < 1. So 2A(S,Sigma') < 1 for small eta, a contradiction. QED

**Corollary 14: PROVED (level 2).** It rests on Theorem 12 and Proposition 13(b) (level 1, this report) and on (ST), that is on the facts T3, T7, K4, K5, K6 and (K7) of the level 2 file, which I did not prove.

**10.9 Remarks.** (i) Theorem 18 gives a short proof of the Main Theorem for two intervals of EQUAL length, for every gap and every S, without numerical work: A(S,Sigma) <= |Sigma|m(S) <= |S||Sigma|/2. (ii) (10.1) contains criterion (B) of K1, and Corollary 19 contains the first bound of T2 without the alternative |Sigma|m(S). (iii) Numerical tests with high precision eigenvalues (`expo.py`, `testC.py`, `searchC.py`; S with 2 to 5 components): A(S,Sigma) <= |Sigma|m(S) held in all cases, also for q < 1/2 when t is large; for q < 1/2 this is only an observation.
