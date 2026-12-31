Curated by Paata Ivanisvili

# N130, texts 8 to 11: blind reconstruction

Sources used: EX/blind_inputs/n130_8.md (md5 8c0c6dc4df2fa9c3b2c77c2d97f61a32), n130_9.md (cc6eb56ba1624e8cc732cdb04f9178dd), n130_10.md (2290c8376357adb06743be61d169d5df), n130_11.md (c8fb6a026c13ebffc001cfc3b56ff8a8) and my own reports:
[BR1] = n130_5_blind_reconstruction.md, [BR2] = n130_5b_..., [BR3] = n130_C3_..., [BR67] = n130_67_blind_reconstruction.md. Black boxes only as named in the files. No forbidden file was opened. Started 15:15, finished 15:35 Pacific time, 30 December 2026.

## Table of the statements

| Statement | Verdict | Level | Depends on |
|---|---|---|---|
| Text 11, Theorem Y1 (model sets, measure hypothesis) | **PROVED** (sections 2-4; level 0.26M, better than M/17) | 1 | Lemma 1 of text 11, [BR67], [BR3] |
| Text 9, Theorem Z (integers, measure hypothesis) | **PROVED** (case r = 0 of the same proof; level 0.26M, better than M/17) | 1 | the same |
| Text 9, Corollary Z1 | **PROVED** (section 5; follows from Z) | 1 | Z, end of the proof of Theorem K (black box) |
| Text 11, Corollary Y2 | **PROVED** (section 5; follows from Y1) | 1 | Y1, (T1) (black box) |
| Text 11, Lemma 1 (interpolation) | **PROVED** (section 1; C = 180) | 1 | Remez, Hahn-Banach |
| Text 10, Theorem Q (every cluster is small) | **PROVED** (sections 2-4, the part of the proof without bad clusters; c = c(sigma), C = C(sigma); level 0.26M, better than M/20) | 1 | [BR67], [BR3] |
| Text 10, Corollary Q1 | **PROVED** (section 5; follows from Q) | 1 | Q, (T1) |
| Text 8, Theorem X (clusters are unions of n intervals) | **PROVED** (section 6; level 0.41M, better than M/120) | 1 | method of Theorem V [BR67], [BR2] |
| Text 8, Theorem Y | **PROVED** (section 7; follows from X) | 1 | X, (T1) |

No hint was asked or received; no LEVEL 2 REQUEST. Which statement follows from which: section 8 (among others: Z implies Theorem S, T and Corollary U of text 6; X implies Theorem W of text 7).

## Order of work and dependencies

* Question (c) asks for a bound (1+|E|)(1+|Sigma|) >= M^{1-o(1)}. The strongest statements for it are Z1 and Y2 (bound M up to powers of log M, clusters only near a lattice or a model set). They follow from Theorems Z and Y1. So I begin with Y1; Z is the same proof with r = 0 (and Gamma = Z), and Q is the
  part of the proof that deals with small clusters. Theorem X has no arithmetic structure, but a stronger smallness hypothesis; it is proved separately with the energy method.
* New ingredients compared with [BR67]: (1) for model sets the function nu -> f(u-nu) is replaced by a band-limited function W(u;x,z) on R x R^r, sampled at the points of Gamma; (2) a positive proportion of bad clusters is allowed; they are replaced by interpolation with norm e^{small M} (Lemma 1 of text 11). This is enough, because
  F = (1-a(D))[(1-a)f] is formed with f itself and not with the modified function; (3) for X: most points x are good on average; the bad ones are treated with Remez' inequality.

(Details below.)

## 0. Attempts to refute

* *Is a small c in 2. of Z and Y1 necessary?* For the Gaussian combs sum_nu e^{-pi e^2nu^2}g((x-nu)/e) every cluster at the last scale d ~ M^{1/2}/e has measure ~ M/d, so |E cap [-2D,-D]| ~ M there: 2. fails exactly for small c. At all smaller scales 2. holds. No contradiction.
* *Is it possible that c in Theorem Q does not depend on Gamma, W_1, W_2?* Yes: in the proof the lattice enters only through M_0 and r_*(M) (choice of lattice vectors with small z-component). In Y1 the constant c does depend on Gamma, W_1, W_2 in my proof (size of lattice boxes), as in the statement.
* *Theorem X:* clusters with n intervals of total measure |Q| have |Q-Q| <= 2n|Q|; so 4. gives the hypothesis of Theorem V only on average over the clusters. I checked whether a few bad clusters (up to a small proportion) can destroy the conclusion; they cannot (section 6).
No counterexample was found; all statements are true (proofs below).

## 1. Lemma 1 of text 11 (with C = 180, "large" = at least 64)

**(a) One variable.** Let N >= max(64,p^2), G in {0,...,N-1}, #G >= N/2, Th >= 1, |m| <= Th N, P a polynomial of degree < p. Then |P(m)| <= (180Th)^p N^{-1} sum_{n in G}|P(n)|.
Proof. mu := (#G)^{-1}sum_G|P|. At least #G/2 >= N/4 points of G satisfy |P| <= 2mu. The set T := {t in [0,N]: |P(t)|^2 <= 4mu^2} is a union of at most p intervals (|P|^2-4mu^2 is a real polynomial of degree <= 2p-2), so it contains at most |T|+p integers. Hence |T| >= N/4-p >= N/8 (p <= N^{1/2} <= N/8).
Remez: sup_{[0,N]}|P| <= T_{p-1}(2N/|T|-1)2mu <= T_{p-1}(15)2mu <= 30^{p-1}2mu. Chebyshev: |P(m)| <= T_{p-1}(2Th+1)sup_{[0,N]}|P| <= (6Th)^{p-1}30^{p-1}2mu. With mu <= (2/N)sum_G|P| we get 4(180Th)^{p-1}N^{-1}sum_G|P|. QED
**(b) r+1 variables.** *Under the hypotheses of the lemma |P(m)| <= (180Th)^{(r+1)p}(#B)^{-1} sum_{n in G}|P(n)| for all P of degree < p in each variable.* Induction on r; r = 0 is (a). Write B = B' x {0,...,N_r-1}, G_{n'} := {k: (n',k) in G}, G' := {n' in B': #G_{n'} >= N_r/2}. Each n' in B'\G' costs more than N_r/2 points of B\G,
so #(B'\G') <= 2^{-r-1}#B/(N_r/2) = 2^{-r}#B'. By the induction hypothesis for G' in B' (r variables) and then by (a) in the last variable for each n' in G':
  |P(m',m_r)| <= (180Th)^{rp}(#B')^{-1} sum_{n' in G'}|P(n',m_r)| <= (180Th)^{(r+1)p}(#B)^{-1} sum_{n' in G'} sum_{k in G_{n'}}|P(n',k)|. QED
**(c) Duality.** By (b) the functional P|_G -> P(m) is well defined on the subspace {P|_G} of l^1(G), with norm <= (180Th)^{(r+1)p}/#B. By the Hahn-Banach theorem it extends to l^1(G) with the same norm, i.e. it is given by numbers tau(n), n in G, with |tau(n)| <= (180Th)^{(r+1)p}/#B. **Lemma 1 of text 11 is proved.**

## 2. Model sets: lattice facts and the function W

*Setting.* r >= 1: as in texts 10, 11. r = 0 (this will give Theorem Z): Gamma = Gamma* = Z, W_1 = W_2 = one point, Lambda_1 = Lambda_2 = Z, lambda_0 = 1; all statements about z are then empty. C_G denotes constants that depend on r, Gamma, W_1, W_2 only. rho_2 := 1+max{|z|: z in W_1 cup W_2}; B(z_i^c,rho_1) in W_i, rho_1 <= 1.
Everything is symmetric under (Gamma,W_1) <-> (Gamma*,W_2), since Gamma** = Gamma. For l in Lambda_1 let g(l) in Gamma be the point with x_g = l, z_g in W_1.

**Lemma 2.1.** Let r >= 1. (a) For every rho in (0,1] there is ell(rho) such that for all (x_0,z_0) in R x R^r there is g in Gamma with |x_g-x_0| <= ell(rho), |z_g-z_0| <= rho. (b) There are c_6 in (0,1), Th >= 1 (of type C_G) and for every H_0 >= 1 a number L_*(H_0) such that: if g_0 in Gamma, z_{g_0} in W_1, L >= L_*(H_0), there
are a basis e_0,...,e_r of Gamma, g_1 in Gamma and integers N_i >= H_0 with B := {g_1+sum n_ie_i: 0 <= n_i < N_i} in {g: |x_g-x_{g_0}| <= L, z_g in W_1}, #B >= c_6L, and g_0 = g_1+sum m_ie_i with |m_i| <= Th N_i.   (For r = 0 (b) is trivial: B = {g_0-[L],...,g_0+[L]}, c_6 = Th = 1.)
Proof. S_T(x,z) := (T^{-r}x,Tz), det S_T = 1. The dual lattice of S_TGamma consists of the points (T^rx',z'/T), (x',z') in Gamma*. For H >= 1 let delta_*(H) := min{|x'|: 0 != (x',z') in Gamma*, |z'| <= H} (or 1 if this is larger); delta_*(H) > 0, because only finitely many points of Gamma* have |z'| <= H, |x'| <= 1, and x' != 0 for all of them
except 0 (injectivity on Gamma*). If T^{r+1} >= H/delta_*(H), every nonzero point of the dual lattice has norm >= H/T. By the transference theorem the last successive minimum of S_TGamma is <= C_rT/H; hence S_TGamma has covering radius <= C_rT/H.
(a) Take H := C_r/rho, T^{r+1} := H/delta_*(H): |z_g-z_0| <= C_r/H = rho, |x_g-x_0| <= T^r C_rT/H = C_r/delta_*(C_r/rho) =: ell(rho).
(b) T := L^{1/(r+1)}, S_Te_i a Minkowski-reduced basis of S_TGamma: |S_Te_i| <= C_rT/H, prod|S_Te_i| <= C_r covol(Gamma), so the coordinates t_i of a vector v satisfy |t_i| <= C_G|v|/|S_Te_i|. Let c_7 := rho_1/(4(r+1)), N_i := [c_7T/|S_Te_i|] (>= H_0 if H = C_GH_0), g_1 in Gamma with |S_T(g_1-(x_{g_0},z_1^c))| <= c_7T.
All points g of B satisfy |S_T(g-(x_{g_0},z_1^c))| <= (r+2)c_7T <= rho_1T/2, so |x_g-x_{g_0}| <= T^{r+1} = L and z_g in W_1. #B >= prod(c_7T/(2|S_Te_i|)) >= c_6T^{r+1}. Finally |S_T(g_0-g_1)| <= 2rho_2T+c_7T, so |m_i| <= C_GT/|S_Te_i| <= Th N_i. Condition: L >= H/delta_*(H), i.e. L_*(H_0) := C_GH_0/delta_*(C_GH_0). QED

**Lemma 2.2.** Let 0 < b <= lambda_0/8, f_* in L^2(R), f_*^ = 0 outside a bounded part of Lambda_2+[-b,b]. Put W(u;x,z) := int_{-b}^b e^{2 pi i xv} sum_{g'} f_*^(x_{g'}+v)e^{2 pi i u(x_{g'}+v)}e^{-2 pi i z.z_{g'}} dv  (g' in Gamma*, z_{g'} in W_2; finite sum). Then **f_*(x_g+u) = W(u;x_g,z_g) for all g in Gamma**, and there is NN in L^2(-1,1),
||NN|| <= C_G||f_*||, such that for all q >= 1, y = (y_0,y') in R x R^r, x in R, |z| <= 3rho_2:   |(y.grad)^qW(u;x,z)| <= C_G(q+1)^{2r+4}(4 pi b|y_0|+2 pi rho_2|y'|)^q b^{1/2}NN(u).
Proof. For xi = x_{g'}+v: x_gx_{g'} = <g,g'>-z_g.z_{g'} with <g,g'> in Z; so e^{2 pi i(x_g+u)xi} = e^{-2 pi i z_g.z_{g'}}e^{2 pi i x_gv}e^{2 pi i u xi}: this is the identity.
Let KK(x,z) have the Fourier transform kap_0(v/b)kap_2(zeta), kap_0, kap_2 smooth, kap_0 = 1 on [-1,1], = 0 outside [-2,2], kap_2 = 1 for |zeta| <= rho_2-1, = 0 for |zeta| >= rho_2. Then W(u;.) = W(u;.)*KK. (y.grad)^qKK has the Fourier transform (2 pi i(y_0v+y'.zeta))^q kap_0(v/b)kap_2(zeta); integrating by parts,
|(y.grad)^qKK(x,z)| <= C_G(q+1)^{2r+4}(4 pi b|y_0|+2 pi rho_2|y'|)^q b(1+b^2x^2)^{-1}(1+|z|^2)^{-r-1}. By Cauchy-Schwarz the claim holds with NN(u)^2 := int int|W(u;x,z)|^2(1+|z|^2)^{-r-1}dxdz. By Plancherel in x, for every unit cube Q in R^r:
int_{-1}^1 int_Q int_R|W|^2dxdzdu = int_{-b}^b int_{-1}^1 int_Q|sum_{g'}f_*^(x_{g'}+v)e^{2 pi i(ux_{g'}-z.z_{g'})}|^2dzdudv <= C_G int_{-b}^b sum_{g'}|f_*^(x_{g'}+v)|^2dv = C_G||f_*||^2, because these exponentials are orthogonal on a fundamental domain of {(x,-z): (x,z) in Gamma}
(and the intervals x_{g'}+[-b,b] are disjoint). Sum over Q. QED

## 3. Thinning for model sets (generalizes [BR67, Prop. 3.1])

Notation as in [BR67, sections 2, 3]: n = 4ceil(M), kernel k_L, (K), (K1), (K2), J_L = 1_J*k_L; d a power of 2; K_d = delta'M/d; f_err = f1_{R_-\E}. For l in Lambda_1: C_l := [l-lambda_0/4,l+lambda_0/4] (disjoint). near_d := {g in Gamma: z_g in W_1, x_g in [-2d,-d)}, far_d := {g in Gamma: z_g in W_1, x_g in [-4Ad,-Ad/2]}.

**Constants, in this order.** delta' := delta_3/40, delta_3 the absolute constant delta of [BR3]; theta := 1/1000, N := [theta M], k_1 := 8(N+1)^2; A := 10sigma/delta'; Y := max(100/delta', 16 pi e A sigma e^{4/theta}/theta); Y_2 := 2Y+17/delta'; **c' := 10^{-4}/(Y_2+1)**; z := 1/(2*10^5sigma) is called z_* here;
C' := 8/z_*. (Up to here everything depends on sigma only.)  theta_1 := 1/(4000(r+1)log(180Th)), p := [theta_1M]+1; s := z_* theta_1 e^{-4/theta_1}/(8 pi e sigma); **c := c' c_6 s 2^{-r-1}/7** (depends on Gamma, W_1, W_2; take the minimum over the two sides).
**r_*(M)** := max(M^4, 10k_1 ell(rho_1/(4k_1)), s^{-1}L_*(p^2+64)) (maximum over both sides) for r >= 1; for r = 0: r_*(M) := M^3. M >= M_0(sigma,Gamma,W_1,W_2) last. A cell l in Lambda_1 cap [-2d,-d) is *good* if |E cap C_l| <= c'M/d, otherwise *bad*.

**Proposition 3.1.** Let M/2 <= m <= M, r_0 >= r_*(M), rho the power of 2 in [C'r_0,2C'r_0), E, Sigma in (-X-3,0), log_2X <= e^{M/200}, dist(x,Lambda_1) <= sigma M/|x| on E, dist(x,Lambda_2) <= sigma M/|x| on Sigma for |x| >= r_0. Let f have the level m with (E,Sigma), and suppose either (Q) all cells l <= -r_0 are good,
or (Y) |E cap [-2D,-D]| <= cM for all D >= r_0. Then there are f_2 and E_2 in (-X-4,0) with
(a) ||f_2|| <= e^{0.001M};  (b) ||(f-f_2)^ 1_{(-inf,z_*rho/2]}|| <= e^{0.0222M-0.81m};  (c) ||f_2 1_{R_-\E_2}|| <= e^{0.002M-m};  (d) dist(x,Lambda_1) <= 5delta'M/|x| for x in E_2, x <= -rho-1.

**Step 1.** a_d := (-inf,-(3/2)Yd]_{4n/(Yd)} as in [BR67]. **Claim (A).** int_{T_d}|a_d(D)f|^2 <= e^{0.005M-2m} for d >= rho/2, T_d := union over l in Lambda_1 cap [-2d,-d) of {K_d/2 < |x-l| <= lambda_0/4}.
Proof. *(i)* If g in far_d and K_d/2 < |u| <= lambda_0/4, then a_d(D)f(x_g+u) = a_d(D)f_err(x_g+u): otherwise some t in E has |t-x_g-u| <= 0.082K_d (locality radius), dist(t,Lambda_1) <= 2.1sigma M/(Ad) = 0.21K_d; the point of Lambda_1 is x_g (separation lambda_0), so |u| <= 0.3K_d, a contradiction.
*(ii)* b := sigma M/(Yd), f_*^ := a_df^1_{Sigma cap (-inf,-Yd]}; ||a_d(D)f-f_*|| <= 2e^{-m}; Lemma 2.2 gives W with f_*(x_g+u) = W(u;x_g,z_g).
*(iii) Extrapolation along lattice directions.* Cover W_1 by n_G balls B(y_i,rho_1/4), y_i in W_1. Choose e_i in Gamma with |x_{e_i}+Ad/k_1| <= Ad/(10k_1), |z_{e_i}-(z_1^c-y_i)/(2k_1)| <= rho_1/(4k_1) (Lemma 2.1(a); d >= r_*(M)). (r = 0: one integer e.) Let g_0 in near_d, z_{g_0} in B(y_i,rho_1/4). Then z_{g_0}+2k_1z_{e_i} in B(z_1^c,rho_1)
in W_1, so by convexity z_{g_0}+kz_{e_i} in W_1 for 0 <= k <= 2k_1, and g_0+ke_i in far_d for k_1 <= k <= 2k_1. Let h(t) := W(u;g_0+te_i), P its Taylor polynomial of degree N at t = 0. Since (4 pi b|x_{e_i}|+2 pi rho_2|z_{e_i}|)2k_1 <= 8.8 pi A sigma M/Y+C_G <= 16 pi A sigma M/Y,
  |h-P| <= C_GM^{2r+4}(16 pi e A sigma/(theta Y))^{N+1}b^{1/2}NN(u) <= C_GM^{2r+4}e^{-4M}b^{1/2}NN(u) on [0,2k_1].
As in [BR67, Lemma 3] (k_1 >= 8N^2): |P(0)|^2 <= 6^{2N}(32N^2/k_1) sum_{k_1<=k<=2k_1}|P(k)|^2. Sum over g_0 in near_d (at most 3d/lambda_0 points; for fixed i, k the map g_0 -> g_0+ke_i is injective; bd = sigma M/Y):
  sum_{g in near_d}|W(u;g)|^2 <= e^{0.004M} sum_{g in far_d}|W(u;g)|^2+e^{-7M}NN(u)^2.
Integrate over K_d/2 < |u| <= lambda_0/4: by (i), (ii) int_{T_d}|f_*|^2 <= e^{0.004M}(3e^{-m})^2+C_Ge^{-7M}, and (A) follows. **Note that no constant of type C_G enters the exponent**; so A, Y, c' depend on sigma only. QED

**Step 2 (good cells).** As in [BR67, Step 2], with the cells C_l: phi_l := (J_l)_{8n/K_d}, J_l := {(3/4)K_d < |x-l| < lambda_0/8}, h_l := phi_l f1_{E cap C_l}, l in Lambda_1 cap [-2d,-d), d >= rho/2. For these l, E cap C_l lies in |x-l| <= lambda_0/16. The proof of [BR67, Claim (B)] uses only Claim (A), the disjointness of the cells and (K), so
sum_l||h_l^||^2_{L^2(-inf,-Y_2d)} <= e^{0.01M-2m}. For good l Lemma 1 of text 6 (mu <= c'M/d, 20(Y_2+1)c' <= 0.002) gives sum_{l good}||h_l^||^2_{L^2(-inf,d)} <= e^{0.014M-1.8m}. H_d := sum_{l good}h_l. With the cut-off (-inf,(3/4)d]_{8n/d} (locality radius 4n/d <= lambda_0/8, so the localized pieces
stay disjoint; it is >= 1-e^{-9M} on (-inf,d/2] and <= e^{-9M} on [d,inf)): ||H_d^ 1_{(-inf,d/2]}|| <= e^{0.008M-0.9m}. There are <= e^{0.0055M} scales d with cells that meet E. f_1 := f-sum_{d>=rho/2}H_d satisfies |f_1| <= |f|, f_1 = f outside E and in the bad cells, |f_1| <= e^{-9M}|f| on E cap {K_d <= |x-l|} for good l, and
  (3.1) ||(f_1-f)^ 1_{(-inf,rho/4]}|| <= e^{-m_1},  m_1 := 0.9m-0.0135M.
In case (Q) put f_2 := f_1, E_2 := E minus the outer parts {|x-l| > K_d} of the cells with d >= rho/2. Then (a)-(d) hold (z_*/2 < 1/4) and the proof is finished.

**Step 3 (bad cells, case (Y)).** Let d >= rho. As |E cap [-2d-1,-d+1]| <= 2cM, near_d contains at most 2(c/c')d bad points g (i.e. with a bad cell x_g). Let g_0 in near_d be bad. Lemma 2.1(b) with L := sd, H_0 := p^2+64 gives a box B, #B >= c_6sd, x_g in [-2.5d,-d/2] on B; it contains at most 7(c/c')d <= 2^{-r-1}#B bad points.
Lemma 1 of text 11 (G = good points of B): numbers tau(g) = tau_{g_0}(g), |tau| <= (180Th)^{(r+1)p}/#B <= e^{0.0005M}/#B, with sum_g tau(g)P(g) = P(g_0) for all polynomials P on R x R^r of total degree < p (they have degree < p in each coordinate n_i). Put for u in R
  h_{g_0}(u) := f_1(x_{g_0}+u)-sum_g tau(g)f_1(x_g+u),  h' := h_{g_0}1_{|u|<=kap}, kap := 2.1sigma M/d.  (In all these cells E lies in |u| <= kap.)
The operator a -> (sum_g tau_{g_0}(g)a(g))_{g_0} has on l^2 the norm <= (#bad e^{0.001M}/(c_6sd))^{1/2} <= e^{0.0005M}. **So the bad cells are few enough (a small proportion), but the norm is only e^{small M}, not O(1).**
*(i)* a'_d := (-inf,-(3/2)z_*d]_{4n/(z_*d)} (locality radius <= lambda_0/16), f_{1*}^ := a'_df_1^1_{Sigma cap (-inf,-z_*d]}, ||a'_d(D)f_1-f_{1*}|| <= 3e^{-m_1}. Lemma 2.2 with b_1 := sigma M/(z_*d): f_{1*}(x_g+u) = WW(u;g) (the function of the lemma is called WW here, its majorant NN°). Let P be the Taylor polynomial of WW(u;.) at g_0 of total degree < p. On B:
|WW(u;g)-P(g)| <= C_GM^{2r+4}((4 pi b_1sd+C_G)^p/p!)b_1^{1/2}NN°(u) <= C_GM^{2r+4}(8 pi e sigma s/(z_*theta_1))^p b_1^{1/2}NN°(u) <= C_GM^{2r+4}e^{-4M}b_1^{1/2}NN°(u) (choice of s). So |WW(u;g_0)-sum tau(g)WW(u;g)| <= e^{-3.9M}b_1^{1/2}NN°(u), and
(sum_{g_0} int_{|u|<=lambda_0/4}|a'_d(D)h_{g_0}|^2du)^{1/2} <= e^{-3.5M}+(1+e^{0.0005M})3e^{-m_1}. On kap < |u| <= lambda_0/4 only values of f outside E occur (l^2L^2-norm <= (1+e^{0.0005M})e^{-m}). As in [BR67, Step 3(i)]: (sum_{g_0}||h'^||^2_{L^2(-inf,-2z_*d)})^{1/2} <= e^{0.002M-m_1}.
*(ii)* Lemma 1 of text 6 with mu = 4.2sigma M/d, Y -> 2z_*d, Z -> z_*d (factor e^{252z_*sigma M} = e^{0.00126M}) and Hoelder: sum_{g_0}||h'^||^2_{L^2(-inf,z_*d)} <= e^{0.007M-1.8m_1}. H'_d(x) := sum_{g_0 bad}h'(x-x_{g_0}); with the cut-off (-inf,(3/4)z_*d]_{8n/(z_*d)}: ||H'_d^ 1_{(-inf,z_*d/2]}|| <= e^{0.004M-0.9m_1}.
*(iii)* f_2 := f_1-sum_{rho<=d<=X+4}H'_d. Sum over the scales: ||(f-f_2)^ 1_{(-inf,z_*rho/2]}|| <= e^{-m_1}+e^{0.0095M-0.9m_1} <= e^{0.01M-0.9m_1} <= e^{0.0222M-0.81m}: (b). In a bad cell, f_2(x_{g_0}+u) = sum_g tau(g)f_1(x_g+u) for |u| <= kap, with good g, hence of size <= e^{-9M}|f|+|f_err| for |u| > 2delta'M/d.
E_2 := {|x-x_{g_0}| <= 2delta'M/d} in the bad cells with d >= rho, E cap {|x-l| <= K_d} in the good ones, E elsewhere. This gives (c), (d) (|x| <= 2d+1) and (a) (||f_2|| <= 1+3^{1/2}(1+e^{0.0005M})). **Prop. 3.1 is proved.**

## 4. Theorems Y1, Z and Q (level 0.26M instead of M/17, M/17, M/20)

**Theorem 4.1.** Let r >= 0, r_0 >= r_*(M), let f have the level M with (E,Sigma), and let 1. of Y1 hold. Suppose (Y) (that is 2. of Y1) for E and for Sigma, or (Q) (all cells of Lambda_1 and of Lambda_2 below -r_0 are good with the constant c' = c'(sigma)). Let R := 4rho (<= 64r_0/z_* = C(sigma)r_0) and a := 1_{(-inf,-3R/2]}*phi, phi an even
probability density on [-R/128,R/128] (a fixed function of Gevrey class 2, scaled). Then F := (1-a(D))[(1-a)f] satisfies ||F|| <= 1, ||f-F|| <= 2||f1_{(-inf,-R)}||+||f^1_{(-inf,-R)}||, and has the level 0.26M with (E cap (-2R,0), Sigma cap (-2R,0)).
Proof. *(1) Two applications of Prop. 3.1.* To f, (E,Sigma), m = M: f_2, E_2, with ||(f-f_2)^1_{(-inf,z_*rho/2]}|| <= e^{-0.7878M}. Then to g := e^{-0.001M}conj(f_2^) with (Sigma,E_2), (Gamma*,W_2;Gamma,W_1), m := 0.787M (E_2 satisfies dist(x,Lambda_1) <= sigma M/|x| for x <= -r_0, since 5delta' <= sigma).
The result defines f_4 by conj(f_4^) = e^{0.001M}g_2, and Sigma_2. As (g-g_2)^ = e^{-0.001M}conj(f_2-f_4): ||(f_2-f_4)1_{(-inf,z_*rho/2]}|| <= e^{0.001M+0.0222M-0.81*0.787M} <= e^{-0.614M}. Hence f_5 := e^{-0.002M}f_4 has norm <= 1 and the level m_4 := 0.61M with (E_2,Sigma_2).
*(2) The thin function f_5.* We apply [BR3, Prop. 4.1] to f_5, (E_2,Sigma_2), with m_4 in place of M and R = 4rho. Its hypothesis NL+(m_4,R): let x, y in E_2, x <= -R/2 = -2rho, |x-y| <= C_4m_4/|x| (<= lambda_0/8 for large M). Both are within 5delta'M/|.| of points of Lambda_1, which must coincide; so
|x-y| <= 10.1delta'M/|x| < delta_3m_4/|x|, because delta' = delta_3/40. The same for Sigma_2. Hence int int_Om|Vf_5|^2 <= e^{-0.9m_4} = e^{-0.549M}, where Om contains {x <= -3R/5, xi <= R/2} and {xi <= -3R/5, x <= R/2}. Exactly as [BR3, (5.1)] (a lives on x <= -1.49R; a moves frequencies by R/4 only with norm e^{-2M}):
  ||1_{R_-}(D)[af_5]|| <= 2e^{-0.274M},   ||1_{R_-}(x)a(D)f_5|| <= 2e^{-0.274M}.
*(3) Back to f.* f = e^{0.002M}f_5+(f_2-f_4)+(f-f_2). The parts of f-f_2 with frequencies > z_*rho/2 cannot be moved to negative frequencies by a, except with norm int_{|s|>=z_*rho/2}|phi^(s)|ds/(2 pi|s|) <= e^{-2M} ([BR2, Lemma 1.3]; rho R >= M^6); in the same way a(D) cannot move the part of f_2-f_4 in x > z_*rho/2 to x < 0. So
  ||1_{R_-}(D)[af]|| <= 2e^{-0.272M}+||(f_2-f_4)1_{R_-}||+||(f-f_2)^1_{(-inf,z_*rho/2]}||+2e^{0.002M-2M} <= e^{-0.27M},
  ||1_{R_-}(x)a(D)f|| <= 2e^{-0.272M}+||(f_2-f_4)1_{(-inf,z_*rho/2]}||+2e^{0.003M-2M}+||(f-f_2)^1_{R_-}|| <= e^{-0.27M}.
*(4) F.* As in [BR1, section 5]: F^ = (1-a(xi))(f^-(af)^) and F = (1-a)f-a(D)f+a(D)1_{R_-}(D)[af]. Hence the norms of F^ on R_-\(Sigma cap (-2R,0)) and of F on R_-\(E cap (-2R,0)) are <= e^{-M}+2e^{-0.27M} <= e^{-0.26M}. QED

* **Theorem Y1** is case (Y), r >= 1. **Theorem Z** is case (Y) with r = 0, Gamma = Z: r_*(M) = M^3 and all constants depend on sigma only. **Theorem Q** is case (Q), r >= 1: c = c'(sigma), C(sigma) = 64/z_*, and ||F-f|| <= 2(||f1_{(-inf,-r_0)}||+||f^1_{(-inf,-r_0)}||).
  (If |E cap C_l| <= c'M/|l| for l <= -r_0, then all these cells are good, because |l| >= d for l in [-2d,-d).)  All three are **PROVED**.
* *Remark.* If delta_*(H) >= H^{-K_0} (a Diophantine condition on Gamma* and Gamma), then r_*(M) <= M^{C}, by the formulas in Lemma 2.1.

## 5. Corollaries Z1, Y2 and Q1

**Z1.** Suppose that Z1 is false for sigma and f. Then there are M -> infinity and E, Sigma as in Z1 with (1+|E|)(1+|Sigma|) < M/log^6 M. So |E|, |Sigma| <= M/log^6 M <= c(sigma)M for large M, and 2. of Theorem Z holds with r_0 := M^3; 1. is assumed. Theorem Z gives F_M with the level M/17 and sets E_0 = E cap (-2R,0), Sigma_0 = Sigma cap (-2R,0),
2R <= C(sigma)M^3 <= M^4, and F_M -> f in L^2, because R -> infinity. Moreover (1+|E_0|)(1+|Sigma_0|) <= M/log^6 M <= M/log^5 M. The end of the proof of Theorem K (black box (2) of text 6) gives f = 0, a contradiction. **Z1 is proved.** (The proof needs only |E|, |Sigma| <= cM at this point; Proposition 8 of the third text is not needed.)

**Y2.** Suppose that there are M -> infinity and E, Sigma as in Y2 with (1+|E|)(1+|Sigma|) < M/(log^5 M log r_*(M)). Again |E|, |Sigma| <= cM for large M, and Theorem Y1 with r_0 = r_*(M) gives F_M with the level M/17, sets in (-2R,0), R <= C r_*(M), and F_M -> f. Fix B >= 1. We use (T1) with M' := M/17, a := 1+|E|, b := B(1+|Sigma|),
J := 2+log_2(2R) <= C_G log r_*(M) (the sets lie in (-2R,0) and a >= 1). By assumption log r_*(M) <= M^{1/2}, so J log(2+M') <= C_GM^{1/2}log M <= c_0M'; and J ab log^2(2+M') <= C_GB log r_*(M) M log^2 M/(log^5 M log r_*(M)) = C_GB M/log^3 M <= c_0M' for large M.
So there is w_M: R -> [0,1] with int_{-b}^b|(w_MF_M)^|^2 <= e^{-2c_1M'}, w_M >= 1-e^{-c_1M'} on |x| <= c_1M'/b, and M'/b >= log^5 M/(17B) -> infinity. Hence w_MF_M -> f in L^2, int_{-B}^B|f^|^2 = lim int_{-B}^B|(w_MF_M)^|^2 = 0. B is arbitrary, so f = 0, a contradiction. **Y2 is proved.**

**Q1.** (The hypothesis of Theorem Q "f has the level M with (E,Sigma), E, Sigma in (-X,0), log_2X <= e^{M/200}" is understood; it contains ||f|| <= 1.) Theorem Q with r_0 = r_*(M) gives F_M with the level M/20, sets in (-2R,0), R <= C(sigma)exp(M^{1/2}), and F_M -> f (r_0 -> infinity). (T1) with M' := M/20, a := 1+|E|, b := B(1+|Sigma|), J := 2+log_2(2R) <= 2M^{1/2}:
J log(2+M') <= c_0M', J ab log^2(2+M') <= 2B M^{3/4}log^2(2+M) <= c_0M', M'/b >= M^{3/4}/(20B) -> infinity. As before f = 0. **Q1 is proved.**

## 6. Theorem X (level 0.41M instead of M/120)

Notation of [BR67, sections 6, 7]: k_lambda, flat-top kernel k°, ell = ||k°||_1, S = |Vf|^2, Psi = S*(k_lambda tensor k_lambda), Psi_2, Psi_2'; the parameter 4ceil(M), called n there, is called q here (n = number of intervals). In [BR67] the structure of E is used for |x| >= R/8; here for |x| >= r_0; w := 2q/lambda+M^{1/2} <= r_0/1000.
**Constants, in this order:** theta' := 1/1000, N' := [theta'M]; s' := theta'e^{-4/theta'}/(2.2 pi e sigma); A_1 := 16/s'; eta := s'^2/128; Lam := 4A_1+6; theta := min(1/1000, 0.01/(3log(11Lam)+10)), N := [theta M]; delta' := theta e^{-1/theta}/(2 pi e A_1); A := 5sigma/delta'; Y := 4.4 pi e A sigma e^{4/theta}/theta;
Y_2 := Y+29/delta'; Y_3 := Y_2+14; c' := 5*10^{-5}/(Y_3+A_1); **c := eta c'/102**; j_0 := ceil(log_2(4/s')); M_0 last. X_0 := 4r_0, X_j := 2^jX_0, I_j := [-2X_j,-X_j].

**(6.1) Good points.** We may replace E in (-inf,-r_0] by the union of the closed non-degenerate intervals of its clusters (a change by a null set; 2. and 4. survive). If a cluster Q is a union of at most n disjoint intervals J_a, then Q-Q is covered by the intervals J_a-J_b, so |Q-Q| <= sum_{a,b}(|J_a|+|J_b|) <= 2n|Q|.
As in [BR67, (6.1)], for x <= -X_0 the spectrum of Psi_2(x,.) lies in [-1.1sigma M/|x|,1.1sigma M/|x|] and in G_x := union of the sets Q-Q over the clusters Q that meet [x-w,x+w]. For d = X_j, by 4. for D = d/2, d, 2d:
  int_{I_j}|G_x|dx <= sum_Q|Q-Q|(2w+1) <= 2n|E cap [-4d,-d/2]|(2w+1) <= 2n(3c lambda/n)(17M/lambda) = 102cM.
So G_j := {x in I_j: |G_x| <= c'M/X_j} satisfies |I_j\G_j| <= 102(c/c')X_j = eta X_j. In the same way G'_j in I_j for Sigma. (The factor lambda in 4. compensates the length ~M/lambda of the smoothing window.)

**(6.2) Polynomials at good points.** For every j there are polynomials p(x,.), x in G_j, of degree <= N with int_{G_j} int_{|xi|<=A_1X_j}|Psi-p| <= e^{-0.88M}, and the same with x and xi interchanged.
Proof: the proof of [BR67, Prop. 7.1] with the present constants. Its steps (i), (ii), (iii), (v) use only the bound 1.1sigma M/|x| for the spectrum and hold for all x in I_j; only step (iv) (Lemma 1 of text 6) uses the measure of G_x; it needs 20(Y_3+A_1)c' <= 0.001, which is true for x in G_j. QED
If X_j >= X+r_0, then Psi_2 = 0 on I_j x R, G_j = I_j, p = 0. So, as in [BR67, section 8(1)], the sum over all j of all these errors is <= 2eps_0, eps_0 := e^{-0.87M}.

**Lemma 6.1 (Liouville with few bad points).** Let Psi in L^1(R^2), ||Psi||_1 <= 1, |G_j|, |G'_j| >= (3/4)X_j, p(x,.) (x in G_j), q(.,xi) (xi in G'_j) polynomials of degree <= N, a_j := int_{G_j} int_{|xi|<=A_1X_j}|Psi-p|, b_j := int_{G'_j} int_{|x|<=A_1X_j}|Psi-q|, sum_j(a_j+b_j) <= 2eps_0 <= 2. Then
sum_j(int_{G_j} int_{|xi|<=A_1X_j}|Psi| + int_{G'_j} int_{|x|<=A_1X_j}|Psi|) <= GG eps_0,  GG := 2*10^5A_1^3(11Lam)^{3N}121^{2N}  (<= e^{0.011M} by the choice of theta).
Proof. [BR2, Lemma 1.1] (Remez): for polynomials of degree <= N, sup_{I_j}|p| <= 3X_j^{-1}11^N||p||_{L^1(G_j)}, and there is a projection Pi_{G_j} of L^1(G_j) onto them with norm <= 9*121^N; growth from I_j to [-A_1X_j,A_1X_j]: Lam^N. Let P_j := Pi^x_{G_j}Pi^xi_{G'_j}Psi, e_j := a_j+b_j. As in [BR2, (3.1), (3.2)]:
||Psi-P_j||_{L^1(G_jxG'_j)} <= 100*121^{2N}e_j, and int_{G_j} int_{|xi|<=A_1X_j}|Psi-P_j| <= Gam_1e_j, the same for G'_j, Gam_1 := 607A_1(11Lam)^N121^{2N}. On G_{j+1}xG'_j both P_j and P_{j+1} are close to Psi; so |P_j-P_{j+1}| <= 4.5X_j^{-2}(11Lam)^{2N}Gam_1(e_j+e_{j+1}) on [-A_1X_j,A_1X_j]^2.
P_J -> 0 as J -> inf (||P_J||_{L^1(G_JxG'_J)} is bounded). Telescoping: sum_i int_{[-A_1X_i,A_1X_i]^2}|P_i| <= 96A_1^2(11Lam)^{2N}Gam_1eps_0. Add the errors Gam_1e_j. QED

**(6.3) All points, good or bad.** Claim: sum_{j>=j_0} int_{I_j} int_{-A_1X_j/2}^{s'X_j}|Psi| dxi dx <= e^{-0.854M}, and the same with x and xi interchanged.
Proof. Let j >= j_0, x in I_j. Cover [-A_1X_j/2,s'X_j] by SS_0 := [-s'X_j,s'X_j], SS_k := [-(2k+1)s'X_j,-(2k-1)s'X_j], 1 <= k <= KK := ceil(A_1/(4s')). The spectrum of Psi_2(x,.) lies in |u| <= 1.1sigma M/X_j; so by [BR1, Lemma 3(c)] (centre of SS_k, L = s'X_j) the Taylor polynomial P_{x,k} of degree N' satisfies
int_{SS_k}|Psi_2(x,.)-P_{x,k}| <= (2.2 pi e sigma s'/theta')^{N'+1}||Psi_2(x,.)||_1 <= e^{-4M}||Psi_2(x,.)||_1.
*Good xi.* Let TT_k := {xi in SS_k: xi <= -s'X_j/2, xi in some G'_i}. As j >= j_0, s'X_j/2 >= X_0; so each xi in SS_k with xi <= -s'X_j/2 lies in some I_i, s'X_j/4 <= X_i <= A_1X_j. The bad ones have measure <= sum_{X_i<=A_1X_j}eta X_i <= 2eta A_1X_j = s'X_j/4. Hence |TT_k| >= |SS_k|/8 for all k >= 0.
*Remez.* If TT in SS, |TT| >= |SS|/8, P of degree <= N', then |P| <= 2|TT|^{-1}int_{TT}|P| on a subset of TT of measure >= |SS|/16, so sup_SS|P| <= T_{N'}(31)2|TT|^{-1}int_{TT}|P| and int_{SS}|P| <= 16*62^{N'} int_{TT}|P|. Therefore, with Psi = P_{x,k}+(Psi_2-P_{x,k})+(Psi-Psi_2),
  int_{I_j} int_{SS_k}|Psi| <= 16*62^{N'} int_{I_j} int_{TT_k}|Psi| + 17*62^{N'}(int_{I_j} int_{SS_k}|Psi-Psi_2|+e^{-4M} int_{I_j}||Psi_2(x,.)||_1dx).
*Summation.* For xi in G'_i with X_i >= s'X_j/4 we have I_j in [-A_1X_i,A_1X_i], because A_1X_i >= 4X_j. For fixed i the intervals I_j are disjoint. So sum_{j,k} int_{I_j} int_{TT_k}|Psi| <= sum_i int_{G'_i} int_{|x|<=A_1X_i}|Psi| <= GG eps_0 by Lemma 6.1. As 62^{N'} <= e^{0.0042M}: the sum in the claim is
<= 16e^{0.0042M}e^{0.011M}e^{-0.87M}+17e^{0.0042M}(5e^{-M}+(KK+1)e^{-4M}) <= e^{-0.854M} for large M. The second statement is the first one for f*. QED

**(6.4) Conclusion.** UU := {x <= -X_{j_0}, xi <= s'|x|/2} cup {xi <= -X_{j_0}, x <= s'|xi|/2}. Then int int_UU Psi <= 2e^{-0.854M}: let x in I_j, j >= j_0, xi <= s'|x|/2 (<= s'X_j). If xi >= -A_1X_j/2, use (6.3). Otherwise xi in I_i with i >= j, |x| <= 2X_j <= A_1X_i/2, and the symmetric statement of (6.3) applies.
Let R := 4X_{j_0} (<= 128r_0/s' = C(sigma)r_0), t_0 := s'R/16. If (x_0,xi_0) in Om_1 := {x <= -R/2, xi <= t_0} cup {xi <= -R/2, x <= t_0} and |x'|, |xi'| <= t_0/2, then (x_0+x',xi_0+xi') in UU (x <= -R/4, xi <= 1.5t_0 < s'|x|/2, since |x| >= R/2-t_0/2). As k_lambda has mass >= 1-e^{-9M} on [-t_0/2,t_0/2] (2q/lambda <= t_0/2,
because r_0 >= (M/lambda)^4): int int_{Om_1}|Vf|^2 <= 2 int int_UU Psi <= 4e^{-0.854M}.
Let a := 1_{(-inf,-3R/2]}*phi as in Theorem 4.1. f = V*Vf = f_1+h_1+h_2 with the parts of Vf on {x <= -R/2, xi <= t_0}, {x > -R/2}, {x <= -R/2, xi > t_0}: ||f_1|| <= 2e^{-0.427M}; ||ah_1|| <= e^{-pi(0.9R)^2}; h_2 has frequencies >= t_0/2 up to an error e^{-pi t_0^2/4}, and a moves them to R_- only with
norm int_{|s|>=t_0/2}|phi^(s)|ds/(2 pi|s|) <= e^{-2M} (Rt_0 >= M^7). So ||1_{R_-}(D)[af]|| <= e^{-0.42M}, and by symmetry ||1_{R_-}(x)a(D)f|| <= e^{-0.42M}. As in part (4) of the proof of Theorem 4.1, F = (1-a(D))[(1-a)f] has the level 0.41M (>= M/120) with (E cap (-2R,0), Sigma cap (-2R,0)), ||F|| <= 1,
||f-F|| <= 2||f1_{(-inf,-R)}||+||f^1_{(-inf,-R)}||. **Theorem X is proved.**

## 7. Theorem Y

Let M be large in the sequence; if lambda > 1, replace it by 1 (the clusters do not change). We verify SB(M,r_0,sigma,lambda,n,c(sigma)) with n := [M^{1/20}], r_0 = exp(M^{1/2}): 1.-3. are assumed or clear. 4.: for D >= r_0/2 the interval [-2D,-D] is covered by two blocks [-2^{i+1},-2^i] with 2^i >= D/2 >= r_0/4, so i >= M^{1/2}, and
|E cap [-2D,-D]| <= 2M^{1/20-1/2} = 2M^{-9/20}, which is smaller than c lambda/n >= cM^{-1/10} for large M. The same for Sigma. Theorem X gives F_M with the level M/120, sets in (-2R,0), R <= C(sigma)exp(M^{1/2}), and F_M -> f. (T1) with M' := M/120, a := 1+|E|, b := B(1+|Sigma|), J := 2+log_2(2R) <= 2M^{1/2} applies exactly as in Q1
(J ab log^2(2+M') <= 2BM^{3/4}log^2(2+M)), and f = 0. **Theorem Y is proved.**

## 8. Which statement follows from which; remarks

* **Z => Theorem S, T and Corollary U of text 6.** Hypothesis 3 of LB (at most cD/M bad cells) implies |E cap [-2D,-D]| <= C(sigma)cM, i.e. 2. of Z; and F/9 with the F of Z satisfies the conclusion of S (level M/17 >= M/20, ||9(F/9)-f|| <= 2t). **Z => Z1, Y1 => Y2, Q => Q1, X => Y** as shown.
* **X => Theorem W of text 7:** in W the measure of E in a block is <= C M^{1/10}/log D <= CM^{-2/5}, which is smaller than c lambda/n >= cM^{-1/10}; so SB holds. (The hypothesis of Theorem V, |Q-Q| <= c lambda^2/|x| for every cluster, is not of the form SB; it also gives (6.1), so section 6 proves V again, but only with R replaced by C(sigma)R.)
* **Y1 does not contain Z** formally (Lambda_1 = Z would force (1,0) in Gamma, so x_{g'} would be an integer for all g' in Gamma*, which contradicts the injectivity on Gamma* for r >= 1), but it is the same proof; **Q is not a formal consequence of Y1**, because its c depends on sigma only; it is the part of the proof without bad cells.
* **For question (c):** Z1 and Y2 have no loss of a power of M: in these structured cases (1+|E|)(1+|Sigma|) >= M/(power of log M) for every nonzero f. For Diophantine Gamma (delta_*(H) >= H^{-K_0}) log r_*(M) <= C log M, and Y2 gives M/(C log^6 M). Q1 and Y stay at M^{1/4}, because log R ~ M^{1/2} is allowed there.
* **Where the smallness enters.** Measure of the good clusters (c'M/d): only in Lemma 1 of text 6. Number of the bad clusters: a small proportion c/c' of all clusters is enough, because only the exponents matter (norm e^{small M} of the interpolation); the final F is formed with f itself, and f-f_2 has no frequencies below +z_*rho/2 (a positive margin).
* **Better constants than claimed:** 0.26M for Y1, Z, Q; 0.41M for X.
* **Black boxes used:** Lemma 1 of text 6 (proved in [BR67]), the end of the proof of Theorem K (for Z1), (T1) (for Y2, Q1, Y). Theorem J enters through my own proof [BR3, Prop. 4.1]. The end of the proof of Theorem K and (T1) were not checked. Standard facts: Remez, Chebyshev, Markov, Hahn-Banach, reduction theory and transference for lattices.
* Numerics: only two small sanity checks (the identity in Lemma 2.2 for a golden-ratio lattice, up to rounding; Lemma 1 of text 11 for r = 0, 1 with clustered bad points: the numbers tau found are far below the bound). The second reading was my own.
