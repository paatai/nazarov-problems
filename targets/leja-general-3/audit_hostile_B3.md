Curated by Paata Ivanisvili

# N162, third report of constructor B (uniformly perfect, uniformly disconnected sets): hostile audit

Audited text: `EX/n162_B3_audit_version.md`, md5 e1d005530bc9dfb24c96eea1d362048c (= targets/leja-general-3/constructor_B3.md).
Started 02:19 PT, December 30, 2026. I did not open the blind reconstruction or any other report on this target.

STATUS: complete, 02:40 PT, December 30, 2026.

## 0. Verdicts

| statement | verdict |
|---|---|
| **Theorem 1** (UP and UD: Lambda_n <= C n^C, \|w_n'(x_k)\| >= n^{-C}\|\|w_n\|\|) | **VALID WITH FIXES**; the fixes R1, R2 are short additions to Section 3 of the text, or one citation (R3) |
| Section 2, reduction and Lemma 1 | VALID |
| (F1), (F2), (3.1), (3.2) | VALID |
| (F3) | VALID WITH FIXES (R1: localisation and pole at infinity) |
| Lemma 2, (J1), (J2), (J3) | VALID, given R1 |
| 3.3: trace form, (3.3), no local part, (F4) | VALID WITH FIXES (R2: the quasi-support of mu is K) |
| Lemma 3 (one big jump), Lemma 4 | VALID |
| Lemma 5 (J > 0 for small s), Lemma 6 (generator, domain) | VALID; the heart of the proof, derived again in 10.1, second derivation in 10.2 |
| Process Z, (4.2), every point is hit | VALID |
| Lemma 7 (a)-(d) | VALID |
| Lemma 8 (A f_X = -2 pi j_s(.,X)) | VALID |
| Lemma 9, (5.2)-(5.5) | VALID |
| Lemma 10, summation with C log(1/delta) | VALID |
| Cited theorems | all statements are quoted correctly and their hypotheses hold; one page number is wrong |
| Remarks 1, 2 | correct |
| Remark 3 (curves) | right in substance; the obstruction is precisely the discontinuity of j(.,w) at branch points, not at corners (Section 11) |
| Credit | TO BE FIXED: Section 3 is contained in Kajino-Murugan, arXiv:2312.08546 (R3); powers above 1 on ultrametric spaces: Bendikov-Grigor'yan-Pittet-Woess (Section 12) |

No fatal issue. No counterexample to any lemma was found.

## 1. Reduction (Section 2)

| step | what I checked | result |
|---|---|---|
| separation | \|x_i-x_k\| >= tau d/e, d = c N^{-A}: Hoelder continuity of g_K (UP) and Cauchy's estimate (paper leja-planar-sets, Lemma "sep") | ok |
| from D(j,N) to the theorem | \|w_N'(x_j)\| = \|w_j(x_j)\| prod_{j<i<N}\|x_j-x_i\| >= tau exp(M_j) prod = tau \|\|w_N\|\| exp(-D(j,N)), so D(j,N) <= C log(1/delta) gives the second claim; \|\|w_N/(.-x_k)\|\|_K <= e delta^{-1}\|\|w_N\|\| (Bernstein-Walsh, maximum principle in D(x_k,delta)) gives Lambda_N <= N e delta^{-1-C}/tau | ok |
| regularity | g_K = 0 on K is used in h_{i+1} = h_i+M_{i+1}-M_i-f_{x_i} on K; true, UP sets are regular; the nodes are distinct, so h_i is finite on E_i | ok |
| pi_{i+1} >= pi_i - p_i delta_{x_i} | on {Z_{T_i} != x_i} the point Z_{T_i} is in E_{i+1}, so T_{i+1} = T_i | ok |
| H_{i+1}-H_i | int h_i dpi_{i+1} >= H_i - p_i h_i(x_i) >= H_i - ell p_i, since h_i >= 0; h_i(x_i) <= ell needs i >= 1, true since i > j >= 0 | ok |
| summation | i = j+1,...,N-1; H_N = h_N(x_N) <= ell because E_N = {x_N}; H_{j+1} >= 0; M_{j+1}-M_j <= log diam K = 0; so D(j,N) <= ell + sum(cost_i+ell p_i) | ok (even with C = 0) |
| one process for all i | the law of Z does not depend on i; this is used in T_i <= T_{i+1} | ok |

**Lemma 1 and the reduction: VALID.**

## 2. Potential theory (3.1, 3.2)

| step | what I checked | result |
|---|---|---|
| (F1) | r < \|z-w\|, Q from (UD): w is not in Q, every chain has a step >= dist(Q,K\Q) >= cr; so c\|z-w\| <= d_0 <= \|z-w\| | ok |
| supp mu = K | every relatively open piece of K has positive capacity (UP), Omega is connected, K is its own outer boundary | ok |
| rho ultrametric | balls of d_0 are nested or disjoint, Q(z,w) lies in the larger one of Q(z,v), Q(v,w) | ok |
| (3.1) | B(z,r) is a ball of d_0, and the next larger ball has measure > r; its diameter is <= C diam B(z,r) by UP; doubling | ok, up to r = 1 (B = K) |
| (3.2) | doubling (left), reverse doubling from UP (right) | ok |
| Theta exists, symmetric | [Ai] Cor. 2 in both variables | ok, with R1 |
| (J1) | Theta ~ G(a,a')/(g(a)g(a')); G(a,a') >= c by a Harnack chain, <= C by [AH] Lemma 3.4; g(a) ~ mu(D(z,\|z-w\|)) ~ rho | ok, also for \|z-w\| ~ diam K |
| (J2) | u(x) = lim_{y->w} G(x,y)/g(y) is positive, harmonic, 0 on K\{w}; u/g is Hoelder at the scale \|z-w\|; (3.2) changes \|z-z'\|/\|z-w\| into a power of rho(z,z')/rho(z,w); for \|z-z'\| ~ \|z-w\| use (J1) | ok |
| density of harmonic measure, Riesz measures | if (theta-e)g <= u <= (theta+e)g near a point of K, then the extensions by 0 of u-(theta-e)g and (theta+e)g-u are subharmonic, so the Riesz measures satisfy the same inequalities | ok (this is the omitted reason) |
| (J3) | on B: Delta H1_A = 2 pi int_A Theta dmu; total mass 0; additivity over parts of A | ok, sign checked: Lf >= 0 where f is maximal |

**(F1)-(F3), (3.1), (3.2), Lemma 2: VALID WITH FIXES** (R1: the localisation, written out in Section 9).

## 3. Dirichlet form and heat kernel (3.3, Lemmas 3, 4)

| step | what I checked | result |
|---|---|---|
| trace form | planar Brownian motion is irreducible; [CFY] applies if mu is smooth (finite energy) and its quasi-support is K up to a polar set; the second point is not mentioned | true, proof in R2 |
| no local part | (1/2) energy measure of Hf on K = c int_K \|grad Hf\|^2 dA = 0, \|K\| = 0 by the corkscrew condition | ok |
| no killing | 1 is in the extended domain, E(1,1) = 0 | ok |
| jump measure | E(1_A,1_B) = -int_B d(Delta H1_A) = -int_A int_B j for disjoint clopen A, B determines it | ok, factor 1/2 in (3.3) correct |
| Loc is dense | f_r = mean over the balls of radius r: pairs in one ball give the tail of the integral; pairs in different balls give <= (C/r) int \|f-f_r\|^2 <= C int int_{rho<=r} (f-f)^2 rho^{-2} | ok; the same computation with rho^{-2-s} in Lemma 6 |
| D(E) = {(3.3) finite} | Loc in D(E), D(E) closed; the other inclusion from (3.3) and (J1) | ok |
| (F4), t >= 1 | p_t = int p_1 p_{t-1}, P_t 1 = 1 | ok |
| Lemma 3, exit | j(v,w) <= C rho^{-2} for v in D_z, w outside, so P_z(sigma <= u) <= Cu/rho directly from the Levy system; exit only by a jump (D_z clopen) | ok |
| Lemma 3, main term | j(Y_u,v)/j(z,w) by (J2) in both variables; int_{D_w} p_{t-u}(v,w)dmu(v) = 1-O(t/rho); E(t and sigma) = t(1-O(t/rho)); int rho(.,w)^b p_u <= C u^b for b < 1 | ok, error (t/rho)^beta |
| Lemma 3, rest | v outside D_z and D_w: rho(Y_u,v) = rho(z,v) (ultrametric), so <= C t (1/rho) t rho^{-2} | ok |
| Lemma 4 | u = mean potential over Q, Hf_Q = u-g, Delta(u-g) = 2 pi(1_Q/mu(Q)-1)mu; energy finite because potential and density are bounded; f_Q in D(E), so f_Q in D(L) | ok; normalisation Lf_Q = 2 pi(1-1_Q/mu(Q)) |

**Section 3.3: VALID WITH FIXES** (R2, five lines). **Lemma 3, Lemma 4: VALID.**

## 4. The operator -L^{1+s} (Lemmas 5, 6)

| step | what I checked | result |
|---|---|---|
| (4.1) | int_0^oo (e^{-x}-1+x)x^{-2-s}dx = Gamma(-1-s) = Gamma(1-s)/(s(1+s)) > 0; kappa_s = s(1+s)/Gamma(1-s) | ok |
| kernel of -L^{1+s} off the diagonal | P_t has the kernel p_t, -L the kernel j; so kappa_s int_0^oo (tj-p_t)t^{-2-s}dt = J | ok, sign correct |
| Lemma 5, t > rho | tj gives j rho^{-s}/s: the factor 1/s; p_t gives <= C rho^{-2-s} without 1/s | ok |
| Lemma 5, t < rho | \|tj-p_t\| <= C t(t/rho)^b rho^{-2} gives <= C rho^{-2-s}/(b-s), without 1/s | ok; Lemma 3 with an error of first order in tj (p_t ~ tj) would NOT suffice, the gain (t/rho)^b is needed |
| order of the constants | K -> (J1), (J2), beta, (F4) -> C in Lemma 3 -> s_0 = min(beta/2, c/(4C/beta+2C)) -> s -> constants of Z | consistent; none of the first ones depends on s |
| j_s | rho^{-2} rho^{1-s}/(1-s) + rho^{-1-s}/(1+s) + O(1/s) | ok |
| Lemma 6, form | I_e(f) increases to \|\|L^{(1+s)/2}f\|\|^2; ((1-P_t)f,f) = (1/2) int int (f-f)^2 p_t needs P_t 1 = 1; Fubini on t > e | ok |
| Lemma 6, domain | 0 <= J_e <= C rho^{-2-s} for small s, J_e -> J; Fatou for one inclusion, J >= c rho^{-2} and sup I_e for the other | ok |

**Lemma 5, Lemma 6: VALID.** This is the heart. L^{1+s} is not a Bernstein function of L, and in general -L^{1+s} is not Markovian; for instance it has negative entries wherever j(z,w) = 0 < p_t(z,w). It is Markovian here because for s -> 0 it tends to -L uniformly at all scales: J = j rho^{-s}(1+O(s)) with a constant O that does not depend on the pair (own derivation in Section 10).

## 5. The process Z (Lemmas 7, 8)

| step | what I checked | result |
|---|---|---|
| (4.2) | [BGHH] Cor. 2.13(c) with a = 1, b = 1+s; t >= 1 as for p_t | ok |
| points are hit | c <= int_0^2 q_t(z,w)dt <= P_z(T_w <= 2) int_0^2 q_t(w,w)dt <= C P_z(T_w <= 2), because 1/(1+s) < 1; so P_z(T_w <= 2) >= c for all z, w, and T_w has exponential tails, uniformly | ok, this is where the order > 1 is used |
| 7(a) | exit rate from B(w,R) between c R^{-1-s} and C R^{-1-s}; for R < 1 the complement of B(w,R) is a union of balls of mass >= c R, also for R close to 1 (K splits at the largest scale) | ok |
| 7(b) | \|f(w)-f(p)\|^2 <= C r^s E_s(f,f); E_s(f,f) = f(p)-f(w) for f = G(.,p)-G(.,w); two brackets >= 0 by symmetry of G; 1/G(p,p) <= E_s(1_B,1_B) <= C R^{-s} | ok; r <= R; for B = K nothing to prove |
| 7(c) | rho(z,.) is constant on a ball that does not contain z | ok |
| 7(d) | let U = {v : rho(v,w) < min(r,rho(w,p))}; U, B(p,eta r), B are disjoint if rho(w,p) > eta r; the first jump out of U lands in B(p,eta r) with probability >= c(eta); then (b) with R = r/2 | ok (the text leaves out U) |
| Lemma 8, domain | Lf_Q in Loc, Loc in D(L) in D(L^s), so f_Q in D(L^{1+s}) | ok |
| Lemma 8, sign | L^s 1_Q(z) = -(s/Gamma(1-s)) int_0^oo P_t 1_Q(z) t^{-1-s}dt = -int_Q j_s(z,.)dmu for z outside Q; A f_Q = -L^s(2 pi - 2 pi 1_Q/mu(Q)) = (2 pi/mu(Q)) L^s 1_Q < 0 outside Q | ok: A f_X = -2 pi j_s(.,X) |
| martingale for every y | both sides of e^{tA}f_Q - f_Q = int_0^t e^{uA}(A f_Q)du are continuous (q_u continuous, A f_Q bounded), so equality holds everywhere, not only a.e. | ok |
| Q -> X | on K\B uniformly; on B in L^1(mu), and the landing law has a density <= C/mu(B); j_s(z,.) equicontinuous at X for z outside B by dominated convergence | ok |

**The process Z, Lemma 7, Lemma 8: VALID.**

## 6. The proof of (2.1) (Lemmas 9, 10, summation)

| step | what I checked | result |
|---|---|---|
| (5.3) | [0,T] is cut into visits and phases outside; E does not meet B^o, so T is never during a visit; Lemma 8 in each phase; the points of B^o\B only give a further negative term | ok |
| (5.2) | B^o is a closed ball of radius r' < r, r' ~ r; tail u^{-1-s} against log u | ok |
| mean of zeta(w_k) | int_0^oo P(\|w-X\| < e(r)e^{-a})da <= int C e^{-ca}da | ok |
| E N_X <= C P(N_X >= 1) | after each visit T comes before the next visit with probability >= c, by 7(a), 7(d) with p a nearest point of E | ok |
| (5.5) | a_{2^m r} <= E(number of jumps into B(X,2^m r) before T) = E int (rate) du; rate <= C 2^m r rho(z,X)^{-2-s} | ok |
| sum over m | sum_{m<=k} 2^{m-k} <= 2; at least log_2(t/r)-1 values of m | ok |
| end | cost_i+ell p_i <= (C(1+ell) - c'(log_2(t/r)-2)) a_r, and a_r >= 0 factors out | ok. This is the main point: the gain is a_r log(t/r), the loss is C a_r |
| Lemma 10 | y is within C_0 r of p; 7(b) from the centre p; tail 2^{-ks} against log 2^k | ok |
| number of the bad i | rho(x_i,x_k) >= rho(x_i,E_{i+1}) > 2^{-m}/C_0 for k > i, all in B(y,2^{1-m}); 1-regularity | ok, <= C for each m, m <= C log(1/delta) |
| telescoping | dist(y,E_i) increases with i, so all terms are >= 0 and the sum is <= log(1/dist(y,E_{j+1})) <= log(1/delta) | ok |

Constants: s and C_0 depend on K and ell only, not on N, j, i or the order of the nodes. The greedy property is used only through h_i >= 0 and h_i(x_i) <= ell.
K with several pieces at the largest scale: K always splits there (UD). All estimates were checked up to the scale 1: B(z,1) = K, rho <= 1, and for R < 1 the complement of a ball has mass >= c. No case is missing.

**Lemma 9, Lemma 10, (2.1), Theorem 1: VALID** (given the fixes R1, R2).

## 7. The cited theorems (sources opened)

| citation | what the source says | used for | result |
|---|---|---|---|
| [MM] Theorems 1, 3 (p. 267-268) | for E in C: empty interior and uniform complement <=> uniformly disconnected <=> quasiconformally equivalent to a porous subset of R; for compact K: UP + UD <=> image of the middle-third Cantor set | (F2), Remark 1 | quoted correctly; "uniform" is defined there by continua and diameters, which is equivalent to the definition with curves and lengths |
| Vaisala, quoted in [MM] p. 267 | a compact set with empty interior and uniform complement can be removed from every uniform domain, and the rest is uniform | not cited in the text | it gives the missing localisation: D(0,R)\K is a bounded uniform domain, see R1 |
| [Ai] Theorems 1, 2, Corollaries 1, 2 | D uniform, u, v > 0 harmonic, bounded, 0 q.e. on the boundary in B(xi,A_0R): u/v is comparable to a constant in B(xi,R), its oscillation decays like (r/R)^eps, u/v extends Hoelder continuously; R small | (F3), Lemma 2 | quoted correctly (no exterior condition needed); pages are 119-145, not 119-135 |
| [AH] Theorem 1.2, Lemmas 3.4-3.6 | bounded John domain with CDC: semi-uniform <=> strong doubling of harmonic measure; n = 2: G(.,y) ~ 1 at the distance delta(y)/2; harmonic measure of B(xi,R) ~ sum of G at the reference points; CDC = uniform perfectness for n = 2 | (F3) | quoted correctly; uniform implies semi-uniform |
| [CFY] Theorems 2.10, 2.11, (1.3) | (E,F) irreducible regular form, transience is NOT assumed; local part of the trace = (1/2) energy measure of Hu on the quasi-support F of the time change measure | (3.3) | correct; the text has to say that the quasi-support of mu is K, see R2 |
| [CK] Theorem 1.1 | closed d-set F in R^n, n >= 2, 0 < alpha < 2, kernel ~ \|x-y\|^{-d-alpha}: Feller process, Hoelder continuous density, p_t ~ min(t^{-d/alpha}, t\|x-y\|^{-d-alpha}), 0 < t <= 1. For alpha = d (this is the process Y) the constants are not claimed to depend only on the constants of the kernel | (F4), (4.2) | applies with d = 1, alpha = 1 and 1+s; the exception for alpha = d is harmless, since K and j are fixed |
| [LM] Theorem 3.8 | an ultrametric space of Assouad dimension < n embeds bi-Lipschitz in R^n | (K,rho) in R^2 | correct, the dimension is 1 |
| [BGHH] Corollary 2.13(c) | proper ultrametric space, mu(B(x,r)) ~ r^a: J ~ d^{-a-b} <=> p_t ~ t^{-a/b}(1+d/t^{1/b})^{-a-b} for t < R^b, for EVERY b > 0, density jointly continuous | (F4), (4.2) | exactly what is needed for Y (a = b = 1) and Z (a = 1, b = 1+s), without [CK], [LM]; the text gives no number: use this one |

[CF], [DS] were not opened; they are not needed.

## 8. Numerical tests (own programs, folder `n162_B3cantor_audit_code/`)

1. `test_positivity.py` (Lemma 5). Cantor sets on a line, ratios 1/4, 1/3, 0.45, up to 2^10 pieces; four-corner set, ratio 0.20, up to 4^5 pieces. On the line inf and sup of j rho^2 converge when the generation grows (ratio 1/3: 1.29 and 21.8 at generation 10), and inf J rho^{2+s} stays positive for all tested s up to 0.5 (e.g. 1.56 for ratio 1/3, s = 0.5). For the four corners I reproduce the behaviour in the text: positive for s <= 0.1 up to generation 5, negative for s = 0.2 from generation 5 on.
2. `test_lemma9.py` ((2.1) and Lemma 9). Exact hitting distributions of the chain with the generator -L^{1+s}, up to 256 points, five orders of the nodes (random, lexicographic, near first, far first, Leja), ell = 0 and 1. The sum of the positive parts of cost_i + ell p_i grows linearly in the generation (ratio 1/4, near first, ell = 1: 4.1, 7.4, 10.3, 13.9, 19.2, 22.6 for generations 3 to 8). A positive value occurs only for t/r <= 9.6 on the line and t/r <= 46 for the four corners; this is C_0 of Lemma 9.
3. `test_second_operator.py`: the operator of 10.2; the formula for its kernel and the identity -ML f_X = -2 pi n(.,X) hold up to rounding, and the kernel is positive for s = 0.05 in all generations (ratio 1/3 up to 2^10, four corners up to 4^5 pieces), not for s = 0.2 in the four-corner case.
4. `graphs2.py`, `star3.py`: sets that are not UD, see Section 11. (A first program with Galerkin boundary elements was useless: it gave negative jump rates even for a segment, because the discretisation does not keep the Markov property. It was deleted. The present programs use reversible chains.)

## 9. Issues and complete repairs

No issue is fatal. R = to be repaired (complete text given), C = cosmetic.

**R1 ((F3): localisation and pole at infinity; the text says "routine, not written out").** *Text:*
> Let K be in D(0,1), D' = D(0,4)\K. K has empty interior and uniform complement, so by a theorem of Vaisala (quoted in [MM], p. 267) K can be removed from every uniform domain; hence D' is a bounded uniform domain, and the CDC holds at K since K is UP. Fix x_0 with |x_0| = 2, v = G_{D'}(.,x_0). Near K both v and g are positive, harmonic, bounded, and 0 on K. By [Ai, Corollaries 1, 2] v/g extends to K as a continuous function theta with 1/C <= theta <= C. If a <= v/g <= b near a point of K, then v-ag and bg-v, extended by 0, are subharmonic there; so the Riesz measures satisfy the same inequalities, and the harmonic measure omega of D' at x_0 is theta mu on K. By [AH, Theorem 1.2] omega is doubling on K for small radii, so mu is; for radii in [r_0,1] use mu(D(z,r_0)) >= c. By [AH, Lemmas 3.5, 3.6], doubling and a Harnack chain between the reference points, v(a_r(z)) ~ omega(D(z,r)), so g(a_r(z)) ~ mu(D(z,r)). The functions G_Omega(.,y) are used near z only, so [Ai] applies to them in D'. Finally G_Omega(a,a') >= c by a Harnack chain; and G_Omega(.,a')-G_{D'}(.,a') is harmonic in D', 0 on K and bounded on |x| = 4, so G_Omega(a,a') <= G_{D'}(a,a')+C <= C by [AH, Lemma 3.4].

**R2 (Section 3.3: the time change measure).** [CFY] needs that K is the quasi-support of mu. *Text:*
> Let F' in K be quasi-closed with mu(K\F') = 0. For x in Omega the hitting distribution of K has a density with respect to mu; so Brownian motion from x hits K for the first time in F', almost surely. Let it start at z in K. K has area 0, so almost surely B_t is in Omega for all rational t > 0. z is regular for K, so there are times s_n -> 0 with B_{s_n} in K; take rational t_n in (0,s_n). By the Markov property at t_n the first point of K after t_n lies in F', and it is reached not later than s_n. So F' is hit immediately from z, z is regular for F', and K\F' is polar.

**R3 (one citation for Section 3; credit).** N. Kajino, M. Murugan, "Heat kernel estimates for boundary traces of reflected diffusions on uniform domains", arXiv:2312.08546, contains Section 3 for every uniform domain with CDC, unbounded ones included: Proposition 3.14 (the Naim kernel extends continuously, two-sided bound, Hoelder estimate (3.35) = (J2)), Proposition 5.7 (no local part, no killing), Theorem 5.8 (Doob-Naim formula = (3.3)), Corollary 5.10 (kernel with respect to the harmonic measure at infinity, two-sided bound = (J1)), Theorem 5.13 (domain, conservative, Feller, heat kernel bounds = (F4); needs a uniformly perfect boundary). It has to be cited, and with it R1, R2, [CFY], [Ai], [AH] can be dropped. (It treats reflected Brownian motion on Omega. This is the same form: K = phi(E), phi quasiconformal, E in R porous, so |E| = 0; almost no horizontal or vertical line meets E, so W^{1,2} functions off E are W^{1,2} across E, and this is invariant under phi.) I read the statements, not the proofs. For (F4) and (4.2) cite [BGHH, Corollary 2.13(c)].

**Cosmetic.** C1: [Ai] has the pages 119-145. C2: Lemma 7(d): name the set U that Z has to leave (Section 5 above). C3: in Lemma 1 the constant C can be 0. C4: Remark 3 of Section 6 says that the method fails "for curves in general" and names polygons; the obstruction is not at corners but at branch points, see Section 11. C5: Lemma 2: the corkscrew points a, a' have to be taken at a scale c|z-w| with small c (then |a-a'| ~ |z-w|; otherwise a = a' is possible and G(a,a') is infinite). C6: Section 7(b): "the limit is not reached at m = 6" for ratio 0.20: my values for s = 0.05 are 1.54, 1.10, 0.87 for m = 3, 4, 5, the same trend. C7: Section 1, example "Assouad dimension < 1": correct, and [DS] is not needed: cover K in D(z,r) by N <= C e^{-a} discs of radius er, a < 1; the distances |w-z| fill at most N intervals of total length <= 2C e^{1-a} r < r/8 for a small fixed e; so [r/4,r/2] contains an interval of length >= r/(8(N+1)) without such distances, and Q = K in D(z,r') with r' in this interval is the set required in (UD).

## 10. The decisive points, own derivations

**10.1 Why -L^{1+s} is Markovian for small s.** Write J = kappa_s int_0^oo (tj-p_t)t^{-2-s}dt, rho = rho(z,w), kappa_s ~ s. Only two facts are used: (i) |p_t-tj| <= C tj (t/rho)^beta for t <= rho, (ii) p_t <= C rho j for t >= rho (from p_t <= C/t and j ~ rho^{-2}). Hence
 J/kappa_s = j rho^{-s}/s + O(j rho^{-s}/(beta-s)) + O(j rho^{-s}), so J = j rho^{-s}(1+O(s)),
with a constant in O(s) that is the same for all pairs and all scales. So s_0 depends only on the constants in (i), (ii). The formula also shows what is needed: int_0^rho (p_t/(tj)-1)^+ dt/t <= C, uniformly in z, w. The bound p_t <= C tj alone is not enough (Section 11).

**10.2 A second derivation without heat kernels.** Let E_k be the mean over the balls of radius 2^{-k} of rho, M = (1/s)(I-E_K)+sum_{k>=0} 2^{ks}(I-E_k), where E_K is the mean over K, 0 < s < beta. -M is a Markov generator. For z != w the kernel of -ML = (1/s)(E_K L-L)+sum 2^{ks}(E_k L-L) is, since (E_k L)(z,w) = (L1_B)(w)/mu(B), B = B(z,2^{-k}):
 for w not in B: 2^{ks}[ j(z,w) - mean_{v in B} j(v,w) ] >= -C 2^{ks}(2^{-k}/rho)^beta j(z,w) by (J2);   for w in B: 2^{ks}[ j(z,w) + mu(B)^{-1} int_{K\B} j(v,w)mu(dv) ] >= 2^{ks} j(z,w).
The first sum is >= -C' j rho^{-s}/(beta-s), the second one together with the term 1/s is >= j rho^{-s}/s. So the kernel is positive for small s, by (J1), (J2) alone. This confirms the mechanism of Lemma 5 independently of (F4) and Lemma 3. (I use it only as a check; I do not construct a process from it.)

**10.3 The identity is general.** Let -M be a Markov generator with M1 = 0 and the jump kernel n. Formally -ML f_X = -M(2 pi - 2 pi delta_X) = -2 pi n(.,X) off X. So "A f_X < 0 off X" has nothing to do with powers of L. The only real conditions are that -ML is again a Markov generator and that its process hits points. For M = L^s this is Lemma 5 and 1+s > 1.

**10.4 Why the sum over i is only C log(1/delta).** The gain of the index i is 2 pi E int_0^T j_s(Z_u,X)du. To enter B(X,r) from the distance t, Z has to enter all balls B(X,2^m r), 2^m <= t/(2r), and each entrance is paid by the compensator of the jumps, whose density is at most a multiple of 2^m r/rho times j_s. So the gain is >= c a_r log(t/r), while the loss is <= C(1+ell)a_r. The factor a_r cancels, and only the i with t <= C_0 r remain; these are <= C for each dyadic value of t.

## 11. Can A = -L^{1+s} work for all uniformly perfect sets?

**Answer: no.** It fails for every s in (0,1) for sets with a point where three or more segments meet, for instance for three segments at 120 degrees, for the letter T and for the cross (computation of the leading terms, confirmed numerically). What fails is only one thing, the positivity of J.

*What stays true.* Let K be UP with empty interior and connected complement, L the operator of the trace on K of planar Brownian motion (all sides of K). Then L f_X = 2 pi(1-delta_X), -L^s generates a Markov process, and A f_X = -2 pi j_s(.,X) < 0 off X. Lemma 1 is general, too.

*What fails.* Let z_0 in K be a point that is approached along branches i on which j(.,w) has different limits j_i(w). Near z_0 the process mixes the branches fast. So for z on the branch i at the distance x from z_0, w at the distance y (distances measured by mu), x << t << y: p_t(z,w) = t j'(w)(1+o(1)), where j' is a weighted mean of the j_i. Hence
 J(z,w) = (kappa_s/s)[ j' y^{-s} - (j'-j_i) x^{-s} ] approximately, which is < 0 for j_i < j' and (y/x)^s > j'/(j'-j_i).
There are infinitely many scales, so x/y can be as small as we like, for every fixed s. So (J2), the continuity of j(.,w) at all scales, is not a technical assumption; (J1) alone is not enough. (This is a derivation at the level of leading terms, confirmed below; for the cross it is easy to make rigorous, since j = O(1) for points of opposite legs near 0, but p_t >= c/y for t ~ y.)

| K | limits of j(.,w) at the vertex | largest admissible s (own programs) |
|---|---|---|
| segment, circle | equal | all s < 1 by theory (the coarse model gives 0.2, independent of the number of scales): L^2 is a local operator (L = \|D\| on the circle), so L^{1+s} = (L^2)^{(1+s)/2} is a Bernstein function of L^2 |
| corner 90, 30 degrees | equal (one side dominates) | independent of the number of scales: about 0.15 and 0.03 in a coarse model (4 to 16 scales); numerical evidence only |
| three legs, 120 degrees | 1/4 and 1/2, mean 1/3, so (y/x)^s > 4 | goes to 0 like 1/(number of scales): predicted 0.0833, 0.0556, found 0.0819, 0.0546 for 16, 24 scales (`star3.py`) |
| letter T | j_i/j' -> 0 for the horizontal legs seen from the stem | 0.025, 0.001, 0.0003 for 4, 8, 16 scales |
| cross | opposite legs: 0 | about (smallest scale)^2: 0.15, 0.05, 0.01, 0.003, 0.0003, 0.0001 for 32,...,1024 points (`graphs2.py`, exact gluing on the circle) |

*Curves with two different sides.* On an arc j(z,w) is a sum over the two sides, with the weights dmu_+-/dmu(z). On fractal arcs the two harmonic measures can be mutually singular; then the weights are 0 or 1 almost everywhere and have no continuity. I expect failure for all s, but I have not proved it. For a closed Jordan curve one can use the exterior side only: then L = |D| in the conformal coordinate and -L^{1+s} is Markovian for all 0 < s < 1; but then L f_X contains the exterior normal derivative of log|z-X| on the curve. This is constant for the circle (there L f_X = pi(1-delta_X)), but not for other curves, so A f_X need not be negative off X. So with two sides the positivity is lost, with one side the identity.

*Other functions of L do not help.* For A = -L psi(L), psi(lambda) = int (1-e^{-t lambda})nu(dt), the same computation needs nu((x,y)) <= C nu((y,oo)) for all x < y, so nu is finite and A has the order 1; then points are not hit.

*What is left.* By 10.3 any Markov generator -M with M1 = 0 gives A = -ML with A f_X = -2 pi n(.,X) < 0 off X. If the complement is uniform, M = L^s works. In general one needs an M that is not a function of L and for which -ML has a positive kernel. Whether such an M exists for the cross or for quasicircles I do not know.

So the proof as it stands needs (J1) and (J2). They hold if the complement is uniform, and for planar K with empty interior this means UD, by [MM, Theorem 1]. Simple arcs with corners may be within reach (numerical evidence only).

## 12. Answer to the question of the sheet, novelty, credit

**(1) The question.** The sheet asks for polynomial growth of Lambda_n for all uniformly perfect K in the plane. The theorem gives it for all uniformly perfect and uniformly disconnected K, that is, for all quasiconformal images of the middle-third Cantor set. The points may lie anywhere in K, the starting point is arbitrary, 0 < tau <= 1. These sets are in general not contained in finitely many smooth curves, so they are not covered by the earlier results of the project; the case K in R is due to Andrievskii and Nazarov. The exponent depends on K in a non-explicit way and is probably very large. Still open: quasicircles and other fractal curves, graphs beyond those treated by other methods, general uniformly perfect sets. By Section 11 the present method does not extend to them without a new operator.

**(2) Novelty and credit (short search, December 30, 2026).** No polynomial bound for Leja sequences on planar Cantor sets was found (Goncharov and Paksoy, arXiv:2111.02631, treat other nodes on Cantor sets of the line; Pouchol, arXiv:2607.01836, treats the line). Section 3 of the text is known: Kajino and Murugan, arXiv:2312.08546, see R3; for random walks on trees Kigami, Adv. Math. 225 (2010), 2674-2730. That powers above 1 of a Markov generator can be Markov generators on ultrametric spaces is known for *isotropic* Laplacians, for all powers: Bendikov, Grigor'yan, Pittet, Woess, arXiv:1304.6271, Theorem 3.1. The generator -L here is not isotropic, and only small s are possible; Lemma 5, the identity A f_X = -2 pi j_s(.,X) and its use for Leja sequences I did not find in print. These papers should be cited.

**Not checked.** The proofs of the quoted theorems (statements only), the constructor's programs, constructor_B.md, constructor_B2.md. The rows of the table in Section 11 for corners rest on numerics.
