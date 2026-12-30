Curated by Paata Ivanisvili

# Hostile audit of N130, text `n130_C5_audit_version.md`

Started: 2026-12-30 11:10 PST. Hostile auditor (same as for the texts n130_5, n130_5b, n130_C3, n130_C4). No other report on this target is read.

## 0. Verdicts (filled at the end)

* **Theorem P: VALID** (Lemmas 1-6, 9, Propositions 7, 8, 10, 12, Corollary 11: VALID). The loss is 35k, additive; every error term carries one factor c(r); the constant C_5 = 113 does not depend on A, and A is chosen after it.
* **Theorem Q: VALID WITH ONE SMALL FIX** (S1: the same cut-off of [3A] for the two levels in Step T, as in my report on the fourth text). It depends on Section 6 and Theorem 1 of [3A] (through them on N134).
* **Corollary R: VALID** (from Theorem Q as fixed).
* Improvements with proofs in Section 4: no condition on X in P, Q, R (D1); the critical scales can be chosen far apart (R+).

## 1. Table: step - what I checked - result

### 1.1 Sections 2-4

| step | what I checked | result |
|---|---|---|
| parameters | k >= log^2 M from omega >= M^{-1}log^4 M; k <= M/900 from omega <= 10^{-6}M/A; so C, C_A <= e^{k/10} uniformly in omega; b_{i-1}g_i = M^2/32; range 1/128 for all j because D_j >= M^3; b_i k <= D_i/120 | correct, uniform down to omega = M^{-1}log^4 M |
| order of the constants | C_5 = 113 comes from Lemma 5 and does not contain A (k contains A: theta M = 2.3 sqrt3 (A omega M)^{1/2} <= 4k, (3+8pi)*4 = 112.5); then A = e^{C_5+60}; then C_A, M_0 | no circle |
| content c(r) | nonincreasing, e^{-M} <= c <= C; the two norms are exchanged by f -> f#; S(r) contains bumps of all widths b_j | correct |
| clusters | defined on E cap Y_i^+, x with abs(x) >= D_i/4 >= r_0/4, so (1.1) applies; clusters that meet Y_i lie where rho~_i = 1 | correct |
| Lemma 2, first factor | noise nu in the first slot, S = s'(D) in the second: norm(1_{supp rho} S f) <= norm(rho~_i conj(sigma)(D) f) + e^{-3M}; rho~_i in S(D_i/4) is contained in S(r) because r <= D_i/4; sigma in S(r) | correct: factor c(r) |
| Lemma 2, second factor | noise in the second slot: S* = sigma(D) up to e^{-3M}, applied to rho f 1_E = rho f - rho nu | correct: factor c(r)+e^{-M}. f on (0,inf) does not enter (range g_i <= 1/16) |
| Lemma 3 | sigma = 1 on (-inf,-0.6D_i], in S(r); range of sigma(D)^2 below g_i, so the clusters are orthogonal; sum u_m = chi f - chi nu | correct |
| Lemma 4 (i) | comparison with the disc around the tip -t of radius rho_0/2, square root, half-disc: (4/pi) arctan(...)^{1/2} <= 2.21 (Ts/rho_0)^{1/2}; own random-walk test (T = 10, 20): true values are about 0.6 theta or less | correct |
| Lemma 4 (ii) | density of C minus slit; dA = 4 abs(w)^2 dalpha dv; int alpha/(alpha^2+(v-eta)^2) over abs(w) <= W is <= pi W; the averaging over t in [s,2s] removes the singularity (abs(xi)-t)^{-1/2} at the tip, the averaging over the disc removes points z near the slit | correct; own test: averaged density <= 0.12 T^{3/2}/s in all samples |
| Lemma 4 (iii) | Jensen; 1/(1-theta') <= 2.1; monotone in theta' if W > 3I; concavity; subharmonicity of abs(p)^2 | correct |
| Lemma 5 | rho_0 = M D_i/omega, w_i rho_0 = 4M, condition omega <= M/(60A); Hoelder for the sum over clusters; c(r)^{-2 theta} <= e^{2 theta M} because c(r) >= e^{-M} | correct: growth e^{C_5 k} *relative to c(r)^2*, uniform in the number of clusters |

### 1.2 Sections 5-7 (recursion, Theorem P)

| step | what I checked | result |
|---|---|---|
| Lemma 6 | abs(t-x_j) <= 8D_i also for i = n; (9.01e)^k = 24.5^k; remainder 2(10/A)^k G | correct |
| Prop. 7 | abs(zeta+D_n) <= AD_{i+1} lies in abs(zeta) <= 3AD_i; Lambda^2 (10/A)^k e^{C_5k} = (9000 e^{-60})^k = e^{-50.9k}; Lambda^2 = e^{6.80k}; same r <= D_n/4 <= D_i/4 at all scales; end term contains the content factor; at most e^k steps | correct |
| Prop. 8 | (6.1) with f_m in both factors; k points in Z_n, (9.56e)^k <= e^{3.3k}; exponents 9+3.3 < 14, -40+3.3 < -35, 3.3+1.71-173+113 = -55; abs(v) > V: e^{-2.9M} <= e^{-M}c(r); G_n >= 0 | correct |
| Lemma 9 | errors e^{-3M} <= E(r), since E(r) >= e^{20k-2M} | correct |
| Prop. 10, columns, low rows | r = D_{n_0}/4 <= D_n/4 for all n >= n_0; rho moves frequencies by < 1 | correct |
| Prop. 10, high rows | E cap hull(U_n) = U_n (otherwise a cluster would reach over a point of another one); the rest of E has distance >= g_n; theta_n has a transition of width g_n/4, moves frequencies by <= 16 M^{-3/2} D_n; tau_n = 1 left of -6.5D_n; on supp tau_n only blocks n' >= n+2 of Sigma, and [-2.1D_n-1,1] lies in [-8D_{n'},8D_{n'}] | correct |
| Prop. 10, sum | L_X^2 <= 4e^k; exponents 20+2+0.2 < 23, -25+2+0.2 < -20 | correct |
| recursion (Cor. 11) | start c_0 <= C <= e^k: only the trivial bound, nothing about (-r_0/4,0) is used; if c_j >= e^{43k-M} the second term dominates and c_{j+1} <= e^{-9k}c_j; otherwise the bound is reached and stays (c is nonincreasing); (M+k)/(9k)+1 <= h steps | correct |
| Prop. 12, end | r_1 = R/4 <= D_n/4 for n >= n_1; sqrt(2) C e^{31.5k-M} * 2e^{k/2} <= e^{33k-M}; Steps 1-4 of Theorem J with ranges 1/128; e^{-M}+5e^{33k-M} <= e^{35k-M} | correct |

### 1.3 Section 8 (Step T, Theorem Q, Corollary R)

| step | what I checked | result |
|---|---|---|
| Step T, columns | X_i = 2^i Y, Y >= m^3 >= 2.4*10^7 kappa_m max(a,b), since a, b <= m (so F1 of my report on the fourth text is taken care of) | correct |
| Step T, small eps_1 | B = kappa^2 b/eps_1, eps_1^3 = kappa^2 J'ab/m; sum u_k <= J'+C eps_1 m/kappa, (1/gamma) sum u_k <= C(kappa J'+eps_1 m); sum (a_k' B m)^{1/2} <= (2J'aBm)^{1/2} = sqrt2 eps_1 m; beta_k <= eps_1; eps_1 m = (kappa^2 J'ab m^2)^{1/3} <= L; tau_0 = 4e^{-m} (case T1, far part <= e^{-m}); 4 pi X H_{k-1} <= log(tau_{k-1}/tau_0), so tau_{k-1} >= e^{4 pi X H - m} | correct; eps_1 occurs in Section 6 of [3A] only through B |
| large ab | the only restriction is L <= c_3 m, i.e. kappa^2 J'ab <= c_3^3 m and kappa J' <= c_3 m; no separate bound for ab or J' | correct |
| Prop. 7 of [3A] with free y | exponent 6 pi S_X y + ma/(pi y), minimum 2(2400 kappa m^2 a/X)^{1/2} <= 98 kappa^{1/2} for X >= m^2 a | correct |
| Step T, (ii), (iii) | levels m-C_3L/3-log 2, then m-C_3L; roles of a, b symmetric in L | correct, but F2 has to be taken over (S1 below) |
| Theorem Q, parameters | A omega M = k_*^2; k_m between 0.7k_* and k_*+1 for m in [M/2,M]; h <= 222.3(N+1)+3, 2h <= H-100; omega <= delta_1 m because c_Q = 1/(4*10^6 A) and m >= M/2; omega >= c_Q M^{1/2} because (N+1)^4 <= M; X: k_m/2 >= M^{1/2} | correct |
| N-critical scales after deletions | N and omega are fixed at the beginning; the sets are only cut; for each level m in [M/2,M] the window [omega, m^3] is contained in [c_Q M/(N+1)^2, M^3] | correct |
| (P_l), (T_l), final P | r_0/4 = 2^{q_l+1}; 2R <= 2^{q_l+H-96}; J'_l = q_l-p_l+H+1; r_0 >= 4M^3 >= m^3 | correct |
| sum of the losses | P: (N+1)*35(k_*+1) = 0.0175M+35(N+1); T: sum J'_l <= J+2NH, Hoelder with exponents 2/3, 1/3 gives (N^2 sum J'_l)^{1/3}; with (1.2): C M/log^4 M + C M (kappa^2/log^5 M)^{1/3} <= C M/log M | correct; level >= 3M/4 |
| own simulation | 10^5 random configurations (N <= 6): supports, noncritical ranges, order of the cut-offs v_{s+1} <= u_s/2, sum J'_l, number of steps: no violation; largest loss of the steps P: 0.0175 M | consistent |
| F -> f, inner part | Lemma 1 of the fourth text with ranges 1/128; J_0 <= 5 log M+1003(N+1); (N+1)ab log^4 M <= M/log M by (1.2) | correct |
| Corollary R | N = number of the scales with the window end c_Q M^{1-theta/2}; N+1 <= M^{theta/4}, so N-critical scales are among them; N singletons, J = N; 2(N+1)^4 M^{1-theta} <= C M/log^8 M | correct; N is defined before the N-critical scales, no circle |

## 2. Attempts to refute

* **Is a decrease by e^{-9k} in every step r -> 4r plausible?** For a comb-like structure without critical lags up to infinity the content would be a polynomial of (r,s), hence not decreasing, and f would not be in L^2; so there is no such f, and the recursion says how small the content must be if everything is only approximately true. With k about M/100 one gets the old one-step result (loss about 0.07M), with small k many steps with loss O(k). Consistent.
* **Regularized combs** (teeth 2 eps (M/pi)^{1/2} for n << 1/eps): the scales from omega/(eps M^{1/2}) up to M^{1/2}/eps are critical, i.e. O(log(M/omega)) scales, one group. For omega = c_Q M/(N+1)^2 this is O(log N) scales. Theorem Q does not apply, because (1+abs(E))(1+abs(Sigma)) is about M^2. Consistent.
* **f_b = (1+H)^{-b} comb**: all scales critical, N = 1, J about M, product about M^4. Consistent.
* **Very small omega** (omega = M^{-1}log^4 M): k = log^2 M up to constants, h about M/log^2 M; all constants C_A are absorbed by e^{k/10}. The theorem then says: if there are no lags in [omega/abs(x), M^3/abs(x)], the far part can be deleted with a loss O(log^2 M), after M/log^2 M scales. No contradiction found.
* **Uncontrolled part x > 0, xi > 0.** It enters nowhere: the ranges are <= 1/16 in Lemma 2, and in Prop. 10 the functions h_{n'} are small on abs(x) <= 8D_{n'} because of the clusters of Sigma, not because of information about f there.

## 3. Issues, with the complete text of the fixes

**S1 (to be fixed, small; Step T, "the rest is as in constructor_4.md, Step T, (ii), (iii)").** The frozen fourth text uses the same function beta in x and in xi although the cut-off theta of [3A] depends on the level (F2 of my fourth report). *Fix.* Add: "In both applications of the claim we take the cut-off theta of [3A], Lemma 2, with N_0 = ceil(8m) and kappa_m = 1+log N_0. For the second one the level is m' = m-C_3L/3-log 2; the proof in [3A] needs only 8m' <= N_0 <= 9m', and this holds if C_3c_3 <= 1/4 and m is large. The claim is used there with b in place of a, with the same J', and with L computed with m; its hypothesis L <= c_3m' holds after replacing c_3 by c_3/2, and Y >= m^3 >= m'^2 max(a,b)."

**S2 (cosmetic).** omega is the parameter of Theorem P and a cut-off in Section 7, omega' an integration variable; H is an integer in Section 8, a function in Sections 4-6 and a height in [3A].

No fatal issue. The proofs of Theorem P, Theorem Q and Corollary R are complete otherwise.

## 4. Two improvements (complete proofs, mine, not audited)

**D1. The conditions on X can be dropped in Theorems P, Q and Corollary R** (E, Sigma measurable in R_-, possibly unbounded; no tail condition).

*Notation.* Y_i^* = [-10D_i,-0.26D_i]; S_i = the functions rho = rho_1*Phi as in the definition of S(r), with support in Y_i^*. N_i^2 = int over [-20D_i,-D_i/8] of abs(f)^2+abs(f^)^2; nu_i^2 = the same integrals off E, off Sigma. A point lies in at most 8 of these intervals: sum N_i^2 <= 16, sum nu_i^2 <= 16e^{-2M}. K_i = sup of norm(sigma(D)(rho f)), norm(rho sigma(D)f) over all pairs with one of rho, sigma in S_i and the other one in S(D_i/4). Kt_i^2 = K_i^2+nu_i^2+e^{-2M}(N_i^2+2^{-i}). KK_p^2 = e^{-2M}+sum_{i>=p}K_i^2. So sum_{i>=p}Kt_i^2 <= C KK_p^2, and everything is symmetric under f -> f#.

*(L)* If one cuts Phi^v in the proof of Lemma 1 at abs(t) about g and at abs(t) about D_i/1000, one gets sigma(D) = S+S_1+S_2: S has the range g, norm(S_1) <= e^{-3M} with range D_i/1000, norm(S_2) <= e^{-3M}2^{-i} (because b_jD_i >= M^5 2^i). Hence norm(1_Y sigma(D)u) <= C norm(u 1_{Y+[-D_i/1000,D_i/1000]}) + e^{-3M}2^{-i}norm(u). The same holds for multiplications (x and xi exchanged), and for theta_n of Prop. 10: theta_n = theta'+theta'', theta' moves frequencies by < D_n/10, abs(theta'') <= e^{-3M}, and <= e^{-3M}2^{-n} at distances >= D_n/100 from supp theta_n. In particular K_i <= C(N_i+e^{-3M}2^{-i}) and KK_0 <= C.

*Lemma 2'.* For supp rho in Y_i, supp sigma in (-inf,-D_i/4], Phi' in N_j, j >= max(i-1,0): the error in Lemma 2 is <= C e_i, e_i = nu_i Kt_i+e^{-3M}(N_i^2+2^{-i}). (Same proof: S_1+S_2 costs e^{-3M}(N_i^2+2^{-i}); only the noise on [-20D_i,-D_i/8] is met; the content factors are norm(rho~_i conj(sigma)(D)f) and norm(sigma(D)(rho f)), both <= K_i.) *Lemmas 3', 5'.* The same with Kt_i^2 in place of c(r)^2: in Lemma 5 use sum norm(u_m)^2 <= C N_i^2 and (N_i^2/Kt_i^2)^theta <= e^{2 theta M}; the constant C_5 does not change.

*Prop. 7'.* abs(B(beta*Phi_*,tau*Phi'_*)) <= eta_n := sum_{i>=n}4^{-(i-n)}(e^{8k}e_i+e^{-40k}Kt_i^2). Indeed the proof of Lemma 6(a) gives abs(beta^i), abs(tau^i) <= Lambda 2^{-(i-n)}; in Lemma 2' both densities carry this factor, in Lemma 6(b) one of them does and D_n/D_i is the second factor; the last term is <= C Lambda^2 4^{-(i-n)} -> 0, so no X is needed. *Prop. 8', Lemma 9'.* int_{-9D_n}^{9D_n}G_n <= gamma_n := e^{4k}(eta_n+e_n)+e^{-45k}Kt_n^2, and Lemma 9 holds with norm^2 <= C gamma_n (errors e^{-3M}N_n^2 <= gamma_n). *Sums.* By Cauchy-Schwarz sum_{i>=p}e_i <= C e^{-M}KK_p; hence sum_{n>=p}gamma_n <= e^{14k-M}KK_p+e^{-34k}KK_p^2.

*Prop. 10'.* KK_{p+2}^2 <= e^{15k-M}KK_p+e^{-33k}KK_p^2. *Proof.* Let i >= p+2, rho in S_i, sigma in S(D_i/4) (the other case by symmetry). By (L), rho sigma(D)f = rho sigma(D)(rho^b f)+O(e^{-3M}2^{-i}), rho^b = 1_{[-10.1D_i,-0.255D_i]}*phi_i. So both norms are <= C norm((rho^# f)^ 1_{(-inf,-D_i/4]})+e^{-3M}2^{-i}, rho^# in {rho, rho^b}, supp rho^# in [-10.2D_i,-0.251D_i]; this set meets I_n only for i-2 <= n <= i+3. Low rows of rho^# f 1_{U_n}: norm^2 on (-7D_n,7D_n) <= C gamma_n. High rows: as in the text, norm^2 on (-inf,-7D_n) <= C(V_n^2+nu_n^2+e^{-6M}(N_n^2+2^{-n})), V_n = norm(theta_n tau_n(D)f); the error terms are local by (L), since theta_n and tau_n(D) see f only near [-2.1D_n,-0.9D_n]. As every n occurs for at most 6 numbers i, sum_{i>=p+2}K_i^2 <= C sum_{n>=p}(gamma_n+V_n^2)+C e^{-2M}.
*Bound for sum V_n^2.* tau_n(D)f = tau_n(D)nu'+tau_n(D)sum_{n'>=n+2}h_{n'}, nu' = (f^ 1_{R_- \ Sigma})^v. By (L) sum_n norm(theta_n tau_n(D)nu')^2 <= C norm(nu')^2+C e^{-6M} <= C e^{-2M}. Replacing theta_n by theta'_n costs <= e^{-3M}(N_n+norm(nu' 1_{near})+2^{-n}), square summable. The functions theta'_n tau_n(D)h_{n'} have frequencies in [-2D_{n'}-0.1D_n,-D_{n'}+0.2D_n]; these are disjoint for n', n'' with a difference >= 2, so norm(sum_{n'})^2 <= 2 sum_{n'}norm(theta'_n tau_n(D)h_{n'})^2. For n' >= n+3, tau_n(D)h_{n'} = h_{n'}; for n' = n+2 use (L). Now sum first over n <= n'-2: sum_n abs(theta'_n)^2 <= C 1_{[-2.1D_{n'-2},0]}+C e^{-6M}, so sum_{n>=p}V_n^2 <= C sum_{n'>=p+2}norm(h_{n'}1_{[-8D_{n'},8D_{n'}]})^2+C e^{-2M} <= C sum_{n'>=p+2}gamma_{n'}+C e^{-2M} by Lemma 9' for f#. As e^{-2M} <= e^{-M}KK_p, the claim follows. []

*End.* As in Corollary 11 (KK_p is nonincreasing, KK_0 <= C) KK_{2h} <= e^{43k-M}. In Prop. 12 the blocks are orthogonal at the resolution R: with the kernel k_* of [C3], Lemma 7, with R/10 in place of g_n, int_{-3R}^{3R}abs(sum_n (a_pf 1_{U_n})^)^2 <= 4 sum_{n>=n_1}int_{-4R}^{4R}abs((a_pf 1_{U_n})^)^2+C e^{-3M} <= C sum_{n>=2h}gamma_n+C e^{-3M} <= C e^{57k-2M}. So Prop. 12 holds with eta = e^{29k-M}, and Theorem P follows as in the text. In Theorem Q the first application of Theorem P makes the sets bounded; Step T is used only afterwards. []

**R+. Separated critical scales.** *Let 0 < theta < 1, 0 <= s < theta, mu = min(theta/4,(theta-s)/3), f not 0, norm(f) <= 1. For all M >= M_f and all E, Sigma for which f has the level M and (1+abs(E))(1+abs(Sigma)) <= M^{1-theta} there are at least M^mu/log^2 M integers i_1 < i_2 < ... with 2^{i_1} >= M^3, i_1 >= M^s, i_{j+1}-i_j >= M^s, such that E or Sigma contains x, y with 2^{i_j} <= abs(x) < 2^{i_j+1} and c_Q M^{1-2mu}/abs(x) <= abs(x-y) <= M^3/abs(x).* *Proof.* Otherwise choose such integers greedily; the choice stops after n < M^mu/log^2 M steps, and all scales >= max(M^s,3 log_2 M) with such pairs lie in n intervals [i_j,i_j+M^s). Add [n_0,max(n_0,ceil(M^s))] and join intervals that meet: N <= n+1 intervals with J <= (n+1)(M^s+2) elements. (N+1)^2 <= M^{2mu} for large M, so they contain all N-critical scales. (N+1)^2(J+(N+1)^2)M^{1-theta} <= C(n+2)^3M^{s+1-theta}+C(n+2)^4M^{1-theta} <= C M/log^6 M <= M/log^5 M. By Theorem Q f = 0. [] For s <= theta/4 one has mu = theta/4: *the M^{theta/4}/log^2 M scales of Corollary R can be chosen with mutual distances >= M^{theta/4}.* For s near theta the critical lags reach scales r >= 2^{M^s}.

## 5. The points that decide the validity (own derivation)

1. *Noise times content.* B(rho,sigma) = <rho f, conj(sigma)(D) f> is bilinear. If the noise nu (norm <= e^{-M}) is in one slot, the other slot is a content function rho~ conj(sigma)(D)f or sigma(D)(rho f), whose norm is <= c(r) by definition. So the error is e^{-M}c(r), not e^{-M}. This is the source of the additive loss.
2. *Growth relative to the content.* The transforms p_m of the pieces rho f 1_{Q_m} have small energy, sum <= C c(r)^2, on the whole ray xi < -0.6D_i, because c(r) controls all rows below -r. A function of exponential type 4 omega/D_i with this property is bounded in abs(zeta) <= 3AD_i by the energy times e^{C theta M}, theta about (A omega/M)^{1/2} the harmonic measure of the far circle in the slit disc: C theta M = C_5 k. So the interpolation error is (C e^{C_5}/A)^k c(r)^2 with a constant C_5 independent of A, and A can be taken large.
3. *Recursion.* energy at r <= e^{O(k)-M}c(r)+e^{-25k}c(r)^2, and the content at 4r is at most e^{k} times the root of the energies of the clusters of E (low rows) and of Sigma (high rows). Hence c(4r) <= e^{-9k}c(r) until c is about e^{43k-M}; this needs O(M/k) steps and no start information.
4. *Balance of the losses.* N+1 deletions cost (N+1)k; the O(M/k) scales that each of them leaves are added to the groups of critical scales and cost (kappa^2 J'ab M^2)^{1/3} each. With k = M/(2000(N+1)) both sums are small exactly under (1.2).

## 6. What remains open

(a), (b), (c) of the sheet, if the critical scales of E, Sigma cannot be covered by N intervals with J elements, (N+1)^2(J+(N+1)^2)(1+abs(E))(1+abs(Sigma)) <= M/log^5 M; by R+ every counterexample to (c) is of this kind for all large M, with at least M^{theta/4}/log^2 M critical scales that are M^{theta/4} apart. In a full critical chain all scales may be critical, and nothing beyond c log^2 M is known. No example with a product << M is known to me.

Not checked: the proofs of Section 6 and Theorem 1 of [3A] and N134 themselves (audited elsewhere).
