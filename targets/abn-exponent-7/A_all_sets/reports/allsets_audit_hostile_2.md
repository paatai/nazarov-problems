Curated by Paata Ivanisvili

# Hostile audit 2: N131, all_sets_C.md (Part 3; Part 4, Sections 2 and 3; Part 5; logic of the whole)

30 December 2026, 23:54 PT - 31 December 2026, 00:12 PT. Frozen folder n131_allsets_audit_version; md5 checked: a4b3b38b64c3f73edd90f76d8c355484 (all_sets_C.md), d62b0d4b0a9365c4f9b8b7aa1de92b7e (ASSEMBLY_4_B.md). NOT audited here, taken as given: Part 1, Part 2, Part 4 Sections 0, 1 (Theorem 12', Corollary 1), Parts I-III and the appendices of ASSEMBLY_4_B.md. Every verdict below is relative to them. No other report on this target was opened.

## 0. Verdict

| Statement | Verdict | Reason in one line |
|---|---|---|
| Part 3: existence of maximizers, (M), Lemma 1 | VALID | no limit over grids; constants absolute |
| Part 3: Lemmas 2, 3 | VALID | kernel, windows, leak and Lemma 1 are combined correctly |
| Part 3: Theorem 4 | VALID WITH FIXES | trivial range l < mesh is missing (F1) |
| Part 3: Theorem 5 | VALID WITH FIXES | one line: the cells used are longer than the mesh (F1) |
| Part 4: Lemma 2 | VALID WITH FIXES | "w_j >= 3E+j" is false for huge j; a weaker true bound is enough (F2) |
| Part 4: block lemma (BL) | VALID WITH FIXES | scope of Corollary 1 (F3); the counting at the end of Step 4 must be redone (F4) |
| Part 5: from (BL) to the theorem | VALID | duality of the two starts gives rho <= 80 log T; (7.2) of Theorem 10 holds |
| logic of the whole: (FC) implies the exponent pi for all measurable sets | VALID, given the parts not audited here | (FC) enters only through Theorem 10; no circle |
| (h) kappa_0 >= pi in the place of pi | YES | Section 5: omega_* = best exponent for finite unions, without (FC), again given the parts not audited here |

No fatal error and no gap. F1-F4 are short; the exact texts are in Section 6.

## 1. Part 3: exact maximizers

| Step | What I checked | Result |
|---|---|---|
| Existence | omega_* > kappa' > kappa: measurable pairs with E >= kappa'T_n, T_n -> infinity; approximation by grid cells (HS norm, Part 5, end) gives classes with max(E-kappa\|S\|\|Sigma\|) >= A_n -> infinity. For the maximizer (C_0-kappa)T+C_0 >= A_n, so T -> infinity, and E >= kappa T+A_n. No limit object is used; kappa in (pi,C_0), so all constants are absolute, independent of grids and of T_1 | correct |
| (M), Lemma 1 | \|\|Q(f-f1_K)\|\|^2 = delta-2 delta a+\|\|Q f1_K\|\|^2 <= delta+a, norm^2 1-a, -log(1-a) <= 2a for a <= 1/2. A cell with a > 1/2 satisfies the last sentence trivially | correct |
| Lemma 2 | h_k(gy) = transform of a density on [-g/2,g/2]; u = u*K; \|kernel\| <= pi^{-2k}(l/\|x-y\|)^2 for \|x-y\| >= l | correct |
| Lemma 3 | windows with exponent k/2, tails (2pi)^{-k}; int\|f-u\|^2 = delta; G on S n 5W (take the w as a refinement of the cells W); HS bound 1/2; off S u = -(f-u); a <= C delta <= 1/2, so Lemma 1 applies; sum over W | correct |
| Theorem 4, choice of I | I = least integer with 2^{-I}40(I+2)V/N <= 1/10 (theta_i contains I, but this is consistent: theta_iV > 1/10 for i < I) ; I <= 2log_2T | correct |
| Theorem 4, M's Claim | proved again: chain of windows of decreasing level, <= i+1 steps of length 2; (4I+9)(N/(40(I+2))+2IN/C_3) <= N/4 | correct |
| Theorem 4, two cases | (1) 3N/4 cells of U_I with \|S n 5W\|V <= 1/2 contradict Lemma 3. (2) removal by Lemma T11 (any PART of the thin set, R = l, D = max(1,5 theta_iV) <= 10 theta_iV) against (M): r_i <= C log T/T, but r_i > M/(10C_3T) | correct, (log T)^3 is enough |
| l below the mesh | not covered by the proof (S n W is then no union of mesh cells) | trivial, but must be said: F1 |
| Theorem 5, pigeonhole | number of g-clusters <= number of g-cells <= Q_0 for g >= k/h_M; at most Q_0-1 jumps; hull of a cluster <= (Q_0+1)g_a | correct |
| (a) | \|S_{c_1 l}\| >= \|S_{h_1}\| = 1+eps_5; N_nd >= .78 eps_5/l. The cells are admissible: S has <= 1/mu_S components, so h_1 >= eps_5 mu_S and l >= h_1/c_1 >= 10 mu_S | correct (line missing: F1) |
| (b) | Taylor degree d = CT/s+2 on each J, errors (C l b)^{2d} <= e^{-3C_0T} in sum over J; Turan-Nazarov inequality in L^2 form on J minus S, measure >= c_1 l, order Q_0 d (polynomial coefficients: limits of exponential sums); a/delta <= (C/c_1)^{2n_1} <= e^{kappa T/4} | correct |
| (c) | \|\|a\|\| varies by e^{1/10} on a regular J; off-diagonal terms <= C log Q_0·e^{-s/2}; Jensen in the disc of radius 4/b: <= CT zeros; p'/p = sum over zeros + O(Tb), Tb <= Te^{-s/4}/l; P(detected) >= .7 for an irregular J; <= 2K_0b intervals I, K_0b >= 1 | correct |
| (d), end | light regular cells <= CQ_0/(Tl) <= N_nd/4; m >= eps_5/(128Q_0) against kappa T m <= C(eps_5)Q_0(T/s+2): s <= C(eps_5)Q_0^2; Q_0^2 <= c(eps_5)T because K_0 <= T^{1/4} | correct |
| exchange S, Sigma | f^1_Sigma/\|\|.\|\| is extremal for (Sigma,S) with the same delta; after a dilation \|Sigma\| = 1, \|S\| = T | correct |

## 2. Part 4, Section 2: Lemma 2 (light clusters or a heavy family)

| Step | What I checked | Result |
|---|---|---|
| (8), (M) | \|Sigma_g\| <= M k N(k/g); (M) for Sigma: extremal function f^1_Sigma/(1-delta)^{1/2}, loss log 2+2 delta <= 1. An h-cluster is a union of components of S, so of mesh cells | correct (for g below the mesh see F1) |
| kernel | exists: product of sinc(rho_n t), rho_n = A/(n log^2(n+B)), sum rho_n <= 1, A of order log B large: \|psi(t)\| <= C exp(-\|t\|/log^2(2+\|t\|)); psi^ >= 0, support [-1/2,1/2]. k/g = C_2T^{c_2}h | correct |
| 𝒦_0, B_K, R_j | sum(hull K+h) = \|S_h\|; B_K = component of S_h, disjoint; for fixed j >= 1 a point lies in at most 2 of the R_j(K) (gaps inside K are < h) | correct |
| bad K | some j with int_{R_j}\|u\|^2 >= c delta e^{Z_0j/log^2(2+Z_0j)}/(j^2 M N(h)) >= e^{w_j}delta/N(h) | correct |
| j >= j_1 | the text says w_j >= 3E+j. This is FALSE for very large j (log^2(Z_0j) > cZ_0, and hull S/h is not bounded). What is needed is only w_j >= 3E+2log(1+j)+3, and this is true for all j >= T^{2c_2}; the sum over j converges | true after F2 |
| j < j_1 | part off S: <= 8j_1N(h)e^{-w_1} clusters. Part on S: each side of R_j(K) has length h/2 and meets at most one cluster L; c(L) >= w_1-log 4 >= T^{1-2c_2}; dist(L,K) <= j_1h; one L serves <= 2j_1+2 clusters | correct |
| long high L | number <= N(h)T^{-3c_2}, serve <= 4T^{-c_2}N(h) <= 4T^{-c_2+theta_0}n_S(h), theta_0 <= c_2/256 | correct |
| case (i) | #L >= T^{-2.5c_2}N(h); Markov with \|S\| = 1; pTN(h)\|S n L\| <= 2T^{1-2.5c_2} <= c(L); #K >= pN(h) | correct |
| case (ii), bad K | T^{2c_2-2.5c_2+theta_0} -> 0: at most n_S/8 bad, at least 3n_S/8 of 𝒦_0 good | correct |
| case (ii), thin K | \|S n K\|\|Sigma_g\| <= 1/8: energy of B_K off S >= cT delta/\|Sigma_g\|, B_K disjoint: <= C M N(C_2T^{c_2}h) such K | correct, first alternative if they are many |
| case (ii), dyadic class | ratio of the sizes <= 16\|Sigma_g\|/(c_3n_S) <= T^2: O(log T) classes; subfamily with c(K) < theta := kappa T s m_s/2-2 has energy <= e^theta delta (#<= N(h)), a <= 1/2 because theta <= E/2-2; (M) gives a contradiction if it has m_s/2 elements | correct |
| (2.1) in case (ii) | m_s >= T^{-theta_0}N(h)/(C log T) >> pN(h); kappa T s m_s >= c n_S/(M log T N(C_2T^{c_2}h)) >= c(log T)^{25} if the first alternative fails; hull <= 2hT^{theta_0} <= hT^{3c_2} | correct |
| first alternative => (BL) | (log T)^{-30} >= (C_2T^{c_2})^{-1/16} for T >= T_0 | correct |

Nothing in Lemma 2 needs a lower bound for N(h); the condition N(h) >= T^{10} of Part 5 is not used in Part 4.

## 3. Part 4, Section 3: the block lemma (BL)

| Step | What I checked | Result |
|---|---|---|
| Parameters | 50c_2 = e_nu c^2 eta/2: nu^{eta/2} >= T^{50c_2}, nu^{c/2} >= T^{50c_2/c} >= nu' T^{c_2}; hull <= hT^{3c_2} <= h nu^eta; 5c_2+e_nu < eps_1/16 = 6.25·10^{-4} | correct |
| Step 1 | n_K < nu: at most nu+1 such K have their centre in one V (K_h disjoint, contained in (3V)_h); N(D_1) >= cpN(h)/nu. Exceptional K with n_K >= nu: C sum n_V^{1-eta/2} <= C nu^{-eta/2}N(h) | correct |
| Step 2 | N_* <= C M \|S_{k/g_y}\|, k/g_y <= D_2; energy off Sigma^{(i)} <= e^{theta_i}delta (theta_i = the level of the text) | correct |
| Step 3 | Lambda_0 <= 3e^{theta_i}delta; at most 3pN(h)/T clusters with large Lambda_K; >= pN(h)/4 usable K. c(K) >= (log T)^{20} absorbs theta_i <= (log T)^{13}. Cells w not in W_i: \|Sigma^{(i)}_{g_1} n w\| < g_1nu^{c/2}, at most C M hN(h) of them; n_K^{1-c} <= 4(D_1/h)nu^{-c}; product <= Ck_1M nu^{-c/2}N(h) << pTN(h) | correct: #W_i >= p_1hN(h) |
| Step 4, geometry | end points move by g/2: A(2g) <= A(g)+2g n; long components: each end point is charged to 20g/phi of length: <= phi N/20; short ones >= (1/2)phi N after assignment to the left end; neglected pairs <= .01 phi N; (3.1) | correct |
| Step 4, classes | O(log T) classes of w, then <= 7(log T)^2 pairs (j,m) with weight (log T)^{-4}; #W'_{j,m} >= #W*(log T)^{-9} | correct |
| Step 4, Corollary 1 exchanged | function f^1_{Sigma^{(i)}}, set Sigma^{(i)} (its g-clusters, not those of Sigma), leak off S: f = 0 there, so <= delta+e^{theta_i}delta; (log T)^{20}g <= g_0 because g <= 3g_0/nu'; g_0 <= gT^{1/2}; hull <= 40g/phi <= g n^eta; thickening k_1/g_0 = h | correct, but the corollary must be stated for ARBITRARY finite unions: F3 |
| Step 4, x_U | at least .007#U sets remain if the claim fails, 2log_2T values X; measure >= p_1m^cX(log T)^{-14}. b <= 1/2: (M) for Sigma [unions of mesh cells: yes, the U are g-clusters of a union of sets Sigma n U_0]. b > 1/2: X >= E/3, measure <= T <= E/kappa. In both cases m^c <= (log T)^{30}T^{5.5c_2}, but m^c >= T^{6.9c_2} | correct |
| Step 4, U disappears | Sigma n U_0 lies in one g-cluster (diameter < g_y <= g); so int over it < e^{theta_{i+1}}delta/N_* and it is not in Sigma^{(i+1)}; the whole component of Sigma_g^{(i)} is lost, a piece of length g at its left end has weight >= 2^{-\|j\|}/2 | correct |
| Step 4, "at least half of the w" | true, but it does not follow from the numbers as written (1/10 of the w, with the factors 2, gives only 7/15 of the w): F4 | true after F4 |
| Step 5 | log(2+N) drops by >= c phi for half of the dusty w; <= C(log T)^5 bad i < I = (log T)^{10}; for another i at most log T·#W*/(log T)^3 of the w are dusty at some g | correct |
| Step 6 | N_w(g) >= c nu^{c/2} >= nu' for g <= g_1, so not dusty means n < phi N; <= .71 log T doublings: loss T^{2.9phi}; sum over w <= 3N_Sigma(g_y); (8) with k/g_y <= D_2; exponent .01+.006+6c_2 < 1/32 | correct |

So (BL) holds with y_0 = c_2, r = 1/16, every theta_0 <= c_2/256, relative to Corollary 1.

## 4. Part 5 and the logic of the whole

| Step | What I checked | Result |
|---|---|---|
| (1.1)-(1.3) | cells against \|S_l\|/l: factor 2; \|S_{ah}\| <= a\|S_h\| because components of S_h are >= h; 2^j-steps | correct |
| Lemma 1, claim | bad x between h'' and h': N(2x) <= (1+T^{-theta_0})N(x)/2; N(h') <= 8(h''/h')N(h''), also if 2h'' > x_2; h'/h'' <= 8T^{theta_0}(h'/h)^r <= (h'/h)^{9r/8}; exponent (4/3)(17/16)r < 3r; h'' >= hT^{y_0/2} | correct |
| Lemma 1, iteration | h_i -> infinity, N -> 1, stop at N < T^{10}; loss T^{3r} between two h_i, T^{10} after the last one | correct |
| Lemma 2 | K_0 = T^{theta_0/10}: (T5) gives log(h_M/h_1) <= C(eps_5)T^{.3theta_0}(log T)^{12} <= T^{theta_0/2}/4; without a good scale \|S_{h_M}\| <= 1+2eps_5 < 2 <= K_0 | correct |
| Step 1 | with r = 1/16: rho-log(k/T) <= (3/8)rho+24 log T, so rho <= 40 log T, which contradicts rho > 80 log T. Lemma 1 is used at k/g_0 > h_0 and k/h_0 > g_0 only; \|S_{h_0}\|, \|Sigma_{g_0}\|/T <= T^{theta_0/10} | correct: rho <= 80 log T |
| Step 2 | h_0 <= T, g_0 <= T^2, so h_0, g_0 >= T^{-82}; h_1, g_1/T >= exp(-T^{c_*/2}) because theta_0/2 <= c_*/8; \|S_q\| <= 1+eps/20, \|Sigma_{qT}\| <= (1+eps/20)T are literally (7.2) of Theorem 10 | correct |
| Step 3 | order of constants: kappa, eps, eps_5; theta_0, y_0 absolute; then T >= T_0(eps); T can be taken arbitrarily large | correct |
| uniform constant | limsup of the sup over ALL sets with \|S\|\|Sigma\| = T; small T by (N) | correct |
| measurable sets | HS estimate; delta(S,Sigma) > 0 by (N), so E is continuous along S_n -> S, Sigma_n -> Sigma in measure; used only to produce maximizers | correct |
| no circle | Part 3 uses (N), T11, M's Claim, windows; Part 4 uses Part 3 and Corollary 1; Part 5 uses both and Theorem 10. (FC) enters ONLY through Theorem 10. The maximizers are fixed before (FC) is used | correct |

**Range of (BL).** Part 4 gives h' in {C_2T^{c_2}h, T^{eps_1}h, T^{1/2}h}, which lies in [hT^{y_0},hT] with y_0 = c_2; theta_0 <= r y_0/16 = c_2/256. The hypotheses of the two versions agree.

## 5. Point (h): (FC) with kappa_0 >= pi in the place of pi

**YES.** *Theorem'.* Let kappa_0 >= pi, and let (FC') be: for all M, N, eps there is C(M,N,eps) with E <= (kappa_0+eps)|S||Sigma|+C(M,N,eps) for unions of <= M, <= N intervals. Then E(S,Sigma) <= (kappa_0+eps)|S||Sigma|+C(eps) for all measurable sets of finite measure.
*Reason.* (FC) is used at one place only, the last line of the proof of Theorem A; the number pi as an EXPONENT occurs only in the statements of Theorems A, 9, 10 and in the choice pi < kappa < omega_*. All other pi are types (spectrum in an interval of length s) and do not change. We may assume kappa_0 < C_0 (otherwise (N)). Changes: (1) Theorem A: eps'_k = eps 2^{-k-8}/C_0, so (kappa_0+eps/4)(1+eps/(16C_0))T+(eps/8)T+o(T) <= (kappa_0+eps)T; (2) Theorem 9: only pi -> kappa_0 [the factors are 1+o(1)]; (3) Theorem 10: eps/(20C_0) in (7.2), so (kappa_0+eps/4)(1+eps/(8C_0)) <= kappa_0+eps; (4) Part 5: kappa in (kappa_0,omega_*), eps = min{1,(kappa-kappa_0)/2}, eps_5 = eps/(20C_0). In Parts 3 and 4 only pi <= kappa <= C_0 is used.
*Consequence (without the hypothesis (FC); given the parts not audited here).* Let e_fin := sup_{M,N} limsup_{T->inf} sup{E/T : <= M, <= N intervals, |S||Sigma| = T}. By (N) for bounded T, (FC') holds with kappa_0 = e_fin >= pi. So **omega_* = e_fin**: the best exponent for all measurable sets is the supremum over M, N of the best exponents for M and N intervals. [The number of intervals has to be fixed while T -> inf; without this the statement is trivial by approximation.] This should be stated as the main theorem, and (FC) => pi as its corollary.
*Even less is needed: fixed shapes.* In the last line of Theorem A all lengths, gaps and hulls lie in [e^{-R_*},e^{R_*}] (times T for Sigma), R_* = R_*(eps). Enlarge the intervals to end points of a grid of mesh eps'e^{-3R_*}: the measures grow by a factor 1+O(eps'), E does not decrease, and up to translation only finitely many pairs (S^+,Sigma^+) are left. So the only use that is made of (FC') follows from: for every FIXED pair of finite unions limsup_{t->inf} E(S,t Sigma)/(t|S||Sigma|) <= kappa_0. Hence **omega_* = sup of this limsup over all pairs of finite unions of intervals**, which is the quantity of lines A, D, E.

## 6. Issues with exact texts (none is fatal)

**F1 (to be fixed; cells below the mesh). Part 3, Theorem 4 = (8) = (T4), and Theorem 5.** The proof needs l-cells that are unions of mesh cells; the remark "change the mesh by a factor <= 2" helps only for l >= mesh. (8) is used at all scales, e.g. in Lemma 2 of Part 4 at g = Z_0/h. *Add to the remark on grids:* "If l <= mu_S, Theorem 4 is trivial: S has at most 1/mu_S components, so at most 1/l+2/mu_S <= 3/l cells of length l meet S, and |Sigma_{k/l}|/T >= k/(lT) >= C_2/l. In the same way at most 3T/g <= (3/C_2)|S_{k/g}| cells of length g <= mu_Sigma meet Sigma. In Theorem 5 |S_h| <= 1+h/mu_S gives h_1 >= eps_5mu_S, so l >= h_1/c_1 >= 10mu_S and 1/b >= l: all cells there can be taken as unions of mesh cells; the same for Sigma."

**F2 (to be fixed; false inequality, harmless). Part 4, Lemma 2, "j >= j_1: w_j >= 3E+j".** False for huge j, and j is not bounded, because nothing is known about hull S. *Replace by:* "w_j >= 3E+2log(1+j)+3 for j >= j_1 [Z_0j >= T^{1+c_2}, and x/log^2(2+x) >= (4/c)log(2+x) for large x]; as ||u||^2 <= 1, there are <= sum_{j>=j_1}4N(h)e^{E-w_j} <= N(h)e^{-E} such K."

**F3 (to be fixed; scope of a quoted statement). Corollary 1 (and Theorem 12').** It is stated for the maximizer S and for Sigma' in Sigma, but Step 4 applies it to the set Sigma^{(i)} in the place of S (with the g-clusters of Sigma^{(i)}, not those of Sigma). *Add after Corollary 1:* "S and Sigma' may be arbitrary finite unions, f any function in L^2(S); T >= T_0 is then only a parameter. [The proofs use no property of maximizers and no bound for |S|, |Sigma'|: the terms e^{-3C_0T}||f||^2, e^{-2C_0T}||f||^2 are part of Lambda_0.] In Step 4 it is applied to Sigma^{(i)}, f^1_{Sigma^{(i)}} and S in the places of S, f and Sigma'."

**F4 (to be fixed; the numbers do not give the claim). Step 4, "for at least half of the w in W'".** From "at most the part 1/10 of its w" one gets only 7/15 of the w, because m_{w,j} and the total weights M_w vary by a factor 2. Example (all classes with the same weight c = 2^{-|j|}m, used uniformly): a part 8/15 of the w have M/(4c) bad classes with m_{w,j} = 2m- and M/(2c) good ones with m_{w,j} = m, so the bad ones carry M_w/2; the other w have 2M/c good classes. Then exactly 1/10 of the w in the classes are bad. *Replace the sentence "In each class ... disappear" by:* "In each class (j,m) at most the part 1/50 of 𝒰 remains. Call (w,j) bad if more than m_{w,j}/2 components remain; so in each class the sum of m_{w,j} over the bad w is <= 2#𝒰/50. With M_w := sum_j 2^{-|j|}m_{w,j} (pairs that are not neglected) we get sum_w sum_{j bad}2^{-|j|}m_{w,j} <= (1/25)sum_w M_w. As the M_w differ at most by a factor 2, the bad pairs carry more than M_w/2 for at most 4/25 of the w. For all other w at least 1/4 of the weighted short components disappear."

**Cosmetic.** (C1) Step 4: the window V of Corollary 1 contains the centre of U, not its left end; so n_U may belong to the cell j+1 (factor 2 in (3.1)). (C2) Theorem 5: add "T >= T_0(eps_5)". (C3) Step 4, b > 1/2: E-2 instead of E-1. (C4) Theorem 4, second case: write that Lemma T11 is used in the form (4.4) of Appendix A (removal of ANY part of the thin set, one scale) with D = max(1,5theta_iV); define I as the least integer with 2^{-I}40(I+2)V/N <= 1/10. (C5) Step 6: g_1 need not be a dyadic multiple of g_y; one doubling more. (C6) Theorem 5 (b): quote the inequality used: O. Kovrijkine, Proc. AMS 129 (2001), 3037-3047, Lemma 3 (L^p form of Nazarov's Turan inequality with polynomial coefficients).

## 7. Order of the constants

C_0 of (N); C_5 of T11; C_2 >= 2C_0+2C_5+10 (k); the constant of M = C(log T)^4; c, eta of the count; e_nu, eps_1, phi, c_2; the constant of Corollary 1 and (3.2); then C_6 (theta_{i+1}-theta_i = C_6(log T)^2); theta_0 <= min{c_2/256,c_*/4}; T_0(theta_0). Independently kappa, eps, eps_5, C(eps_5), C(eps), and T last. No circle: the constant in (3.2) does not depend on C_6; the number of bad i in Step 5 is <= C phi^{-1}(log T)^5, also independent of C_6.

## 8. The three points that decide the validity (own derivation)

**D1 (Theorem 4).** Let S meet N cells of length l, V = |Sigma_{k/l}|, N > M V/T. A typical cell has mass 1/N, so mass times V is < T/M: too light to pay for itself. Either for some level theta >= 1/(10V) the cells with neighbourhood mass <= theta contain measure r >= theta N/C_3; then their removal costs <= C theta V+C log T <= (CC_3/M)Tr+C log T, while maximality demands >= kappa Tr, and r > M/(10C_3T) makes log T negligible: contradiction. Or 3N/4 cells have |S n 5W|V <= 1/2. In such a cell f cannot be localized: |f|^2 <= CV·(leak near W), and maximality gives a point with |f|^2 >= cT delta. So every such cell uses the leak cT delta/V, there are <= CV/T of them: contradiction. Only (N), windows and maximality enter; no scale range, no number of components.

**D2 (Step 4: a rich window cannot be dusty).** Let the rich windows (>= p_1|S_h| of them, p_1 = T^{-5.5c_2}) have m >= T^{6.9c_2/c} short g-clusters U each. The dual count gives log-energy <= C|U||S_h|m^{1-c}(log T)^C =: x_U up to (log T)^{13}. If x_U ~ X for a part (log T)^{-2} of them, their total measure is >= p_1|S_h|m·X/(|S_h|m^{1-c}) = p_1m^cX up to logarithms. But by maximality a part of Sigma with energy e^{X(log T)^{12}}delta has measure <= X(log T)^{12}. So m^c <= T^{5.5c_2+o(1)}: false. The factor |S_h| cancels; this is why nothing about the size of |S_h| is needed. Hence almost all U have energy <= e^{(theta_i)+C(log T)^2}delta/N_* and are not in Sigma^{(i+1)}. After < (log T)^{10} levels a level without dust is found, and there Sigma grows only by T^{O(phi)} over T^{.49} in scale: |Sigma_{g_y}| fills the rich windows, and (8) gives N(D_2) >= T^{-.017}N(h).

**D3 (Part 5, Step 1: the two starts are dual).** Below h_0, g_0 nothing happens (Theorem 5); above them N, N_Sigma decrease at most like h^{-3/16} (BL). At h = k/g_0 (8) gives N(k/g_0) <= T^{o(1)}, so 1/h_0 <= N(h_0) <= e^{(3/16)rho}T^{12}; in the same way T/g_0 <= e^{(3/16)rho}T^{12}. The product is e^{rho} up to T^{O(1)} on the left, e^{(3/8)rho}T^{24} on the right. So rho <= 40 log T: there is no room between the two starts, all structure lives at scales >= T^{-82}exp(-T^{theta_0/2}), and Theorem 10 applies.

## 9. The points named in the task

| Point | Answer |
|---|---|
| (a) existence, T -> infinity, grids | correct; no limit over grids is taken, constants depend only on pi <= kappa <= C_0 |
| (b) unions of grid cells | every removed set is such a union, for l, g_y >= mesh by the remark, below the mesh by F1 |
| (c) Theorem 5 | pigeonhole, Turan, regular cells, final contradiction: correct |
| (d) Lemma 2 | correct after F2; case (ii) correct |
| (e) Steps 3, 4 | correct after F3, F4; b > 1/2 correct |
| (f) Steps 5, 6 | correct; .01+.006+6c_2 <= .017 < 1/32 |
| (g) Part 5 | correct; rho <= 80 log T (by contradiction with 40), hypotheses (7.2) are met |
| (h) kappa_0 for pi | YES, Section 5; omega_* = e_fin without (FC) |

## 10. Two final paragraphs

**(1) Does it answer the question of the sheet?** The sheet asks for kappa* = limsup t^{-1} sup{log C(E,Sigma) : |E||Sigma| <= t}, C = 1/(1-cos alpha). Since 1/delta <= C <= 2/delta, kappa* = omega_*. So the text proves: IF (FC) holds, kappa* = pi, with one constant C(eps) for all sets. (FC) is not proved, so the question stays open. Unconditionally the text proves (relative to the parts not audited here) that kappa* is decided by finite unions of fixed shape: arbitrary measurable sets, many intervals and many scales cannot make the exponent larger. Nothing is said about a bound C e^{pi|S||Sigma|} without eps, and all T_0 are astronomically large.

**(2) Novelty and credit (short search).** Known: Amrein-Berthier, Benedicks (qualitative), Nazarov 1993 (exponential bound, Turan-type inequality; L^p form: Kovrijkine, Proc. AMS 129 (2001), 3037-3047, Lemma 3), Jaming 2007 (higher dimension). For ONE interval against every set: L. D. Abreu, M. Speckbacher, arXiv:2607.19192 (claimed; not checked by me). I found no source for a reduction from measurable sets to finite unions with the sharp exponent, for the two-sided localization of exact maximizers (Theorem 4), or for (BL). The principle "maximize a functional with a volume penalty and get density estimates by removing pieces" is classical in free boundary problems: H. W. Alt, L. A. Caffarelli, J. reine angew. Math. 325 (1981), 105-144; one sentence of credit would be fair. A different, one-sided problem (half-line against finitely many intervals) with sharp exponent: F. Bustillos, V. Leiva, C. Martin-Barreiro, M. Rodriguez, Mathematics 15 (2027), no. 117.
