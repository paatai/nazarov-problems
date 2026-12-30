Curated by Paata Ivanisvili

# N055: thinness at the second level for integers s, all d (constructor R, supplement to constructor_R4.md)

30 December 2026. [R4] = `constructor_R4.md`, [R3] = `constructor_R3.md`, [G2] = `targets/riesz-growth-all-radii/constructor_G2.md`.

**Status: complete first version, checked only by the author.** Here s >= 2 is an integer, d >= s+2. No positivity condition.

## 1. Statement

Setting of [R3, 6.2] = [G2, 13.2]. By [R4, Theorem B] (k = s+1) there are orthogonal subspaces L_1, N_1 of R^d, dim L_1 <= s+1, b_1 in N_1, such that Y_1(r) := sup{|x_{N_1}-b_1| : x in E, |x| <= r} <= CT^{eps_1-1}r^2 for T^{eps_1}t <= r <= T_1 = T^{1-eps_1}. Suppose dim L_1 = s+1. The eigenvalues alpha_1 <= ... <= alpha_{s+1} < a of A_0 := **A** restricted to L_1 have a sum >= 0. Let lam = alpha_{s+1}/a > 0 (so |A_0| <= s lam a), varpi = lam a, t_2 = (M/varpi)^{1/(s+1)} >= t, and suppose (regime F) lam T >= T^{eps_*}t_2, where eps_1 is small compared with eps_*. Put T_2 = lam T^{1-3eps_1}; so T_2 >= T^{eps_*/2}t_2.

**Theorem C.** For every small eps_2 (eps_1 << eps_2 << eps_*) and all large T there is a subspace L_2 of L_1, dim L_2 <= s, N_2 = L_1 minus L_2 (orthogonal complement in L_1), b_2 in N_2 with
|x_{N_2}-b_2| <= T^{4eps_1}r^2/(lam T) for all x in E, |x| <= r, T^{eps_2}t_2 <= r <= T_2.
In particular (0 in E) every x in E with |x| <= T^{eps_2}t_2 has a distance <= T^{5eps_1+2eps_2}t_2^2/(lam T) from L_2. Moreover |q_{L_1}| <= T^{eps_2}varpi t_2, and for f = f_{x_0,varrho} as in [R4, Section 5], admissible for r in [T^{eps_2}t_2,T_2T^{-eps_2}]: int f p dmu <= T^{-c}varpi r^2int f dmu.

## 2. The external field on E

For x in E, |x| <= 8r, T^{eps_1}t_2 <= r <= T_2:
(2.1) |q+F(x)| <= |q_{L_1}|+Cvarpi r, |(q+F(x)).e-q_{L_1}.e| <= Cvarpi r for unit vectors e in L_1.
Proof. q+F(x) = q_{L_1}+A_0x_{L_1}+**A**(x_{N_1}-b_1)+(F(x)-**A**x). Here |A_0x_{L_1}| <= Cvarpi r; a|x_{N_1}-b_1|+|F(x)-**A**x| <= CT^{eps_1}a r^2/T <= CT^{-2eps_1}varpi r, because r <= lam T^{1-3eps_1} (and r >= T^{eps_1}t). QED

**Lemma 4.1 of [R4] in terms of the field.** Let g(y,R) = sup{|q+F(x)| : x in E cap B(y,2R)}. Then [R4, (4.1)] and [R4, 4.2] hold with ((|q|+a|y|)R)^2+(aR^2)^2 replaced by (R g(y,R))^2 (in (4.2): by (R_*g(y,R_*))^2).
Proof. In the proof of [R4, 4.1] the constant vector Q and the field F_{y,R} of the charges outside B(y,4R) occur only through Q+F_{y,R}(x), x in E cap B(y,2R), and by [R2, 4.1(3)]
Q+F_{y,R}(x) = q+F(x)+int_{B(0,T/8) minus B(y,4R)}K(x-x')dmu(x'), |int| <= C sum_{2^i>=R}2^{-is}mu(B(y,2^{i+1})) <= CR^{-1}U(y,R).
So |Q+F_{y,R}|R+u(y,4R) <= C{R g(y,R)+U(y,R)} on E cap B(y,2R), which is all that is used. In 4.2, R g(y,R) <= R_*g(y,R_*) for R <= R_*. QED

## 3. The mean potential

Repeat [R4, Section 5] with (a,t) replaced by (varpi,t_2), for T^{eps}t_2 <= r <= T_2T^{-eps/2}. The changes: M = varpi t_2^{s+1}, so MR_*^{1-s} <= varpi t_2^2 for R_* >= t_2, and varpi r^2 >= varpi t_2^2 = Mt_2^{1-s} >= cT^{1-s}. In 5.1 use test fields f'e, e in L_1: by (2.1) |q_{L_1}| <= CT^{eps/32}{T^{eps/16}P(r)/r+Mrho^{-s}+varpi r}, Mrho^{-s} <= varpi t_2 for rho >= t_2. In 5.2, R_*g(y,R_*) <= R_*(|q_{L_1}|+Cvarpi r) <= T^{-eps/8}(P(r)+varpi r^2). The iteration needs 8^Jr <= T_2T^{-eps/2}/8, which is possible for r <= T_2T^{-eps}. Result: int f p dmu <= T^{-eps/12}varpi r^2int f dmu for admissible f, T^{eps}t_2 <= r <= T_2T^{-eps}, and |q_{L_1}| <= T^{2eps}varpi t_2.

## 4. Thinness

As in [G2, 13.2]: choose eta <= eta_*(d,s) such that no eigenvalue of A_0 lies in [eta^2varpi,eta varpi); N_2 in L_1 is the span of the eigenvectors with alpha >= eta varpi (N_2 is not 0, since alpha_{s+1} = varpi), L_2 its complement in L_1, dim L_2 <= s; b_2 in N_2 with A_0b_2 = -q_{N_2}, |b_2| <= C_eta T^{2eps}t_2. Y_2(r) = sup{|x_{N_2}-b_2| : x in E, |x| <= r}. We go through [R4, Section 6] with (a,t,T_1) replaced by (varpi,t_2,T_2T^{-eps}) and heights x_{N_2}-b_2. In all places n, X lie in L_1, so by (2.1) and its proof the field acts as q_{L_1}+A_0x_{L_1}+O(T^{-2eps_1}varpi r) (component in L_1: O(a r^2/T) = O(varpi r^2/(lam T))).
*6.2 (rough localization):* unchanged, with E_0 = eta eta'varpi r/4 and Section 3.
*6.3:* Psi(x) = |x_{N_2}-b_2|^2-l|x_{L_2}|^6, w = Y_2(2r), l = 2^7w^2r^{-6}. For x in E, r <= |x| <= 2r: |x_{N_1}| <= 2Y_1(2r) <= CT^{eps_1-1}r^2 <= r/4 (r <= T_1/T^{2eps_1}) and |x_{N_2}| <= r/4, so |x_{L_2}| >= r/2 and Psi(x) < 0. The identity (6.1) becomes
int f{2eta varpi|x_{N_2}-b_2|^2-C_2w^2(eta^2varpi+|q_{L_1}|/r)-Cvarpi[(Y^*)^2(t_2/r)^{s+1}+w r^2/(lam T)]}dmu <= Cw^2r^{-2}int f p dmu:
the pairs with 2r <= |y| <= T_2 as before; those with |y| >= T_2/2 give <= Cw MT_2^{-s} = Cw varpi t_2^{s+1}T_2^{-s} <= Cw a t_2^2/T = Cw varpi t_2^2/(lam T), because (t_2/(lam T))^{s-1}T^{3s eps_1} <= T^{-(s-1)eps_*+3s eps_1} <= 1.
*6.4 (tiny masses):* unchanged (C_3 large; varpi r^2 >= cT^{1-s}).
*6.5:* assume w >= r^2/(lam T); R_* = T^{-eps_7}w, eps_7 = eps_2/(16s). By 4.2 in the form of Section 2, Z(y) = en(y,64R_*)+U(y,R_*)^2+(R_*g(y,R_*))^2, and R_*g(y,R_*) <= CT^{-eps_7}varpi r^2. Case I, w >= T^{-eps_7}t_2: unchanged. Case II, w < T^{-eps_7}t_2: the flat case of [R4, 4.1] is used with the (s+1)-dimensional subspace L_1 (k = s+1). For x, y in E cap B(0,2r), |(x-y)_{N_1}| <= 2Y_1(2r) <= CT^{eps_1-1}r^2 <= CT^{eps_1}w. So take rho_0 = CT^{eps_1}w/b_0, R = t_2; then as before en(y,rho) <= C_del(t_2/rho)^{2del}V(y,t_2) <= T^{-eps_2/2}(varpi r^2)^2 for rho_0 <= rho <= t_2, and the step from rho_0 to R_* costs a factor (rho_0/R_*)^{s-1} <= CT^{(s-1)(eps_1+eps_7)}, which is allowed as eps_1 <= eps_7.
*6.6:* Y_2(2^{-8}r) <= th_0Y^*+C_eta r^2/(lam T) for T^{eps_2}t_2 <= r <= T_2T^{-eps}/2.
*Iteration:* near the upper end Y_2(rho)rho^{-2} <= 2/rho <= CT^{eps}/T_2 = CT^{3eps_1+eps}/(lam T). So Y_2(r) <= CT^{3eps_1+eps}r^2/(lam T); as eps may be taken <= eps_1/10 and T^{-eps_1/10} absorbs constants, this is <= T^{4eps_1}r^2/(lam T). For r between T_2T^{-eps} and T_2 the bound is trivial up to the factor T^{eps}. With r = T^{eps_2}t_2 and |b_2| <= Y_2(r) (0 in E): |x_{N_2}| <= 2Y_2(r), |x_{N_1}| <= 2Y_1(r) <= CT^{eps_1}r^2/T. QED

*Use.* In [G2, 13.4], [R3, 6.4] the statements (b)-(d) (potential bound and thinness on the second level) may be replaced by Theorem C; so on both levels no positivity condition in R^d is needed.
