Curated by Paata Ivanisvili

# N055, Theorem S3 (N = 4, s = 3, m = 1/4): blind reconstruction, second reader

**Verdict: Theorem S3 is PROVED, WITH CHANGES, at LEVEL 2** (30 December 2026, 06:32 PT; fact (F) is used without proof, as allowed). Level 2 file opened at 06:08 PT. At level 1 I had only the scheme, no proof (see the log).
Read: blind_inputs/n055_S3_blind_statements.md, n055_S3_level2.md, CHECK_BRIEF.md, OWN_VM_RULES.md. Nothing else about the problem.

| step | verdict | remark |
|---|---|---|
| L1 (iii) => (H3) | PROVED | only use of (iii) |
| L2 field, L3 one-centre inequality | PROVED | L3 holds for every centre under (i), (ii) |
| L4 means over the centres | PROVED | cubic estimate for the mollified field |
| L5 linear term | PROVED | even without the logarithmic mean |
| L6 kernels | PROVED | closed form of S for b <= 1+a |
| L7 almost maximal points | PROVED | as stated |
| L8 radial functional | PROVED | (b) by a local functional concave in P; RL <= -0.057 |
| L9 cubic estimate | PROVED WITH CHANGES | one harmless hypothesis added |
| L10 point picking | REPLACED by L10' | weight (1+d\|q\|/r)^(-1/4): shorter, no logarithms; the original L10 was not checked |
| L11 limit | PROVED | with L10'; uses (F) |
| Theorem S3 | PROVED | from L1, L7, L8, L10', L11 |

No false statement was found in the level 2 file. Program and output: n055_S3_recon2_code/check_S3.py, check_S3.out (ALL PASS).

## 0. Conventions and elementary facts

m = 1/4, E = supp nu, om = 2 pi^2 = |S^3|, theta(y,r) = r^{-3}nu(B(y,r)), G(x) = 1/(2|x|^2), tau_r(w) = (1/2)max(|w|,r)^{-2}. Then grad G = -K and -Laplace G = om delta_0. "mean" is the mean value. C denotes constants that may depend on nu and on the balls in question. In (ii) one may increase A (because r <= rho), so 3/4 <= A < 1.

*Definitions (from the level 2 file).* (H1): for some C_1, A < 1 and all p: nu(B(p,r)) <= C_1r^{9/4} (r >= 1), <= C_1r^{3-A} (r <= 1). (H3): int_{B(0,R)}theta(y,r)^2dnu(y) = o(log(1/r)) as r -> 0, for every R. With v from (0.2) and P_y from (0.1): p_y = P_y/r, h_y(r) = r^{-2}mean_{dB(y,r)}(v-v(y))^2, H_y(t) = 2t^{-2}int_0^t r h_y dr, k_y(r) = mean over x in dB(y,r) of |d/dq((v(y)-v)/q)|^2, q = |x-y|. For 0 < t1 < t2 <= 1, L = log(t2/t1): xi(r) = 0 (r <= t1), L^{-1}log(r/t1) (t1 <= r <= t2), 1 (r >= t2).
Kernels: phi(t) = (1/2)t^4(3-2t)(1-t)^{-2}, k(t) = phi'(t)/(2t). For 0 < a <= 1 <= b, t = a/b, t0 = a/(1+a): S(a,b) = a^{-6}phi(t) if b >= 1+a, S(a,b) = a^{-6}[phi(t0)+k(t0)(t^2-t0^2)] if b <= 1+a. For 1 <= a <= b: S_o(a,b) = S_o(b,a) = a^{-6}S(1,b/a).

**(0.1)** Put P_y(r) = int_0^r t^{-3}nu(B(y,t))dt = (1/2)int_{|z-y|<r}(|z-y|^{-2}-r^{-2})dnu(z) (Fubini) and I(y,s) = (1/2)int_{|z-y|<s}|z-y|^{-2}dnu(z) = P_y(s)+(1/2)s^{-2}nu(B(y,s)). By (ii), for |y| <= rho, s <= rho, rho >= 1: I(y,s) <= C rho^m(s/rho)^{1-A}. Points have measure 0, and int_{|z-y|>t}|z-y|^{-3}dnu(z) <= C t^{-3/4} for t >= rho.

**(0.2)** v(x) = int[G(x-z)-(1/2)min(1,|z|^{-2})]dnu(z) converges locally uniformly, -Laplace v = om nu, and V = -grad v = int K(.-z)dnu(z) a.e. If x' in B(0,rho), d = |x-x'|, then |v(x)-v(x')| <= C(rho)d^{1-A} for d <= 1 and <= C(rho)d^{1/4} for d >= 1.
*Proof.* |v(x)-v(x')| <= I(x,3d)+I(x',2d)+C d int_{|z-x'|>=2d}|z-x'|^{-3}dnu(z). For d <= 1 use (0.1) with a fixed radius rho+3, and int_{|z-x'|>=2d}|z-x'|^{-3}dnu <= 3 int_{2d}^infty t^{-4}nu(B(x',t))dt <= C(d^{-A}+1). For d >= 1 use (0.1) with the radius rho+4d; the last term is <= C(rho)d.d^{-3/4}. []

**(0.3)** (Newton) mean_{dB(y,r)}G(.-z) = tau_r(y-z); so v(y)-mean_{dB(y,r)}v = P_y(r), and mean_{dB(x,r)}v-mean_{dB(y,r)}v = int[tau_r(x-z)-tau_r(y-z)]dnu(z). If mu is a radial probability measure with bounded density, then K*mu(x) = K(x)mu(B(0,|x|)).

**(0.4)** int_{B(0,R)}|V|^2dx <= C R^{5/2} for R >= 1 (hence also for balls B(y,R), with C depending on y).
*Proof.* Let nu_1 = nu restricted to B(0,2R), V = V_1+V_2 accordingly. On B(0,R): |V_2| <= 8 int_{|z|>2R}|z|^{-3}dnu <= CR^{-3/4}. And int|V_1|^2dx = om intint G(x-z)dnu_1dnu_1 <= om nu(B(0,2R)) sup_{|x|<2R}I(x,4R) <= C R^{9/4}R^{1/4}. []

**(0.5)** v is continuous and in H^1_loc; int grad v.grad eta dx = om int eta dnu for eta in H^1 with compact support, eta continuous (mollify eta). For every y and almost every direction e, r -> v(y+re) is locally absolutely continuous on (0,infty) with derivative e.grad v.

**(0.6)** (H1) implies (ii) (with A >= 3/4, which may be assumed in (H1)): for r >= 1, C_1r^{9/4} <= C_1rho^{9/4}(r/rho)^{3-A} because 3-A <= 9/4 and r <= rho; for r <= 1, C_1r^{3-A} <= C_1rho^{9/4-3+A}r^{3-A}. So everything proved under (i), (ii), (H3) holds under (i), (H1), (H3).

## L1. (iii) implies (H3): int_{B(0,R)}theta(y,r)^2dnu(y) = o(log(1/r))

Let R >= 1, y in B(0,R), 0 < r <= r_0 <= 1/4. As Phi lives on (1/2,4), F_r[chi_{2R}nu](y) = F_r[nu](y) =: f_y(r). From f_y(r) = f_y(r_0)+int_r^{r_0}U_t(y)dt/t we get f_y(r)^2 <= 2f_y(r_0)^2+2 log(r_0/r)int_0^{r_0}|U_t(y)|^2dt/t. Integrate over B(0,R), where chi_{2R} = 1: int f_y(r)^2dnu <= C(r_0)+2 log(1/r)eps(r_0), and eps(r_0) = int_{B(0,R)}int_0^{r_0}|U_t|^2(dt/t)dnu -> 0 as r_0 -> 0 by (iii) for 2R and dominated convergence. Hence ||f_.(r)||_{L^2(B(0,R),nu)} <= m_1(r)log^{1/2}(3/r) with m_1 bounded, m_1(r) -> 0. Because Phi = 1 on [1,2] and points have measure 0, theta(y,r) = r^{-3}sum_{i>=1}nu({2^{-i}r <= |z-y| < 2^{1-i}r}) <= sum_{i>=1}2^{-3i}f_y(2^{-i}r). By Minkowski, ||theta(.,r)|| <= sup_{s<=r}m_1(s) sum 2^{-3i}(log(3/r)+i)^{1/2} = o(log^{1/2}(1/r)). []

*Notation used below.* (H3) means: for each R there is a non-decreasing bounded function eta on (0,1], eta(0+) = 0, with int_{B(0,R)}theta(y,t)^2dnu(y) <= eta(t)log(3/t) for 0 < t <= 1.

## L2. The field

**(a)** For R >= 1, 0 < t <= 1/2: int_{B(0,R)}theta(x,t)^3dx <= C t int_{B(0,R+1)}theta(y,2t)^2dnu(y) <= C t eta(2t)log(3/t).
*Proof.* theta(x,t)^3 = t^{-9}nu(B(x,t))^2 int 1_{|x-y|<t}dnu(y), and nu(B(x,t)) <= nu(B(y,2t)); integrate in x first: <= C t^{-9}t^4 int_{B(0,R+1)}nu(B(y,2t))^2dnu(y). []

**(b)** V in L^3_loc: |V(x)| <= int|x-z|^{-3}dnu(z) = 3 int_0^infty theta(x,t)dt/t <= 3 int_0^{1/2}theta(x,t)dt/t+C(R) on B(0,R), and by (a) and Minkowski the L^3(B(0,R)) norm of the integral is <= C int_0^{1/2}(t log(3/t))^{1/3}dt/t < infty.

**(c)** With T = V V^T-(1/2)|V|^2 I: int T:DX dx = 0 for all X in W^{1,3}(R^4;R^4) with compact support, and, under (i), (ii) alone, for all X in Lip_0.
*Proof.* Let phi_e be a radial mollifier (support in B(0,e)), nu_e = nu*phi_e, V_e = V*phi_e = -grad(v*phi_e). Since V_e is a gradient and div V_e = om nu_e, T_e = V_eV_e^T-(1/2)|V_e|^2I satisfies div T_e = om nu_eV_e. For X in Lip_0: -int T_e:DX = om int X.V_enu_edx = (om/2)intint K(x-z).(X(x)-X(z))nu_e(x)nu_e(z)dxdz = (om/2)intint Psi_e dnu dnu, where Psi_e is the mollification in both variables of Psi(x,z) = K(x-z).(X(x)-X(z)). We have |Psi| <= C min(|x-z|^{-2},|x-z|^{-3}), Psi = 0 unless x or z is in supp X, and |.|^{-2} is superharmonic, so |Psi_e| <= C|x-z|^{-2} for all x, z and <= C|x-z|^{-3} for |x-z| >= 4; this majorant (restricted to: x or z in a neighbourhood of supp X) is nu x nu integrable by (0.1). Psi_e -> Psi off the diagonal, which has measure 0. So the right side tends to (om/2)intint Psi = 0 by (i), and T_e -> T in L^1_loc by (0.4). For X in W^{1,3} mollify X and use T in L^{3/2}_loc. []

## L3. One-centre inequality (needs only (i), (ii); any centre)

Let y = 0, r = |x|, U = v(0)-v, U_r = dU/dr = V.x/|x|; 0 < t1 < t2 <= 1, L, xi, g = xi r^{-4}, b(r) = 2 int_r^infty t^{-3}xi dt as in the level 2 file; b' = -2 xi r^{-3}; b = r^{-2} for r >= t2; b = b(0) on [0,t1].

**(a)** int(2b/r^2+2g)U_r^2dx <= int g|V|^2dx < infty.
*Proof.* For X = f(r)x: T:DX = -f|V|^2+rf'U_r^2-(1/2)rf'|V|^2. Take f = b(r)max(r,s)^{-2}, 0 < s < t1; X is Lipschitz, |X| = r^{-3}, |DX| <= Cr^{-4} for r >= 1. By L2(c) with a cut-off at |x| ~ R (error <= C R^{-4}int_{B(0,2R)}|V|^2 <= CR^{-3/2}) int T:DX = 0. For r > s, rf' = -2g-2b/r^2, so T:DX = g|V|^2-(2g+2b/r^2)U_r^2; for r < s, T:DX = -b(0)s^{-2}|V|^2 <= 0. Hence int_{|x|>s}(2g+2b/r^2)U_r^2 <= int g|V|^2, finite by (0.4). Let s -> 0. []

**(b)** om int g(|x|)(v(x)-v(0))dnu(x) = int g|V|^2dx+int g'(r)U U_rdx. This is (0.5) with eta = g(v-v(0))zeta(x/R); by (0.2), (0.4) the terms with grad zeta are <= CR^{-5+1/4}(R^{5/2}R^4)^{1/2} = CR^{-3/2} -> 0, and all integrals converge absolutely. []

**(c)** With q = U/r, h(r) = mean_{dB(0,r)}q^2, k(r) = mean_{dB(0,r)}|dq/dr|^2, H(t) = 2t^{-2}int_0^t r h dr:
om^{-1}int[(2b/r^2+2g)U_r^2+g'U U_r]dx = (1/(2L)){(h+H)(t2)-(h+H)(t1)}+int_0^infty(2br^3+2 xi r)k dr.
*Proof.* On a ray put U_r = q+rq'. Then r^3[(2b/r^2+2g)U_r^2+g'UU_r] = (2br^3+2 xi r)q'^2+(2br-2xi/r+xi')q^2+(1/2)(4br^2+r xi')(q^2)'. Here r xi' = 1/L on (t1,t2) and 0 elsewhere, and (br^2)' = 2br-2xi/r. Integrate the last term by parts over (s,R): the coefficient of q^2 becomes -(br^2-xi)', and the boundary terms are (1/(2L))(q^2(t2)-q^2(t1)) and [2br^2q^2]_s^R. The latter tends to 0 in the mean over the rays (as s -> 0: 2b(0)U^2 -> 0 by continuity of v; as R -> infty: 2q^2 = O(R^{-3/2})). An elementary integration gives br^2-xi = (r^2/(2L))(t1^{-2}-t2^{-2}) for r <= t1, (1-r^2/t2^2)/(2L) for t1 <= r <= t2, 0 for r >= t2; so -int(br^2-xi)'h dr = L^{-1}[t2^{-2}int_0^{t2}rh-t1^{-2}int_0^{t1}rh] = (H(t2)-H(t1))/(2L), finite because h(r) <= Cr^{-2A}. [] (Tested numerically on a profile U, program part 7.)

**(d)** (a)-(c) give, for every y in R^4, with h_y, H_y, k_y formed at the centre y (b = r^{-2}, xi = 1 for r >= t2):
**int xi(|x-y|)|x-y|^{-4}(v(x)-v(y))dnu(x) >= 4 int_{t2}^infty r k_y(r)dr-(h_y(t1)+H_y(t1))/(2L).** []

## L4. Means over the centres (nu satisfies (i), (ii), (H3))

phi: radial, smooth, >= 0, support in B(0,1), int phi = 1, phi >= c_0 > 0 on B(0,1/2); phi_e = e^{-4}phi(./e), V_e = V*phi_e, nu_e = nu*phi_e. Fix R and write lg = log(1/e); o(.) is for e -> 0.

**Step 1 (oscillation).** O_e(x)^2 := mean_{B(x,e)}|V-V_e(x)|^2. Then int_{B(0,R)}O_e^3dx = e o(lg), int_{B(0,R)}|V-V_e|^3dx = e o(lg), int_{B(0,R)}nu_e^3dx <= e^{-2}o(lg).
*Proof.* Let a, a' in B(x,e). The part of nu in {|z-x| >= 4e} contributes to |V(a)-V(a')| at most C e int_{|z-x|>=4e}|z-x|^{-4}dnu <= C f_e(x), f_e(x) = e int_{4e}^infty theta(x,t)t^{-2}dt. The part in B(x,4e) contributes at most W_e(a)+W_e(a'), W_e(a) = int_{B(a,5e)}|a-z|^{-3}dnu(z) = 3 int_0^{5e}theta(a,t)dt/t+theta(a,5e). So O_e(x)^3 <= C f_e(x)^3+C mean_{B(x,e)}W_e^3+C(mean_{B(x,e)}W_e)^3, and |V-V_e|(x) <= C(f_e+W_e)(x)+C mean_{B(x,e)}W_e. By L2(a) and Minkowski, with eta for the ball B(0,R+2): ||W_e||_3 <= C int_0^{5e}(t eta(2t)log(3/t))^{1/3}dt/t+... <= C(e eta(10e)(1+lg))^{1/3}. In ||f_e||_3 <= e int_{4e}^{1/2}||theta(.,t)||_3t^{-2}dt+Ce split at t = sqrt(e): the first part is <= C(eta(2 sqrt e)(1+lg))^{1/3}e.e^{-2/3}, the second <= C(1+lg)^{1/3}e.e^{-1/3}. So both cubes are e o(lg). Finally nu_e(x) <= C e^{-1}theta(x,e) and L2(a). []

**Step 2 (cubic estimate).** For chi >= 0 in C_c^infty: int chi|V_e|^2nu_edx = o(lg).
*Proof.* By L2(c), T*phi_e is divergence free; div T_e = om nu_eV_e. So om int chi|V_e|^2nu_e = int chi V_e.div(T_e-T*phi_e) = -int(T_e-T*phi_e):D(chi V_e). Now (VV^T)*phi_e(x)-V_eV_e^T(x) = int phi_e(x-a)(V(a)-V_e(x))(V(a)-V_e(x))^Tda, so |T_e-T*phi_e| <= C O_e^2; and |DV_e(x)| = |int grad phi_e(x-a)(V(a)-V_e(x))da| <= C e^{-1}O_e(x). Hence the integral is <= C e^{-1}int_{supp chi}O_e^3+C||O_e||_3^2||V_e||_3 = o(lg)+o(1). []

**Step 3.** int_{B(0,R)}mean_{B(y,2r)}|V|^2dnu(y) = o(log(1/r)).
*Proof.* With e = 4r and chi = 1 on B(0,R+1): r^{-4}nu(B(x,2r)) <= C nu_e(x), so the left side is <= C int chi|V|^2nu_e <= 2C int chi|V_e|^2nu_e+2C||V-V_e||_3^2||nu_e||_3 (norms on supp chi) = o(lg)+(e o(lg))^{2/3}e^{-2/3}o(lg)^{1/3} = o(lg). []

**Step 4.** int_{B(0,R)}(h_y(r)+H_y(r))dnu(y) = o(log(1/r)).
*Proof.* v(y) = mean_{dB(y,r)}v+P_y(r), so h_y(r) <= 2r^{-2}mean_{dB(y,r)}(v-mean_{dB(y,r)}v)^2+2p_y(r)^2 <= C mean_{B(y,r)}|V|^2+2p_y(r)^2 (Poincare-trace inequality on a ball, scale invariant). By Minkowski and (H3), ||p_.(r)||_{L^2(B(0,R),nu)} <= r^{-1}int_0^r||theta(.,t)||dt = o(log^{1/2}(1/r)). With Step 3 this gives h; and int H_y(r)dnu = 2r^{-2}int_0^r t(int h_y(t)dnu)dt = o(log(1/r)). []

## L5. The linear term (nu satisfies (i), (ii), (H3))

Let F in C^1(R x R^4;R^4), F(s,y) = 0 for |y| >= R_0, X(y) = F(v(y),y). For t > 0 put A_t = intint_{|x-y|>t}X(y).K(y-x)dnu(x)dnu(y). **Claim: A_t -> 0 as t -> 0. Consequently, for fixed t2, int F(v(y),y).[int xi(|x-y|)(x-y)|x-y|^{-4}dnu(x)]dnu(y) = -L^{-1}int_{t1}^{t2}A_tdt/t -> 0 as t1 -> 0** (because xi(r) = L^{-1}int_{t1}^{t2}1_{r>t}dt/t).
*Proof.* X is continuous with compact support, X in W^{1,3} (DX = F_s(v,.)(grad v)^T+D_yF, L2(b)), and |X(x)-X(y)| <= C|x-y|^{1-A} for |x-y| <= 1 by (0.2).
(1) With the notation of L2(c), om int X.V_enu_edx = -int T_e:DX -> -int T:DX = 0, since T_e -> T in L^{3/2}(B(0,R_0)).
(2) int X.V_enu_edx = intint X(a).V_e(a)phi_e(a-y)da dnu(y). Replacing X(a) by X(y) costs at most C e^{1-A}int_{B(0,R_0+1)}int min(|y-z|^{-3},e^{-3})dnu(z)dnu(y) <= C e^{1-A}int_{B(0,R_0+1)}[theta(y,e)+int_e^1theta(y,t)dt/t+1]dnu(y) <= C e^{1-A}(1+lg)^{3/2} -> 0 by (H3). So int X(y).(K*phi_e*phi_e*nu)(y)dnu(y) -> 0, and by (0.3) K*phi_e*phi_e(x) = K(x)M(|x|/e) with M(s) = int_{B(0,s)}phi*phi, 0 <= M <= Cs^4, M = 1 on [2,infty).
(3) K(x)(1_{|x|>t}-M(|x|/t)) is odd, vanishes for |x| >= 2t and is <= C t^{-3}. By antisymmetry A_t-intint X(y).K(y-x)M(|x-y|/t)dnu dnu = (1/2)intint(X(y)-X(x)).K(y-x)(1_{|x-y|>t}-M)dnu dnu, which is at most C t^{1-A}int_{B(0,R_0+1)}theta(y,2t)dnu(y) -> 0. []

## L6. The kernels

phi(t) = (1/2)t^4(3-2t)(1-t)^{-2}, k(t) = phi'(t)/(2t) = (1/2)t^2(6-8t+3t^2)(1-t)^{-3}, t = a/b, t0 = a/(1+a); S and S_o as in the level 2 file. Let B = b^{-2}.

**Formulas.** phi(t) = (1/2)sum_{j>=2}(j+1)t^{j+2}. For 1 <= b <= 1+a: a^2S(a,b) = (1/2)[(6+4a+a^2)(1+a)^{-1}B-(3+3a+a^2)(1+a)^{-3}]. In particular S(1,b) = (11/4)b^{-2}-7/16 for 1 <= b <= 2, S(1,1) = 37/16. (Exact check: program part 1.)

**(a)** Let |x| = a <= 1 < |z| = b, c = cos(x,z), D = |x-z|^2 = a^2+b^2-2abc, Y(c) = (1/2)min(1,1/D)-(1/2)b^{-2}-ac b^{-3}. Claim: a^{-4}Y(c) <= S(a,b).
*Proof.* By the generating function sum t^jU_j(c) = (1-2tc+t^2)^{-1}, U_0 = 1, U_1 = 2c, |U_j| <= j+1: (1/2)D^{-1}-(1/2)b^{-2}-acb^{-3} = (1/2)b^{-2}sum_{j>=2}t^jU_j(c) <= b^{-2}t^{-2}phi(t) = a^{-2}phi(t). This proves the claim for b >= 1+a.
Let b <= 1+a. Where D <= 1, Y = 1/2-(1/2)b^{-2}-acb^{-3} is decreasing in c; where D >= 1, Y is convex in c. So Y <= max(Y(c_1),Y(-1)), where D = 1 at c_1.
At c_1: 2abc_1 = a^2+b^2-1 and Y(c_1) = (1/2)[1-2B+(1-a^2)B^2], convex in B on [(1+a)^{-2},1]. At B = (1+a)^{-2}, c_1 = 1 and Y = a^4.a^{-6}phi(t0) > 0; at B = 1 it is -a^2/2 < 0. So a^{-4}Y(c_1) <= a^{-6}phi(t0) <= S(a,b).
At c = -1: a^{-4}Y(-1) = a^{-6}phi_-(t), phi_-(t) = phi(-t) = (1/2)t^4(3+2t)(1+t)^{-2} <= phi(t). As a function of t^2 it has the slope k_-(t) = (1/2)t^2(6+8t+3t^2)(1+t)^{-3}, increasing on (0,1] because its logarithmic derivative is >= 2/t-3/(1+t) > 0. Here t0 <= t <= a, and k_-(a) <= k(t0): with a = t0/(1-t0), 2t0^{-2}(1-t0)^3[k(t0)-k_-(a)] = t0(8-12t0+6t0^2-t0^3) > 0 as t0 <= 1/2. So phi_-(t) <= phi(t0)+k(t0)(t^2-t0^2) = a^6S(a,b). []

**(b)** Let |x| = a > 1. If |z| <= a then tau_a(z) = a^{-2}/2 is the maximum of tau_a, so tau_a(x-z)-tau_a(z) <= 0. If |z| = b > a, scale by a and apply (a) with |x| = 1: a^{-4}[tau_a(x-z)-tau_a(z)] <= a^{-6}[S(1,b/a)+(x.z/a^2)(b/a)^{-4}] = S_o(a,b)+x.z a^{-4}b^{-4}. []

**(c)** For fixed a, S(a,b) is a convex increasing C^1 function of B, S -> 0 and dS/dB -> 0 as B -> 0: it is a^{-6}phi with phi = (1/2)sum(j+1)(t^2)^{(j+2)/2} up to b = 1+a and then its tangent. For fixed b, a^2S(a,b) is non-decreasing in a in (0,1]: for b >= 1+a it is (1/2)sum(j+1)a^{j-2}b^{-j-2}; for b <= 1+a it is affine in B with d/da = (4+2a+4a^2+4a^3+a^4)/(2(1+a)^4) at B = 1 and (4+6a+2a^2)/(2(1+a)^4) at B = (1+a)^{-2}, both positive; the two parts match at b = 1+a. Hence a^2S(a,b) <= S(1,b), a^2S(a,1) <= 37/16. And 0 <= S(1,b) <= 37b^{-4} (b <= 2: S(1,b) <= 37/16; b >= 2: S(1,b) = phi(1/b) <= 6b^{-4}), so 0 <= S(a,b) <= 37a^{-2}b^{-4}, and 0 <= S_o(a,b) <= 37a^{-2}b^{-4} <= 37a^{-3}b^{-3} for 1 <= a <= b. []

## L7. Almost maximal points. nu != 0 satisfies (i), (H1), (H3); 0 < eps <= 1/20

**(a) Normalization.** P_x(kap) <= C_1/(1-A)+4C_1kap^{1/4}, so s* = sup{kap^{-m}P_x(kap): x in E, kap >= 1} is finite, and s* > 0. Choose x_0 in E, kap_0 >= 1 with kap_0^{-m}P_{x_0}(kap_0) > (1-eps)s*. Replace nu by c nu(x_0+kap_0 .) with c kap_0^{2+m}s* = 1. (i), (H1), (H3) stay true (with other constants), P_x(kap) becomes P_{x_0+kap_0x}(kap_0kap)/(kap_0^ms*). So now: **0 in E, P_0(1) > 1-eps, P_x(kap) <= kap^m for all x in E, kap >= 1.** By (H1), int_{|x-y|<=1}|x-y|^{-2}dnu(x) <= C uniformly in y.

**(b) The weight.** Let eta >= 0 be smooth, supp eta in (1,1+eps), int eta = 1, Pi(y) = int eta(kap)P_y(kap)dkap, vt = v-Pi = int eta(kap)mean_{dB(.,kap)}v dkap (v convolved with a smooth compactly supported density, so smooth), Gt = grad vt, s = (Pi-1+2eps)_+, w = chi_Lam^2s^2. On E: Pi <= (1+eps)^{1/4}, so 0 <= s <= 3eps.
*Pairs:* (w(y)-w(x))(Pi(y)-Pi(x)) >= -|chi_Lam(y)-chi_Lam(x)|^2(s(x)^3+s(y)^3). *Proof.* If s(x) = 0 or s(y) = 0 the left side is >= 0. Otherwise let p = s(y), q = s(x), c = chi_Lam(y), d = chi_Lam(x); Pi(y)-Pi(x) = p-q, and (c^2p^2-d^2q^2)(p-q)+(c-d)^2(p^3+q^3) is a quadratic form in (c,d); for p >= q (the other case is symmetric) its diagonal coefficients p^2(p-q)+p^3+q^3 and p^3+q^3-q^2(p-q) are positive and its discriminant condition reads (p-q)^2(p^4+p^3q-p^2q^2+pq^3+q^4) >= 0 (exact check: program part 1), true because p^4+q^4 >= 2p^2q^2. []
*Good Lam:* J(Lam) = int_{B(0,Lam)}s^2dnu satisfies J <= C Lam^{9/4}, and J(1) > 0 because s is continuous, 0 in E, s(0) >= P_0(1)-1+2eps > eps. If J(4Lam) > 40J(Lam) for all large Lam, J would grow at least like 40^j on 4^j; but 4^{9/4} < 23. So **J(4Lam) <= 40J(Lam) for arbitrarily large Lam.**

**(c) Averaging.** Go(y) = int_{|x-y|>1}(x-y)|x-y|^{-4}dnu(x). Multiply L3(d) by w(y) and integrate in dnu(y) (w is bounded with compact support; for t1 > 0 all integrals converge absolutely, by (0.1), (0.2)). By L4 the term with (h+H)(t1)/(2L) tends to 0 as t1 -> 0. On the right side:
- |x-y| > 1, kap = |x-y|, x, y in E: by (0.3), v(x)-v(y) = P_x(kap)-P_y(kap)+int[tau_kap(x-z)-tau_kap(y-z)]dnu(z), and P_x(kap) <= kap^m.
- |x-y| <= 1: v(x)-v(y) = [Pi(x)-Pi(y)]+[vt(x)-vt(y)-Gt(y).(x-y)]+Gt(y).(x-y).
 The Pi-part is, by antisymmetry and (b), -(1/2)intint_{|x-y|<=1}(w(y)-w(x))(Pi(y)-Pi(x))xi|x-y|^{-4} <= intint_{|x-y|<=1}|chi_Lam(y)-chi_Lam(x)|^2s(y)^3|x-y|^{-4}dnu dnu <= C Lam^{-2}.3eps.J(4Lam) <= C_2 eps Lam^{-2}int w dnu for good Lam.
 The second part is O(|x-y|^{-2}) after multiplication by |x-y|^{-4}; as t1 -> 0, xi -> 1 for |x-y| > 0 and dominated convergence applies.
 The linear part is int w Gt.[int xi(|x-y|)(x-y)|x-y|^{-4}dnu(x)]dnu(y)-int w Gt.Go dnu, and the first integral tends to 0 by L5 with F(s',y) = chi_Lam(y)^2((s'-vt(y)-1+2eps)_+)^2Gt(y), which is C^1 and equals w(y)Gt(y) for s' = v(y).
Let t1 -> 0, then t2 -> 0, and take a good Lam with C_2Lam^{-2} <= 1. As int w dnu > 0, there is y in E with w(y) > 0, so Pi(y) > 1-2eps, and, since k_y >= (p_y')^2 (p_y(r) is the mean over dB(y,r) of q = (v(y)-v)/r),
4 int_0^infty r p_y'^2dr <= eps + I + II' + III' - Gt(y).Go(y), where
I = int_{|x-y|>1}|x-y|^{-4}(|x-y|^m-P_y(|x-y|))dnu(x), II' = intint_{|x-y|>1}|x-y|^{-4}[tau_{|x-y|}(x-z)-tau_{|x-y|}(y-z)]dnu(z)dnu(x), III' = int_{|x-y|<=1}|x-y|^{-4}[vt(x)-vt(y)-Gt(y).(x-y)]dnu(x). []

**(d) Radial form.** Let y = 0, and let Nin, Nout be the images of nu on {|x| <= 1}, {|x| > 1} under x -> |x|; P = P_y, p = P/r. Then P(r) <= r^m for r >= 1, P(1+eps) >= Pi(y) > 1-2eps, and
**4 int_0^infty r p'^2dr <= int a^{-4}(a^m-P(a))dNout(a)+intint S dNin(a)dNout(b)+(1/2)intint S_o dNout dNout+(1/2)Nout((1,1+eps))^2+eps.**
*Proof.* II': by L6(b), II' <= intint_{|z|>|x|>1}[S_o(|x|,|z|)+x.z|x|^{-4}|z|^{-4}] <= (1/2)intint S_o dNout dNout+(1/2)|Go|^2; for the last term note that intint_{|x|,|z|>1}x.z|x|^{-4}|z|^{-4} = |Go|^2 and that the part {|x| = |z|} of it is a sum of squares.
III': vt(x)-vt(0)-Gt(0).x = int eta(kap)int[tau_kap(x-z)-tau_kap(z)-1_{|z|>kap}x.z|z|^{-4}]dnu(z)dkap. For |z| < kap the bracket is <= 0; for |z| > kap > 1 it is <= (1/2)min(1,|x-z|^{-2})-(1/2)|z|^{-2}-x.z|z|^{-4} <= |x|^4S(|x|,|z|) by L6(a). So III' <= intint S dNin dNout.
-Gt.Go: Gt(0) = int eta(kap)int_{|z|>kap}z|z|^{-4}dnu dkap = Go-e with |e| <= Nout((1,1+eps)). So (1/2)|Go|^2-Gt.Go = -(1/2)|Go|^2+e.Go <= (1/2)|e|^2. []

## L8. The radial functional

Data: Nin a finite measure on (0,1], Nout a measure on [1,infty), finite on bounded sets; n = Nin((0,1]); N(r) = Nin((0,r]) (r < 1), N(r) = n+Nout([1,r]) (r >= 1); P(r) = int_0^r t^{-3}N dt, p = P/r. Assumed: P(1) = 1, P(r) <= r^m for r >= 1. En = 4 int_0^1 r p'^2dr;
RL = I+II+III+(1/2)Nout({1})^2-En-Eo, I = int a^{-4}(a^m-P)dNout, II = intint S dNin dNout, III = (1/2)intint S_o dNout dNout, Eo = 4 int_1^infty r p'^2dr.
**Claim: RL < 0.**

*First facts.* N(r) = r^3P'(r) a.e.; n > 0 as P(1) = 1; for r > 1, 1+N(1)(1-r^{-2})/2 <= P(r) <= r^{1/4}, so n+Nout({1}) = N(1) <= 1/4. (3/8)r^{-2}N(r) <= P(2r), so N(r) <= C r^{9/4}; all integrals below converge and all boundary terms at infinity vanish. int_{(0,1]}a^{-2}dNin = 2P(1)+n = 2+n. Put
Q = int_1^infty r^{-1}P'^2dr, La = int_1^infty r^{-7/4}P'dr, R = int_1^infty r^{-3}P^2dr; int_1^infty r^{-2}PP'dr = R-1/2.
Reference case: P*(r) = r^{1/4} on [1,infty), that is Nout* = (1/4-n)delta_1+(9/16)b^{5/4}db, Nout*([1,r]) = (1/4)r^{9/4}-n.

**Step 1.** I-Eo = -3Q+(15/4)La-2.
Indeed F(a) = a^{-4}(a^m-P(a)) is continuous, F(1) = 0, so I = -int_1^infty F'N dr = int[(15/4)r^{-7/4}P'-4r^{-2}PP'+r^{-1}P'^2]dr; and Eo = 4 int r^{-1}(P'-P/r)^2dr = 4Q-8(R-1/2)+4R = 4Q-4(R-1/2)+2.

**Step 2.** With z1 = int_1^infty S(1,b)(9/16)b^{5/4}db and c1 = z1+37/64+11/2:
III <= c1[(15/4)La-n]+(11/2)[n+2+Q-4R]+(37/32)n^2-(111/16)Q, with equality for P = P*.
*Proof.* For a >= 1 put J(a) = int_{[a,infty)}S(1,b/a)dNout(b), N_-(a) = N(a-) for a > 1, N_-(1) = n. Let g(b) = (dS/dB)(1,b/a), B = (b/a)^{-2}: by L6(c) g is non-increasing in b, g(a) = 11/4, g(infty) = 0. As (d/db)S(1,b/a) = -2a^2b^{-3}g(b), Fubini and N = b^3P' give
J(a) = -(37/16)N_-(a)+2a^2int_a^infty g P'db = -(37/16)N_-(a)-(11/2)a^2P(a)+2a^2int_{(a,infty)}P(b)(-dg(b)).
In the last integral P(b) <= b^{1/4}, with equality for P*. By scaling, 2a^2int b^{1/4}(-dg) = c a^{9/4}; the case P*, where J(a) = a^{9/4}z1 for a > 1, N_- = a^{9/4}/4, shows c = c1. So J(a) <= c1a^{9/4}-(37/16)N_-(a)-(11/2)a^2P(a).
Now III = int_{[1,infty)}a^{-6}[J(a)-(1/2)S(1,1)Nout({a})]dNout(a), and (N_-(a)+(1/2)Nout({a}))dNout(a) = (1/2)d(N^2) on [1,infty) with the initial value n^2. So III <= c1 int a^{-15/4}dNout-(11/2)int a^{-4}P dNout-(37/32)int a^{-6}d(N^2). Integrate by parts, N = a^3P': the three integrals are -n+(15/4)La; -n-int(a^{-4}P)'N da = -n+4(R-1/2)-Q; -n^2+6Q. []

**Step 3.** So I-Eo+III <= T(P) := -(71/16)Q-22R+(15/4)(1+c1)La+const(n), concave in P. With D = P*-P >= 0, D(1) = 0, int a^{-7/4}D' = (7/4)int a^{-11/4}D and concavity:
T(P)-T(P*) <= {(7/4)[71/32-(15/4)(1+c1)]+44}int_1^infty a^{-11/4}D da <= 0, because the factor is 1.4326...-(105/16)z1 = -5.244... < 0 (program part 3).
By the equality in Step 2 and Eo* = 3/2, I* = 0: T(P*) = -3/2+III* = -3/2+(37/32)(1/4-n)^2+(1/4-n)z1+(3/8)z1, since intint_{1<a<b}S_o(9/16)^2(ab)^{5/4} = (9/16)z1 int_1^infty a^{-5/2}da = (3/8)z1.

**Step 4.** II <= 1.2+1.5n+(37/16)(1/4-n)(2+n).
For fixed a in (0,1], as in Step 2 (convexity of S in B and P <= P*): int S(a,b)dNout(b) <= int S(a,b)dNout*(b) = (1/4-n)S(a,1)+a^{-2}z(a), z(a) = a^2int_1^infty S(a,b)(9/16)b^{5/4}db. By L6(c) S(a,1) <= (37/16)a^{-2}, z is non-decreasing, z(1) = z1. **z(a) <= 0.6+0.9a^2 on (0,1]**: explicit formula for z and the 200 inequalities z((i+1)/200) <= 0.6+0.9(i/200)^2 in interval arithmetic (program part 2, smallest margin 0.0528). Integrate with int a^{-2}dNin = 2+n. The same program gives **z1 = 1.01749...**

**Step 5.** Together with Nout({1}) <= 1/4-n: RL <= A(n)-3/2-En, A(n) = 1.2+1.5n+(37/16)(1/4-n)(2+n)+1.02(5/8-n)+(53/32)(1/4-n)^2, which is decreasing on (0,1/4] (A' <= 1.5-1.02-(37/16)(7/4) < 0).

**Step 6.** Lower bounds for En. Let sig = log(1/r) >= 0; En = 4 int_0^infty(dp/dsig)^2dsig, p = 1 at sig = 0. As N <= n on (0,1), P(r) >= 1-(n/2)(r^{-2}-1), so p >= psi_n(sig) = (1+n/2)e^{sig}-(n/2)e^{3sig}, decreasing in n.
(i) En >= 4(psi_n(sig)-1)^2/sig whenever psi_n(sig) >= 1 (Cauchy-Schwarz on (0,sig)). e^{sig} = 7/4, n <= 1/5: psi >= 1.3890, En >= 1.082. e^{sig} = 2, n <= 3/20: psi >= 1.55, En >= 1.745. e^{sig} = 2, n <= 1/10: psi >= 1.7, En >= 2.827. (With e^{sig} = 9/4, n <= 1/10: psi >= 1.7929, En >= 3.10. So the numbers 1.006, 1.641, 2.984 of the level 2 file are correct too.)
(ii) En >= 3/4 for all n <= 1/4: let lam = psi_{1/4}' = (9/8)e^{sig}-(3/8)e^{3sig} on [0,(1/2)log 3], lam = 0 beyond; lam is >= 0 and non-increasing. So int lam p' = int(-dlam)(p-1) >= int(-dlam)(psi_{1/4}-1) = int lam^2, and int p'^2 >= 2 int lam p'-int lam^2 >= int lam^2 = 3/16.

**Step 7.** A is decreasing, so A(n)-3/2-En is at most
0.6921-0.75 on [1/5,1/4]; 0.9234-1.082 on [3/20,1/5]; 1.1513-1.745 on [1/10,3/20]; 1.5974-2.827 on (0,1/10] (program part 4). **So RL <= -0.057 < 0.** []
(Test on 60 random admissible data, every term computed from its definition: bound - RL >= 0.149, program part 6.)

## Corollary of L7, L8: there is no nu != 0 with (i), (H1), (H3)

Suppose there is one. For eps = 1/j, j >= 20, L7(d) gives data Nin^j, Nout^j, P^j with P^j(r) <= r^m (r >= 1), P^j(1+1/j) > 1-2/j and L7(d). With absolute constants: N^j(r) <= Cr^{9/4} for r >= 1; int_{(0,1]}a^{-2}dNin^j <= 2P^j(1)+N^j(1) <= C; so by 0 <= S <= 37a^{-2}b^{-4}, S_o <= 37a^{-3}b^{-3} the right side of L7(d) is bounded, and int r(p^j')^2dr <= C. Hence p^j(r) <= p^j(1)+(C log(1/r))^{1/2} and P^j(r) <= r(1+C log^{1/2}(1/r)) for r < 1, N^j(r)r^{-2} <= (8/3)P^j(2r) -> 0 as r -> 0, uniformly in j.
For a subsequence Nin^j -> Nin, Nout^j -> Nout weakly on (0,1], [1,infty) (no mass is lost at 0), P^j -> P locally uniformly on (0,infty), because P(r) = (1/2)int(a^{-2}-r^{-2})_+dN(a) and the part a < d is uniformly small as d -> 0. So P(1) = 1 and P(r) <= r^m for r >= 1. In the limit: the energy is lower semicontinuous; I, II, III converge (continuous integrands; the parts a < d and b > R are uniformly small: int_{a<d}a^{-2}dNin^j <= 2P^j(d)+d^{-2}N^j(d) -> 0, and int_{b>R}b^{-15/4}dNout^j <= CR^{-3/2}); limsup Nout^j((1,1+1/j)) <= Nout({1}). So the limit data satisfy RL >= 0, against L8. []

## L9. Absolute estimate for the square function

Let nu satisfy (i), (ii), (H3), p in R^4, B >= 1 with: nu(B(p,4)) <= B; |v(x)-v(p)| <= B on B(p,3); int_{|x-y|<=1}|x-y|^{-2}dnu(x) <= B for y in B(p,3); int_{|x-y|>1}(|x-y|^{-4}|v(x)-v(y)|+|x-y|^{-3})dnu(x) <= B for y in B(p,2). (The bound of the term |x-y|^{-3} is not in the level 2 statement; it could be derived from the others, but it is free in L11.)
**Then int_{B(p,1)}int_0^infty r k_y(r)dr dnu(y) <= C(B).**
*Proof.* Fix the profile psi in C_c^infty(B(p,2)), 0 <= psi <= 1, psi = 1 on B(p,1). Integrate L3(d) against psi(y)dnu(y). By L4 the term with h+H disappears as t1 -> 0. The part |x-y| > 1 of the right side is <= B nu(B(p,2)) <= B^2. For |x-y| <= 1 write u = v-v(p), |u| <= B on B(p,3), and antisymmetrize:
Z = (1/2)intint_{|x-y|<=1}(psi(y)-psi(x))(u(x)-u(y))xi|x-y|^{-4}dnu dnu.
Here x, y in B(p,3), and psi(y)-psi(x) = -grad psi(y).(x-y)+O(|x-y|^2); the error contributes at most C B intint_{|x-y|<=1; x,y in B(p,3)}|x-y|^{-2} <= C B^3. The main part is
(1/2)intint u(y)grad psi(y).(x-y)xi|x-y|^{-4}-(1/2)intint u(x)grad psi(y).(x-y)xi|x-y|^{-4} (over |x-y| <= 1). In the second integral exchange x and y: it equals -(1/2)intint u(y)grad psi(x).(y-x)xi|x-y|^{-4} = (1/2)intint u(y)grad psi(y).(x-y)xi|x-y|^{-4}+(1/2)intint u(y)(grad psi(x)-grad psi(y)).(x-y)xi|x-y|^{-4}, and the last term is <= C B^3. So Z <= C B^3+intint_{|x-y|<=1}u(y)grad psi(y).(x-y)xi|x-y|^{-4}dnu dnu. By L5 with F(s,y) = (s-v(p))grad psi(y) the same integral over all x, y tends to 0 as t1 -> 0, and its part |x-y| > 1 is <= C B.B.nu(B(p,2)) <= C B^3. Altogether 4 int psi(y)int_{t2}^infty r k_ydr dnu(y) <= C(B) for every t2; let t2 -> 0. []

## L10' (replaces L10). Point picking with a slowly varying weight

Let nu != 0 satisfy (i), (ii), (H3), and 0 < d <= 1. There are q_d in R^4, R_d >= 1 such that nu_d(F) = nu(q_d+R_dF)/nu(B(q_d,R_d)) satisfies, for **all** q in R^4:
nu_d(B(0,1)) = 1; nu_d(B(q,r)) <= 2(1+d|q|)^{1/4}r^{9/4} for r >= 1; and, by (F), nu_d(B(q,r)) <= C(1+d|q|)^{1/4}r^{2+beta} for 0 < r <= 1, C absolute.
*Proof.* Let sig(q,r) = r^{-9/4}(1+d|q|/r)^{-1/4}nu(B(q,r)), S_d = sup{sig(q,r): q in R^4, r >= 1}. If |q| <= r, (ii) with rho = r gives sig <= C_0. If |q| > r, (ii) with rho = |q| gives r^{-9/4}nu(B(q,r)) <= C_0(|q|/r)^{A-3/4} <= C_0(|q|/r)^{1/4}, so sig <= C_0d^{-1/4}. Hence 0 < S_d < infty. Choose (q_d,R_d), R_d >= 1, with sig(q_d,R_d) >= S_d/2. For r >= 1,
nu_d(B(q,r)) <= S_d(R_dr)^{9/4}(1+d|q_d+R_dq|/(R_dr))^{1/4}/{(S_d/2)R_d^{9/4}(1+d|q_d|/R_d)^{1/4}} <= 2r^{9/4}(1+d|q|)^{1/4}, because 1+d|q_d|/R_d+d|q| <= (1+d|q_d|/R_d)(1+d|q|).
(F) is invariant under dilations and multiplication by constants. With R = 1: D_q(1) = sum 2^{-i}2^{-3i}nu_d(B(q,2^i)) <= 2(1+d|q|)^{1/4}sum 2^{-7i/4}, and nu_d(B(q,r)) = r^3theta <= C D_q(1)r^{2+beta}. [] (No logarithms and no restriction |q| <= j are needed.)

## L11. The limit

**There is a sequence d -> 0 such that nu_d converges weakly to a measure nu' != 0 that satisfies (i), (H1) (3-A = 2+beta) and (H3).**
*Proof.* By L10' the masses of balls are bounded, so a subsequence converges weakly to nu'. For open balls nu'(B) <= liminf nu_d(B), so nu'(B(q,r)) <= 2r^{9/4} (r >= 1), <= C r^{2+beta} (r <= 1) for all q: (H1). The closed unit ball has nu'-measure >= 1.
*(i).* nu_d satisfies (i). Let X in Lip_0, Psi(x,z) = K(x-z).(X(x)-X(z)); Psi is continuous for x != z, |Psi| <= C_X min(|x-z|^{-2},|x-z|^{-3}), Psi = 0 unless x or z in supp X. By L10' the part |x-z| < s of intint Psi dnu_d dnu_d is <= C_Xs^beta, the part |x-z| > 1/s is <= C_X s^{1/2}, uniformly in d (for x in a fixed ball), and the same holds for nu'. On s <= |x-z| <= 1/s use a continuous cut-off and the weak convergence of nu_d x nu_d. So intint Psi dnu'dnu' = 0.
*(H3).* Each nu_d satisfies (i), (ii), (H3) (they are inherited from nu). For |p| <= 1/d-3 the hypotheses of L9 hold for nu_d with an absolute B: for |y| <= 1/d all balls satisfy nu_d(B(y,r)) <= 3r^{9/4} (r >= 1), <= C r^{2+beta} (r <= 1); so int_{|x-y|<=1}|x-y|^{-2} and int_{|x-y|>1}|x-y|^{-3} are bounded; and for |x-y| = kap, by the proof of (0.2), |v(x)-v(y)| <= C kap^{beta} for kap <= 1 and <= C kap^{1/4}(1+d(|y|+kap))^{1/4} <= C kap^{1/2} for kap >= 1, and int_{|x-y|>1}|x-y|^{-7/2}dnu_d(x) <= C. So int_{B(p,1)}int_0^1r(p_y^d)'(r)^2dr dnu_d(y) <= C, C absolute (p^d belongs to nu_d; k_y >= (p_y')^2).
Pass to the limit: P_y^d(r) = (1/2)int(|y-z|^{-2}-r^{-2})_+dnu_d(z) -> P_y'(r) uniformly for y in B(p,1), r in [r_0,1], since the part |y-z| < s is <= C s^beta and the truncated kernels are equicontinuous with bounded support. For a partition r_0 < ... < r_k = 1, sum_i(p_y(r_i)-p_y(r_{i-1}))^2/log(r_i/r_{i-1}) <= int_{r_0}^1r p_y'(r)^2dr (Cauchy-Schwarz). Hence for zeta in C_c(B(p,1)), 0 <= zeta <= 1, the integral of zeta(y) times this sum, formed with nu', is <= C. Refine the partitions and let r_0 -> 0 (monotone convergence): int zeta(y)int_0^1r|d/dr p'_y(r)|^2dr dnu'(y) <= C, where p'_y belongs to nu'.
So, as in L1: int_{B(p,1/2)}p'_y(r)^2dnu'(y) <= 2 int_{B(p,1/2)}p'_y(r_0)^2dnu'+2 log(r_0/r)int_{B(p,1/2)}int_0^{r_0}t|d/dt p'_y|^2dt dnu' = o(log(1/r)). As P_y(2r) >= (3/8)r^{-2}nu'(B(y,r)), theta(y,r) <= (16/3)p'_y(2r). Cover B(0,R) by finitely many balls B(p,1/2). This is (H3). []

## Conclusion: Theorem S3

Let nu satisfy (i), (ii), (iii) and nu != 0. By L1, (H3) holds. By L10' and L11 there is nu' != 0 with (i), (H1), (H3). This contradicts the corollary of L7 and L8. So nu = 0. **QED**

## Remarks

0. (ii) with a smaller m implies (ii) with m = 1/4 (rho >= 1), so the theorem holds for all m <= 1/4.
1. *Where the hypotheses are used.* (iii) only in L1. (F) only in L10'/L11: uniform small-scale bound of the rescaled measures (convergence of (i), hypotheses of L9, continuity of P_y in the limit). Under (H1) instead of (ii) neither (F) nor L9-L11 is needed. I did not find a proof without (F).
2. *Changes against the level 2 file.* L10 is replaced by L10' (shorter; no logarithm). In L9 the harmless bound of int_{|x-y|>1}|x-y|^{-3}dnu is added. All other statements are proved as they stand (in L8(c) with slightly better numbers).
3. *Numbers recomputed by me:* S(1,1) = 37/16, dS/db(1,1) = -11/2, z(1) = 1.017497..., z(a) <= 0.6+0.9a^2 (margin 0.0528), A(n), En >= 3/4 for n <= 1/4 (3/16 = int psi'^2 exactly). The smallest margin of the whole numerical part is 0.057 (n = 1/5).
4. *Program:* n055_S3_recon2_code/check_S3.py (sympy, mpmath). Parts 1-4 are exact or interval arithmetic; parts 5-8 are independent numerical tests of L6(a), (b), of L8, of L3(c) and of L7(d). Output: ALL PASS.
## Log

- 05:30 PT. Correction of the plan: weights k(r) that are bounded near r = 0 are useless (for them the quadratic form cannot be >= 0). One needs k ~ r^(-2-2 mu) with mu < 1 near 0 and mu > m near infinity. The singular weight is allowed for nu-almost every centre: (iii) gives int theta(p,r)^2 dnu(p) = O(log 1/r). So (iii) IS used; (F) is not used. The argument at one maximum point is replaced by an integral over the points where u - eps|x|^(m') is close to its maximum.
- 05:30 PT. Numerics (not a proof): with k a sum of three powers and all zonal harmonics about p, and with nu >= 0 used, the final inequality holds for m = 0.25 with quotient about 0.82 (< 1 is needed), for m = 0.20 with 0.58. Without nu >= 0 it fails for m = 0.25 (quotient 1.56). So the approach should give the theorem for m = 1/4; an explicit certificate is needed.
- 06:08 PT. CORRECTION of the numerics above: the quotients 0.82 (m = 0.25) and 0.58 (m = 0.20) were wrong (the test measures were point rings on a coarse radial grid). With smeared rings the quotient of the maximum-point argument is about 1.6 for m = 0.25 and 1.1 for m = 0.20; it is < 1 only for m < 0.19 or so. So at level 1 I have the scheme (typical centres, singular weights, almost maximal points, tangent-line majorant F_0(r) + 2 F_1(r) cos(theta) with a dual norm), but with my kernels it proves only m < 0.18 or so (numerically), not m = 1/4. No complete proof was written at level 1.
- 06:08 PT. The coordinator allowed me to open blind_inputs/n055_S3_level2.md. Opened now. Everything below is LEVEL 2.
- 06:21-06:31 PT. Numbers recomputed (program), L1-L11 written and proofread. One failure of my own test of L8 was a fault of the test data (atoms outside the range where P <= r^(1/4) was enforced); repaired.
- 06:32 PT. Final version.
