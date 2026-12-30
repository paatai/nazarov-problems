Curated by Paata Ivanisvili

(Second part of the report with md5 d35e5d2f80caa57e15d3bf2de1e5d2a2. The first part is the file `blind_reconstruction_1.md`, md5 400dcd11f57e0e3d7736529358acf2b2. The text below is unchanged.)

# Part II: second file (Statements 2, 3, 6, 7, 8)
Begun 2026-12-30 11:41 PT. Input: `blind_inputs/n142_type2_blind_statements_2.md` (md5 736cf5b5fa113bf96fe4c3ce95c825e6). Level 1.

## 7. Verdicts (second file)
| statement | verdict | level |
|---|---|---|
| 6 | PROVED (Section 8), stronger: g_j does not depend on s, kappa is one point mass, 1 in place of 3 | 1 |
| 7 | PROVED (Section 9) | 1 |
| 3 | PROVED (Section 10) | 1 |
| 2 | PROVED (Section 11) | 1 |
| 8 | PROVED (Section 12), C = 18, norm >= (m/2)^{1/2} | 1 |

## 8. Statement 6
**Balance lemma.** *There are t(sigma) in [0,1], max t = 1, such that for every j*
max_{sigma_j = 1} t(sigma)lambda_j^sigma = max_{sigma_j = -1} t(sigma)lambda_j^sigma =: g_j.
Proof. Let p >= 1 and W^sigma := (sigma_j(lambda_j^sigma)^p)_j in R^n. Then 0 is in the convex hull of the W^sigma, sigma in V: otherwise some xi has <xi,W^sigma> > 0 for all sigma; but if sigma_jxi_j <= 0 for all j, then <xi,W^sigma> <= 0. So there are T_p >= 0, sum T_p = 1, with sum_sigma T_p(sigma)sigma_j(lambda_j^sigma)^p = 0 for all j. Put t_p := (T_p/max T_p)^{1/p} in [0,1], max t_p = 1. Then
sum_{sigma_j=1}(t_plambda_j)^p = sum_{sigma_j=-1}(t_plambda_j)^p,
and each side lies between M^p and 2^{n-1}M^p, M its largest base; so the two maxima differ at most by the factor 2^{(n-1)/p}. Let p -> infinity along a subsequence with t_p -> t. []
**Proof of Statement 6.** g_j(s) := g_j for all s; g_j >= min_sigma lambda_j^sigma > 0, because t = 1 somewhere. Let s in V and j be given. By the lemma there is sigma* with sigma*_j = s_j and t(sigma*)lambda_j^{sigma*} = g_j. Let kappa be the mass t(sigma*) at sigma*. Then s_jsum kappa(sigma)sigma_jlambda_j^sigma = g_j, and for all i
|sum kappa(sigma)sigma_ilambda_i^sigma| = sum kappa(sigma)lambda_i^sigma = t(sigma*)lambda_i^{sigma*} <= g_i <= 3g_i. **Statement 6 is PROVED.**

## 9. Statement 7
Build the order from the top. If P is the set of elements already placed, let L_i(P) = 1+sum_{j in P}w_iju_j for i not in P. Place next (below P) an i with the smallest L_i(P); u_i := L_i(P) = 1+sum_{j above i}w_iju_j. For every k not yet placed L_k(P+i) = L_k(P)+w_kiu_i <= L_k(P)(1+w_ki), as u_i <= L_k(P). So u_i <= prod_{j above i}(1+w_ij) <= prod_{j != i}(1+w_ij) <= (1+r/(n-1))^{n-1} < e^r (arithmetic-geometric mean; r > 0). **Statement 7 is PROVED.**

## 10. Statement 3
Section 3, Step 1 with U = X_0* (finite-dimensional, no limit) and del = c_1 gives a form B >= 0 on X_0* with B(u,u) <= ||u||^2, B(sum y_jx_j,sum y_jx_j) <= tau^{-2}|y|^2, B(x_j,x_j) >= c_1^2/(4tau^2) for all j. (Only the inequality E||sum q_j^{1/2}g_jx_j|| >= c_1 is used there, which is the hypothesis now.) H, S : X_0* -> H as there, ||S|| <= 1, S* : H -> X_0** = X_0. Put r_j = 1/B(x_j,x_j) <= 4tau^2/c_1^2 and Te_j := r_jS*Sx_j. Then x_j(Te_j) = r_jB(x_j,x_j) = 1 and
||Ty|| = ||S*S sum r_jy_jx_j|| <= |S sum r_jy_jx_j| <= tau^{-1}|(r_jy_j)| <= (4tau/c_1^2)|y|. **Statement 3 is PROVED.**

## 11. Statement 2
If a_i = 0 the i-th condition is empty: put y_i = 0 and work with the principal submatrix; so let all a_i > 0. If A is singular, use A+eps I (diagonal >= 1, invertible for small eps > 0) and a limit of the bounded solutions; so let A be invertible.
**Step 1.** For th in [0,oo)^n, Th = diag(th), let N(th) = max{tr(Th A W) : W orthogonal} (trace norm of Th A): convex, homogeneous, N(th) >= tr(Th A) >= sum th_i. The function J(th) = N(th)-2sum a_ith_i^{1/2} tends to infinity, so it has a minimum point th; th_i > 0 for all i, because raising th_i from 0 to e changes J by <= C e-2a_ie^{1/2} < 0. Polar decomposition: Th A = P U^T, P = (Th AA^T Th)^{1/2} > 0, U orthogonal. tr(Th A W) = tr(P U^TW) is maximal only for W = U, so N is differentiable at th, dN/dth_i = (AU)_ii = P_ii/th_i. Stationarity of J: P_ii = a_ith_i^{1/2}. Hence
sum th_i <= tr(Th A) <= N(th) = tr P = sum a_ith_i^{1/2} <= |a|(sum th_i)^{1/2}, so sum th_i <= |a|^2.
**Step 2 (Bang for P).** Let eta_i = s_ith_i^{1/2}, where s in {-1,1}^n maximises <P eta,eta>+2sum th_iz_ieta_i. Changing the sign s_i gives s_i((P eta)_i+th_iz_i) >= P_iith_i^{1/2} = a_ith_i.
**Step 3.** y := U eta: |y|^2 = sum th_i <= |a|^2, Th A y = P U^TU eta = P eta, so s_i((Ay)_i+z_i) >= a_i. **Statement 2 is PROVED.**

## 12. Statement 8
Let m >= 2 (any m, not only even), M = 2^k with M <= m < 2M. Omega = {-1,1}^{k+1} with the uniform probability; psi_1..psi_M the Walsh functions of the first k coordinates, psi_{M+1}..psi_m further Walsh functions. |psi_j| = 1, orthonormal. K := {(int f psi_j)_{j<=m} : |f| <= 1}: compact, convex, symmetric, in B_2^m (Bessel).
*d(K).* For b >= 0, |b| = 1: max_K sum b_j|v_j| = max_e ||sum e_jb_jpsi_j||_1 >= int E_e|sum e_jb_jpsi_j(om)|dom >= 2^{-1/2} > .6 (Khinchine's inequality in L^1 with Szarek's constant, |b_jpsi_j(om)| = b_j).
*L(K) <= 18.* (Nazarov's theorem in this case; short proof.) |a| = 1, a >= 0, u_s = sum s_ja_jpsi_j, Ph(x) = int_0^x arctan. Let s maximise int Ph(u_s). The change of s_i and Taylor's formula give s_i int psi_iarctan(u_s) >= 2a_i int int_0^1(1-t)(1+(|u_s|+2a_i)^2)^{-1}dt >= a_i(1+int(|u_s|+2a_i)^2)^{-1} >= a_i/11 (Jensen; int u_s^2 = 1, a_i <= 1). f = 11 arctan(u_s): |f| <= 11pi/2 < 18, |int f psi_i| >= a_i.
*Linear maps.* Let T : l_2^m -> (R^m,K), <Te_j,e_j> >= 1. The projection of K to the first M coordinates is {(int f psi_j)_{j<=M} : f on {-1,1}^k, |f| <= 1} (conditional expectation), i.e. the unit ball of L^oo({-1,1}^k) in the coordinates of the orthonormal basis psi_1..psi_M. So T_1 = (first M coordinates of T, restricted to l_2^M) is a map into L^oo with ||T_1|| <= ||T||, int(T_1e_j)psi_j >= 1. For every om sum_{j<=M}|T_1e_j(om)|^2 <= ||T_1||^2 (duality), so M <= sum_{j<=M}||T_1e_j||_2^2 <= ||T||^2. Hence ||T|| >= M^{1/2} > (m/2)^{1/2} >= m^{1/2}/4. **Statement 8 is PROVED, with C = 18 and (m/2)^{1/2}.**

## 13. Remarks (second file)
1. Statement 6 as stated is weak: constant g_j and one point mass suffice, and the factor 3 is not needed. If the sheet uses a stronger property (for example one kappa for all j, with s_jsum kappa sigma_jlambda_j = g_j(s) for all j at once), it is not covered by this proof; please check the use.
2. Statement 2: the idea of making a matrix symmetric and positive by an orthogonal matrix and a diagonal scaling, and then using Bang's lemma, is K. Ball's (The plank problem for symmetric bodies, Invent. Math. 104 (1991)); the choice of th by the minimum of J is made here for the bound |y| <= |a|.
3. Statement 8 does not need Nazarov's general theorem; a direct proof for Walsh functions is included.
4. Numerical check: Statement 2 on 150 random matrices, n <= 5, off-diagonal entries up to size about 20-60: min |z+Ay|_i/a_i = 1.00005, max |y|/|a| = .9994. Nothing else was computed.
5. Not done: no second reader; the proofs were reread once by me.

Second file finished 2026-12-30 11:42 PT.
