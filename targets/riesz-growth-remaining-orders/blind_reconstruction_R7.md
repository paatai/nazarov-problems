Curated by Paata Ivanisvili

# Blind reconstruction, N055, constructor R, seventh report (s = 3)

| statement | verdict | level |
|---|---|---|
| Theorem (from (S_gamma) and F1, F1', F2–F5) | PROVED (it follows; no gap found) | 1 |

Input: only blind_inputs/n055_R7_blind_statements.md (md5 a4f2c6942736b8a609f6e6a929feac7d). The sheet N055 was not opened. Started: 30 December 2026, 04:38 Pacific. Finished: 04:45 Pacific. Level 1: no hint beyond the input file.

## 0. Plan

Suppose M = mu(B(0,T)) <= C_*T^g along a sequence T -> infinity. Lower bound at a small scale: D^e(R_1) >= c/R_1 (F1 with r = 1). Upper bound at a large scale: D^e(R_2) <= C T^{small}M/R_2^3. If D^e decreases on [R_1,R_2] faster than r^{-w}, then at a suitable scale R in between the measures mu(R.)/(D^e(R)R^3) have a limit nu != 0 with (S1)–(S3), exponent w, on the subspace near which E lies (Lemma B).
- dim L_1 <= 3: [t^2/T, t], w > 0 small, F5.
- dim L_1 = 4, t_2 >= about t_3 := (t^4T)^{1/5}: [t^2/T, t_3], w = gamma, (S_gamma).
- dim L_1 = 4, t_2 smaller: either [t^2/T, t_2^2/(lam T)] with w = gamma and (S_gamma), or [t_2^2/(lam T), t_2] with w > 0 small, F4 and F5.

## 1. How I read the input; simple facts

**1.1 Readings.** Measures are nonnegative and locally finite. The constants beta, C in F1, F1' depend on eps', C_f (and d, C_*), not on T; C'_f > 0 depends only on C_f and d; the constants in F3 may depend on eps_1. chi is radial, so its restriction to a subspace is the chi of (S3). c, C > 0 are constants that do not depend on T; they may change from line to line. If the facts hold along a sequence of T, they hold along every subsequence. All r below are <= T/4.

**1.2** For 0 < r <= r' <= T/4: D^e(r) <= C(r'/r)^3D^e(r').   (1)
Proof. If 2^jr <= r', then theta(0,2^jr) <= (r'/(2^jr))^3theta(0,r'); the sum of 2^{-j}theta(0,2^jr) over these j is <= 2(r'/r)^3theta(0,r'). If 2^jr is in (2^ir',2^{i+1}r'], i >= 0 (one j for every i), then 2^{-j} < 2^{-i}r/r'; if 2^{i+1}r' <= T/4, then 2^{-j}theta(0,2^jr) <= 16(r/r')2^{-(i+1)}theta(0,2^{i+1}r'); if 2^{i+1}r' > T/4, then 2^jr > T/8 and 2^{-j}theta(0,2^jr) <= (8r/T)*64 theta(0,T/2). So
  D_T(0,r) <= 2(r'/r)^3theta(0,r') + C(r/r')D_T(0,r'),   (2)
where the first term is the part with 2^jr <= r'. With f(r) <= f(r') this gives (1). []
**1.3** For |p| <= r <= T/8: D^e_p(r) <= C D^e(r). Proof. B(p,2^jr) is in B(0,2^{j+1}r), so theta(p,2^jr) <= 8 theta(0,2^{j+1}r); for the last j (2^jr > T/8) theta(p,2^jr) <= 64 theta(0,T/2) and 2^{-j} < 8r/T. And max(|p|,r) = r. []   (3)
**1.4** D_T(0,r) <= 10M/r^3 for r <= T/4, since theta(0,2^jr) <= M/(2^jr)^3 and (r/T)theta(0,T/2) <= 8Mr/T^4.   (4)
**1.5** Let theta_0 = mu(B(0,1)) > 0 (0 in E). F1 with p = 0, r = 1, R = R_1 gives D^e(R_1) >= c/R_1 for 1 <= R_1 <= T^{9/10} and for every effective field, because R_1^{1-beta} <= R_1.   (5)

## 2. Lemma B (blow-up)

**Lemma B.** Let w in (0,1), n_0 in {3,4}, C_f be fixed. For T in a sequence -> infinity let (q',f) be an effective field with the constant C_f, L = L(T) a subspace of R^d of dimension n_0, and 1 <= R_1 < R_2 <= T^{9/10} such that
 (B1) R_1^wD^e(R_1) >= K_T R_2^wD^e(R_2) with K_T -> infinity;
 (B2) for every fixed N_0 there are delta_T -> 0 with dist(x,L) <= delta_TR for all x in E, |x| <= N_0R, whenever R_1 <= R <= R_2/N_0.
Then there is a measure nu != 0 on R^{n_0} with (S1) (on R^{n_0}), and with (S2) and (S3) for w in place of gamma and some A in (0,1).

**2.1 The scale R.** Let s = sup{r^wD^e(r): R_1 <= r <= R_2}, finite by (1). Choose R in [R_1,R_2] with R^wD^e(R) >= s/2 and put k = D^e(R) > 0, N = R_2/R. Then
  D^e(rho R) <= 2rho^{-w}k for 1 <= rho <= N.   (6)
By (1) and (B1) s/2 <= R^wD^e(R) <= CN^3R_2^wD^e(R_2) <= CN^3K_T^{-1}R_1^wD^e(R_1) <= CN^3K_T^{-1}s; so N^3 >= cK_T -> infinity.
Let nu_T be the image of k^{-1}R^{-3}mu under x -> x/R; so nu_T(B(p,r)) = k^{-1}r^3theta(Rp,Rr). Let beta, C be the constants of F1, F1' for eps' = 1/10 and C_f, and A = 1-beta in (0,1).
**2.2 Growth and square function.** Let 1 <= rho <= N, |p| <= rho, 0 < r <= rho. F1 (with Rp, Rr <= R rho <= T^{9/10}; |Rp| <= T/2^{13} for large T), (3) and (6) give theta(Rp,Rr) <= C D^e_{Rp}(R rho)(rho/r)^{1-beta} <= C rho^{-w}k(rho/r)^A, that is
  nu_T(B(p,r)) <= C rho^{-w}(rho/r)^Ar^3;  in particular nu_T(B(0,rho)) <= C rho^{3-w}.   (7)
From the definitions U_r[chi_rho nu_T](x) = k^{-1}U_{Rr}[chi_{R rho}mu](Rx). So F1' and (6) give
  int int_0^infinity|U_r[chi_rho nu_T]|^2(dr/r)chi_rho dnu_T = k^{-3}R^{-3}int int_0^infinity|U_r[chi_{R rho}mu]|^2(dr/r)chi_{R rho}dmu <= C rho^{3-3w}.   (8)
**2.3 The field is small.** f is non-decreasing and C'_f f(NR) <= D^e(NR), so by (6)
  f(r) <= CN^{-w}k for 0 < r <= NR.   (9)
**2.4 nu_T is not small.** By (9) D_T(0,R) >= k-CN^{-w}k >= k/2 for large T. Let 2^J <= N. By (7) with r = rho = 2^j the terms 2^{-j}theta(0,2^jR) with 2^J <= 2^j <= N have a sum <= C2^{-J}k. The part of D_T(0,R) with 2^jR > NR (and the last term) is by (2) (r = R, r' = NR) at most CN^{-1}D_T(0,NR) <= CN^{-1}k. So there is a fixed J such that for large T sum_{j<J}2^{-j}theta(0,2^jR) >= k/4, hence theta(0,2^jR) >= k/8 for one j < J, and
  nu_T(B(0,2^J)) >= 1/8.   (10)
**2.5 Limit.** We rotate R^d so that L(T) = R^{n_0} x {0} for all T (K, chi and U_r are compatible with rotations). By (7) nu_T is bounded on every ball; for a subsequence nu_T -> nu weakly (against continuous functions with compact support). By (B2) nu is supported on R^{n_0}. By (10) nu(closed B(0,2^J)) >= 1/8, so nu != 0. As nu(B(p,r)) <= liminf nu_T(B(p,r)) for open balls, (7) gives (S2) for nu with w in place of gamma and this A.
For fixed r > 0 and rho >= 1 the functions y -> phi(|y-x|/r)chi_rho(y), |x| <= 2rho, are equicontinuous with supports in one compact set. So U_r[chi_rho nu_T] -> U_r[chi_rho nu] uniformly on B(0,2rho), and int|U_r[chi_rho nu_T]|^2chi_rho dnu_T -> int|U_r[chi_rho nu]|^2chi_rho dnu. By Fatou's lemma in r and (8), nu satisfies (S3) with w.

**2.6 The equation for nu_T.** Let Y: R^d -> R^d be Lipschitz, |Y| <= 1, supp Y in B(0,rho_1), rho_1 >= 1; T is large. (LE) for X(x) = Y(x/R), divided by k^2R^3 (K(Rv) = R^{-3}K(v)), is
  (1/2)int int_{B(0,T/8R)^2}K(y-y').(Y(y)-Y(y'))dnu_T dnu_T = -k^{-1}int(q+F(Ry)).Y(y)dnu_T(y).   (11)
Pairs with |y|, |y'| >= N contribute nothing (N > rho_1). By the antisymmetry of K the pairs with exactly one point in B(0,N) contribute int Y(y).[int_{N<=|y'|<T/8R}K(y-y')dnu_T(y')]dnu_T(y). Put k_T = int_{N<=|y'|<T/8R}K(-y')dnu_T(y') in R^d. For |y| < rho_1 <= N/2 the bracket differs from k_T by at most C rho_1 int_{N<=|y'|<T/8R}|y'|^{-4}dnu_T, and
  int_{N<=|y'|<T/8R}|y'|^{-4}dnu_T <= sum_{i>=0,2^iNR<T/8}(2^iN)^{-4}nu_T(B(0,2^{i+1}N)) = (8/(kN))sum_i 2^{-i}theta(0,2^{i+1}NR) <= (16/(kN))D_T(0,NR) <= CN^{-1-w}.
Moreover |q+F(Ry)-q'| <= f(rho_1R) <= CN^{-w}k for Ry in E, |y| < rho_1 (effective field and (9)). So with c_T = k^{-1}q'+k_T
  (1/2)int int_{B(0,N)^2}K(y-y').(Y(y)-Y(y'))dnu_T dnu_T = -c_T.int Y dnu_T + e_T,  |e_T| <= C(rho_1)N^{-w} -> 0.   (12)
**2.7 Uniform integrability.** Let Lip Y <= l. By (7) with rho = rho_1+1 =: rho_2, for eta <= 1:
  int int_{|y-y'|<eta}|K(y-y')||Y(y)-Y(y')| <= l int_{B(0,rho_2)}sum_{i>=0}(2^{-i-1}eta)^{-2}nu_T(B(y,2^{-i}eta))dnu_T(y) <= C(rho_1,l)sum_i(2^{-i}eta)^{1-A} <= C(rho_1,l)eta^{1-A};
and for 2rho_1 <= N_0 <= N
  int int_{|y|<rho_1, N_0<=|y'|<N}|K(y-y')||Y(y)| <= C(rho_1)sum_{i>=0}(2^iN_0)^{-3}(2^{i+1}N_0)^{3-w} <= C(rho_1)N_0^{-w}
(for 2^{i+1}N_0 > N use nu_T(B(0,N)) <= CN^{3-w}). The same bounds hold for nu, by (S2). The integrand cut off smoothly to {|y-y'| >= eta, |y|, |y'| <= N_0} is continuous with compact support, and nu_T x nu_T -> nu x nu weakly. So the left side of (12) converges to (1/2)int int K(y-y').(Y(y)-Y(y'))dnu dnu, which is absolutely convergent.
**2.8 The constant field disappears.** For Y = e psi, e = c_T/|c_T|, psi a fixed cut-off function, 0 <= psi <= 1, psi = 1 on B(0,2^J), the left side of (12) is bounded (2.7) and int psi dnu_T >= 1/8; so |c_T| <= C. For a subsequence c_T -> c_0, and
  (1/2)int int K(y-y').(Y(y)-Y(y'))dnu dnu = -c_0.int Y dnu for all Lipschitz Y with compact support.   (13)

**2.9 c_0 = 0.** Suppose c_0 != 0, e = c_0/|c_0|, psi_rho(y) = 1 on B(0,rho), 0 off B(0,2rho), Lipschitz with constant 1/rho, 0 <= psi_rho <= 1. Put Y = e psi_rho in (13). By symmetry the modulus of the left side is at most int_{B(0,2rho)}[int|y-y'|^{-3}min(1,|y-y'|/rho)dnu(y')]dnu(y). Let rho' = 4rho and |y| < 2rho. By (S2) (with rho' in place of rho)
  int_{|y-y'|<rho'} <= C sum_{i>=0}(2^{-i}rho')^{-3}(2^{-i}rho'/rho)nu(B(y,2^{-i}rho')) <= C sum_i 2^{-i}rho'^{-w}2^{iA} <= C rho^{-w}  (A < 1),
  int_{|y-y'|>=rho'} <= sum_{i>=0}(2^irho')^{-3}nu(B(0,2^{i+2}rho')) <= C sum_i(2^irho')^{-w} <= C rho^{-w}  (w > 0).
So |c_0|nu(B(0,rho)) <= |c_0|int psi_rho dnu <= C rho^{-w}nu(B(0,2rho)), i.e. nu(B(0,2rho)) >= c|c_0|rho^w nu(B(0,rho)) for all rho >= 1. For rho >= rho_0 the factor is >= 16, and nu(B(0,rho_0)) > 0 for large rho_0; hence nu(B(0,2^irho_0)) >= 16^i nu(B(0,rho_0)), against nu(B(0,rho)) <= C rho^{3-w}. So c_0 = 0.
**2.10 (S1).** Let X: R^{n_0} -> R^{n_0} be Lipschitz with compact support. Y(y) = zeta(|y''|)X(y') for y = (y',y'') in R^{n_0} x R^{d-n_0}, zeta a cut-off function with zeta = 1 near 0, is Lipschitz with compact support, and Y = X on supp nu. (13) with c_0 = 0 (after division by sup|Y|) is (S1). This proves Lemma B. QED

## 3. Proof of the Theorem

**3.1 Set-up.** Let 1/2 <= gamma < 7/9, (S_gamma) true, g < (17-9gamma)/(9-3gamma), and suppose that R^{-g}mu(B(0,R)) does not tend to infinity. Then there are C_* and T -> infinity with M = mu(B(0,T)) <= C_*T^g. The function (17-9gamma)/(9-3gamma) is decreasing (its derivative is -30/(9-3gamma)^2) and equal to 5/3 at gamma = 1/2; so g < 5/3, and the facts apply to this sequence. As M >= mu(B(0,1)) > 0, g >= 0. Write M = T^m, t = T^tau; then m <= g+o(1), and t^4 = M/a >= cMT gives tau >= (1+m)/4-o(1). By F2 tau < 5/6 and t^2/T >= T^c. Put
  t_3 = (t^4T)^{1/5},  h_0 = (17-9gamma-(9-3gamma)g)/40 > 0,
  Phi = -(2tau-1)(1-gamma)+(3-gamma)(4tau+1)/5-m = (2tau(1+3gamma)+8-6gamma)/5-m.
Phi is increasing in tau; with tau >= (1+m)/4-o(1), Phi >= (17-9gamma-(9-3gamma)m)/10-o(1) >= 4h_0-o(1) >= 3h_0 for large T.   (14)
Note t_3/t = (T/t)^{1/5} >= T^{1/30} and t_3 <= T^{13/15} < T^{9/10}.
Constants: eps_* = min(h_0,1/30); then eps_1 > 0 so small that F3 and F4 hold and 20eps_1 <= min(eps_*,(5-3g)/2). R_1 := T^{4eps_1-1}t^2 (>= 1 and <= T^{4eps_1}T^{2/3}). By (5) D^e(R_1) >= c/R_1 for every effective field.

**3.2 Flatness from F3.** Let x in E, |x| <= N_0R <= T^{9/10}, R >= R_1, and r = max(N_0R,T^{eps_1}t). F3 for x and for 0 in E gives dist(x,L_1) <= |x_{N_1}| <= |x_{N_1}-b_1|+|b_1| <= CT^{eps_1-1}r^2. If r = T^{eps_1}t, this is CT^{-eps_1}R_1 <= CT^{-eps_1}R. If r = N_0R, it is <= CN_0(T^{eps_1-1}N_0R)R <= CN_0T^{eps_1-1/10}R. So (B2) holds with L = L_1, or with any larger subspace L, on every range [R_1,R_2] with R_2 <= T^{9/10}.   (15)

**3.3 Case A: dim L_1 <= 3 for infinitely many T.** Take the example field f(r) = Car, L of dimension 3 containing L_1, R_2 = t, w = (5-3g)/16 in (0,1). By (4) and a = M/t^4: D^e(t) <= 10M/t^3+Cat <= CM/t^3. With t >= c(MT)^{1/4} and M <= C_*T^g
  D^e(R_1)/D^e(t) >= cR_1^{-1}t^3/M = cT^{1-4eps_1}t/M >= cT^{5/4-4eps_1}M^{-3/4} >= cT^{(5-3g)/4-4eps_1} >= cT^{(5-3g)/8}.
As R_1 < t and t/R_1 <= T, (B1) holds with K_T >= cT^{(5-3g)/8-w} -> infinity; (B2) is (15). (R_1/t = T^{4eps_1-1}t < 1 because t < T^{5/6}.) Lemma B gives nu != 0 on R^3 with (S1), (S2), (S3), where w stands in place of gamma. F5 with a' = w (version with (S3)) says nu = 0, a contradiction.
(Also the first version of F5 can be used: (S2) with A < 1 implies its integral bound for every b in (2A,2), since then int_0^rho(rho/r)^{2A}r^{b-1}dr <= C rho^b, and theta_{nu'}(x,r) <= C rho^{3-w}r^{-3} for r > rho.)

**3.4 Case B: dim L_1 = 4: bounds for D^e.** Take the effective field of F3. For t <= r <= T^{9/10}, by min(r,T^{2eps_1-1}r^2) <= T^{4eps_1-1}r^2 and t <= r,
  f(r) <= C_0a(lam r+T^{4eps_1-1}r^2) = C_0(M/r^3)[(r/t_2)^4 + T^{4eps_1}(r/t_3)^5],
because a = M/t^4, lam = (t/t_2)^4 (0 if t_2 = infinity) and t_3^5 = t^4T. With (4):
  D^e(r) <= CT^{4eps_1}M/r^3 for t <= r <= min(t_2,t_3).   (16)

**3.5 Case B1: dim L_1 = 4 and lam T < T^{eps_*}t_2 for infinitely many T (this includes lam = 0).** For lam > 0 the condition is t^4T < T^{eps_*}t_2^5. So R_2 := T^{-eps_*/5}t_3 <= min(t_2,t_3), and R_2 >= t since t_3 >= T^{1/30}t. By (5), (16) and R_1 = T^{4eps_1}t^2/T
  R_1^gamma D^e(R_1)/(R_2^gamma D^e(R_2)) >= cR_1^{-(1-gamma)}R_2^{3-gamma}T^{-4eps_1}/M >= cT^{Phi-8eps_1-3eps_*/5} >= cT^{h_0} -> infinity.
Also R_1 < t <= R_2 <= T^{9/10}. This is (B1) with w = gamma; (B2) holds with L = L_1 by (15). Lemma B gives nu != 0 on R^4 with (S1), (S2), (S3) for gamma, against (S_gamma).

**3.6 Case B2: dim L_1 = 4 and lam T >= T^{eps_*}t_2 for infinitely many T.** Then lam > 0 and t_2 <= T^{-eps_*/5}t_3. Put R_3 := T^{7eps_1}t_2^2/(lam T). As lam = (t/t_2)^4,
  R_3/R_1 = T^{3eps_1}(t_2/t)^6 >= T^{3eps_1},  R_3/t_2 = T^{7eps_1}t_2/(lam T) <= T^{7eps_1-eps_*} -> 0.   (17)
So R_1 < R_3 < t_2 < t_3 <= T^{9/10}. For infinitely many T one of the following holds.
*(i) D^e(R_1) >= T^{h_0}(R_3/R_1)^gamma D^e(R_3).* This is (B1) on [R_1,R_3] with w = gamma, K_T = T^{h_0}; (B2) holds with L = L_1 by (15). Lemma B contradicts (S_gamma) as in 3.5.
*(ii) D^e(R_1) < T^{h_0}(R_3/R_1)^gamma D^e(R_3).* By (5), D^e(R_3) >= cT^{-h_0}(R_1/R_3)^gamma R_1^{-1}. By (16) D^e(t_2) <= CT^{4eps_1}M/t_2^3. With (17) and gamma <= 1
  D^e(R_3)/D^e(t_2) >= cT^{-h_0-4eps_1-3eps_1}(t/t_2)^{6gamma}T^{1-4eps_1}t^{-2}t_2^3/M = cT^{-h_0-11eps_1} * T t^{6gamma-2}t_2^{3-6gamma}/M.
Here gamma >= 1/2 is used: 3-6gamma <= 0 and t_2 <= t_3, so t_2^{3-6gamma} >= t_3^{3-6gamma}, and
  T t^{6gamma-2}t_3^{3-6gamma}/M = T^{1+(6gamma-2)tau+(3-6gamma)(4tau+1)/5-m} = T^{(2tau(1+3gamma)+8-6gamma)/5-m} = T^{Phi}.   (18)
So D^e(R_3)/D^e(t_2) >= cT^{Phi-h_0-11eps_1} >= cT^{h_0} (Phi >= 3h_0, 11eps_1 <= h_0). With w := h_0/2 in (0,1) and t_2/R_3 <= T this gives (B1) on [R_3,t_2] with K_T >= cT^{h_0/2}.
(B2) on [R_3,t_2]: if x in E, |x| <= N_0R <= t_2 and R >= R_3, then by F4 the distance of x from a subspace L' of dimension <= 3 is <= T^{6eps_1}t_2^2/(lam T) = T^{-eps_1}R_3 <= T^{-eps_1}R; enlarge L' to dimension 3. Lemma B gives nu != 0 on R^3 with (S1), (S2), (S3) for w in place of gamma, and F5 (a' = w) says nu = 0, a contradiction.

**3.7 End.** One of the cases A, B1, B2(i), B2(ii) occurs for infinitely many T, and each of them is impossible. So R^{-g}mu(B(0,R)) -> infinity for every g < (17-9gamma)/(9-3gamma). For gamma = 3/4 this number is (41/4)/(27/4) = 41/27 = 3/2+1/54; and (17-9gamma)/(9-3gamma) > 3/2 is equivalent to 34-18gamma > 27-9gamma, i.e. gamma < 7/9. QED

## 4. Summary for the coordinator

**4.1 Answer.** The Theorem follows from (S_gamma) and F1, F1', F2–F5. No step failed and no hint was used (level 1).
**4.2 Order of the constants.** gamma, g -> h_0 -> eps_* -> eps_1 (F3, F4) -> C_f -> beta, C of F1, F1' with eps' = 1/10, A = 1-beta -> T. No constant has to be small compared with beta, so there is no circle, even if C_f depended on eps_1.
**4.3 Where each input is used.** F1: growth (7) and the lower bound (5). F1': only (S3), i.e. for (S_gamma) (F5 can be used without it, see 3.3). F2: t < T^{5/6} (all ranges are below T^{9/10}, t_3/t >= T^{1/30}, R_1 < t) and R_1 >= 1. F3: flatness (15) and the better field (16). F4: only B2(ii). F5: cases A and B2(ii). g < 5/3: case A. gamma >= 1/2: only in (18).
**4.4 The exponent.** The worst case is t = (MT)^{1/4} with t_2 >= t_3; for gamma = 1/2 every t_2 is equally bad. A numerical minimum over m, tau, t_2 (gamma = 1/2, 0.6, 0.7, 3/4, 7/9) changes its sign exactly at g = (17-9gamma)/(9-3gamma). For gamma < 1/2 the same proof gives every g < 5/3 (then t_2 = t is the worst case in (18), and T t/M >= cT^{(5-3g)/4}).
**4.5 Points that decide the validity.**
(1) The constant field: q' and the far part k_T need not be small compared with D^e(R) a priori. They vanish only in the limit, because a nonzero constant field would force super-polynomial growth of nu (2.9). This uses w > 0.
(2) nu != 0: D^e(R) contains the field term f(R) and the sum over all larger scales; both are negligible because D^e decreases like rho^{-w} up to rho = N -> infinity (2.3, 2.4).
(3) In case B2 the range [R_1,R_3] with (S_gamma) and the range [R_3,t_2] with F5 must fit together at R_3; that is the computation (18).
**4.6 Readings to be confirmed (1.1).** The constants in F1, F1', F3, F4 do not depend on T; C'_f > 0 depends only on C_f and d; chi is radial. If one of them is meant differently, the proof has to be adapted there.
**4.7 Not checked.** F1–F5 themselves (they are inputs), and whether (S_gamma) is true for any gamma.
