Curated by Paata Ivanisvili

# Blind reconstruction A4 (level 1) of `boltzmann-shock-profiles` (problem N183)

Written from `blind_statements_A4.md` (md5 21eec9d856b118d2d527a49a0eac4498). Started Tuesday 22 December 2026, 05:38 PT. This version: 05:52 PT. FIRST VERSION, PROVISIONAL: see Section 2.

## 0. Verdict table (preliminary)

| Claim | Verdict | Where |
|---|---|---|
| Lemma 1 | open until the compactness theorem of A2 is available to me | - |
| Lemma 2 | open for the same reason | - |
| Lemma 4 | proved from Lemmas 1 and 2 and (T) | 3.2 |
| Lemma 3 | proved from Lemmas 1, 2, 4 and (T) | 3.4 |
| Lemma 5 | proved from Lemmas 1-4 and (T), (P); all moments, not only the tail B^{-3/2} | 3.5 |
| Theorem 6 (a)-(d) | proved from the lemmas and (C); in (d) even sup_x int f|log f| dv < oo | 4 |

## 1. Facts on the hard sphere gain term

*Normalization.* For v, v_* put c = (v+v_*)/2, R = |v-v_*|/2, v' = c+R sigma, v'_* = c-R sigma, and let sigma be uniformly distributed on the unit sphere. Q^+(f,f), Q^-(f,f) = f(v) int |v-v_*| f(v_*) dv_*; in weak form
 int Q^+(f,f) psi dv = int int f f_* |v-v_*| E_sigma psi(v') dv dv_*.
Another constant in front of the kernel changes only constants. The first coordinate of v is xi, the other two are v_perp. Let mu = mu_{v,v_*} be the measure |v-v_*| Law(v') on R^3; so Q^+(f,f)(A) := int_A Q^+(f,f) dv = int int f f_* mu_{v,v_*}(A). C denotes absolute constants.

**1.1 (Archimedes).** xi' - c_xi is uniformly distributed on [-R,R]. So the image of mu under v' -> xi' is Lebesgue measure on [c_xi-R, c_xi+R]; in particular mu{|xi'| < y} <= 2y. Given xi', v'_perp is uniformly distributed on the circle with centre c_perp and radius r(xi') = (R^2-(xi'-c_xi)^2)^{1/2}.

**1.2.** mu{|v'| < u} <= 8u^2/R, and mu{|v'| < u} = 0 if | |c|-R | >= u.
*Proof.* |v'|^2 = |c|^2+R^2+2|c|R x with x uniform on [-1,1]. If ||c|-R| < u < |c|+R, then mu{|v'|<u} = 2R (u^2-(|c|-R)^2)/(4|c|R) <= u^2/(2|c|), which is enough if |c| >= R/2; if |c| < R/2, or if u >= |c|+R, then u > R/2 and mu <= 2R <= 8u^2/R. QED

**1.3 Lemma (uniform kernels).** Let a > 0, 0 < theta <= 1. For t > 0 and every pair v != v_* put
 Lam(t) = int_{|xi'| <= theta|v'|} e^{-a|v'|t/|xi'|} dmu/|xi'|,   Lam' = int_{|xi'| > theta|v'|} dmu/|xi'|.
Then, with constants that do not depend on the pair,
 Lam(t) <= C_a (1+log_+(1/t))^2 e^{-at/(2theta)} =: k_theta(t),   Lam' <= C(1+log(1/theta))^2,   int_0^oo Lam(t) dt <= (C/a) theta (1+log(1/theta)).
*Proof.* Let N = max(|c|,R); so |v'| <= 2N. For i,j >= 0 let E_{ij} = {2N 2^{-j-1} < |v'| <= 2N 2^{-j}, |v'|2^{-i-1} < |xi'| <= |v'|2^{-i}}. By 1.1 mu(E_{ij}) <= 4N 2^{-i-j}. For j >= 2 the set is empty unless ||c|-R| < N/2; then R >= N/2, and 1.2 gives mu(E_{ij}) <= C N 4^{-j}. So in all cases mu(E_{ij}) <= C N min(2^{-i-j}, 4^{-j}). On E_{ij} |v'|/|xi'| >= 2^i and 1/|xi'| <= 2^{i+j+1}/N. In Lam(t) we use a|v'|t/|xi'| >= at/(2theta) + a 2^i t/2. Hence
 Lam(t) <= C e^{-at/(2theta)} sum_i e^{-a2^it/2} sum_j min(1, 2^{i-j}) <= C e^{-at/(2theta)} sum_i (i+2) e^{-a2^it/2},
which is the first claim. In Lam' only i <= log_2(1/theta) occur, without the exponential. Finally int_0^oo e^{-a|v'|t/|xi'|} dt/|xi'| = 1/(a|v'|), so the last integral is at most (1/a) sum_j (2^{j+1}/2N) mu{|xi'| <= 2 theta N 2^{-j}, |v'| <= 2N 2^{-j}} <= (C/a) sum_j min(theta, 2^{-j}). QED

**1.4 Lemma (rotations).** Let f >= 0 be invariant under the rotations about the xi-axis.
(i) mu{|v'_perp| < r} <= C r for every pair. So Q^+(f,f){|v_perp| < r} <= C r (int f)^2.
(ii) For 0 < delta < 1/2 and every measurable A: Q^+(f,f)(A) <= C_delta |A|^delta int int f f_* |v_perp|^{-delta} (|v|+|v_*|)^{1-2delta} dv dv_*.
*Proof.* (i) Given xi', the arc of the circle in the disc |v'_perp| < r is a fraction <= min(1, Cr/r(xi')) of it, and int dxi'/r(xi') = pi.
(ii) We may average mu over the simultaneous rotations of v, v_*. Let abar(xi,w) in [0,1] be the mean of 1_A over the circle {xi, |v_perp|^2 = w}; so |A| = pi int int abar dxi dw. Given xi', w = |v'_perp|^2 = |c_perp|^2+r^2+2|c_perp| r cos(phi) has the density 1/(pi (H^2-(w-w_0)^2)^{1/2}), H = 2|c_perp| r(xi'), whose norm in L^{1/(1-delta)}(dw) is C_delta H^{-delta}. By Hoelder's inequality in w and then in xi'
 mu-average(A) <= C_delta |c_perp|^{-delta} (int int abar dw dxi)^delta (int r(xi')^{-delta/(1-delta)} dxi')^{1-delta} = C_delta |c_perp|^{-delta} |A|^delta R^{1-2delta}.
Now average over the angle between v_perp and v_{*perp}: |v_perp+v_{*perp}| >= |v_perp||sin| gives the mean C_delta|v_perp|^{-delta} of |c_perp|^{-delta}, and R <= (|v|+|v_*|)/2. QED

**1.5 Lemma (compactness of the gain term).** Let g_k >= 0 be invariant under rotations about the xi-axis, sup_k int (1+|v|^2) g_k < oo, sup_k g_k{|v_perp|<r} -> 0 as r -> 0, and let g_k -> g weakly in L^1(dv). Then Q^+(g_k,g_k) -> Q^+(g,g) in the norm of L^1(dv).
*Proof.* By 1.4 (ii) and rotation invariance Q^+(g_k,g_k) = int int g_k g_{k*} Phi(v,v_*) dv dv_*, where Phi(v,v_*) in L^1(R^3) is the density of the mean of mu over independent rotations of v and v_*, if v_perp != 0. Its norm is the mean of |v-v_*|. The map Phi is continuous with values in L^1 on the open set v_perp != 0, v_{*perp} != 0. Indeed, by the proof of 1.4 (ii) Phi is the mean over the angle psi between v_perp and v_{*perp} of the explicit functions (1/pi) 1(|xi'-c_xi| < R) (H^2-(w-w_0)^2)_+^{-1/2}/pi of (xi',w), w = |v'_perp|^2. For almost every (xi',w,psi) they depend continuously on the pair, and the computation there shows that they are bounded in L^{1/(1-delta)}(dxi' dw dpsi), locally uniformly in the pair. So Vitali's theorem applies. Let K_m = {1/m <= |v_perp|, |v| <= m}. On K_m x K_m Phi is uniformly approximated by finite sums sum chi_l(v,v_*) e_l with continuous chi_l and e_l in L^1; for these the claim follows from the weak convergence of g_k(v)g_k(v_*) to g(v)g(v_*). The remainder is small uniformly in k by the assumptions on moments and on {|v_perp|<r}. QED

## 2. The truncated equations: what is assumed (PROVISIONAL)

`blind_statements_A4.md` takes the definition of the truncated equations and the compactness theorem from `blind_statements_A2.md`. My task allows me to open only A4. I asked the coordinator at 05:38 PT whether I may read A2; until the answer comes I have not opened it. So this section lists what the proofs below use. It has to be compared with A2.

(T) V_n is bounded and invariant under rotations about the xi-axis; f_n >= 0 vanishes outside V_n, is invariant under these rotations and satisfies xi d_s f_n = rho_n^{-1}(Q_n^+(f_n,f_n) - Q_n^-(f_n,f_n)), Q_n^- = rho_n alpha_n f_n, where
 int Q_n^+ psi = int int ff_*|v-v_*|E_sigma[chi_n psi(v')], int Q_n^- psi = int int ff_*|v-v_*|E_sigma[chi_n] psi(v),
with a cut-off chi_n(v,v_*,sigma) in [0,1] that has the usual symmetries (exchange of the particles, reversal of the collision) and tends to 1 pointwise. f_n(s,.) -> M_-^n, M_+^n as s -> -oo, +oo; the momentum flux of f_n is P.
(P) (Povzner) For q > 2 there are lam, c, C, B_0 with: E_sigma[chi_n(|v'|^q+|v'_*|^q-|v|^q-|v_*|^q)] |v-v_*| <= -c|v|^{q+1} if v, v_* in V_n, |v| >= B_0, |v_*| <= lam|v|, and <= C(|v|^q|v_*|+|v||v_*|^q) in all other cases with |v_*| <= |v|.
(C) (compactness, limit) For all n_k -> oo and all s_k a subsequence of f_{n_k}(s_k+.) converges, at least in the sense of distributions, to a function with finite density for almost every s, which is not 0. The profile f is such a limit, with shifts s_k for which the limit is not a constant Maxwellian.

## 3. Lemmas 3, 4 and 5 from Lemmas 1 and 2

Write Q_n^+ and Q_n^- for the gain and loss terms of the truncated equation, G_n = Q_n^+(f_n,f_n)/rho_n. The equation is xi d_s f_n = G_n - alpha_n f_n. We use (T) of Section 2: 0 <= Q_n^+ <= Q^+ as measures, alpha_n(s,v) <= rho_n^{-1} int |v-v_*| f_n(s,v_*) dv_*, V_n is bounded, f_n is invariant under rotations about the xi-axis, f_n(s,.) tends to M_-^n, M_+^n as s -> -oo, +oo, and the momentum flux int xi^2 f_n dv = P does not depend on s. In particular X_n := sup_s rho_n(s) < oo and all moments of f_n are bounded for each fixed n; the point is to get bounds that do not depend on n. By Lemma 1, rho_n >= c_*. theta always denotes a number in (0,1/100]; so alpha_n >= 0.4|v| if |xi| <= theta|v|.

**3.1 Duhamel's formula.** For xi > 0
 f_n(s,v) = int_0^oo exp(-(1/xi) int_{s-t}^s alpha_n(s',v) ds') G_n(s-t,v) dt/xi,
because alpha_n >= c_1/X_n > 0 and f_n is bounded in s for fixed v; for xi < 0 the same holds with s+t instead of s-t and |xi| instead of xi. For a weight h >= 0 and any set of velocities we shall use G_n(s',v)dv <= rho_n(s')^{-1} int int f_n f_{n*} mu_{v,v_*}, and int int f_nf_{n*} dv dv_* = rho_n^2.

**3.2 Proof of Lemma 4.** Let lambda in (0,1], eps in (0,1/4], K = K(eps) of Lemma 1, and theta = 1/100. Split rho_n(s) = I_1+I_2+I_3 according to |xi| >= lambda; |xi| < lambda, |xi| <= theta|v|; |xi| < lambda, |xi| > theta|v|.
*I_1* <= P/lambda^2.
*I_2.* By Lemma 2, 3.1 and Lemma 1.3 with a = 0.4: I_2 <= sum_{+-} int_0^oo k_theta(t) rho_n(s-+t) dt. The set of the t in [m,m+1] with rho_n(s-+t) > K has measure <= eps. So I_2 <= 2K int k_theta + X_n om(eps), where om(eps) = 2 sum_m sup{int_A k_theta: A in [m,m+1], |A| <= eps} -> 0 as eps -> 0.
*I_3.* By Lemma 2 alpha_n >= c_1/rho_n, hence int_{s-t}^s alpha_n ds' >= (c_1/K)(t - eps(t+1)) >= c_1t/(2K) for t >= 4eps, and the same to the right. So for t >= 4eps the exponential in 3.1 is at most e^{-c_1t/(2K lambda)}. With Lam' <= C from 1.3,
 I_3 <= sum_{+-} [ int_0^{4eps} C rho_n(s-+t) dt + int_{4eps}^oo e^{-c_1t/(2K lambda)} C rho_n(s-+t) dt ] <= C X_n (eps + K lambda/c_1).
Altogether X_n <= P/lambda^2 + C K + X_n (om(eps) + C eps + C K(eps) lambda/c_1). Choose first eps and then lambda such that the last bracket is <= 1/2. As X_n < oo, X_n <= 2P/lambda^2+2CK =: R_J. QED

From now on alpha_n >= alpha_0 := c_1/R_J.

**3.3 Moments of the cone part.** Let p >= 1, m_p(s) = int |v|^p f_n(s,v) dv. As |v'|^p <= (|v|^2+|v_*|^2)^{p/2} <= C_p(|v|^p+|v_*|^p), 3.1 and 1.3 give
 int_{|xi| <= theta|v|} |v|^p f_n(s,v) dv <= C_p sup_{s'} m_p(s') int_0^oo 2k'(t) dt,
where k'(t) = sup over all pairs of Lam(t). By 1.3 int k' <= C int (1+log_+(1/t))^2 e^{-0.2t/theta} dt -> 0 as theta -> 0. So for theta = theta(p) small enough
 sup_s m_p <= 2 sup_s int_{|xi| > theta|v|} |v|^p f_n dv.   (3.1)
(Both sides are finite for fixed n.)

**3.4 Proof of Lemma 3.** By (3.1) with p = 1, sup m_1 <= (2/theta) sup_s int |xi| f_n dv <= (2/theta)(P R_J)^{1/2}. QED

**3.5 Proof of Lemma 5.** *First estimate.* By 3.1, G_n dv <= rho_n^{-1} int int f_nf_{n*} mu, and 1.1,
 int_{|xi|<r} f_n(s,v)dv <= sum_{+-} int_0^oo rho_n(s-+t) int_{-r}^r e^{-alpha_0 t/|xi|} dxi/|xi| dt <= 2R_J int_{-r}^r dxi/alpha_0 = 4R_J r/alpha_0.
*Third estimate.* |d_s f_n| <= (G_n+alpha_nf_n)/|xi|, and int (G_n+alpha_nf_n) dv <= 2 rho_n^{-1} int int f_nf_{n*}|v-v_*| <= 4m_1. Integrate over |xi| >= r and over [s,s'].
*Second estimate.* We show more: sup_s m_{q+1} <= C(q,J) for every q > 2; then int_{|v|>B}|v|^2f_n <= B^{1-q} m_{q+1}, and q = 5/2 gives the claim. Let y(s) = int xi|v|^q f_n dv. By the equation and Povzner's inequality (P) of Section 2
 y' = rho_n^{-1} int |v|^q (Q_n^+-Q_n^-) dv <= -c rho_n^{-1} int int_{|v| >= B_0, |v_*| <= lam|v|} f_nf_{n*} |v|^{q+1} + C rho_n^{-1} int int f_nf_{n*} (|v|^q|v_*| + |v||v_*|^q) + C.
Since rho_n >= c_* and m_1 <= C_J, at least half of the mass of f_n(s,.) lies in |v_*| <= lam B_1 if B_1 = B_1(J) is large. So y' <= -(c/2) int_{|v|>=B_1}|v|^{q+1}f_n + C_J(1+m_q), and by Young's inequality
 y' <= -c' m_{q+1} + C' <= -c'|y| + C',  c',C' depending on q and J.   (3.2)
y is bounded on R for fixed n. If y(s_0) > C'/c', then y increases exponentially as s decreases from s_0; if y(s_0) < -C'/c', then y decreases exponentially as s increases. Both are impossible, so |y| <= C'/c' for all s, and (3.2) gives int_s^{s+1} m_{q+1} ds' <= (C'+2C'/c')/c' =: C''.
Let z(s) = int |xi||v|^q f_n dv <= m_{q+1}. Then |z'| <= rho_n^{-1} int |v|^q(Q_n^++Q_n^-)dv <= C m_{q+1}. In [s,s+1] there is a point with z <= C''. So z(s) <= (1+C)C''. By (3.1) with p = q+1, sup m_{q+1} <= (2/theta) sup z <= C(q,J). QED

**3.6 Uniform integrability.** There are gamma > 0 and C_J with int_A f_n(s,v)dv <= C_J|A|^gamma for all measurable A, all s and n >= n_1. Consequently sup_{s,n} int f_n(1+log_+ f_n)^2 dv < oo and sup_{s,n} int f_n|log f_n| dv < oo.
*Proof.* Let |A| <= 1, and split off |xi| < y and |v| > B. On the rest the exponential in 3.1 is <= e^{-alpha_0t/B} and 1/|xi| <= 1/y. So with 3.5
 int_A f_n(s,v)dv <= C_J(y+B^{-2}) + (2B/(alpha_0y)) sup_{s'} G_n(s')(A).   (3.3)
First let A = {|v_perp| < r}: by 1.4 (i) G_n(A) <= C R_J r, and with B = r^{-1/5}, y = (Br)^{1/2} we get f_n(s){|v_perp|<r} <= C_J r^{2/5}. So sup_s int f_n|v_perp|^{-1/3}dv <= C_J, and by Hoelder's inequality with the moments, sup_s int f_n(1+|v|)|v_perp|^{-1/6}dv <= C_J. By 1.4 (ii) with delta = 1/6, G_n(s')(A) <= C_J|A|^{1/6} for every A. Insert this in (3.3) with B = |A|^{-1/30}, y = |A|^{1/15}. This is the first claim, with gamma = 1/15. Then int_{f_n>2^k} f_n <= C|{f_n>2^k}|^gamma <= C(R_J2^{-k})^gamma, and the sum of (k+2)^2 times this converges. For the negative part, f log(1/f) <= |v|f + C e^{-|v|/2} where f <= 1. QED

## 4. Theorem 6

**4.1 The limit in the coordinate s.** By 3.5, for r = |s-s'|^{1/2} <= 1,
 int |f_n(s,v)-f_n(s',v)| dv <= C_J|s-s'|^{1/2}.   (4.1)
By 3.6 and the moment bounds, {f_n(s,.)} is contained in a weakly compact subset of L^1(dv). With (4.1) and a diagonal argument we may pass to a further subsequence of n_k such that for every s
 f_{n_k}(s_k+s,.) -> F(s,.) weakly in L^1(dv), and int f_{n_k}(s_k+s,v)psi(v)dv -> int F(s,v)psi(v)dv locally uniformly in s, for psi in L^oo.   (4.2)
F is the limit of A2 (it is determined by the convergence in the sense of distributions), after a change on a null set. All bounds of Section 3 hold for F(s,.), for every s: rho_F <= R_J, the moments, the estimates of Lemma 5, 3.6, and (4.1); and rho_F >= c_*. rho_{n_k}(s_k+.) -> rho_F locally uniformly.
*Strong convergence.* By 1.5 (its hypothesis on {|v_perp|<r} was proved in 3.6) and since Q_n^+(f_n,f_n) differs from Q^+(f_n,f_n) by a term that tends to 0 in L^1(dv), uniformly in s (Section 2), G_{n_k}(s_k+s,.) -> Q^+(F,F)(s,.)/rho_F(s) in the norm of L^1(dv) for every s, and alpha_{n_k}(s_k+s,v) -> alpha_F(s,v) := rho_F^{-1} int |v-v_*|F(s,v_*)dv_* for every v. In 3.1 the integrand for |xi| >= y, |v| <= B is dominated by e^{-alpha_0t/B} G_n/y. So f_{n_k}(s_k+s,.) converges in L^1({|xi|>=y,|v|<=B}), and by Lemma 5 in L^1((1+|v|^2)dv): for every s
 f_{n_k}(s_k+s,.) -> F(s,.) in L^1((1+|v|^2)dv).   (4.3)
F satisfies 3.1 with alpha_F and Q^+(F,F)/rho_F. In particular xi d_sF = (Q^+(F,F)-Q^-(F,F))/rho_F in the sense of distributions, and for almost every v along the lines.

**4.2 The coordinate x.** x(s) = int_0^s ds'/rho_F(s') is a C^1 diffeomorphism of R with 1/R_J <= dx/ds <= 1/c_*, and f(x(s),v) = F(s,v). So all estimates that are uniform in s hold for f, uniformly in x.

**4.3 Proof of (a), (b), (d).** (a) is Lemma 4 and the first two estimates of Lemma 5 for F. (b): |s(x)-s(x')| <= R_J|x-x'|, so by (4.1) and the tail estimate
 int (1+|v|^2)|f(x,v)-f(x',v)|dv <= C_J(1+B^2)|x-x'|^{1/2} + C_JB^{-3/2}  for |x-x'| <= 1/R_J, B >= 1.
(d) sup_x int f|log f|dv < oo by 3.6, which is more than claimed; int Q^+-(f,f)dv = int int ff_*|v-v_*| <= 2 rho m_1 <= C_J; and with ds = rho_F dx the equation of 4.1 becomes xi d_xf = Q(f,f). QED

**4.4 The two Maxwellians.** A Maxwellian with density rho, velocity (u,0,0) and temperature T has the fluxes j = rho u, P = rho(u^2+T), 2E = j(u^2+5T) (E: flux of |v|^2/2). With p_0 = P/j this means T = u(p_0-u), 4u^2-5p_0u+2E/j = 0. So there are at most two such Maxwellians, M_- and M_+, and u_-+u_+ = 5p_0/4. The entropy flux is int xi M log M dv = j(-S(u)+const(j)), S(u) = (5/2)log u+(3/2)log(p_0-u). S'(u) = (5p_0-8u)/(2u(p_0-u)). The condition u_-^2 > (5/3)T_- is equivalent to u_- > 5p_0/8, so u_-+- = 5p_0/8 +- d with d > 0. For g(d) = S(5p_0/8-d)-S(5p_0/8+d) we have g(0) = 0 and
 g'(d) = 4d [ 1/((5p_0/8+d)(3p_0/8-d)) - 1/((5p_0/8-d)(3p_0/8+d)) ] > 0,
because (5p_0/8+d)(3p_0/8-d) = 15p_0^2/64 - dp_0/4 - d^2 is the smaller product. Hence S(u_+) > S(u_-): with h(M) := int xi M log M dv,
 h(M_-) > h(M_+).   (4.4)

**4.5 Entropy.** For f_n the function h_n(s) = int xi f_n log f_n dv is non-increasing and h_n(-oo)-h_n(+oo) = int D_n ds <= H, D_n = (entropy production of f_n)/rho_n >= 0. By (4.3), the bound for int f_n(1+log_+f_n)^2 in 3.6 and the moments, h_{n_k}(s_k+s) -> int xi F log F dv =: h_F(s) for every s. So h_F is non-increasing.
*Lower semicontinuity.* Let g_k -> g weakly in L^1(dv) with bounded second moments. Then D(g) <= liminf D(g_k), D(g) = (1/4) int int E_sigma |v-v_*| (g'g'_*-gg_*)log(g'g'_*/gg_*) dv dv_*, because (a,b) -> (a-b)log(a/b) is convex, lower semicontinuous and >= 0 on [0,oo)^2, and g_kg_{k*}, g'_kg'_{k*} converge weakly on R^6 x S^2. In the same way int_I D(F(s))/rho_F ds <= liminf int_I D_{n_k}(s_k+s)ds for every bounded interval I; so int_R D(F)/rho_F ds <= H.

**4.6 Proof of (c).** Let a_k -> +oo. The functions F(a_k+s,.) satisfy all uniform bounds and (4.1). As in 4.1, a subsequence satisfies (4.2) and (4.3) with a limit F'(s,.), which solves the same equation. (In 4.1 only the equation in the form 3.1 and the uniform bounds are used.) By 4.5 int_I D(F'(s))ds <= C liminf int_{a_k+I} D(F)/rho_F ds = 0 for all bounded I. So for almost every s, F'(s)'F'(s)'_* = F'(s)F'(s)_* almost everywhere, and F'(s,.) is a Maxwellian (rho >= c_* > 0); see C. Cercignani, R. Illner, M. Pulvirenti, The Mathematical Theory of Dilute Gases, Springer 1994, Section 3.2. By rotation invariance its mean velocity is (u,0,0), and by (4.3) and the moment bounds (m_{7/2}) its fluxes are j, P, E. So F'(s,.) is M_- or M_+ by 4.4.
Hence every sequence a_k -> +oo has a subsequence along which F(a_k,.) converges in L^1((1+|v|^2)dv) to M_- or to M_+. As s -> F(s,.) is continuous with values in this space, F(s,.) cannot have both as limit points for s -> +oo. So F(s,.) -> M^+ in {M_-,M_+} as s -> +oo, and in the same way F(s,.) -> M^- in {M_-,M_+} as s -> -oo.
h_F(-oo) = h(M^-) and h_F(+oo) = h(M^+), again by 3.6. As h_F is non-increasing, (4.4) excludes M^- = M_+, M^+ = M_-. If M^- = M^+, then h_F is constant. This contradicts the normalization of the shifts s_k in A2. So M^- = M_- and M^+ = M_+. With 4.2 this is (c). QED
