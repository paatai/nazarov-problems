Curated by Paata Ivanisvili

# Blind reconstruction A4 (level 1) of `boltzmann-shock-profiles` (problem N183): regularity and convergence of the shock profile

Written from `blind_statements_A4.md` (md5 21eec9d856b118d2d527a49a0eac4498) and `blind_statements_A2.md` (md5 c364fdaca58e62d7a8b304ddf9fa529f), statements only. Started Tuesday 22 December 2026, 05:38 PT; this version 06:32 PT. Formulas are in plain text; "QED" ends a proof; f' = f(v'), f_* = f(v_*); sums over +- run over the two signs of xi.

## 0. Verdicts

| Claim of `blind_statements_A4.md` | Verdict | Uses | Where |
|---|---|---|---|
| Lemma 1 | PROVED under (T1)-(T5) | entropy bound, energy bound, a compactness argument that is carried out here | 3.1, 3.2 |
| Lemma 2 | PROVED under (T1)-(T5), with 0.5 instead of 0.4 | Lemma 1 | 3.3 |
| Lemma 3 | PROVED under (T1)-(T5) | Lemma 4, (T5) | 4.3 |
| Lemma 4 | PROVED under (T1)-(T5) | Lemmas 1, 2 | 4.2 |
| Lemma 5 | PROVED under (T1)-(T5); stronger: sup_s int |v|^p f_n dv <= C(p,J) for every p and n >= n_1(p,J) | Lemmas 2-4 | 4.5 |
| Theorem 6 (a) | PROVED under (T1)-(T6) | Lemmas 4, 5 | 5.2 |
| Theorem 6 (b) | PROVED under (T1)-(T6); stronger: Hoelder continuous with exponent 3/16 | Lemma 5 | 5.2 |
| Theorem 6 (c) | PROVED under (T1)-(T6) | 5.1 and Theorem 5 (c) of A2 | 5.2 |
| Theorem 6 (d) | PROVED under (T1)-(T6); stronger: sup_x int f|log f| dv < oo | 4.6, 5.1 | 5.2 |

No error was found in the statements. "Under (T1)-(T6)" means the hypotheses listed in Section 2. Two of them are not in the statement files that I was allowed to read and have to be compared with the text of part 2: the exact form of the cut-off (T1), and the energy bound (T5) for the truncated equation (A2 states S1 only for the equation without cut-off). Section 2 lists the few properties of the cut-off that are really used, and 2.6 reduces (T5) to a weaker condition. The finiteness of the suprema for fixed n follows from (T1), (T2). The compactness of translates and the exclusion of translates with rho -> oo are not assumed; what is needed of them is proved in 3.1, 3.2 and 5.1.

*Structure.* The energy bound alone gives, by Povzner's inequality on the whole line, bounds for int |xi||v|^q f_n dv, uniformly in s and without any bound for the density (2.4). With the entropy bound this excludes large densities outside a small set of s: a dense gas would be concentrated near v = 0 and could not carry the energy flux E (3.1). The lower bound in Lemma 1 follows by compactness, because the support of a limit cannot be one point (E j > P^2) and spreads by collisions to the half space xi > 0 (3.2). Then uniform estimates for the kernel of the gain term on spheres (1.3) absorb the slow velocities in Duhamel's formula and give rho_n <= R_J (4.2).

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
*Proof.* By 1.4 (ii) and rotation invariance Q^+(g_k,g_k) = int int g_k g_{k*} Phi(v,v_*) dv dv_*, where Phi(v,v_*) in L^1(R^3) is the density of the mean of mu over independent rotations of v and v_*, if v_perp != 0. Its norm is the mean of |v-v_*|. The map Phi is continuous with values in L^1 on the open set v_perp != 0, v_{*perp} != 0. Indeed, by the proof of 1.4 (ii) Phi is the mean over the angle psi between v_perp and v_{*perp} of the explicit functions (1/pi) 1(|xi'-c_xi| < R) (H^2-(w-w_0)^2)_+^{-1/2}/pi of (xi',w), w = |v'_perp|^2. For almost every (xi',w,psi) they depend continuously on the pair, and the computation there shows that they are bounded in L^{1/(1-delta)}(dxi' dw dpsi), locally uniformly in the pair. So Vitali's theorem (Section 7 (3)) applies. Let K_m = {1/m <= |v_perp|, |v| <= m}. On K_m x K_m Phi is uniformly approximated by finite sums sum chi_l(v,v_*) e_l with continuous chi_l and e_l in L^1; for these the claim follows from the weak convergence of g_k(v)g_k(v_*) to g(v)g(v_*). The remainder is small uniformly in k by the assumptions on moments and on {|v_perp|<r}. QED

## 2. The truncated equations: hypotheses, and what follows from them directly

At 05:38 PT I asked whether I may open `blind_statements_A2.md`; I received the permission (statements only) at 06:10 PT. That file states Theorem 5 and the auxiliary statements S1, S2, but it does not contain the definition of the truncated equations, nor their energy bound or a compactness theorem for them. So I list here exactly what I use. (T1)-(T5) are HYPOTHESES on f_n, to be compared with the text of part 2: (T2)-(T4) are my reading of the words of A4 ("regular orbits from M_-^n to M_+^n, total entropy production at most H"), (T1) and (T5) are not in the two files. (T6) is what the two files say about f. No compactness theorem for the truncated equations is used: Lemmas 1 and 2 are proved in Section 3 from (T1)-(T5).

(T1) V_n = {v: |v| <= n, |xi| >= 1/n}; chi_n(v,v_*,sigma) = 1 if v, v_*, v', v'_* all lie in V_n, and 0 otherwise; for f >= 0 on V_n
 int Q_n(f,f) psi dv = int int f f_* |v-v_*| E_sigma[chi_n (psi(v')-psi(v))] dv dv_*  for bounded psi.
f_n in C^1(R; L^1(V_n)), f_n >= 0, solves xi d_s f_n = rho_n^{-1} Q_n(f_n,f_n), rho_n = int f_n dv > 0.
(T2) f_n(s,.) is invariant under rotations about the xi-axis; f_n(s,.) -> M_-^n, M_+^n in L^1(V_n) as s -> -oo, +oo.
(T3) int xi f_n, int xi^2 f_n, int xi|v|^2 f_n do not depend on s; they converge to j, P, E (notation of A2: E is the flux of |v|^2) as n -> oo. I write j, P, E for them also when n is finite; for n >= n_0(J) this changes only constants.
(T4) int_R d_n(s) ds <= H = H(J), d_n = D_n(f_n)/rho_n, D_n(f) = (1/4) int int |v-v_*| E_sigma[chi_n (f'f'_*-ff_*) log(f'f'_*/(ff_*))] dv dv_*.
(T5) (the bound S1 for the truncated equation) int |v|^2 f_n(s,v) dv <= C_0 P for all s and n >= n_0(J).
(T6) f, written in the coordinate s, is the limit of f_{n_k}(s_k+.) at least in the sense of distributions on R x {xi != 0}, and f has the properties (a)-(c) of Theorem 5 of A2.

*What is used of the cut-off.* If the cut-off of part 2 is not the one of (T1), only the following has to be checked: 0 <= chi_n <= 1; the symmetries (exchange of the particles, reversal of the collision, rotations about the xi-axis); (2.1), and |xi| >= 1/n on V_n (Lemma 2 (ii) absorbs the error 4/n of (2.1) in this way); the inequality (2.3); (P) in 2.3; and that V_n is bounded, which gives sup_s rho_n < oo and the finiteness of all moments for fixed n (this follows here from (T1), (T2): s -> f_n(s,.) is continuous with limits at +-oo, and V_n is bounded).

*Notation.* Q_n^+ is the part of Q_n with psi(v'), G_n = Q_n^+/rho_n, and alpha_n(s,v) = rho_n^{-1} int |v-v_*| E_sigma[chi_n] f_n(s,v_*) dv_*; so xi d_s f_n = G_n - alpha_n f_n, and 0 <= Q_n^+ <= Q^+(f_n,f_n). m_p(s) = int |v|^p f_n(s,v) dv, w = v-v_*. The index n of f_n, rho_n, d_n is often omitted. By Cauchy-Schwarz rho >= j^2/P. C_J denotes constants that depend only on J (H = H(J)); "n large" means n >= n_1(J). Finally
 E j - P^2 = rho_-^2 T_-(3u_-^2 - T_-) > 0.   (2.0)

**2.1 Pairs.** Let A = (|v|^2+|v_*|^2)/2, B = |v+v_*||v-v_*|/2 <= A. Then |v'|^2 = A+Bx, |v'_*|^2 = A-Bx with x uniform on [-1,1], and xi', xi'_* are uniform on an interval of length |w| (1.1). So with x_0 = min(1,(n^2-A)/B), for v, v_* in V_n
 x_0 - 4/(n|w|) <= E_sigma[chi_n] <= x_0,  and  x_0 >= 3/5 if |v_*| <= n/2,  x_0 >= 1-2lam^2 if |v_*| <= lam n;   (2.1)
the last two because (n^2-A)/B >= n^2/A-1 and A <= (1+lam^2)n^2/2.
*Rotations.* For a uniformly distributed rotation R_phi about the xi-axis, mean |v-R_phi v_*| >= max(|v_perp|,|v_{*perp}|) (triangle inequality for the mean). As f is invariant, functions of (v,v_*) may be replaced by such means in integrals against f f_*.

**2.2 Entropy inequality.** For a, b >= 0, M >= 2: a <= Mb + (2/log M)(a-b)log(a/b) (clear if a <= Mb; otherwise (a-b)log(a/b) >= (a/2)log M). The reversal (v,v_*,sigma) -> (v',v'_*,w/|w|) preserves |w|dv dv_* dsigma and chi_n. So for every measurable set Omega of triples in {chi_n = 1}, with image Omega' under the reversal,
 int int ff_*|w| P_sigma(Omega) <= M int int ff_*|w| P_sigma(Omega') + (8/log M) D_n(f).   (2.2)
Let r >= 40/n, kap = 1/40, Omega = {chi_n = 1, |v_*| <= n/2, |w| >= r, |xi'| >= kap|w|, |xi'_*| >= kap|w|}. If |v_*| <= n/2 and |w| >= r, then kap|w| >= 1/n and P_sigma(Omega) >= 3/5-4kap = 1/2. On Omega' |xi|, |xi_*| >= kap|w| >= kap r, so |w| <= kap^{-1}(|xi||xi_*|)^{1/2}; and int_{|xi| >= kap r}|xi|^{1/2}f <= (kap r)^{-3/2}P. Hence, with an absolute constant C,
 rho^{-1} int int_{|v_*| <= n/2, |w| >= r} ff_*|w| dv dv_* <= C [ M P^2 r^{-3}/rho + d/log M ]  for r >= 40/n, M >= 2.   (2.3)

**2.3 Povzner's inequality (P).** Let q > 2. There are lam in (0,1/2], c > 0, C, n_0, depending only on q, such that for n >= n_0 and v, v_* in V_n with |v_*| <= |v|, the quantity I = |w|E_sigma[chi_n(|v'|^q+|v'_*|^q-|v|^q-|v_*|^q)] satisfies
 I <= C|v|^q|v_*|;  I <= -c|v|^{q+1} if |v| >= 1 and |v_*| <= lam|v|.
*Proof.* |v'|^q+|v'_*|^q <= (|v'|^2+|v'_*|^2)^{q/2} = (|v|^2+|v_*|^2)^{q/2} <= |v|^q+C|v|^{q-2}|v_*|^2, and |w| <= 2|v|: the first claim. For the second let |v_*| <= lam|v|. Then |A-|v|^2/2|+|B-|v|^2/2| <= C lam|v|^2, so without the cut-off E_sigma[|v'|^q+|v'_*|^q] = int_{-1}^1(A+Bx)^{q/2}dx <= |v|^q(4/(q+2)+C lam). By (2.1) P_sigma(chi_n = 0) <= 2lam^2+8/(n|v|), and the increment is at most C|v|^q in absolute value. So I <= |w||v|^q(-(q-2)/(q+2)+C(lam+1/n)), and |w| >= |v|/2. QED

**2.4 Tails.** For every q > 2 and n >= n_1(q,J)
 sup_s int |xi||v|^q f_n(s,v) dv <= C(q,J),  sup_s int_s^{s+1} m_{q+1}(s') ds' <= C(q,J).   (2.4)
*Proof.* Let y(s) = int xi|v|^q f dv. By symmetrization y' = rho^{-1} int int_{|v_*| <= |v|} ff_* I dv dv_*. By (P)
 y' <= -c rho^{-1} int int_{|v| >= 1, |v_*| <= lam|v|} ff_*|v|^{q+1} + C rho^{-1} m_q m_1.
By (T5) m_1/rho <= (m_2/rho)^{1/2} <= C_J; and the mass of f(s,.) in {|v_*| <= lam B_1} is at least rho/2 if B_1 = B_1(q,J) is large. So y' <= -(c/2) int_{|v| >= B_1}|v|^{q+1}f dv + C_J m_q. Since |v|^q <= delta|v|^{q+1}+C_delta|v|^2 and m_2 <= C_0P,
 y' <= -c'm_{q+1}+C' <= -c'|y|+C',  c', C' > 0 depending on q and J.   (2.5)
For fixed n y is bounded on R. If y(s_0) > C'/c', then by (2.5) y-C'/c' grows exponentially as s decreases from s_0; if y(s_0) < -C'/c', then -y-C'/c' grows exponentially as s increases. So |y| <= C'/c' on R, and integration of (2.5) gives int_s^{s+1}m_{q+1} <= (C'+2C'/c')/c' =: C''. Let z(s) = int |xi||v|^q f dv <= m_{q+1}(s). Then |z'| <= rho^{-1} int int ff_*|w|((|v|^2+|v_*|^2)^{q/2}+|v|^q) <= C m_{q+1}. As z <= C'' at some point of [s,s+1], z(s) <= C''+C C''. QED

**2.5 A first Lipschitz bound.** alpha_n(s,v) <= |v|+m_1/rho <= |v|+C_J, and for 0 < r <= 1, n large
 int_{|xi| >= r} |f_n(s,v)-f_n(s',v)| dv <= C_J r^{-3}|s-s'|.   (2.6)
*Proof.* On |xi| >= r we have 1 <= |v|/r. So int_{|xi| >= r} alpha_n f_n dv <= C_J m_2 r^{-2}. If |xi'| >= r, then max(|v|,|v_*|) >= r/2; so int_{|xi| >= r}G_n dv <= 2rho^{-1} int int_{|v| >= r/2} ff_*(|v|+|v_*|) <= 2 int_{|v| >= r/2}(|v|+m_1/rho)f dv <= C_J r^{-2}. Now |d_s f_n| <= (G_n+alpha_n f_n)/r there. QED
No bound for rho_n enters in (2.4) and (2.6).

**2.6 Remark on (T5) (not used below).** The bound S1 has a short proof with the present tools. It also gives (T5), with an absolute C_0, if one knows only
 (T5') for every s at least half of the mass of f_n(s,.) lies in {|v| <= n/2}
(for the equation without cut-off, chi = 1, V = R^3, this condition is void, and the proof below is a proof of S1; in this case even y' >= m_2/4-9P/4, because E_sigma|sigma_1| = 1/2, |w|^2/2-|w|(|xi|+|xi_*|) >= |w|^2/4-2(xi^2+xi_*^2) and int int ff_*|w|^2 = 2rho m_2-2j^2).
*Proof.* Let y(s) = int xi|xi|f dv; |y| <= P. Since |xi'|+|xi'_*| >= |xi'-xi'_*| = |w||sigma_1|, symmetrization gives
 y' >= (1/(2rho)) int int ff_* ( |w|^2 E_sigma[chi_n|sigma_1|]-|w|(|xi|+|xi_*|) ) dv dv_*.
Let |v_*| <= n/2. The set where |x| <= x_0 and |sigma_1| >= 1/10 has probability >= 3/5-1/10, so E_sigma[1(|x| <= x_0)|sigma_1|] >= 1/20. The factor chi_n also removes the slabs {|xi'| < 1/n} and {|xi'_*| < 1/n}. There |w||sigma_1| <= |xi|+|xi_*|+2/n <= 2(|xi|+|xi_*|), and their probability is <= 4/(n|w|); so |w|^2E_sigma[chi_n|sigma_1|] >= |w|^2/20-(8/n)(|xi|+|xi_*|) >= |w|^2/20-8(xi^2+xi_*^2). If |v_*| > n/2, the expectation is >= 0. The mean over rotations of |v-R_phi v_*|^2 is >= |v|^2-2|xi xi_*|. So with (T5') and Cauchy-Schwarz
 y' >= (1/40)(m_2/2-2P)-8P-2(P m_2)^{1/2} >= m_2/160-CP,  hence int_s^{s+1}m_2 ds' <= CP for all s.
Let z(s) = int |xi||v|f dv <= (Pm_2)^{1/2}. |z'| <= rho^{-1} int int ff_*|w|(|v'|+|v|) <= C m_2. So z <= CP on R. In the cone |xi| <= |v|/100 we have alpha_n >= 0.25|v| (proof of Lemma 2 (ii) in 3.3, with half of the mass). So 4.1 (in the cone) and 4.4 with p = 2 give sup m_2 <= 2 sup int_{|xi|>theta|v|}|v|^2f dv <= (2/theta) sup z <= C_0P, theta and C_0 absolute. QED

## 3. Lemmas 1 and 2

**3.1 Lemma 1, first part.** Let eps in (0,1]. By (T4) the set {s' in [s,s+1]: d(s') > H/eps} has measure <= eps. It remains to show: there is K(eps) = K(eps,J) such that for n >= n_1(J) (n_1 does not depend on eps) d(s') <= H/eps implies rho(s') <= K(eps).
Let d(s') <= H/eps, rho = rho(s') > K, f = f_n(s',.). Let r in (0,1], eta_0 in (0, r j^2/(16P)] be numbers that will depend only on J. In (2.3) choose first M = M(eps,J) and then K = K(eps,J) >= 4P/r^2 so large that its right side is <= eta_0. For n large {|v_*| <= n/2} has mass >= rho-4C_0P/n^2 >= rho/2. So there is v_0 with
 int_{|v-v_0| >= r} |v-v_0| f(v) dv <= 2eta_0.
Hence f has mass <= 2eta_0/r <= rho/8 outside the ball B(v_0,r). By rotation invariance the same holds for the ball around the image of v_0 under the rotation by the angle pi; so the two balls intersect, and |v_{0perp}| <= r. Also (|xi_0|-r)_+^2 (7rho/8) <= P gives |xi_0| <= 2r. So |v_0| <= 3r. If |v| >= 4r, then |v-v_0| >= r and |v| <= 4|v-v_0|; so int_{|v| >= 4r}|v|f dv <= 8eta_0. Now split the flux E at |v| = 4r and |v| = L >= 1, and use Cauchy-Schwarz, (T5) and (2.4) with q = 3:
 E <= 4r int |xi||v| f + L^2 int_{|v| >= 4r}|v| f + L^{-1} int |xi||v|^3 f <= 4r C_0^{1/2}P + 8L^2 eta_0 + C(3,J)/L.
Choose L, then r, then eta_0, depending only on J, such that the right side is < E/2. This is a contradiction. So rho(s') <= K(eps). QED

**3.2 Lemma 1, second part.** Let A_0 = {1 < |v_perp| < 2, 1 < xi < 2}. Suppose that no pair (c_*,n_1) exists. Then there are n_k -> oo and s_k with int_{A_0} f_{n_k}(s_k,v)dv -> 0. Put g_k(s,.) = f_{n_k}(s_k+s,.), rho_k(s) = int g_k(s,v)dv for s in [-1,0].

*Step 1 (limit measures).* On {|xi| >= r} the g_k(s,.) have mass <= P/r^2, and int_{|v| > L}(|xi|+xi^2+|xi||v|^2)g_k dv <= C_J/L by (T5) and (2.4) (q = 3), for L >= 1. With (2.6) and a diagonal argument we may pass to a subsequence such that there are measures F(s) on {xi != 0}, s in [-1,0], with
 int psi g_k(s,v)dv -> int psi dF(s) uniformly in s in [-1,0], for every psi in C_c({xi != 0});   (3.1)
s -> int psi dF(s) is continuous, and F(s) is invariant under rotations about the xi-axis. Since |int_{|xi|<r} xi|v|^2 g_k dv| <= r m_2 <= C_0Pr, we get int xi|v|^2 dF(s) = E for every s in [-1,0]. Let U(s) and U^-(s) be the support of F(s) in {xi > 0} and in {xi < 0} (closed subsets of these open half spaces). As E > 0, U(s) is not empty.

*Step 2 (propagation).* By the equation, for xi > 0 and s < s'
 g_k(s',v) >= e^{-(s'-s)(|v|+C_J)/xi} g_k(s,v) + int_s^{s'} e^{-(s'-t)(|v|+C_J)/xi} G_k(t,v) dt/xi,   (3.2)
and for xi < 0 the same holds in the other direction (g_k(s,v) bounded below by g_k(s',v)). So U(s) increases and U^-(s) decreases with s.
Claim: let -1 <= s < s' <= 0, and let v_1 != v_2 lie in supp F(t) for all t in [s,s']. Let S(v_1,v_2) be the sphere with diameter [v_1,v_2]. Then S(v_1,v_2) cap {xi > 0} is contained in U(s').
Proof. Let w_0 in S(v_1,v_2), xi(w_0) > 0, and let 0 <= psi <= 1 be continuous with small support around w_0, compact in {xi > 0}, psi(w_0) > 0. The function (v,v_*) -> |v-v_*|E_sigma psi(v') is continuous and positive at (v_1,v_2); and P_sigma(chi_n = 0) -> 0 uniformly for (v,v_*) near (v_1,v_2) by (2.1). So there are c > 0 and disjoint balls B_1, B_2 around v_1, v_2 with closures in {xi != 0} such that |v-v_*|E_sigma[chi_{n_k}psi(v')] >= c on B_1 x B_2 for large k. By (3.1), and since the integrals of F(t) against continuous functions with support in B_i that are positive at v_i are continuous and positive on [s,s'], there is b > 0 with int_{B_i} g_k(t,v)dv >= b for all t in [s,s'] and large k. So int psi G_k(t,v)dv >= cb^2/rho_k(t). By 3.1 with eps = (s'-s)/2, rho_k <= K(eps) on a subset of [s,s'] of measure at least (s'-s)/2. Hence (3.2) gives liminf int psi g_k(s',v)dv > 0, that is int psi dF(s') > 0. As the support of psi around w_0 was arbitrarily small, w_0 in U(s'). QED

*Step 3 (two points).* For every s_1 in (-1,0], U(s_1) contains at least two points. Suppose U(s_1) = {v_1}. Then U(s) = {v_1} for all s in [-1,s_1], and v_1 = (u,0,0), u > 0, by rotation invariance. If v_2 in U^-(s_2) for some s_2 in (-1,s_1], then v_2 in U^-(t) for t in [-1,s_2], and by Step 2 S(v_1,v_2) cap {xi > 0}, an infinite set, is contained in U(s_2): contradiction. So F(s) = m(s)delta_{v_1} for s in (-1,s_1]. Let eps = (1+s_1)/2, K = K(eps). For every k the set {s in [-1,s_1]: rho_k(s) <= K} has measure >= eps; so there is an s in (-1,s_1) with rho_k(s) <= K for infinitely many k. For these k int_{|xi| < r}(|xi|+xi^2)g_k(s,v)dv <= 2rK. With the tail bound of Step 1 the fluxes pass to the limit: j = m(s)u, P = m(s)u^2, E = m(s)u^3. So E j = P^2, which contradicts (2.0). QED

*Step 4 (filling).* Fix s_1 in (-1,0), and v_1 != v_2 in U(s_1). Let W be the intersection of the sets U(s), s in (s_1,0]. W is closed in {xi > 0} and contains v_1, v_2. It is stable: if p_1 != p_2 lie in W, then S(p_1,p_2) cap {xi > 0} is contained in W. (Given s in (s_1,0], apply Step 2 on [s'',s] with s_1 < s'' < s.) Recall Thales: w in S(p_1,p_2) if and only if (p_1-w).(p_2-w) = 0.
(i) W contains a ball. Let S = S(v_1,v_2); S cap {xi > 0} is in W. Let w be inside S, at a small distance delta from v_1, and let e, e' be the unit vectors that make the angle 45 degrees with the outer normal of S at the point of S nearest to w and are orthogonal to each other, in one plane with this normal. The rays from w in the directions e, e' meet S at distance O(delta) from w, hence in S cap {xi > 0} for small delta. So w in W. These w form a non-empty open set.
(ii) W = {xi > 0}. Let c_1 be the centre of a ball in W, xi(c_1) > 0, and let r_2 be the supremum of all r with B(c_1,r) cap {xi > 0} in W. Suppose r_2 < oo. Let T = {w: |w-c_1| = r_2, xi(w) >= 0}, and O = B(c_1,r_2) cap {xi > 0}, an open set contained in W. For w in T let nu = (c_1-w)/r_2. If xi(w) = 0, then nu.e_1 = xi(c_1)/r_2 > 0. Let b be the unit vector in the direction nu+e_1 if xi(w) = 0, and b = nu if xi(w) > 0; let h be a unit vector orthogonal to nu and e_1, and e = (b+h)/2^{1/2}, e' = (b-h)/2^{1/2}. Then e.e' = 0, e.nu > 0, e'.nu > 0, and if xi(w) = 0 also e.e_1 > 0, e'.e_1 > 0. So p_1 = w+te and p_2 = w+te' lie in O for small t > 0, and (p_1-w).(p_2-w) = 0. For w' near w there is p_2' near p_2 with (p_1-w').(p_2'-w') = 0, because the gradient of this expression in p_2' is p_1-w' != 0. So a neighbourhood of w, intersected with {xi > 0}, is contained in W. As T is compact, B(c_1,r_2+eps') cap {xi > 0} is contained in W for some eps' > 0: contradiction. QED

So A_0 is contained in W, hence in U(0). For psi in C_c(A_0), 0 <= psi <= 1, psi != 0, we get 0 < int psi dF(0) = lim int psi g_k(0,v)dv <= lim int_{A_0} f_{n_k}(s_k,v)dv = 0: contradiction. So c_* > 0 and n_1 exist. In this argument f_{n_k} may be any functions that satisfy (T1)-(T5) with n = n_k; so c_* and n_1 depend only on J, not on the choice of the profiles. QED

**3.3 Proof of Lemma 2.** By (2.1), |w|E_sigma[chi_n] >= (3/5)|w|-4/n if |v_*| <= n/2.
(i) Restrict the integral in rho alpha_n to v_* in A_0 (|v_*| < 3 <= n/2). The mean over rotations of |v-R_phi v_*| is at least |v_{*perp}| >= 1. So rho alpha_n(s,v) >= (3/5-4/n) int_{A_0}f(s,v_*)dv_* >= c_*/2 =: c_1 for all v in V_n, n >= 40.
(ii) Let |xi| <= |v|/100. As v in V_n, |v| >= 100|xi| >= 100/n, so 4/n <= 0.04|v|. The mean over rotations of |v-R_phi v_*| is at least |v_perp| >= 0.99|v|, and {|v_*| <= n/2} has mass >= rho(1-C_J/n^2) by (T5). So alpha_n >= (0.594(1-C_J/n^2)-0.04)|v| >= 0.5|v| >= 0.4|v| for n large. QED

## 4. Lemmas 4, 3 and 5, and uniform integrability

Let X_n = sup_s rho_n(s); it is finite for every n, but a priori not uniformly. theta always denotes a number in (0,1/100]; so alpha_n >= 0.4|v| if |xi| <= theta|v| (Lemma 2).

**4.1 Duhamel's formula.** For xi > 0
 f_n(s,v) = int_0^oo exp(-(1/xi) int_{s-t}^s alpha_n(s',v)ds') G_n(s-t,v) dt/xi,
and for xi < 0 the same with s+t instead of s-t and |xi| instead of xi. (On V_n alpha_n/|xi| >= c_1/(nX_n) > 0 by Lemma 2; so the remainder in the formula with int_0^{T_0} has L^1(dv)-norm <= X_n e^{-c_1T_0/(nX_n)}, which tends to 0 as T_0 -> oo.) We use G_n(s',v)dv <= rho_n(s')^{-1} int int f_nf_{n*} mu_{v,v_*}(dv), and int int f_nf_{n*}dv dv_* = rho_n^2.

**4.2 Proof of Lemma 4.** Let lambda in (0,1], eps in (0,1/4], K = K(eps) of Lemma 1, theta = 1/100. Split rho_n(s) = I_1+I_2+I_3 according to |xi| >= lambda; |xi| < lambda, |xi| <= theta|v|; |xi| < lambda, |xi| > theta|v|.
*I_1* <= P/lambda^2.
*I_2.* By 4.1 and 1.3 (a = 0.4), I_2 <= sum_{+-} int_0^oo k_theta(t)rho_n(s-+t)dt. In [m,m+1] the set of t with rho_n(s-+t) > K has measure <= eps. So I_2 <= 2K int_0^oo k_theta dt+X_n om(eps), om(eps) = 2 sum_{m >= 0} sup{int_S k_theta dt: S in [m,m+1], |S| <= eps}, and om(eps) -> 0 as eps -> 0.
*I_3.* By Lemma 2 alpha_n >= c_1/rho_n. So for t >= 4eps
 int_{s-t}^s alpha_n ds' >= (c_1/K)|{s' in [s-t,s]: rho_n(s') <= K}| >= (c_1/K)(t-eps(t+1)) >= c_1t/(2K),
and the same to the right. By 1.3 with Lam' <= C,
 I_3 <= sum_{+-}[ int_0^{4eps} C rho_n(s-+t)dt + int_{4eps}^oo e^{-c_1t/(2K lambda)} C rho_n(s-+t)dt ] <= C X_n(eps+K lambda/c_1).
Altogether X_n <= P/lambda^2+CK+X_n(om(eps)+C eps+C K(eps)lambda/c_1). Choose first eps and then lambda such that the last bracket is <= 1/2. As X_n < oo, X_n <= 2P/lambda^2+2CK =: R_J. QED

Hence alpha_n >= alpha_0 := c_1/R_J on V_n.

**4.3 Lemma 3.** By (T5) int |v|f_n dv <= (rho_n m_2)^{1/2} <= (R_JC_0P)^{1/2}. QED

**4.4 Moments of the cone part.** Let p >= 1. As |v'|^p <= (|v|^2+|v_*|^2)^{p/2} <= C_p(|v|^p+|v_*|^p), 4.1 and 1.3 give
 int_{|xi| <= theta|v|}|v|^p f_n(s,v)dv <= C_p sup_{s'} m_p(s') int_0^oo k_theta(t)dt,
and int_0^oo k_theta dt -> 0 as theta -> 0 (1.3). So for theta = theta(p) small enough
 sup_s m_p <= 2 sup_s int_{|xi| > theta|v|}|v|^p f_n dv.   (4.1)

**4.5 Proof of Lemma 5.** *First estimate.* By 4.1, 1.1 and alpha_n >= alpha_0
 int_{|xi|<r} f_n(s,v)dv <= R_J int_0^oo int_{-r}^r e^{-alpha_0t/|xi|} dxi dt/|xi| = 2R_J r/alpha_0.
*Second estimate.* We show more: sup_s m_{q+1} <= C(q,J) for every q > 2 and n >= n_1(q,J). Indeed by (4.1) with p = q+1 and (2.4) sup_s m_{q+1} <= 2 sup_s int_{|xi| > theta|v|}|v|^{q+1}f_n dv <= (2/theta) sup_s int |xi||v|^q f_n dv <= C(q,J). For q = 5/2: int_{|v|>B}|v|^2f_n dv <= B^{-3/2}m_{7/2} <= C_JB^{-3/2}.
*Third estimate.* |xi d_s f_n| <= G_n+alpha_nf_n, and int(G_n+alpha_nf_n)dv <= 2rho_n^{-1} int int f_nf_{n*}|v-v_*| <= 4m_1 <= C_J by Lemma 3. Integrate over |xi| >= r and over [s,s']. QED

**4.6 Uniform integrability.** There is gamma > 0 with int_A f_n(s,v)dv <= C_J|A|^gamma for all measurable A with |A| <= 1, all s and n >= n_1(J). Consequently sup_{s,n} int f_n(1+log_+ f_n)^2 dv < oo and sup_{s,n} int f_n|log f_n| dv < oo.
*Proof.* Split off |xi| < y and |v| > B (y <= 1 <= B). On the rest the exponential in 4.1 is <= e^{-alpha_0t/B} and 1/|xi| <= 1/y. So by 4.5 and (T5)
 int_A f_n(s,v)dv <= C_J(y+B^{-2})+(2B/(alpha_0y)) sup_{s'} int_A G_n(s',v)dv.   (4.2)
First let A = {|v_perp| < r}, r <= 1. By 1.4 (i) int_A G_n dv <= CR_Jr. With B = r^{-1/5}, y = r^{2/5}, (4.2) gives int_{|v_perp|<r}f_n(s,v)dv <= C_Jr^{2/5}. So sup_{s,n} int f_n|v_perp|^{-1/3}dv <= C_J, and by Cauchy-Schwarz sup_{s,n} int f_n(1+|v|)|v_perp|^{-1/6}dv <= C_J. By 1.4 (ii) with delta = 1/6 and (|v|+|v_*|)^{2/3} <= (1+|v|)(1+|v_*|), int_A G_n(s',v)dv <= C_J|A|^{1/6} for every A. Insert this in (4.2) with B = |A|^{-1/30}, y = |A|^{1/15}: the first claim with gamma = 1/15. Since |{f_n > 2^k}| <= R_J2^{-k}, int_{f_n > 2^k}f_n dv <= C_J2^{-gamma k} for 2^k >= R_J, and sum_k (k+2)^2 2^{-gamma k} converges. Where f_n <= 1, f_n log(1/f_n) <= |v|f_n+Ce^{-|v|/2}. QED

## 5. Theorem 6

**5.1 Compactness.** By the third and first estimates of Lemma 5 with r = |s-s'|^{1/2} <= 1,
 int |f_n(s,v)-f_n(s',v)| dv <= C_J|s-s'|^{1/2}.   (5.1)
*Claim.* Let n_k -> oo and let s_k in R be arbitrary. A subsequence satisfies, for every s in R,
 f_{n_k}(s_k+s,.) -> F(s,.) in L^1((1+|v|^2)dv).   (5.2)
F(s,.) satisfies the bounds of Lemmas 3-5, 4.6 and (5.1), rho_F >= j^2/P, and
 xi d_sF = rho_F^{-1}(Q^+(F,F)-nu(F)F) in the sense of distributions on R x R^3, nu(F)(v) = int |v-v_*|F(s,v_*)dv_*.   (5.3)
*Proof.* By 4.6 and the moment bounds {f_n(s,.)} is relatively weakly compact in L^1(dv) (Section 7 (2)). With (5.1) and a diagonal argument we pass to a subsequence with f_{n_k}(s_k+s,.) -> F(s,.) weakly in L^1(dv) for every s. In particular rho_{n_k}(s_k+s) -> rho_F(s). Because of the uniform bounds, F satisfies the same estimates. *Gain term.* 0 <= Q^+(f_n,f_n)-Q_n^+(f_n,f_n), and the integral of this difference is int int f_nf_{n*}|w|P_sigma(chi_n = 0) <= C_J/n: for |v|, |v_*| <= n/4 we have x_0 = 1 and |w|P_sigma(chi_n = 0) <= 4/n by (2.1), and the pairs with |v| > n/4 or |v_*| > n/4 contribute at most C int int_{|v|>n/4}f_nf_{n*}(|v|+|v_*|) <= C_J/n. The hypothesis of 1.5 on {|v_perp| < r} was proved in 4.6. So by 1.5 G_{n_k}(s_k+s,.) -> G_F(s,.) := Q^+(F,F)(s,.)/rho_F(s) in the norm of L^1(dv) for every s. *Loss term.* alpha_{n_k}(s_k+s,v) -> alpha_F(s,v) := nu(F)(v)/rho_F(s) for every s and v, by weak convergence, the tails and (2.1); and alpha_n(s,v) <= |v|+C_J. *Strong convergence.* In 4.1, for y <= |xi|, |v| <= B, the integrand of the t-integral has L^1(dv)-norm <= y^{-1}e^{-alpha_0t/B}C_J, and for each t it converges in L^1({y <= |xi|, |v| <= B}). So f_{n_k}(s_k+s,.) converges in this space by dominated convergence; the limit is F(s,.). The rest is small uniformly in n: int_{|v|>B}(1+|v|^2)f_n dv <= C_JB^{-3/2} and int_{|xi|<y,|v|<=B}(1+|v|^2)f_n dv <= C_J(1+B^2)y. This is (5.2). Finally xi f_n -> xi F, G_n -> G_F and alpha_nf_n -> alpha_FF in L^1(dv) for every s (along the subsequence), with norms that are bounded uniformly in s; so the weak form of xi d_sf_n = G_n-alpha_nf_n on R x R^3 passes to the limit, and this is (5.3). QED

**5.2 The profile.** Apply 5.1 to the sequences n_k, s_k that define f. By (T6) F(s,.) is f written in the coordinate s, after a change on a null set. The map x(s) = x_0+int_0^s ds'/rho_F(s') is a C^1-diffeomorphism of R with 1/R_J <= dx/ds <= P/j^2 (rho_F is continuous by (5.1)); x_0 is fixed by f. We put f(x(s),v) = F(s,v). So the bounds that are uniform in s hold for f for every x.

*(a)* is Lemma 4 and the first two estimates of Lemma 5 for F.

*(b)* |s(x)-s(x')| <= R_J|x-x'|. By (5.1) and the tail bound, for R_J|x-x'| <= 1 and B >= 1,
 int(1+|v|^2)|f(x,v)-f(x',v)|dv <= C_J(1+B^2)|x-x'|^{1/2}+C_JB^{-3/2}.
Take B = |x-x'|^{-1/8}: the right side is <= C_J|x-x'|^{3/16}. So x -> f(x,.) is even Hoelder continuous.

*(d)* sup_x int f|log f|dv < oo by 4.6; this is more than claimed. int Q^+(f,f)dv = int Q^-(f,f)dv = int int ff_*|v-v_*| <= 2rho m_1 <= C_J. With ds = rho dx, (5.3) becomes xi d_xf = Q^+(f,f)-nu(f)f = Q(f,f) in the sense of distributions on R x R^3.

*(c)* Let x_m -> -oo; write x_m = x(a_m). By (5.2) there is, for every m, an index k(m) with n_{k(m)} >= m such that f_{n_{k(m)}}(s_{k(m)}+a_m,.) and F(a_m,.) differ by at most 1/m in L^1((1+|v|^2)dv). By 5.1, applied to the indices n_{k(m)} and the shifts s_{k(m)}+a_m (at s = 0), a subsequence of F(a_m,.) = f(x_m,.) converges in L^1((1+|v|^2)dv) to some g. By Theorem 5 (c) of A2 int psi g dv = int psi M_- dv for all psi in C_c({xi != 0}). So g = M_-. As every sequence x_m -> -oo has such a subsequence, f(x,.) -> M_- in L^1((1+|v|^2)dv) as x -> -oo. In the same way f(x,.) -> M_+ as x -> +oo. QED

(The null set in Theorem 5 (c) does no harm: by (b) the convergence for almost every x gives the convergence for every x.)

## 6. Numerical checks (not part of the proofs)

`code_blind_A4/collision_kernels.py` (output `collision_kernels.txt`): 1.1 (Monte Carlo, relative error 0.003); 1.2: the largest observed value of mu{|v'|<u}R/u^2 is 1.02 (allowed: 8); 1.3: the ratios Lam(t)/((1+log_+(1/t))^2e^{-at/(2theta)}) stay below 0.18 for theta = 0.1, 0.01 and t from 10^{-6} to 0.5, over 300 random pairs including spheres through or close to v = 0; the Povzner constants without cut-off agree with -(q-2)/(q+2).
`code_blind_A4/truncated_pairs.py` (output `truncated_pairs.txt`): (2.1) for n = 5, 20, 100; (P) with the cut-off, n = 50, 200, q = 2.5, 3, lam = 0.02, 0.1 (largest observed value of the mean increment divided by |v|^q: -0.0986 and -0.1793 for the two q); Lemma 2 (ii) for truncated Maxwellians (smallest observed value of alpha_n/|v| on the cone: 0.819); the choice of e, e' in Step 4 of 3.2.
`code_blind_A4/s1_remark.py` (output `s1_remark.txt`): the inequality y' >= m_2/4-9P/4 of 2.6 for seven densities, among them thin discs, beams, and a cold gas with a few hot particles.
These are samples, not verified bounds. The truncated equation itself was not solved numerically.

## 7. Standard facts, with proofs

(1) *The reversal* (v,v_*,sigma) -> (v',v'_*,w/|w|) preserves |w|dv dv_*dsigma: in the coordinates c = (v+v_*)/2, |w|, omega = w/|w|, sigma this measure is const |w|^3 dc d|w| domega dsigma, and the map only exchanges omega and sigma.
(2) *Weak compactness* (Dunford-Pettis; used in 5.1). Let f_k >= 0 on R^3 with sup_k int (f_k-min(f_k,M)1(|v| <= M)) dv =: eps(M) -> 0 as M -> oo. Then a subsequence converges weakly in L^1. Proof: u_k^M = min(f_k,M)1(|v| <= M) is bounded in L^2; by a diagonal argument u_k^M -> u^M weakly in L^2 for all M in N along a subsequence. The norm of u^M-u^{M'} in L^1 is at most eps(M)+eps(M'), so u^M -> u in L^1. For bounded psi, |int (f_k-u)psi| <= sup|psi| (eps(M)+int |u^M-u|)+|int (u_k^M-u^M)psi|; let k -> oo and then M -> oo. In 5.1 eps(M) -> 0 by 4.6 and (T5).
(3) *Vitali* (used in 1.5). If h_k -> h almost everywhere on a space of finite measure and sup_k int |h_k|^p < oo for some p > 1, then h_k -> h in L^1: int |h_k-h| <= int min(|h_k-h|,M)+CM^{1-p}; let k -> oo and then M -> oo. (In 1.5 the functions have supports in a fixed bounded set as long as the pair stays in a bounded set.)
(4) From A2: only part (c) of Theorem 5, in the proof of Theorem 6 (c), and the fact that f is the limit of f_{n_k}(s_k+.). S1 is used only through the hypothesis (T5); S2 and the H-theorem for the limit equation are not used.

## 8. Disclosures

- Opened for this task: the rules file for blind work, `blind_statements_A4.md`, and, after the permission of the coordinator (received 06:10 PT), `blind_statements_A2.md`. Nothing else of the target folder was opened or listed, except my own report and `code_blind_A4/`.
- Before I started on the proofs, a listing of two temporary directories showed me the names of files that belong to the sheet of N183. I did not open them.
- A first version of this report (05:52 PT) was provisional: Lemmas 1 and 2 were open there. Its proof of Theorem 6 (c) went through the entropy flux; now Theorem 5 (c) of A2 is used instead, which is shorter.
- No literature search was made; nothing in the proofs depends on the literature.
