Curated by Paata Ivanisvili

# FD-Q3, type 2 case (N142): blind reconstruction

Skeleton saved 2026-12-30 10:44 PT. Input read: only `blind_inputs/n142_type2_blind_statements_1.md` (md5 a2a189ca6ab3c7b7c98cdce2311116a4), Statements 1, 4, 5.

## 0. Verdicts (first file, Statements 1, 4, 5)
| statement | verdict | level |
|---|---|---|
| 1 (a) | PROVED (Sections 1, 2), with the better constant 145 | 1 |
| 1 (b) | PROVED (Section 3), with 145 in place of 9000 | 1 |
| 4 (a), (b) | PROVED (Section 4), with 144 in place of 6724 | 1 |
| 5 (a) | PROVED (Section 5) | 1 |
| 5 (b) | PROVED (Section 5), with 2/Gamma in place of 1/(6 Gamma) | 1 |

## 1. From a Gaussian lower estimate to the coefficient problem
N(y) := ||sum y_jx_j||_{X*} = h_K(y), K = closure of {(x_j(f))_j : ||f|| <= 1}; N is a seminorm on R^m, N(y) <= |y| by (B), type 2 constant tau. Put D_q = diag(q_1..q_m).
**Proposition 1.** *Suppose E N(sum b_jg_je_j) >= del|b| for all b >= 0 (del > 0). Then for all a, z there is s in {-1,1}^m and v with v in lam K, |z_j+v_j| >= a_j for all j, lam = 4 tau del^{-2}|a|.*
Proof. *Step 1: there is a symmetric P >= 0 with <Py,y> <= N(y)^2, P <= tau^{-2}I, P_jj >= del^2/(4tau^2) for all j.* The set PP of all P >= 0 with <Py,y> <= N(y)^2 for all y and P <= tau^{-2}I is convex and compact. By the minimax theorem it is enough: for every q >= 0, sum q_j = 1, some P in PP has tr(D_qP) >= del^2/(4tau^2). Let M be the maximum of tr(D_qP) over PP. By duality (separation, see 1.1) for every eta > 0 there are finitely many y_k and R >= 0 with sum y_ky_k^T+R >= D_q and sum N(y_k)^2+tau^{-2}tr R <= M+eta. Let G, G_R be independent Gaussian vectors, G = sum g_ky_k, G_R with covariance R. The covariance of G+G_R is >= D_q, so (adding an independent centred vector does not decrease E N)
del <= E N(sum q_j^{1/2}g_je_j) <= E N(G)+E N(G_R) <= tau(sum N(y_k)^2)^{1/2}+(tr R)^{1/2}.
One of the two terms is >= del/2; so M+eta >= del^2/(4tau^2).
*Step 2 (Bang).* Let r_j = a_j/P_jj and let s maximise Q(s) = sum_{j,k}P_jkr_jr_ks_js_k+2sum r_js_jz_j. Q(s) >= Q(s with the i-th sign changed) gives s_i(v_i+z_i) >= P_iir_i = a_i (if a_i > 0), v := P(s_jr_j)_j. *Norm of v:* for all y |<v,y>| <= <Py,y>^{1/2}<P(sr),(sr)>^{1/2} <= N(y)tau^{-1}|r| <= N(y)tau^{-1}(4tau^2/del^2)|a|. So v in lam K. []
With del = c^2/41 this is lam = 6724 tau c^{-4}.
**1.1 Duality.** For symmetric Q let ph(Q) = inf{sum N(y_k)^2+tau^{-2}tr R : sum y_ky_k^T+R >= Q, R >= 0, finitely many y_k}. ph is finite (R = Q^+), >= 0, positively homogeneous and subadditive. By Hahn-Banach there is a symmetric P with tr(PD_q) = ph(D_q) and tr(PQ) <= ph(Q) for all Q. Q <= 0: ph(Q) = 0, so P >= 0. Q = yy^T: <Py,y> <= N(y)^2. Q = R >= 0: tr(PR) <= tau^{-2}tr R, so P <= tau^{-2}I. Hence P in PP and M >= ph(D_q). []
**1.2 From v to F.** |sum y_jv_j| <= lam N(y) for all y; by Helly's theorem there is, for every eta > 0, F in X with x_j(F) = v_j (j in J finite) and ||F|| <= (1+eta)lam. For a compact K: v in lam K exactly. (If N comes from K alone, this is the statement on L(K).)

## 2. The Gaussian estimate
**Proposition 2.** *K in B_2^m compact, convex, symmetric, max_{v in K}sum b_j|v_j| >= c|b| for all b >= 0. Then MM(b) := E h_K(sum b_jg_je_j) >= (c^2/6)|b| for all b >= 0.* (No type condition.)
Proof. Let |b| = 1, be = max b_j. (1) h_K(e_j) = max_K|v_j| >= c, and by Jensen MM(b) >= E|g| b_jh_K(e_j) for every j; so MM(b) >= (2/pi)^{1/2} c be.
(2) Let xi_j be independent, P(xi_j = 1) = p, P(xi_j = 0) = 1-p, xi' an independent copy, e_j independent signs. The hypothesis for the vector (xi_jb_j) and symmetrisation give
c E|(xi_jb_j)| <= E max_K sum xi_jb_j|v_j| <= p max_K sum b_j|v_j| + E max_K sum (xi_j-xi_j')b_j|v_j|.
The first term is <= p|b||v| <= p. In the second xi_j-xi_j' has the law of e_j et_j, et_j = |xi_j-xi_j'| in {0,1}. Contraction principle (Ledoux-Talagrand, Theorem 4.12, form without absolute values: E max_{t in T}sum e_j|t_j| <= E max_{t in T}sum e_jt_j; proof: for one sign, max_{t,u}[A(t)+|t_1|+A(u)-|u_1|] <= max_{t,u}[A(t)+A(u)+t_1-u_1]), then Jensen (drop et_j; |g_j| has mean (2/pi)^{1/2}):
second term <= E max_K sum e_jet_jb_jv_j <= E h_K(sum e_jb_je_j) <= (pi/2)^{1/2}MM(b).
(3) X := |(xi_jb_j)|^2 has E X = p, E X^2 <= p^2+p be^2, and by Hoelder E X^{1/2} >= (E X)^{3/2}(E X^2)^{-1/2} >= p(p+be^2)^{-1/2}. So (pi/2)^{1/2}MM(b) >= c p(p+be^2)^{-1/2}-p.
(4) If be >= .21c, (1) gives MM(b) >= .79788 x .21 c^2 = .16755c^2 > c^2/6. If be < .21c, take p = .28c^2 <= 1: MM(b) >= .79788 x (.28/(.28+.0441)^{1/2}-.28)c^2 >= .79788 x .2118 c^2 > .1689c^2 > c^2/6. []

**Conclusion for 1 (a).** Proposition 1 with del = c^2/6: lam = 4 tau x 36 c^{-4}|a| = 144 tau c^{-4}|a|. With 1.2: **Statement 1 (a) is PROVED, with 145 in place of 6724** (and L(K) <= 144 tau(h_K)d(K)^{-4}).

## 3. Statement 1 (b)
J infinite; only the j with a_j > 0 matter; if they are finitely many use 1 (a), otherwise number them 1, 2, 3, ... Tf := (x_j(f))_j in l_2(J), ||T|| <= 1, T*y = sum y_jx_j (norm convergent). del := c^2/6, kap := del^2/(4tau^2), th > 0 small.
**Step 1.** *There is a symmetric bilinear form B >= 0 on X* with B(u,u) <= ||u||^2 (u in X*), B(T*y,T*y) <= tau^{-2}|y|^2 (y in l_2), B(x_j,x_j) >= kap for ALL j in J.* For a finite J_0 and a finite-dimensional U in X* containing x_j, j in J_0, there is such a form on U (y in R^{J_0}, j in J_0): the proof of Proposition 1, Step 1, and of 1.1 with y_k in U and the order of symmetric tensors in U (E||sum g_ku_k|| <= tau(sum||u_k||^2)^{1/2} in X*; Proposition 2 for the closure of {(x_j(f))_{J_0}}). As |B_U(u,w)| <= ||u|| ||w||, a limit along an ultrafilter over the pairs (U,J_0) exists and has all properties.
**Step 2.** Let H be the Hilbert space of B, S : X* -> H, ||S|| <= 1, ph_j := S*Sx_j in X**, P_ij := B(x_i,x_j) = ph_j(x_i). Then ||sum y_jph_j|| = ||S*ST*y|| <= tau^{-1}|y|, and |(P_ij)_i|_2 <= tau^{-2}.
**Step 3 (into X).** r_i := (1+2th)a_i/P_ii, so |r| <= (1+2th)/kap. Choose 0 = m_0 < m_1 < ... with |(r_i)_{i>m_k}| <= th 4^{-k}|r| (k >= 1), I_k = (m_{k-1},m_k], C_0 := 2/tau+tau^{-2}, and n_k >= m_k with C_0|(r_i)_{i>n_k}| <= th kap min_{i<=m_k}r_i. Principle of local reflexivity (Lindenstrauss-Rosenthal; Johnson-Rosenthal-Zippin): linear U_k : span{ph_j : j in I_k} -> X, ||U_k|| <= 1+th, x_i(U_kph) = ph(x_i) for i <= n_k. Put f_j := U_kph_j (j in I_k). Then x_i(f_j) = P_ij+E_ij, E_ij = 0 for i <= n_k, |(E_ij)_i|_2 <= |Tf_j|+tau^{-2} <= C_0, and ||sum_{j in A}y_jf_j|| <= (1+th)tau^{-1}|y_A| for A in I_k.
**Step 4 (Bang with a perturbation).** For n in N let s = s^(n) in {-1,1}^n maximise
Q_n(s) = sum_{i,j<=n}P_ijr_ir_js_is_j+2sum_{i<=n}s_ir_i(z_i+sum_{j<=n}E_ijr_js_j).
With v_i := sum_{j<=n}(P_ij+E_ij)r_js_j (note E_ii = 0) the change of the sign s_i gives, after division by 4r_i,
s_i(z_i+v_i) >= P_iir_i-sum_l|E_li|r_l >= P_iir_i-C_0|(r_l)_{l>n_k}| >= (1-th)P_iir_i = (1-th)(1+2th)a_i >= a_i (i in I_k), since E_li = 0 for l <= n_k.
**Step 5 (limit).** A subsequence of s^(n) converges pointwise to s. F := sum_k sum_{j in I_k}s_jr_jf_j converges absolutely in X, ||F|| <= (1+th)tau^{-1}(|r|+sum_{k>=1}|(r_i)_{i>m_k}|) <= (1+th)^2(1+2th)tau^{-1}kap^{-1} = (1+th)^2(1+2th) x 144 tau c^{-4}. The finite sums F_n = sum_{j<=n}s_j^(n)r_jf_j tend to F in norm along the subsequence (the blocks k > k_0 are uniformly small), so v_i = x_i(F_n) -> x_i(F) and |z_i+x_i(F)| >= a_i for all i. **Statement 1 (b) is PROVED, with 145 in place of 9000.**

## 4. Statement 4
Apply 1 (a) (K compact, X = span K with the gauge of K, x_j = coordinates, so h_K is the norm of X* on sum y_jx_j).
(a) N(y) = ||sum y_jphi_j||_p, p >= 2: for w_k put W_k = sum_j(w_k)_jphi_j. E||sum g_kW_k||_p <= (int E|sum g_kW_k|^p dmu)^{1/p} = (E|g|^p)^{1/p}||(sum W_k^2)^{1/2}||_p <= (E|g|^p)^{1/p}(sum||W_k||_p^2)^{1/2} (triangle inequality in L^{p/2}), and (E|g|^p)^{1/p} <= (p-1)^{1/2} (Nelson). So tau <= p^{1/2}, L(K) <= 144p^{1/2}c^{-4}.
(b) h_K(y) = max_{k<=N}|<u_k,y>|. Y_k := sum_l g_l<u_k,w_l> is Gaussian with variance <= sum_l h_K(w_l)^2; the maximum of 2N centred Gaussian variables with variances <= sig^2 has mean <= sig(2 ln 2N)^{1/2}. So tau <= (2 ln 2N)^{1/2}. **Statement 4 is PROVED, with 144 in place of 6724.**

## 5. Statement 5
Divide the i-th coordinate by a_i: a_i = 1. Multilinear extension: for t in [-1,1]^m let V(t) = E F(S), S_j independent signs with E S_j = t_j. V(t) in lam K (convexity), V is affine in each t_j, V_i(t) = t_i+H_i(t), H_i independent of t_i. D_ij(t) := dV_i/dt_j = E(F(S)_i|_{S_j=1}-F(S)_i|_{S_j=-1})/2; D_ii = 1, |D_ij| <= I_ij.

**(a)** *Order.* Build a list from its END: P = elements already placed; for l not in P let L_l(P) = 1+sum_{i in P}I_lix_i. Place next (before all of P) an l with the smallest L_l(P) and put x_l := L_l(P). If l' is not yet placed, L_{l'}(P+l) = L_{l'}(P)+I_{l'l}x_l <= L_{l'}(P)(1+I_{l'l}). So every x_l <= prod_{i != l}(1+I_li) <= e^r, and x_l = 1+sum_{i after l}I_lix_i.
*Signs.* Let th_l = e^{-r}x_l in [e^{-r},1]. Go through the list from its beginning; at the turn of l the earlier t_i are fixed, the later ones are 0; choose t_l = +-th_l with the sign of H_l at this point (any sign if H_l = 0). Then |V_l| >= th_l at this moment. The later choices change H_l by at most sum_{i after l}I_lith_i. So at the end |V_l(t)| >= e^{-r}(x_l-sum_{i after l}I_lix_i) = e^{-r} for all l. v = V(t). [] **5 (a) is PROVED.**

**(b)** *Better: some v in lam K has |v_i| >= 2a_i/Gamma for all i.* The hypothesis gives sum_i|D_ij(t)| <= Gamma/2 for all j, t (j-th term = 1, so Gamma >= 2). Let 0 < eps < 2/Gamma, Gamma/2 < be < 1/eps, u(x) = x^2/(2eps) for |x| <= eps, |x|-eps/2 for |x| >= eps (convex, C^1, |u'| <= 1). Let t maximise
Th(t) = sum_iu(V_i(t))-(be/2)sum_jt_j^2 over [-1,1]^m.
Suppose |V_j(t)| < eps for some j. *If |t_j| = 1:* t_j dTh/dt_j >= 0, i.e. be <= t_jsum_iu'(V_i)D_ij <= sum_i|D_ij| <= Gamma/2, a contradiction. *If |t_j| < 1:* as functions of t_j alone (V_i affine) the terms u(V_i), i != j, are convex and u(V_j) = V_j^2/(2eps) near t_j has the second derivative 1/eps; so Th is strictly convex near t_j (1/eps > be): no maximum, a contradiction. So |V_i(t)| >= eps for all i. Let eps -> 2/Gamma (compactness of the cube). [] As 2/Gamma >= 1/(6Gamma), **5 (b) is PROVED.**

## 6. Remarks (first file)
1. Order of the argument for 1 (a): (D_c), (B) -> Gaussian lower bound (Prop. 2, no type) -> by duality and type 2 a matrix P >= 0 with <Py,y> <= N(y)^2, ||P|| <= tau^{-2}, P_jj >= del^2/(4tau^2) -> Bang's lemma for P. Type 2 enters only once, for the vectors y_k. The factor tau (not tau^2) comes from the extra condition P <= tau^{-2}I.
2. All constants are better than claimed: 144 (145) for 6724 and 9000; 2/Gamma for 1/(6 Gamma). With del = c^2/41 in Prop. 1 one gets exactly 6724.
3. Published facts used: Bang's lemma (proved here in the form needed), Helly's theorem, Hahn-Banach, contraction principle (proof indicated), principle of local reflexivity, Nelson's hypercontractive bound for one Gaussian variable, the bound sig(2 ln n)^{1/2} for the mean of a maximum of n Gaussian variables.
4. Numerical check: 5 (a) on 3000 random matrices (m <= 8): min |V_i|e^r = 1.0000 as constructed. Nothing else was computed.
5. Not done: no second reader; the proofs were reread once by me.

First file finished 2026-12-30 11:00 PT.
