Curated by Paata Ivanisvili

# N027, definability of Q -> C(Q): hostile audit, part 1 (Theorem U, the upper bound)

Start: Wed Dec 30 11:50 AM PST 2026. End: 12:43 PM PST. Objects (frozen copy `n027_def_audit_version/`): `constructor_S.md`, md5 e86363fec6552b72c44839cf6d7cdc71 (Sections 1-8 completely, Section 9 once); `LEMMA_exact_growth_S.md`, md5 d724f72c75820174592c02afaa8036d0; `MAIN_READY_draft.txt`, md5 ef9823a8d667ad3d3eeb4b58c866e8f5 (overview only). Sources read: sheet of N027; [A] = `a1-weak-type-exact/constructor_A.md`, Sections 1, 8; [F] = `a1-weak-type-constant/constructor_F.md`, Sections 1-4; `constructor_E.md`, Sections 0-4; `paper/weak-type-multipliers/main.tex` (statements). `review_*.md` were not opened before the verdicts below were saved (12:31 PM; see Section 11). Own programs: `n027_def_U_audit_code/`.

## 0. Verdicts

| statement | verdict |
|---|---|
| set-up: y, x_p, C(Q) are those of the sheet, d = 1 | VALID for eps_J = +-1; for eps_J in [-1,1] by N026, Theorems 2, 3 (reference to be added, I4) |
| Lemma 1, Corollary 1 (crude family) | VALID |
| Lemma 2, **Proposition 3** (Case 3 included) | VALID |
| Lemma 5 (limit problem) | VALID (I7 cosmetic) |
| Lemma 6 (functions F[S,p]) | VALID |
| **Lemma 7** (local comparison; (B), (D)) | VALID |
| **Lemma 8**, Proposition 9 (march) | VALID WITH FIXES (I1: the first front; I2: case u <= 0 in Step 3) |
| Lemmas 10, 11, **12** | VALID (I3 cosmetic) |
| **Proposition 13** (corner; passage from T to C(Q)) | VALID WITH FIXES (uses I2) |
| **Theorem U: T <= Lam+P[pi](Lam mod 1)+C l^-1 log l, uniformly in the phase** | **VALID WITH FIXES** (I1, I2, I4, I6: a few lines each, all written out in Section 6; no change of the statement) |
| LEMMA_exact_growth_S.md (Lemma X) | VALID WITH FIXES (one missing hypothesis, Section 7); not used in the final chain |
| Section 9, Theorem 14 (extra, read once) | VALID WITH FIXES (I8: C_M = l in 9.6) |

**No fatal error, no gap in the logic of Theorem U.** Answers to the special questions: (1) *Class of pi:* every pi that is 1-periodic and Lipschitz in x, piecewise Lipschitz in t (finitely many jumps are allowed, I6), with H_t concave and S_out(t,2^-x) <= pi_t(x). An upper bound for x >= x0 only is enough, because S_out(t,2^-x) increases under x -> x+1. (2) *Uniformity:* the error is C l^-1 log l with C depending only on the Lipschitz constants of pi; the phase enters only through a dilation of H_t. (3) *Independent numerical test* (Sections 3, 5): the recursion solved directly for finite Lam tends to the solution of (LP), levels rho > 0 and the sign of the phase included, and the full problem on all scales agrees with "inner problem + S_out" within 0.002. My own values at the two decisive phases are P(log2(5/4)) = 1.2692, P(log2(7/4)) = 1.2689; so the two certified numbers are on the right sides.

## 1. Set-up, Sections 1-3 of `constructor_S.md`, line by line

*Scales.* delta = kappa Lam, Lam = log2(1/delta), kappa delta = delta^2/Lam, L0 = log(1/kappa) = Lam log 2+l. OK.
*(R), (R1), (R2).* The recursion of the sheet (Proposition "rec", d = 1): g(P) >= g(P_+)/2+(W_p[g](P_-)+pQ)/2, p = g(P_+)/Q. With y = g/Q, x_p = (W_p+pQ)/Q, a = 2Q(1-u), b = 2Q(1-v): boundary value 1-|u-v| for max(u,v) >= 1; on the diagonal x_p >= p(Q-1)/Q = kappa p; the jump (R). (R1): x_p[g] <= g_p, so g satisfies the jumps with x_p[g], y <= g, x_p = x_p[y] <= x_p[g] <= g_p. (R2): z_+ = z_- = z. OK.

| step | what I checked | result |
|---|---|---|
| Lemma 1 (a) | d_v^2{(1-v)[Muv-Phi_w]}: -2[Mu-(u+r)Phi'_w] <= -3(u+r)+7 L0 r recomputed; error 7.1 kappa delta(1-u) <= eps delta^2(1-u), as eps delta^2 = C0 l kappa delta; h_3'' = eps+12u/eps resp. eps; jump of R_v at v = u is h_3-u h_3'-4cu^3; G_nunu <= (2-eps)(1-u) (lam/mu^2 = 1-eps); slope at v = 0 with M-(1-r)log(1+u/r) <= L0+3+log(8/eps^2), 3/log 2 < 5; u < 0 | OK |
| (b) u = 1 | R(1,v) = -c-h_2(1) for all v < 1; exact boundary value; the left slope at u = 1 is >= -T0 | OK |
| (c) diagonal | -Phi_w = r^2 phi*(w)-W(2rt+t^2); minimum q-(kappa KrW+q)^2/0.98 | OK |
| (d) jumps | u_+ > 1 -> 1 with the larger level; u_- < 0 -> 0 (defect decreases, y_p-y_0 is the same); p <= (T0+kappa KM)u_+v, T0+kappa KM = 1+2 delta+O(kappa l) < (1-C1 kappa)(1+5 delta); Lemma 5 of [A] for N = 2, A = 0 with K_d phi* <= (x^{1/2}-1)^2 | OK |
| Corollary 1 | T0 uh vh = uv+(T0-1)[1-(1-u)(1-v)/T0]; R <= -c uh^4-h_3(uh) also for v > u; last term <= kappa K(1-u)g(uh vh), g(x) = x(3+log 1/x); kappa v log2(1/v) = delta^2 t+kappa delta t log2(1/t); v < 0: (u-v)(v+tau)/(1-v) | OK |
| Lemma 2 | (a) as (F7) of [E]; (b) limit kappa -> 0 of (2.2) for fixed (u,v), h does not depend on kappa; (c), (d) | OK |
| Prop. 3, Step 0 | W-y >= (1-u){w0(1-v)-C l kappa delta-kappa uv[log2(1/u)+C]}; log2(1/u) <= 2 Lam | OK |
| Step 1 | gluing at v = 1 (slope argument), near uv = 0; min over t of t^2-2at+a is a-a^2, a = kappa(1+e1/3)p | OK |
| Step 2, Case 1 | claim W(z_+) <= (1+e1/2)uv_+ for v_+ >= v/2; for v_+ < v/2: p <= uv(1/2+o(1)) <= uv_-, Lemma 2(c) | OK |
| **Case 3** | all terms recomputed: kappa A(u)v cancels as (1+C kappa)(1+e1/2) <= 1+e1; Loss = delta us-s^3/(1+s) for s <= delta u^2/2; Loss >= delta us-s^3+(1/2)(s-2 delta u^2)_+^2 for s <= 1/12 (cubic constant exactly 1); delta us/2 cancels against (kappa us/2)log2(1/(uv)), log2(1/(uv)) <= Lam+2l; rest <= C l kappa delta+C(l kappa)^2 <= w0/8 | OK |
| Case 4 | s >= 1/2: f(s) = 1+u-2v-s-us-(1-u)s^2/(1+s), worst case s = max(1/2,1-2v), equality 2uv-(1-u)/6 at v = 1/4; v_- > -1/2: z*, slope >= -1 | OK |
| (2.5) | both inequalities recomputed | OK |
| Lemma 5 (a)-(d) | scheme with weights 1-dt/eta, dt/eta <= 4d/t; dK/drho >= -(1-t)/t is preserved exactly; q_1 solves the comparison equation with equality; lower bound for k_0 near t = 0 needs eta = 1 | OK |
| (e) | the contact points a <= 2eta <= b, convexity of rho -> c_rho on R, H_t concave is needed for F_t <= c_0+H_t | OK |
| (f) | the sup is attained for r_t(eta) <= rho or eta <= t^2/2, since (J(eta)-c_rho)/eta-(J(2eta)-c_rho)/(2eta) = (c_{r(2eta)}-c_rho)/(2eta); the t-derivative of the sum converges because \|dK_rho/drho\| <= C log2(4+rho)/rho by convexity (to be said) | OK |
| (g) | 1-(1-x1)^5 <= 5x1; beta = C x1 t^-C | OK |

*Class of outer data.* If S_out(t,2^-x) <= pi_t(x) holds only for x >= x0, it holds for all x >= 0: S_out(t,2^-x) <= S_out(t,2^-(x+n)) <= pi_t(x+n) = pi_t(x) by Lemma 2(d) and periodicity. So "x >= x0" is no restriction. Replacing pi by min(pi, A(log2(1/t)+C)) keeps all conditions of Section 3 and does not increase P (Lemma 5(d)).

*Which C(Q)?* The sheet (d = 1) has |eps_J| <= 1; Theorem U is for +-1. The two constants, and the two functions B, are equal for one-sided level sets by `paper/weak-type-multipliers/main.tex` (N026), Theorems 2 and 3. So the C(Q) of Theorem U is that of the sheet. (The text only says "multipliers +-1"; one line with this reference must be added, because the final claim is about C(Q) of the sheet.)

## 2. Sections 4-6, line by line

| step | what I checked | result |
|---|---|---|
| (4.1), completion | phi(a) = Q^{1/2}Phi(u), sigma = tau/2, L_u(v) = F_phi/Q+kappa p; d-u_e = Phi(d)^2/tau(d); u_e = kappa p+O(delta^2) | OK |
| Lemma 6 (a) | in [F], Lemma 3, (1) is used only at a = 0: Q(1-kappa p)-b/2+kappa pQ = Q-b/2 in both zones; slope 1/2-q_1 phi_0 | OK |
| (b) | d_u^2 L_u(v) = 2 Phi'Phi''(v-v_B(u)); the zone-a segment is the tangent at u_A: its value at u = v is kappa p+(Phi-(u-v)Phi')^2 = kappa p; case v < v_B(1): the tangent at u = 1 lies above the chord | OK |
| (d) | L^p-L^0 = 2m(1-Phi_0), m = 1-(1-kappa p)^{1/2} | OK |
| (e) | (1/4)[u int_u^1 A'^2+A^2] = (u-u^4)/12; A-uA' = u^2; errors kappa^2 l^C = kappa delta l^C/Lam, delta^3; both sides equal v at u = 1 | OK |
| **Lemma 7 (A)** | F(a)/2+c_{r(a)}/2 <= F(a/2); 3e/4+e4/2 <= e; (5.4) by the representation of Xh_rho(a') as a supremum of chords; (5.5) from a = a' | OK |
| **(B)** top | uv >= delta l^{25}/4 >= rho* delta; delta t = 2^-(Lam-log2 t); e eta >= l^3 for eta >= l^15 | OK |
| (B) bottom | eta0(rho*+C l) <= l^-21 | OK |
| (B) sides | penalty >= eta l^{C3+45}/32 >= l^5/32 at eta0, >= C l^3(1+eta) | OK |
| (C) | Xh_rho' <= fh'(0+) = k_0+e; -Lam eta0+C l+3 Lam w < 0 since w Lam = Lam^{1/2}l^C | OK |
| **(D)** vertical, eta_- >= 0 | N^b and penalty affine in eta; rho <= r_{u0}(eta_+)+e4 because \|u-u0\| l^16 = Lam^{-1/2}l^C | OK |
| (D) 0 < s <= Lam^{-1/4} | X(-s) <= X(0)+s[X(0)-X(1)]; X(1) >= f(u,1) >= -15 by [E], Lemma 1(a) (u >= Lam^{-2/5}) ; e/8-C l s-e/20 > 0 | OK |
| (D) s >= Lam^{-1/4} | N^b-N = (1-u)[Loss-delta us]; 1-u/m >= s'/(1+2s'); gain >= c x1 kappa delta Lam^{1/2}s, at least c l^{-C7}Lam^{1/4}kappa delta | OK |
| (D) horizontal | y(u_+,v) > 0 forces min(u_+,v) >= -C delta^2; near: (5.5) and concavity in u, eta >= l^-8/9 > eta0 on the whole segment; far: defect >= c kappa delta l^{C3+37}; tangents of N^b at u' = 0, 1 dominate y for u' < 0, u' > 1 | OK |
| Section 6, slopes | kb_rho'' = l^C < 2 Lam; (6.0): on [s-2wb,s] Kb_rho-Kb_0 is constant, D_rho(s) <= rho | OK, but see I1 |
| (6.1) | s <= u <= 1-x1: 1.2 u e8 >= u e8+e(1+eta)+l^-6 at eta = u^2/5; eta >= l^30: H(t) <= H(eta)+C log2(4+eta), (6e8/u)eta dominates | OK |
| Step 2 | G_rho-x_p >= kappa delta u_+(C6 l/2-C l)+2 delta^{2.5}(1-u)-C delta^3; the affine parts with kappa p differ by kappa pv(s'-u)/(s'-v) = O(delta^3) | OK |
| **Step 3** | nu >= 0.29u_+^2; the interval [0.54u^2,2nu] has length >= 0.138 nu, 1-u/(2nu')^{1/2} >= 0.037; loss c(1-u)delta^2 l^-16 against kappa delta l^C = delta^2 l^C/Lam | OK, see I2 |
| **Step 4**, (6.2) | bracket >= D_rho-2q0-(4/5)D_rho-2q0; D_rho >= rho x1(1-2x1) | OK |
| Step 4, zone a | R <= (1/2)sup\|kappa S''(v-v_B)\|(u_rho-u)^2; u >= 1-x1: v_B^rho-v_B^0 = m/Phi', u_rho-u <= C kappa rho, R <= C delta kappa p kappa rho(1-u) against kappa p(1-u); chord case: slope [v-(q-1)^2]/(1-v) recomputed | OK |
| Consequence A(s) -> A(s-wb) | (5.1) with C3 = 13; the same functions for every front, so nothing accumulates | OK |
| Prop. 9 | K#_0 <= K_0+C x1 l^{4C} | OK |

## 3. Numerical test of the passage "recursion (R) near v ~ delta -> limit problem (LP)" (own programs)

*Test problem.* Outer datum pi = 0 (admissible: H_t = -A(t) eta log2 eta). A datum pi_t(x) = e(t) only shifts P by 6 int_0^1 e (neutral mode), so this is the simplest case. `lp.cpp` solves (LP): P[0] = 1.0738 (rho-grid down to 2^-40; a first version that started at rho = 2^-12 gave 1.0767, because K_rho varies on the scale rho ~ t^3 for small t. Useful to know for other numerical work on (LP).) `inner3.cpp` solves the recursion (R) itself for finite Lam in the variables Y = (x_{rho delta}-uv)/(kappa delta) (delta -> 0 with Lam fixed): biconcavity, boundary values rho-Lam nu^2 at u = 0 and 0 at u = 1, ALL vertical jumps (also with eta_- < 0) and all horizontal jumps, the same outer datum for t >= 2^E. It knows nothing about the curve v = -delta u^2/2, about K or about (LP).

## 4. Section 7 (corner) and Section 8, line by line

| step | what I checked | result |
|---|---|---|
| **Lemma 10** | (gG)'' = g''G-2(b-u)(b-v)^{-3}[g'(b-v)+g]; g(b) >= b^2-kappa p; chi-term <= (l^C/Lam)(b-u)/b; strip 8b^2 <= nu <= 9b^2: lower bound of x_p from the curve point s1 = (2nu)^{1/2} >= 4b by [E], Lemma 1(b), concavity in u; nu > 1/2: y(b,v) >= chord = N(b,v); jumps lose c delta^2 b^4; p > 0: q_p >= q_0, so w_p >= y | OK, see I3 |
| Sb, x_c, (7.1) | Sb(u_e) = x_c/kappa; slope-Sb'(d) = Lam d+C9/log 2-x_c/(kappa d)+...; 1 = int(1+kappa Sb')^{1/2}; 90-digit test (`exp.py`): error of (4.2) = 0.02..0.06/Lam, error of (7.1) = 6.9/Lam in units of kappa delta | OK |
| (f1)-(f3) | v_B <= -x_c since Phi >= U Phi'; i = L_u(-x_c) <= 0 (Cauchy-Schwarz), i'' = 2Phi''(Phi-U Phi'); tau = U+kappa St; (f3): L = Lam log 2+4l, so [M-(1-r)log(1+U/r)]/log 2 <= Lam+C l+log2(1/U); u <= d: slope of St >= (1+C9)Lam-C l >= 3 Lam | OK |
| Lemma 11 | second derivatives with -2E = -8 kappa K L r against 7 kappa K L r and 5 kappa K L r; V = 0 <= U: slope tau(u) from the left, <= U+kappa St from the right; U, V <= 0; p <= (1+kappa KM)U_+V; reductions as in Lemma 1(d) | OK |
| **Lemma 12 (a1)** | (i) (2nu)^{1/2} in [2.68uf,2.83uf]; (ii) zone b or curve points <= 2.7uf; difference F+kappa p(1-u)-F_rho: >= 1.8 kappa delta u'/l on the curve, -kappa pv >= 0 on the diagonal, affine between; Lemma 8 with rho_min for rho < rho_min costs kappa delta l^-6 << kappa delta b/l = 2 kappa delta l^-5; Lemma 10 for v <= u <= b; -Phi_w(r(U+r)) = r^2 phi*(w)-rU log w | OK |
| (a2) | UV+i(U) = N^b-kappa Lam A v+x_c v+kappa delta[uKb+u^2kb/2]; kappa K UV log(1/(UV)) = kappa delta A t[Lam+log2(1/t)+log2(1/u)]: the Lam-terms cancel; X^b_rho = X_rho+(C_M-C)A t; tangent point t = rho log 2/u <= l^5; u^2 kb/2 >= u^2 l^2 against 3u^3 log2(1/u); margin 0.9u/l; t >= l^30: Y_0-W >= kappa A(u)v-4 l^2 kappa delta | OK |
| (b), (c) | (u+v)(delta^2/12) cancels; gain c kappa delta u t against C l kappa delta u; (c): cases u <= Lam^{-1/2}, zone a | OK |
| **Prop. 13** (J1) | p <= 2U_+V_+ <= 12 delta/l; x_p[yt] <= Y_p on Q0 for rho <= l^2; monotone in p; Lemma 11(c) | OK |
| (J2) vertical | zeta >= 2.8uf^2; loss c delta^2 l^-18(1+\|v_-\|/delta); v < 0: d_v^2N <= -0.9(1-u) on [0.95,0.97]nu_c | OK |
| (J2) horizontal | q(u_-) >= 12 delta^2 l^-12; \|u_+--u\| >= uf/2: loss c delta^2 uf^4 | OK |
| Theorem U | T^2 <= Lam^2+2 Lam P+C Lam l^-1 log l; the bound C l^-1 log l depends only on the constants of the class of pi, so it is uniform in the phase | OK |

*Uniformity in the phase.* theta enters only through H_t(eta) = eta[-A log2 eta+pi_t(theta-log2 eta)]. If this is concave for one theta, it is for all: H^{theta+a}(eta) = 2^a{eta'[-A log2 eta'-Aa+pi_t(theta-log2 eta')]}, eta' = 2^-a eta. All constants C in Sections 3-7 come from the Lipschitz constants of pi and from absolute constants; the powers of l are absolute. So o(1) = C l^-1 log l with one C.

## 5. Results of the numerical tests

**(T1) Recursion (R) near v ~ delta against (LP), datum pi = 0** (`inner3.cpp`, `lp.cpp`; E = 12, R lattice points per octave in u and t; the main term Lam F* is replaced by its solution on the same lattice). 6K_0(u):

| | u = 1/2 | 1/4 | 1/8 | 1/16 |
|---|---|---|---|---|
| direct, Lam = 64, R = 16 | 0.2653 | 0.6880 | 0.9534 | 1.0678 |
| direct, Lam = 256, R = 16 | 0.2559 | 0.6733 | 0.9338 | 1.0462 |
| direct, Lam = 1024, R = 32 | 0.2395 | 0.6512 | 0.9108 | 1.0231 |
| direct, Lam = 16384, R = 32 | 0.2277 | 0.6360 | 0.8957 | 1.0079 |
| **(LP)** | **0.2245** | **0.6318** | **0.8916** | **1.0080** |

Positive levels (Lam = 16384; first-order error in 1/R, so the values are extrapolated): 6K_1(1/2) = -0.781, -0.852, -0.887 for R = 8, 16, 32 -> -0.921, (LP) -0.920; 6K_4(1/2) = -1.519, -1.656 -> -1.793, (LP) -1.789. The correction for finite Lam is positive and tends to 0 slowly; this agrees with the proof (jumps with 0 < s = -eta_- <= Lam^{-1/4} gain at most C l s per jump, and the slack e covers them for all steps together).
**(T2) Phase.** Datum pi_t(x) = 0.02A(t)cos 2 pi x, theta = 0.3 and 0.8: 6K_1(1/2) direct -0.8472, -0.8527; (LP) -0.9123, -0.9214. 6K_0(1/4): direct 0.63546, 0.63559; (LP) 0.63716, 0.63732. The sign convention pi_t(theta-log2 eta), theta = Lam mod 1, is right.
**(T3) Matching with the outer function** (Proposition 3, (2.5)). `full.cpp` solves (R) on ALL scales -3 delta <= v <= 1 without any prescribed datum; `inner4.cpp` solves only t <= 2^E with the datum -A t log2 t+t S_out(u,delta t), S_out from my own solution of the outer problem (all jumps). Same lattice, R = 8, P_eff = (T^2-Lam^2)/(2 Lam):

| Lam | 12 | 16 | 20 | 24 |
|---|---|---|---|---|
| full problem | 1.540 | 1.4544 | 1.3955 | 1.3500 |
| inner problem + S_out | 1.571 | 1.4526 | 1.3926 | 1.3478 |

6K_0(u) agrees at u = 1/2, ..., 1/16 within 0.002 for Lam >= 16. So no gain is lost or forgotten in the passage from y to uv+kappa h and in the use of S_out.
**(T4) The two decisive phases, with my own outer function (all jumps, lower bounds) and my own (LP) solver** (`full.cpp` mode 1, `lp2.cpp`; R = 16, 32, 64 points per octave, tail below t = 2^-11 added):

| | R = 16 | R = 32 | R = 64 | extrapolated |
|---|---|---|---|---|
| P(log2(5/4)) | 1.26904 | 1.26916 | 1.26920 | **1.2692** |
| P(log2(7/4)) | 1.26873 | 1.26885 | 1.26889 | **1.2689** |

The difference is 3.1*10^-4 for every R. This agrees with the certified inequalities P(log2(5/4)) >= 1.26918 and P(log2(7/4)) <= 1.26915 (or 1.26906): both are on the right side. (Not a proof: no error bounds.)
**(T5) Outer function against the certificate.** At all nodes of my lattice with u, v >= 2^-8 my lower bound for h (valid moves only) is below the certified upper functions F of `h32.bin`, `h64.bin`, `h96.bin`: min (F-h)/(uv) = 1.4*10^-5, 4.9*10^-6, 5.5*10^-6. For instance S_out(1/2,2^-6): mine 0.01105, F 0.01118 (M = 64), 0.01112 (M = 96). A certificate with a wrong jump condition would very likely fail this test.
T1-T3 confirm the structure of Theorem U (and of Theorem L) to about 1 percent, T4 and T5 the two numbers to about 3*10^-5. None of them is used as a proof.

## 6. Issues (none is fatal; complete text of every fix)

**I1 (to be fixed, Section 6, "Slopes" (ii)).** For the first front s = 1-x1 the interval [s,1-x1] is empty, and x1 = l^{-C7} < wb = l^-14 if C7 > 14; so the transition of length wb at s does not fit. Replace the last part of (ii) by:
> "... except for a transition of length q0 at 1-x1 (convex combination with C5 l(1-t)) and a transition of length q0 at s (convex combination (1-chi)·+chi l^12), which lies to the right of s if s <= 1-x1-wb. For s = 1-x1 there is only one transition, from C5 l(1-t) to l^12 on [s-q0,s]; there C5 l(1-t) is an admissible slope by (1.4), as for u >= 1-x1, and l^12 is admissible too. For 1-x1 < u <= 1-x1+w put K#_rho(u) = 0 and mu(u) = C5 l(1-u)^2/2."

All later estimates use only |kb|, |kb'|, |kb''| <= l^C, 0 <= Kb_rho-K_rho-mu <= 4l^-2 and (6.0); they stay true.
**I2 (to be fixed, Lemma 8, Step 3, case u <= 0; also used in Prop. 13, U < 0).** "y(u,v+) > 0 implies 0 < v+ < 1" is not correct (y > 0 on the diagonal down to -x_c), and "x_p(z-) <= -(1-C delta)g(v-)+..." is too weak for |v| >= 1/delta, where the gain is only c min(v^2,1). Replace the two sentences by:
> "y(u,v+) > 0 implies -C delta^2 < v+ < 1, |u| <= C delta^2, y(z+) <= C delta^2(v+)_+ +C delta^4; with g(v) = v^2/(1-v), Lemma 1 gives x_p(z-) <= -g(v-)+C delta^2|v-|/(1+|v-|)+C delta^4+C kappa delta^2(v+)_+."

[Lemma 1 at v < 0: T0(uh-vh)vh/(1-vh) = (u-v)(v+tau)/(1-v), tau = T0-1.] The errors are <= C delta^2 min(|v-|,1)+C delta^4+C kappa delta^2(v+)_+, much smaller than c min(v^2+|v|v+ +v+^2,1), as |v| >= delta l^-8/5.
**I3 (cosmetic, Lemma 10).** Concavity of w_p across the diagonal is not mentioned. Add:
> "At a point (t,t), t < -8 delta b^2, the slope of w_p(.,t) is [g(t)-kappa delta l^{C'}chi]/(b-t) to the right and -g(t)/(b-t)+kappa delta l^{C'}[chi/(b-t)+d chi/dv] to the left (mirror image). As g(t) = x_p(b,t)-kappa p < 0 and d chi/dv >= 0, the slope does not increase."

**I4 (to be added, Section 0).** The theorem is proved for multipliers +-1; the sheet has |eps_J| <= 1. Add: "By problem N026 (`paper/weak-type-multipliers/main.tex`, Theorems 2, 3) the function B_Q and the constant C(Q) are the same for eps_J = +-1 and for |eps_J| <= 1 (one-sided level sets)."
**I5 (to be fixed, LEMMA_exact_growth_S.md, Lemma X).** See Section 7.
**I6 (to be added, Section 3 or Theorem U; the class of pi).** (i) "x >= x0" may be replaced by "x >= 0" (Section 1 above). (ii) Finitely many jumps of pi in t are allowed; this is needed for data that are given by different formulas for t < t* and t > t* (as in both certificates). Text:
> "Let pi satisfy the conditions of Section 3 on [t*-h0,t*] and on [t*,t*+h0] separately, S_out <= pi on both, and let H^-, H^+ be the two functions H at t*. Their least concave majorant again satisfies H(eta) = H(2 eta)/2+A(t*)eta (this relation is kept by the hull), so it is eta[-A(t*)log2 eta+pb(theta-log2 eta)] with a 1-periodic Lipschitz function pb >= pi_{t*-}, pi_{t*+}. Put E_t = (A(t)/A(t*))pb+C|t-t*|. Its function H is (A(t)/A(t*)) times a concave function plus a linear one, hence concave, and E_t >= pi_t if C is large. For |t-t*| <= h replace pi_t by (1-chi)pi_t+chi E_t, chi = 1-|t-t*|/h. The new datum is admissible and >= S_out, and by Lemma 5(d) P changes by O(h). So Theorem U holds for the original pi."

**I7 (cosmetic, Lemma 5(f)).** The t-derivative of sum 2^{-i-1}K_{rho_i}(t) contains dK/drho times d rho_i/dt ~ 2^{i+1}eta; the sum converges because K_rho is convex and |K_rho| <= C log2(4+rho), hence |dK_rho/drho| <= C log2(4+rho)/rho. One line.

## 7. LEMMA_exact_growth_S.md (Lemma X): VALID WITH FIXES (one hypothesis is missing); not used in the final chain

| step | what I checked | result |
|---|---|---|
| gamma, e, k_i | T_m = A+(u-m)^2; e(u_i) = (u_i-m_i)^2; drop of gamma' at u_i is 2(m_{i-1}-m_i) = k_i | OK |
| l1 | slope n-1 on [2^{-n-1}V,2^{-n}V]; concave on [0,V], drop 1 at V/2, V/4, ...; l1(v) = 2^-n l1(2^n v)+nv for v <= 2^-n V | OK |
| growth | F~(u,v/2) = F~(u,v)/2+(gamma-e)v/2 for v <= V | OK |
| F~ biconcave | (b), (c) and scaling; e' = 0 at the ends of J_i; F bilinear on the cells, so three nodes suffice | OK |
| G~, n = 0 | bracket (u-m)(2u'-m-u) is affine on each half, drop k_i at u_i, <= 0 at the ends of J_i; M_w <= l1 by concavity; drop of M_w at w is V/w <= 2 for w >= V/2, <= 2 for w >= V/4 | OK |
| **G~, n >= 1** | M^n has slope n-1 below and n-2 above the height 2^-n V, so drop 1 there. Needed: **drop of Gh_n at 2^-n V, i.e. Gh_v(u',V-)-F_v(u',V+), >= e_i.** This does NOT follow from (d1), (d2), (b), (c): (d2) speaks only about the heights w and V/2, (c) about F. If Gh > F on (w,V), then Gh_v(V-) <= F_v(V-) may be equal to F_v(V+), and G~_n is not concave at 2^-n V | **missing hypothesis** |
| (d3) for n >= 1 | all terms are multiplied by 2^-n; for v_- >= 2^-n V Gh_n = F, M^n = l1, and the inequality is concavity of F~ | OK |
| (f) | second case: at u' = u_- the bracket is e(u_-), M_w(v) = l1(v), so G~(z_-) = F~(z_-) | OK |
| Remark 1 | M_w(v) <= 2v for w >= V/4 | OK |
| Remark 5 | Lemma 1 works with M = 2 L0+1/2 (needed: M >= 2 L0 on the diagonal, 2(M-2L0) >= 1/(1+r) up to O(r) in (1.3)); the constant is (1/2+1)/log 2 = 2.164 | OK |

*Fix.* Add to the hypotheses of Lemma X:
> "(d4) for V/2 < v+ <= V: w <= V, and if w < V, then drop_v at the height V of the function (Gh(u',.) below V, F(u',.) above V) is >= e_i for u' = u_{i-1}, u_i, u_{i+1}. (This is automatic if Gh = F at the heights in [w,V] on the two cells at u_i: by (a) and (c) the drop of F at V is the same as at V/2, hence >= e_i. So it holds if w is the contact vertex.)"

According to VERIFY_S.md and upper_certificate_P.md neither certificate uses Lemma X: (4a) checks the function with exact growth directly ((S2) contains the kink at V(c), (S3) the kink of M), (4b) has the term d(u)L(v) in the hulls ((N1) contains the drop at V_c). So this gap has no influence on the claim.

## 8. Section 9 of the text (Theorem 14: T = Lam+P(Lam mod 1)+o(1) with the true outer function), read once: VALID WITH FIXES

9.1: (1) from the concavity of S+xA with A'' = -2 (A(t)-mean = |t-t'||t''-t|), (2) from 0 <= h/v-h_v <= 2A+2[S(t,x)-S(t,x-1)]; a_n^2 <= C n^{1/2} int |s_n(t+y)-s_n(t)|dy and compactness in L^1: OK. 9.2, (9.1): shift x by an integer into [X,X+1], x+n <= Lam+2l: OK. 9.3: (Lam+2l)/3 < Lam/2, the linear term is neutral in (5.3), (5.4): OK. 9.4: beta'' <= Lam/2, beta <= C, beta'^2 <= Lam beta, beta = C on [0,1/l]: recomputed, OK. 9.5: S'' <= -2Lam+Lam < 0; (kappa^2/4)u int k'^2 = kappa delta u q; cross terms O(l^C Lam^{-1/2}): OK.
**I8 (to be fixed, 9.6: a term is missing).** With the new fh = F+u m+e+(e+om(u))eta the bound (5.2') in Lemma 12 (a2) contains the additional term om(u)eta. It must be compared with (C_M-C)A(u)t. At u ~ uf = l^-3 the text only has om <= C, while A(u) ~ l^-3; so with a constant C_M the inequality x_p < Y_p does not follow. Fix:
> "For l^-4 <= t <= 1/l we have om(t) <= C A(t)log2(2/t). [S(t',x) <= A(t')(log2(1/t')+C); if |t'-t| <= t/2, the bracket is <= C t log2(2/t); if |t'-t| > t/2, then (x/3)(t'-t)^2 >= Lam t^2/12 > C >= S(t',x).] In Section 7 take C_M = l in place of a constant. (f3) stays true (log2(1/U)+(4l+C_M)/log 2 <= C l+log2(1/U), C9 large), as do Lemma 11 and Lemma 12 (b), (c), which only improve with larger M [p <= (1+kappa KM)U_+V, kappa KM = 2 delta+O(kappa l)]. In (a2) the additional term om(u)(t+u^2/2) is <= (l/2)A(u)t+C l u^3, and it is absorbed by (C_M-C)A(u)t and by u^2kb/2 >= l^2u^2."

Also to be said in 9.2: only t in [l^-4/2,1-x1] is used, so the mollification in t needs no values outside [0,1] (C9 > C7).

## 9. The points that decide the validity (own derivation)

**D1. Why the limit problem is also an upper bound at v ~ delta.** On a vertical line N^b is affine in v. Let W = N^b+kappa delta fh(eta), heavy child at eta_+, light child at eta_-, rho = p/delta = r_u(eta_+)+o(1). *(i) eta_- >= 0.* Needed: fh(eta) >= fh(eta_+)/2+Xh_rho(eta_-)/2. Xh_rho is a supremum of chords from (0,chat_rho+e/2) to the graph of fh, so by concavity of fh it is enough to have eta_- = 0: F(a/2) >= F(a)/2+c_{r(a)}/2. For a contact point a of the hull this is the identity J(a/2) = J(a)/2+c_{r(a)}/2, i.e. the exact growth H(eta) = H(2eta)/2+A eta together with r(2^{i+1}eta)(1-t) = 2^{i+1}eta A-t^3(1-t)/2; between contact points use that rho -> c_rho is convex and r is affine. So nothing better than doubling jumps from the curve exists at this scale. *(ii) eta_- = -s < 0.* The light child may gain at most s l^C (concavity of x_p in v and the lower bound f(u,1) >= -15), while beyond the curve N^b-N = (1-u)[Loss-delta us] >= c(1-u)kappa delta Lam min(s^3,s^2). For s <= Lam^{-1/4} the gain is below the slack e/8, for s >= Lam^{-1/4} the loss is >= Lam^{1/4}l^-C, larger than all errors l^C. *(iii) Horizontal jumps.* Near: rho <= r(eta(z_-))+o(1), so z_- is a contact point and the inequality is concavity in u. Far (>= w): -d_u^2N^b = 2 delta^2 eta gives kappa delta Lam w^2 l^-8 >= kappa delta l^30.
**D2. Why nothing accumulates in the march.** A(s) has the same right side for every front s. The function to the left of the front has the slope l^12, which is allowed by the crude bound (1.4) alone; its effect on K is <= 4 l^-2 and does not enter A(s-wb), because Lemma 7 replaces it by F_u+um+e+e eta. The total price is mu+e8 <= C l^-1 log l, fixed in advance. Adding a function m(t) to K_rho for all rho leaves k_rho unchanged (neutral mode), so there is no Gronwall factor.
**D3. The corner.** For V < 0 the slope of F at V = 0 is tau(u) = U+kappa St(U); for V > 0 the crude family has the slope U+kappa K(1-U)U[M-(1-r)log(1+U/r)] = U+kappa U[Lam+O(l)+log2(1/U)]. So one needs kb(t) >= C t(l+log2(1/t)) near 0. This costs only int_0^{uf}kb = O(uf^2 l) = O(l^-5) in x_c. Hence the corner does not change the coefficient of kappa delta in x_c = delta^2/12+kappa delta[K_0(0+)+O(l^-1 log l)].

*Order of the constants.* Constants of the class of pi and absolute constants -> C0, C1 (Lemma 1) -> C5, C6, C_M, C9 -> C7 (x1 = l^{-C7}; needs C7 >= 4C+1 with the C of Lemma 5(g)) -> C8 (q0 = l^{-C8} << l^-6 x1) -> C3 = 13 -> the exponents l^C -> kappa small. No circle.

## 10. Two closing remarks

**Does this answer the question of the sheet?** The source asks to find B_Q explicitly and to compute C(Q) for d = 1. Theorem U is one half of a negative answer: together with Theorem L* and with the two certified numbers (part 2 of the audit; not checked here) it gives that Q -> C(Q) is not definable near Q = 1 in any o-minimal expansion of the real field. So there is no formula for C(Q) in terms of exp, log, algebraic operations, restricted analytic or Pfaffian functions, also not on a small interval (1,1+eps). It does not exclude other descriptions: C(Q) is still the value of a convergent recursion (Theorems "slope", "const"), and Theorem 14 describes it near Q = 1 by a periodic function P. The logical chain needs from this file only Theorem U for the one datum pi of the certificate and the phase log2(7/4). The delicate point of the whole argument is numerical: the certified numbers differ only by 1.26917-1.26912 = 5*10^-5 (after the freeze: 1.26918 and 1.26915), while the true values differ by about 3*10^-4 (T4). Theorem U itself has no such delicate point. Open: d >= 2, single values of Q, an analytic proof that P is not constant.

**Novelty and credit.** Short search (two queries, 30 December: non-definable best constants or log-periodic terms; behaviour of the A_1 weak-type constant as the characteristic tends to 1). Best constants with a log-periodic term are known in other problems, e.g. S. Sadov, arXiv:2210.07614 (an elementary optimization problem, second-order term). For weights near 1 only norm estimates with the rate (1+c delta^{1/2}) were found (for p > 1). I found nothing about C(Q) near Q = 1 or about definability of such constants. The tools: least biconcave functions with jumps are from this project, based on the recursion for the Bellman function in Nazarov, Reznikov, Vasyunin, Volberg; the dichotomy is due to C. Miller (1994). A wider search was not made.

*Not checked here:* `constructor_E.md` beyond its Section 0, 1 and Lemma 1 (these facts are used in Lemma 7, 10 and were recomputed), the proofs of the certificates, the programs of the constructors, the rounding; the numbers were only compared with my own approximate values (T4, T5).

## 11. After the verdict: comparison with `review_E_of_S.md` and `CHANGES_after_freeze.md` (opened 12:32 PM)

All 22 remarks of that review are contained in the frozen text; I found the corrected places in order (Corollary 1 for v < 0, Lemma 12 (a1), q(u') in Proposition 13). The points I1, I2, I3, I5, I6, I8 of this audit are not in that review; in particular it accepts 9.6 as it stands, while the term om(u)eta (I8) has to be treated. After the freeze `constructor_S.md` was not changed, so all fixes above still have to be made. No verdict was changed after reading these two files.
