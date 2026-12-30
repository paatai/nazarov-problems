Curated by Paata Ivanisvili

# N055, s = 3: the lemma in R^4 implies the theorem in every dimension (constructor R, seventh report)

30 December 2026. [R2], [R3], [R4], [R4b] = `constructor_R2.md`, ..., in this folder; [G2] = `targets/riesz-growth-all-radii/constructor_G2.md`; [H2] = `targets/riesz-growth-large-s/constructor_H2.md`; [S3] = `targets/riesz-growth-codim-one/constructor_S3.md`.

**Status: complete, conditional on ONE statement on measures in R^4, (S_gamma) below, for one number gamma < 7/9. [S3] writes the proof for gamma = 3/4.** Checked only by the author.

## 1. Statement

K(v) = v|v|^{-4}. Radial square function ([G2, Section 10]): Phi in C_c^infinity((1/2,4)), 0 <= Phi <= 1, Phi = 1 on [1,2], phi(t) = 3Phi(t)+tPhi'(t), U_r[nu](x) = r^{-3}int phi(|y-x|/r)dnu(y); chi_rho = chi(./rho), chi = 1 on B(0,1), chi = 0 off B(0,2). For gamma in (0,1) let (S_gamma) be the following statement:

**(S_gamma).** *Let 0 < A < 1, and let nu be a measure on R^4 with*
(S1) (1/2)int int K(x-y).(X(x)-X(y))dnu(x)dnu(y) = 0 for all Lipschitz fields X: R^4 -> R^4 with compact support;
(S2) nu(B(p,r)) <= C_1rho^{-gamma}(rho/r)^A r^3 for |p| <= rho, 0 < r <= rho, rho >= 1;
(S3) int int_0^infinity|U_r[chi_rho nu]|^2(dr/r)chi_rho dnu <= C_1rho^{3-3gamma} for rho >= 1. ([S3] needs only that the part over 0 < r < 1 is finite.)
*Then nu = 0.*
(In the notation of [S3]: m = 1-gamma, nu(B(p,r)) <= C rho^{2+m}(r/rho)^{3-A}.) By (S2) the integral in (S1) converges absolutely. The larger gamma, the weaker is the statement.

**Theorem R7.** Let 1/2 <= gamma < 7/9 and suppose that (S_gamma) is true. Let d >= 5, and let mu != 0 be a nice reflectionless measure for the 3-Riesz transform in R^d. Then lim_{R -> infinity}R^{-g}mu(B(0,R)) = infinity for every
g < g_gamma := (17-9gamma)/(9-3gamma).
g_gamma > 3/2 if and only if gamma < 7/9; g_{3/4} = 41/27 = 3/2+1/54. So (S_{3/4}) implies that the answer to Question 10.4 is YES for s = 3 in every dimension.

## 2. What is quoted, and why it holds for s = 3

s = k = 3, d >= 5. Condition (C) of [R2] holds, since s <= 5.
1. [R3, Sections 2, 3, 4]. They are stated for s > 3. This was used only through: s-b > 1 for b < 2 (true for s = 3); s-b/2 is not an integer and > 2 (true: 2 < 3-b/2 < 9/4 for b in (3/2,2)); (C); s > 2 in (3.3); N = (d+1-s)/2 > 1 (true for d >= 5). So [R3, 2.4, 3.1, 3.2] hold for s = 3 and every effective field (q',f_e); in particular the small gain at every centre: for eps' > 0, T >= T_0, |p| <= T/2^{13}, 0 < r <= R <= T^{1-eps'}
(2.1) theta(p,r) <= CD^e_p(R)(R/r)^{1-beta}, beta = beta(d,eps') in (0,1/4].
2. [R3, 4.1] for g < 5/3, eps_0 = 1/6 ((1-eps_0)(s-1) = 5/3 > g): a > 0, t < T^{5/6}, and t^2/T >= cT^{beta/2}.
3. *First level* ([R4, Theorem B], or [R3, 4.3]): orthogonal subspaces L_1, N_1, dim L_1 <= 4, b_1 in N_1, with |x_{N_1}-b_1| <= CT^{eps_1-1}r^2 for x in E, |x| <= r, t_+ = T^{eps_1}t <= r <= T^{1-eps_1}.
4. *Effective field, lam, t_2, regimes D and F*: [R3, 6.2] (only s = k is used). D_T(0,r) <= CMr^{-3} for r <= T/4.
5. *Second level in regime F* ([R4b, Theorem C], s >= 2 an integer; or [R3, 6.4]): every x in E with |x| <= T^{eps_1}t_2 has a distance <= T^{6eps_1}t_2^2/(lam T) from a subspace L_2, dim L_2 <= 3.
6. *Cubic estimate:* [G2, 11.2, 11.3(a)] for s = 3: for every eps' > 0 and every effective field, int int_0^infinity|U_r[chi_Rmu]|^2(dr/r)chi_Rdmu <= CD^e(R)^3R^3 for 0 < R <= T^{1-eps'}, T large. The proof in [G2] uses s = 2 only through (Q6), that is Steps 4 and 5 of `targets/riesz-s2-sequence/constructor_S2_v2.md`, and these are proved there for 1 < s <= 3 and all d > s. (The critical form with the exponents (3,3) is positive for s = 3 in every dimension; for l = 0 the margin is eta(1/(N-1/2)+1/(N+1/2)), N = (d-2)/2, for small eta.)
7. *Liouville theorem on R^3:* [R3, Proposition 5.1] for k = 3. There k >= 4 was assumed; for k = 3 the exponents used in R^{k+1} = R^4 are 3 and 3+kap with -b <= kap < 0, so they are > 1, sigma = 3+kap/2 in (2,3) is not an integer, N = 1; the rest of the proof ([H2, 6.1], [G2, 14.1] for all k >= 2) does not see k. (Second way: by 2.6 the limits satisfy (L2') of [G2, 14.1], and [G2, 14.1] with k = 3 applies directly.)

## 3. Growth on scales that are flat over a 4-plane or a 3-plane

**Proposition 3.1.** Let eps > 0, eps_4 > 0, let (q',f_e) be an effective field, 1 <= h_* <= t_* <= T^{1-eps}, and let L be a subspace such that for every r in [h_*,t_*] there is v_r with dist(x,v_r+L) <= T^{-eps}r for all x in E, |x| <= T^{eps/4}r. (T runs through a sequence -> infinity; h_*, t_*, L, q', f_e may depend on T; eps, C_f do not.)
(a) If dim L <= 4 and (S_gamma) holds, then D^e(h_*) <= T^{eps_4}D^e(t_*)(t_*/h_*)^gamma for large T.
(b) If dim L <= 3 and a' in (0,1), then D^e(h_*) <= T^{eps_4}D^e(t_*)(t_*/h_*)^{a'} for large T.
Proof. This is [R3, 6.5] (that is [G2, 15.1]). Let del = gamma in (a), del = a' in (b), and suppose that the claim fails for T = T_j -> infinity. Choose r_j in [h_*,t_*] with D^e(r)r^{del} <= 2D^e(r_j)r_j^{del} for all r in [h_*,t_*] and D^e(r_j)r_j^{del} >= D^e(h_*)h_*^{del} > T^{eps_4}D^e(t_*)t_*^{del}. Then f_e(r) <= f_e(t_*) <= CD^e(t_*) <= CT^{-eps_4}D^e(r_j) for r <= t_*, and, as D^e(r_j) <= C(t_*/r_j)^CD^e(t_*), J_j := t_*/r_j -> infinity. Let nu_j(F) = mu(r_jF)/(r_j^3D^e(r_j)). For 1 <= rho <= J_j, D^e(rho r_j) <= 2rho^{-del}D^e(r_j). By (2.1) (centre r_jp, radius rho r_j <= T^{1-eps}) and D^e_{r_jp}(rho r_j) <= CD^e(rho r_j)
(3.1) nu_j(B(p,r)) <= Crho^{-del}(rho/r)^{1-beta}r^3 for |p| <= rho, 0 < r <= rho, 1 <= rho <= J_j,
with C independent of j, rho; by [R3, (2.8)] h_{-b}(chi_rho nu_j) <= Crho^{3+b-3del}. As in [R3, 6.5]: nu_j(B(0,2^{i_0})) >= c > 0 for a fixed i_0; by the flatness at the scale r_j and 0 in E, supp nu_j cap B(0,rho) lies within 2T^{-eps} of L for large j; so after rotations a subsequence converges weakly to a measure nu != 0 on R^4 (respectively R^3). (3.1) passes to the limit: (S2) with A = 1-beta (respectively (L1)); (L2^-) by lower semicontinuity. (S3): by 2.6 the left side for nu_j is <= CD^e(rho r_j)^3rho^3/D^e(r_j)^3 <= Crho^{3-3del}; U_r[chi_rho nu_j](x) converges locally uniformly in (x,r), so Fatou's lemma gives (S3) for nu, as (L2') in [G2, 15.1]. The equation (S1) (respectively (L3)) is proved in [G2, 15.1] (it uses (5.4) of [G], (3.1) with an exponent 1-beta < 1, and the smallness of f_e; the dimension of the plane plays no role). By (S_gamma), respectively by 2.7, nu = 0, a contradiction. QED

*Remark.* So for [S3] the hypotheses (S1), (S2) (with some A < 1), (S3) are guaranteed. In addition one has h_{-b}(chi_rho nu) <= Crho^{3+b-3gamma} for b < 2.

## 4. The two regimes

Let 1/2 <= gamma < 7/9, (S_gamma), g < g_gamma (note g_gamma <= 5/3), and suppose that M = mu(B(0,T)) <= C_*T^g for a sequence T -> infinity. eps_* > 0 is small, then eps_1 <= eps_*/300, then the exponents eps_4, a' of 3.1. sigma denotes small positive numbers, which tend to 0 with these parameters and may change from line to line. Put h_1 = T^{7eps_1-1}t^2; by 2.2, h_1 >= 1 for large T.
*All scales r in [h_1,T^{1-3eps_1}] are flat over L_1:* for x in E, |x| <= T^{eps_1/4}r, 2.3 gives |x_{N_1}-b_1| <= CT^{eps_1-1}max(T^{eps_1/2}r^2,t_+^2) <= T^{-eps_1}r, because T^{eps_1-1}t_+^2 = T^{-4eps_1}h_1.

**4.1. Regime D** (dim L_1 = 4, lam T < T^{eps_*}t_2). Let t_3^5 = MT/a = t^4T and alpha = Mt_3^{-3} = at_3^2/T. As t < T^{5/6}: t_+ <= t_3 <= T^{13/15}. By [R3, 6.3] D^e(t_3) <= CT^{eps_*}alpha. Proposition 3.1(a) on [h_1,t_3] with L = L_1 gives D^e(h_1) <= T^sigma alpha(t_3/h_1)^gamma, and (2.1) with p = 0, R = h_1, r = 1 gives c_mu <= CD^e(h_1)h_1. So
(4.1) at_3^2T^{-1}(t_3/h_1)^gamma h_1 >= T^{-sigma}.

**4.2. Regime F** (all other cases; then lam T >= T^{eps_*}t_2; if dim L_1 <= 3, then lam = 1, t_2 = t). varpi = lam a, M = varpi t_2^4, t <= t_2 <= T^{-eps_*}lam T; D^e(t_2) <= Cvarpi t_2 ([R3, 6.4(a)]). Let h_2 = T^{7eps_1}t_2^2/(lam T); so h_1 <= h_2 <= T^{-eps_*/2}t_2. By 2.5 the scales r in [h_2,t_2] are flat over L_2, dim L_2 <= 3: the distance is <= T^{-eps_1}h_2 for |x| <= T^{eps_1}t_2. Proposition 3.1(b) with small a' gives D^e(h_2) <= T^sigma varpi t_2. Proposition 3.1(a) on [h_1,h_2] with L = L_1 gives D^e(h_1) <= T^sigma varpi t_2(h_2/h_1)^gamma. With (2.1) as before
(4.2) varpi t_2(h_2/h_1)^gamma h_1 >= T^{-sigma}.

## 5. The count

a = T^{-1-x}, t = T^tau; x >= -sigma, since a <= C/T.
*Regime D.* t_3 = T^{(4tau+1)/5}. (4.1) reads -2-x+(2+gamma)(4tau+1)/5+(1-gamma)(2tau-1) >= -sigma, that is (18-6gamma)tau >= 13-6gamma+5x-sigma. Hence
log_TM = 4tau-1-x >= (17-9gamma)/(9-3gamma)+x(1+3gamma)/(9-3gamma)-sigma >= g_gamma-sigma.
*Regime F.* lam = T^{-l}, t_2 = T^{tau_2}, 0 <= l <= 1-tau_2, t^4 = lam t_2^4. (4.2) reads -1-x-l+tau_2+gamma(2tau_2+l-1)+(1-gamma)(2tau_2-l/2-1) >= -sigma, that is
3tau_2 >= 2+x+(3/2)(1-gamma)l-sigma. With tau_2 <= 1-l this gives l <= 2(1-x)/(9-3gamma)+sigma. Hence
log_TM = 4tau_2-l-1-x >= 5/3+x/3-(2gamma-1)l-sigma >= 5/3-2(2gamma-1)/(9-3gamma)-sigma = (17-9gamma)/(9-3gamma)-sigma (as 2gamma-1 >= 0, the coefficient of x is positive).
In both cases M >= T^{g_gamma-sigma}, which contradicts M <= C_*T^g for small sigma and large T. So there is no such sequence. Finally (17-9gamma)/(9-3gamma) > 3/2 iff 34-18gamma > 27-9gamma iff gamma < 7/9. This proves Theorem R7. QED

## 6. Remarks

1. The threshold 7/9 is that of constructor H (`riesz-growth-codim-one/NOTE_H_to_S3.md`); his count uses the thickness h_1 = t^2/T of the FIRST level also in regime D.
2. Together with [G2] (s = 2), [R2] (non-integer s < 3), [H2], [H3], [H4], [H5] (s > 3) and (S_{3/4}) this gives Question 10.4 for all 1 < s < d-1 and all d; see `FINAL_all_s.md`.
3. *Points to attack:* 2.1 (R3, Sections 2-4 for s = 3), 2.6 (cubic estimate for s = 3), 2.7 (Liouville theorem for k = 3), the flatness of ALL scales in [h_1,t_3] over the same L_1, the order of the parameters (beta in (2.1) may depend on eps_*, so (S_gamma) is needed for every A < 1), the count in regime F.
