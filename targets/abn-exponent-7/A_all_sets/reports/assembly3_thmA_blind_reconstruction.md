Curated by Paata Ivanisvili

# Blind reconstruction, N131 assembly 3: Theorem A (scales in [T^{-2/5},T^{2/5}] under (FC))

**LEVEL 2 REQUEST (sent 00:28, granted; the level 2 work is PART 2 below, with its own table):** a bound for the parts of F with frequencies in small groups of Sigma that is uniform in the number of groups and in the number of scales, for arbitrary S with |S| = 1 (statement (V') in Section 2; the exact point is in Section 3).

| claim | verdict | level |
|---|---|---|
| Theorem A | NOT PROVED at level 1; at level 2 PROVED modulo one inequality (I1) (Part 2) | 1 / 2 |
| Theorem A follows from (FC), the published reduction theorem and (V) (Prop. 1), or (V') (Lemma 3, Prop. 2) | PROVED | 1 |
| (V), (V') | NOT PROVED ((V') only sketched for S in a bounded interval; not tested numerically) | 1 |

Input: blind_inputs/N131_assembly3_level1.md (md5 614c7ce0308cad84b2b1f5e6d276ced0). Report begun: 30 December 2026, 23:02 Pacific. Theorem 9 is not part of this task.
Not opened for this task: EX/targets/abn-exponent-*, EX/n131_*, EX/integration/n131*, targets/abn-exponent-5, targets/abn-exponent-6, Sections 3.6-3.8 of the sheet N131. (Disclosure: for an earlier task I read parts of targets/abn-exponent-5/H_short_hulls and abn-exponent-4/R_reflection, P_point_reflection; nothing of them is used here.)

## 0. First reductions and plan

Read (allowed): Sections 1, 2, 3.1, 3.2, 3.4, 3.5 of the sheet N131 in my checkout (4a52d912d). Sections 3.6-3.8 were not opened.

*First reductions.* Let N_S, N_Sigma be the numbers of components; |S| = 1 and all lengths are >= T^{-2/5}, so N_S <= T^{2/5}, and N_Sigma <= T^{2/5} as well; hence **N_S N_Sigma <= T^{4/5}**. If T <= T_0(eps), (N) gives E <= C_0T_0+C. So one has to show E(S,Sigma) <= (pi+eps)T for T >= T_0(eps).

*Plan I (superadditivity in the scale).* For fixed (S,Sigma) (FC) gives limsup_k E(S,k Sigma)/k <= (pi+eps)T, whatever N_S, N_Sigma are. So Theorem A follows from
 (SA) E(S,Sigma) <= limsup_{k->oo} E(S,k Sigma)/k + C N_S N_Sigma log^C T,
because N_SN_Sigma log^C T = o(T). For an interval Sigma (SA) follows from powers f^k. For several components f^k has the wrong spectrum (sum set instead of dilate); this is the point to be solved.
*Plan II (compactness).* Reduction to numbers of components bounded in terms of eps (then (FC) with fixed M, N).

## 1. Plan I in more detail (state of work, nothing here is a complete proof)

Let Sigma have the components Sigma_1,...,Sigma_N, F = F_1+...+F_N with spectrum of F_j in Sigma_j, int_{R\S}|F|^2 <= 1; put F_0 := -F, so sum_{i=0}^N F_i = 0. The N+1 functions phi_i = log|F_i| (or their maxima over discs of radius T^{-C}) are subharmonic, phi_j has the growth of type Sigma_j, phi_0 <= O(log T) on R\S, and
 (Trop_kappa) phi_i <= max_{j != i} phi_j + kappa for every i, kappa = log N (+ O(log T) after smoothing): "the maximum is attained twice, up to kappa".
*From tuples to functions for (S,k Sigma).* For weights k phi_i one looks for entire G_0,...,G_N with sum G_i = 0 and |G_i| <= |F_i|^k e^{k err}. They are sections of the trivial bundle {v: sum v_i = 0} of rank N; the dual metric "omit i", P_(i)(v) = sum_{j != i}|v_j-v_i|e^{k phi_j}, is log-plurisubharmonic, and it is the right one where phi_i is a maximum. If the ties are exact and the picture has finitely many regions, the metrics P_(i) can be glued with a loss exp(polylog(k)), and the L^2 theorem for vector bundles (Hoermander, Demailly) gives the G_i. As k -> oo first, this loss disappears.
*What is missing.* The passage from ties up to kappa to exact ties. This is a true obstruction and the place where the scales enter: in the periodic problem on the circle R/Z with the frequencies jW, 0 <= j <= m, and S = one half of every period 1/W, the function F = (1-e(Wx))^m has ties up to O(log m) and the exponent c m; but functions with the frequencies kjW have the period 1/(kW), so for large k no k-version exists. (This is an example for the circle, not for the line.) In Theorem A every rectangle and every gap cell has area >= T^{1/5} >> log T, so a correction of total size N_S N_Sigma kappa = o(T) should be possible.
*A comparison principle that would close the gap (idea).* Let Phi be the largest exact tuple for (slightly larger) sets; Phi_i is harmonic off the set T_i where i attains the maximum together with two others (off R\S for i = 0). For a tuple phi with ties up to kappa put w = max_i(phi_i-Phi_i). Follow Brownian motion with an index i; only on T_i the index has to be changed, and there w drops by at most kappa. So w <= kappa * E[number of changes]. For a random walk along <= N places one expects <= N^2 changes, and N^2 kappa <= T^{4/5} log T = o(T): this is a natural explanation of the exponent 2/5 < 1/2. Not proved: the bound for the number of changes (it needs the geometry of the sets T_i).

## 2. Plan II: Theorem A follows from (FC) and one statement on sparse places [reduction PROVED, statement (V) NOT PROVED]

Published theorem used (sheet N131, "reductions", (i)): *if kappa(E,Sigma) <= pi|E||Sigma| for all pairs of finite unions, then for all K, eps there is C(K,eps) with C(E,Sigma) <= C(K,eps) e^{(pi+eps)|E||Sigma|} for all measurable E of finite measure and all Sigma contained in at most K intervals of length <= K|Sigma|.* Its hypothesis follows from (FC) (fixed pair, dilation of one set, eps -> 0). The roles of the two sets can be exchanged.

**(V)** For every eps > 0 there are R, T_0 < oo and eta > 0 such that for all pairs of Theorem A with T >= T_0 and all F with spectrum in Sigma and int_{R\S}|F|^2 <= 1:
 |F(x)|^2 <= e^{eps T} for all x in S with |S n [x-R,x+R]| <= eta.

**Proposition 1.** (FC) and (V) imply Theorem A.
*Proof.* Let T >= T_0 (else use (N)). S' := {x in S : |S n [x-R,x+R]| > eta}. Take a maximal family of disjoint intervals [x_i-R,x_i+R], x_i in S'. There are at most 1/eta of them (|S| = 1), and S' lies in the union of the intervals [x_i-2R,x_i+2R]. By (V) int_{R\S'}|F|^2 <= 1+|S|e^{eps T} <= 2e^{eps T}, hence E(S,Sigma) <= E(S',Sigma)+eps T+log 2. If |S'| <= eps, (N) gives E(S',Sigma) <= C_0 eps T+C. If |S'| > eps, then S' lies in at most K := max(1/eta,4R/eps) intervals of length <= K|S'|, and the published theorem (roles exchanged) gives E(S',Sigma) <= (pi+eps)|S'|T+C(K,eps)+O(1). So E(S,Sigma) <= (pi+(2+C_0)eps)T+C'(eps). QED
So no compactness in both sets is needed: only the places where S is sparse at one fixed scale R have to be shown to be harmless, for an arbitrary Sigma.

**(V') (the same on the frequency side, in the form in which I tried to prove it).** Put Sigma = T Sigma_1, |Sigma_1| = 1. Split Sigma_1 into groups C_1,...,C_P of consecutive components with hull lengths s_i, let F_i be the part of F with frequencies in T C_i. Suppose that s_i <= H for all i and that every group with s_j <= delta has a distance of at least theta(s_j)s_j from every group C_i with s_i >= s_j. Then int_R |F_j|^2 <= e^{eps T} for all F as in (V) and all j with s_j <= delta, if delta <= delta(eps,H,theta) and T >= T_0; P <= T^{2/5} is not bounded.

**Lemma 3 (split; PROVED).** Let theta be positive and nondecreasing on (0,1], theta(s) = theta(1) for s > 1, and sum_{k>=0} theta(2^{-k}) <= 1/2. Every finite union Sigma_1, |Sigma_1| = 1, can be split into groups C_i of consecutive components (hulls disjoint) such that
 (a) |hull C_i| <= 2|C_i| for every i; (b) d(C_i,C_j) >= theta(s_j)s_j for all i != j with s_i >= s_j, s_i := |hull C_i|.
*Proof.* Begin with the components. As long as (b) fails for a pair, replace C_i, C_j and everything between them by one group. We show (a) for every group C at every stage, by induction on the number of steps. Let s = |hull C| and let G be the total length of the gaps of Sigma_1 in hull C. When C_i, C_j (s_j <= s_i) are joined, the new gap length is <= theta(s_j)s_j; by (a) for C_i and C_j we have s_i+s_j <= 2, so s_j <= 1. Give this step to the dyadic class k >= 0 with 2^{-k-1} < s_j <= 2^{-k}. The new hull is at least as long as 2s_j > 2^{-k}, so a point lies at most once in the smaller partner of a step of class k; hence the sum of s_j over the steps of class k inside C is <= s, and G <= s sum_k theta(2^{-k}) <= s/2. So s = |C|+G <= |C|+s/2. QED
Consequence: at most 2/delta groups have s_i > delta, all hulls are <= 2. So the union Sigma_D of these groups lies in at most 2/delta intervals of length <= 2.

**Proposition 2 (PROVED).** Suppose that for every eps there are delta, T_0 such that in the split of Lemma 3 with theta(s) = c/(1+log^2 s) for s <= 1 (c small) one has, for T >= T_0, the bound (V'): int_R|F_j|^2 <= e^{eps T} for every F with spectrum in T Sigma_1, int_{R\S}|F|^2 <= 1 and every group with s_j <= delta. Then (FC) implies Theorem A.
*Proof.* Let F_D be the part of F with frequencies in T Sigma_D. There are at most T^{2/5} groups, so ||F-F_D||^2 <= T^{4/5}e^{eps T} and int_{R\S}|F_D|^2 <= 2+2T^{4/5}e^{eps T}. If |Sigma_D| <= eps, use (N) for (S,T Sigma_D). Otherwise Sigma_D lies in at most K = max(2/delta,2/eps) intervals of length <= K|Sigma_D|, and the published theorem gives ||F_D||^2 <= C(K,eps)e^{(pi+eps)T}(2+2T^{4/5}e^{eps T}). Hence E(S,Sigma) <= (pi+3eps)T+C'(eps). QED
So **only the smallness of the small groups (V') is missing**; S may be any set of measure 1 there, and by the same split S may be replaced by a union of intervals with |S| <= 2 and with property (b).

## 3. What I know about (V') and the exact point where I am stuck

*Meaning.* ||F_j||^2 is the integral of |F^|^2 over T C_j. So (V') says: the Fourier transform of F is small on the small groups. Put f = F 1_S; f^ = F^ + O(1) in L^2, so f in L^2(S) and f^ is small outside T Sigma_1.
*If S lies in one interval of length L (L fixed)* [sketch]: log|f^|^2/T has at most the growth 2 pi L|Im|, so it is up to o(1) at most 2 pi L u(xi) with the exit-time function u of Sigma_1. By (b) of Lemma 3 a group of size s <= delta << theta(rho)rho has no groups of size >= rho at distances < theta(rho)rho/4 on both sides; this makes u small on it (of the order (rho log(1/theta(rho)))^{1/2}).
*For general S* the pieces of f on far parts of S cancel each other on the gaps of Sigma_1 ("noise"), and growth is not bounded. The inequality that the balance argument of Section 3.4 of the sheet should give in uniform form (derived only in outline; groups instead of components, circles of radius T^{-1/2}, which is possible because all gaps and lengths are >= T^{-2/5}): with M = max_i (1/T)log^+|F_i|, on R\S, where M > 0, the two largest F_i, F_k nearly cancel and
 (B) |d/dx| M <= -2 dist(C_i,C_k) + O(T^{-1/2} log T), and |d/dx| M <= pi max s_i <= 2 pi on S.
If dist(C_i,C_k) >= theta min(s_i,s_k) with a CONSTANT theta, the flux through larger and larger regions decreases geometrically, and M >= lambda only on a set of measure <= C(lambda,theta) (heuristic; I checked it only for symmetric decreasing M). But a constant theta is incompatible with (a) of Lemma 3: the hulls may then grow like T^{c theta}. For summable theta(2^{-k}) the inequality (B) alone allows a cascade: tie pairs of size e^{-tau} at distance e^{tau} from S for all tau <= log T, with M decreasing only like 1-tau/log T. For S = one interval such a cascade is impossible (previous paragraph), so (B) loses information. **Missing: a noise estimate for groups at all scales T^{-2/5},...,1 at the same time, with relative gaps theta(s) that are summable over the dyadic scales, for a set S with unboundedly many far parts.**

## 4. A further tool (PROVED, not needed above): folding without loss

**Lemma 4.** Let F in L^2(R) have its spectrum in the bounded set Sigma, L > 0, F_t(x) = sum_m F(x+mL)e^{-2 pi i m t} (0 <= t < 1). Then F_t is a sum of exponentials with frequencies in Lambda_t = Sigma n (1/L)(Z+t), int_0^1 int_0^L |F_t|^2 = ||F||^2, and int_0^1 int_{[0,L)\(S+LZ)} |F_t|^2 <= int_{R\S}|F|^2. *Proof.* Poisson summation; Parseval in t for fixed x; if x is not in S+LZ, all points x+mL are outside S. QED
So E(S,Sigma) <= sup_t E_circle(S mod L, Lambda_t), with |S mod L| <= |S| and #Lambda_t <= L|Sigma|+N_Sigma. In Theorem A N_Sigma <= T^{2/5} = o(T), so for every fixed L the hull of S can be made <= L at no cost (a circle in place of the line); the same for Sigma by sampling. This does not finish the proof: the folded set may be spread evenly over the circle, and (FC) says nothing about periodic sets.

## 5. Status

*Proved:* Propositions 1, 2, Lemmas 3, 4. *Quoted:* (N); theorem "reductions", (i), of the sheet N131 (Section 3.1). *Ideas only:* Section 1 (superadditivity in the scale), Section 3. *Not used:* numerical computations.
What would help most at level 2: the statement by which small or sparse parts of one set are shown to be harmless when the other set is not bounded, with the sizes of the gaps that are required there, and the number of scales that is allowed.
Stopped: 31 December 2026, 00:28 Pacific.

# PART 2: LEVEL 2 (begun 31 December 2026, 00:50 Pacific)

Input: blind_inputs/N131_assembly3_level2.md (md5 bf4c00448700ea722c51c0e3d9605574), statements S1-S6 (S7 and Theorem 9 are not part of the task). Everything above this line is level 1.

| item | verdict | level |
|---|---|---|
| S1 accounting | PROVED (constant 4 ln(n+2) instead of 40 log_2(n+2)) | 2 |
| S2 localization | PROVED with M_0 = (C/eps) R log(R+2) and error C R^3 (sufficient for Theorem A) | 2 |
| S3 flux count | NOT PROVED with the factor e^{-c Theta} (reduced to (I1)); PROVED without this factor | 2 |
| S4 typical clusters | PROVED if no h-cluster is longer than N^{1-c}h; else NOT PROVED (a weak form, enough for Theorem A, follows from (I1), Prop. 3) | 2 |
| S5 duality | PROVED (N_0 instead of 4N_0) | 2 |
| S6 cleaning | PROVED (error C log^2 T; not needed for Theorem A) | 2 |
| Theorem A | PROVED from S1, S2, S4, S5 + published reduction theorem (S6 not needed); so PROVED modulo (I1) | 2 |

## L0. Conventions and the removal lemma (level 2, own proofs)

"At a cost <= X one reaches (S',Sigma')" means S' in S, Sigma' in Sigma and E(S,Sigma) <= E(S',Sigma')+X. f = extremal function: f in L^2(S), ||f|| = 1, int_{R\Sigma}|f^|^2 = delta (it exists, since P_S P_Sigma P_S is compact). |K| for a cell means |S n K|. By f -> f^ the roles of S and Sigma can be exchanged.
**Lemma R (removal).** For every measurable K: E(S,Sigma) <= E(S\K,Sigma)+max(content(K),0)+3. *Proof.* Let m = int_K|f|^2. If m >= 1/4, content(K) = log(m/delta) >= E-log 4 and E(S\K,Sigma) >= 0. If m < 1/4, g = f1_{S\K} has ||g||^2 >= 3/4 and int_{R\Sigma}|g^|^2 <= (delta^{1/2}+m^{1/2})^2 <= 4max(delta,m). So delta(S\K,Sigma) <= (16/3)max(delta,m), and log(16/3) < 3. QED

## S1 (accounting) — PROVED, level 2 (with the better constant 4 ln(n+2) in place of 40 log_2(n+2))

*Statement used.* In step k the current set has measure <= 1; it contains m_k >= c_1N_k disjoint cells, and the removal of a subfamily K' costs <= rho N_kT max_{K'}|K|+D_1.
*Proof.* Fix a step, omit k; order the cells by their measure, a_1 <= ... <= a_m, R_i := a_1+...+a_i <= 1. Put beta = 1/(n+1), A = 2 ln(n+2).
Claim: there is i with m/2 <= i <= m and a_i <= (A/m)(R_i+beta). Suppose not. If A >= m, then a_i > R_i, impossible. If A < m, then R_i+beta = R_{i-1}+beta+a_i gives (R_i+beta)(1-A/m) > R_{i-1}+beta for all i in [m/2,m]; these are at least m/2 indices, and R_{i-1} >= 0 for the first one, so R_m+beta > beta(1-A/m)^{-m/2} >= beta e^{A/2} = beta(n+2) = 1+beta, a contradiction to R_m <= 1.
Remove the first i cells (i >= m/2 >= (c_1/2)N). The cost is <= rho N T a_i+D_1 <= (rho/c_1)A(R_i+beta)T+D_1, because N <= m/c_1. The sets removed in different steps are disjoint, so the sum of the R_i over all steps is <= 1, and n beta <= 1. Total cost <= 2A(rho/c_1)T+nD_1 = 4 ln(n+2)(rho/c_1)T+nD_1, and 4 ln(n+2) < 3 log_2(n+2). QED

## L1. Windows and the content of one cell (level 2, own proofs)

**Lemma W.** K an interval of length k, 0 < tau <= 1, n >= n_0 even. There is w with 0 <= w <= 1, w >= 1/2 on K, w <= e^{-n} at all points with distance >= tau k from K, and w^ supported in [-a/2,a/2], a = C_1n/(tau k). *Proof.* q(x) = (sin(pi a x/n)/(pi a x/n))^n >= 0 has q^ supported in [-a/2,a/2] and int q >= c n^{1/2}/a. With r = e^2n/(pi a) one has int_{|x|>r}q <= 2 int_r^oo (n/(pi a x))^n dx <= C(n/a)e^{-2n}/n. So q/int q has mass <= e^{-n} outside [-r,r]. Take w = 1_{K'} * q/int q, K' = K+[-r,r], and a such that r = tau k/2. QED
**Lemma C.** T >= 1, f extremal for (S,Sigma), |S| <= 1, |Sigma| <= T, K an interval of length k, K^+ = K+[-tau k,tau k], a = C_2T/(tau k). Then content(K) <= C_0|S n K^+||Sigma_a|+C. The same with S and Sigma exchanged.
*Proof.* By (N) delta >= e^{-C_0T-C}; take n even with e^{-n} <= delta^{1/2}, n <= CT. (fw)^ = f^ * w^ equals (f^1_{R\Sigma}) * w^ outside Sigma_a, so its L^2 norm there is <= delta^{1/2}; and ||fw1_{R\K^+}|| <= e^{-n} <= delta^{1/2}. So g = fw1_{K^+} lies in L^2(S n K^+) and int_{R\Sigma_a}|g^|^2 <= 4delta. (N) for (S n K^+,Sigma_a) gives (1/4)int_K|f|^2 <= ||g||^2 <= 4delta e^{C_0|S n K^+||Sigma_a|+C}. QED
**Families.** int over a union of cells is at most (number) x (maximum). So by Lemma R the removal of any family K' costs <= max_{K'}content^+ + log #K' + 3: *cells of a family cost the maximum, not the sum*.
Also: |S_b| <= (b/l)|S_l| for b >= l (S_l has at most |S_l|/l components), and lN_S(l)/3 <= |S_l| <= 3lN_S(l).

## S2 (localization) — PROVED with M_0 = (C/eps)R log(R+2) instead of (C/eps)(log(R+2))^2, level 2

*Version proved.* Let R >= R_0(eps), S in an interval system with hull <= e^R, |S| <= 1, Sigma with hull <= Te^R, |Sigma| <= T. At a cost <= eps T+C R^3 one reaches (S',Sigma') with |S'_l| <= M_0N_{Sigma'}(T/l) and N_{Sigma'}(T/l) <= M_0|S'_l| for all dyadic l in [e^{-2R},e^{2R}]. (The larger M_0 is harmless, see the proof of Theorem A.)
*Proof.* Suppose that the second inequality fails for some l; g = T/l, N = N_Sigma(g) > M_0|S_l|. Choose a residue class mod 10 of grid cells of length g with >= N/10 cells K_0 that meet Sigma. (i) If |Sigma n 3K_0| <= e^{-5R}T put K = K_0. (ii) Otherwise enlarge 3K_0 in I = 9R steps J_0 = 3K_0, J_{i+1} = J_i^+ with tau = c/R, all inside 9K_0. Since |Sigma n 9K_0| <= 9g <= 9e^{2R}T, there is i with |Sigma n J_{i+1}| <= e|Sigma n J_i|; put K = J_i. The intervals K are disjoint. By Lemma C (exchanged), with b = C_2T/(tau|K|) <= CRl and |S_b| <= CR|S_l| <= CRN/M_0:
 content(K) <= (CR/M_0)N|Sigma n K|+C in case (ii), and <= CR|S_l|e^{-5R}T+C <= CRe^{-3R}T+C in case (i), because |S_l| <= 2e^{2R}.
So S1 applies with c_1 = 1/10, rho = CR/M_0, D_1 = C(R+1)+CRe^{-3R}T (cells of Sigma measured by |Sigma n K|/T). A step removes at least N/20 of the N cells K_0 completely, so N_Sigma(g) is multiplied by a factor <= 19/20. If the first inequality fails, |S_l| > M_0N_Sigma(T/l), the same is done with cells of S of length l: N_S(l) >= |S_l|/(3l) > M_0N_Sigma(T/l)/(3l) >= (M_0/(9T))|Sigma_{T/l}|.
All numbers N_S(l), N_Sigma(T/l) are between 1 and Ce^{3R} and never increase, and there are <= CR values of l. So the process ends after n <= CR^2 steps, and the total cost is <= C(R/M_0)log(R+2)T+CR^2(R+1)+CR^3e^{-3R}T <= eps T+CR^3 for R >= R_0(eps). (If one of the sets becomes empty, E = 0.) QED

## S3 (flux count): reduction to one accounting inequality (I1); (I2) PROVED, (I1) NOT PROVED
Blocks I with lengths < s_{n+1}, class of I = k if s_k <= |I| < s_{k+1}. v_I = (1/T)log^+ |(f1_I)^| (regularized), M = max v_I. Off Sigma_a, where M > 0, the two largest nearly cancel ("tie"); N_i = set of ties whose shorter block has class i; nu_i = |N_i|, d_j = |Sigma_a|+sum_{i>=j}nu_i.
 (I1) sum_{i<k} t_i s_i nu_i <= C sum_{j>=k} (s_j s_k)^{1/2} d_j for every k [balance for the short blocks, with the leakage from the long ones];
 (I2) then an elementary lemma gives s_0 d_0 <= C(s_{n+1}/t~_0) e^{-c sum t~_k}|Sigma_a|.
*(I2), proof.* y_j := s_jd_j, X_k := sum_{i<k}t~_iy_i. s_i nu_i = y_i-y_{i+1}/2 and t~_i <= 2^{1/4}t~_{i+1} give sum_{i<k}t~_is_i nu_i >= (1-2^{-3/4})X_k - t~_ky_k; so (I1) gives X_k <= C' sum_{j>=k}2^{-(j-k)/2}y_j, and t~_kX_k <= C' Omega_k, Omega_k := sum_{j>=k}2^{-(j-k)/4}w_j, w_j := t~_jy_j = X_{j+1}-X_j. For V_k := X_k+Omega_k/2 one computes V_{k+1}-V_k = w_k/2+(1-2^{-1/4})Omega_{k+1}/2 >= c Omega_k >= c' t~_k V_k (t~_k <= 1). So V_k <= V_{k+1}/(1+c't~_k), and t~_0y_0 = X_1 <= V_1 <= V_{n+1}exp(-c'' sum_{1<=k<=n}t~_k). QED

## S5 (duality) — PROVED, level 2 (with N_0 in place of 4N_0)

*Version proved.* |S| <= 1, |Sigma| <= T, S in <= e^R intervals of length <= e^R, Sigma in <= e^R intervals of length <= Te^R; S2 holds with M_0 for dyadic l in [e^{-2R},e^{2R}]; and (H): for all dyadic h in [e^{-R},e^R] with |S_h| >= N_0h the h-clusters (components of S_h) of length <= 20h have total length < |S_h|/20, and the same for Sigma with h in T[e^{-R},e^R]. Then S lies in <= N_0 intervals of length <= Q and Sigma in <= N_0 intervals of length <= TQ, Q = (CM_0N_0)^C (if Q > e^R nothing is claimed beyond the hypothesis).
*Proof.* Let V(h) = |S_h|, W(h) = |Sigma_{Th}|/T, and c(h) = number of components of S_h. V' = c(h), and c is nonincreasing. If V(h) >= N_0h, (H) gives c(h) <= (V/20)/h+V/(20h) = V/(10h), because every component has length >= h and the long ones have length > 20h. So V(2h) <= V(h)+hc(h) <= 1.1V(h): as long as V >= N_0h, V grows at most by the factor 1.1 when h is doubled; the same for W. S2 says that V(l) and lW(1/l) agree up to a factor CM_0 (note |Sigma_{T/l}| ~ (T/l)N_Sigma(T/l)).
(1) Let V(h) >= N_0h for h = 2^i, 0 <= i <= j, and W(h) >= N_0h for h = 2^{-i}, 0 <= i <= j. Then V(2^j) <= 1.1^jV(1) <= 1.1^jCM_0W(1) and V(2^j) >= 2^jW(2^{-j})/(CM_0) >= 2^j1.1^{-j}W(1)/(CM_0). So (2/1.21)^j <= (CM_0)^2, j <= C log(CM_0). Hence there is j_1 <= C log(CM_0)+1 such that V(2^j) < N_02^j for some 0 <= j <= j_1, or W(2^{-j}) < N_02^{-j} for some 0 <= j <= j_1.
(2) In the first case put l = 2^j. S_l has < N_0 components, of total length < N_0l <= Q: S is as claimed. By S2 lW(1/l) <= CM_0V(l) <= CM_0N_0l, so W(1/l) <= CM_0N_0. As long as W(h) >= N_0h, h = 2^i/l, we have N_02^i/l <= W(h) <= 1.1^iCM_0N_0, that is (2/1.1)^i <= CM_0l. So W(h) < N_0h for some h <= (CM_0)^C, and Sigma lies in < N_0 intervals of total length < N_0Th. The second case is the same with S and Sigma exchanged. QED

## Theorem A from S1, S2, S4, S5 and the published reduction theorem (S6 is not needed) — PROVED modulo S4, level 2

*Used form of S4:* for N = |S_h|/h >= C all h-clusters K of length <= 20h, except some of total length <= 4|S_h|N^{-eta}, have content(K) <= C|S n K||Sigma_a|N^{1-c_7}+C(log T)^4N^{3eta}, a = C(log T)^6N^{3eta}/h, 12 eta < 1/10; and the same with S, Sigma exchanged.
Let P(R) be the class of pairs S' in S, Sigma' in Sigma (S,Sigma as in Theorem A) with S' in <= e^R intervals of length <= e^R, Sigma' in <= e^R intervals of length <= Te^R. The pair itself is in P(R_0), R_0 = (2/5)log T+1.
**Claim.** For R_1(eps) <= R <= R_0, 0 < e <= 1 and (S',Sigma') in P(R): at a cost <= eT+T^{1/2} one reaches a pair in P(R'), R' = C log(R/e).
*Proof.* Put M_0 = (C/e)R log(R+2), N_0 = ((C/e)log(R+2))^{C}. As long as S2 (with M_0) fails for some l, make a step of the proof of S2 (its proof uses only |S_l| <= e^R(e^R+l) and the like, so it works in P(R)). If S2 holds and (H) fails for S at a scale h in [e^{-R},e^R], then N = |S_h|/h >= N_0, and the good clusters of S4 of length <= 20h have total length >= |S_h|/20-4|S_h|N^{-eta} >= |S_h|/40; so there are >= N/800 of them. *The enlarged sets do not grow:* Sigma' in Sigma gives |Sigma'_a| <= |Sigma_a| <= T+2aT^{2/5} <= 2T, since Sigma has <= T^{2/5} components and a <= T^{2/5+1/10}. So the removal of any family of good clusters costs <= CN^{-c_7} N T max|S' n K|+T^{1/4}, that is S1 with rho = CN_0^{-c_7}, c_1 = 1/800, D_1 = T^{1/4}. A step of S1 removes >= N/1600 clusters, each of length >= h, so |S'_h| is multiplied by a factor <= 1-1/1600. The same for Sigma'. All steps together are <= CR^2 (each quantity |S_h|, N_S(l), ... is between two bounds of ratio e^{CR} and never increases). S1 for the four kinds of steps separately (they may be mixed, only the disjointness of the removed sets is used) gives the cost <= C(N_0^{-c_7}+R/M_0)log(R+2)T+CR^3+CR^2T^{1/4} <= eT+T^{1/2}. At the end S2 and (H) hold and S5 gives P(R'), R' = C log(M_0N_0). QED
*End of the proof.* Apply the Claim with e_j = eps R_j^{-1/2}, R_{j+1} = C log(R_j/e_j) <= C_eps log R_j, until R_j <= R_*(eps) (then stop). The R_j decrease faster than geometrically, so sum e_j <= C eps R_*^{-1/2} <= eps, and the number of rounds is <= log log T; the errors are o(T). So E(S,Sigma) <= E(S',Sigma')+2eps T for T >= T_0(eps), where S' lies in <= e^{R_*} intervals of length <= e^{R_*}. If |S'| <= eps use (N); otherwise the published theorem "reductions", (i), with the roles exchanged and K = e^{R_*}/eps, gives E(S',Sigma') <= (pi+eps)T+C(eps) under (FC). QED

## S4: what is easy, and where the difficulty lies
Let N = |S_h|/h, blocks = h-clusters, all distances >= h. (a) If all blocks have length <= N^{1-c}h, the plain balance (gain <= pi max|I| per unit length on Sigma_a, cost >= c h per unit length on the ties) gives noise measure <= CN^{1-c}|Sigma_a| and S4 follows. (b) There are <= N^{c} blocks longer than N^{1-c}h, and all but <= N^{1-eta} h-clusters have distance >= N^{1-c-eta}h from them; joining long blocks at smaller distances absorbs <= N^{1-eta} clusters. After this the noise of the long blocks alone has measure <= CN^{c+eta}|Sigma_a|, the shorter blocks have slopes <= N^{1-c}h, and the plain balance gives N^{1+eta}: a loss of N^{eta} instead of a gain. So a gain in the noise of the long blocks is needed; this is the purpose of the factor e^{-c Theta} in S3.
(c) *A weaker S4 is enough for Theorem A* (own remark): it suffices that, for N >= N_0(R) with log N_0 = R^{1/2}, a fixed fraction (1/100 of |S_h|) of the h-clusters of length <= 20h satisfies content(K) <= rho N T|S n K|+(log T)^C N^{1/10} with rho <= (log log N)^{-2}. Then rho log(R+2)/c_1 <= C/log R, and R' = C log(M_0N_0) <= CR^{1/2} still decreases to a constant. So no power N^{-c_7} is needed.
(d) *Why typical clusters should be good (heuristic, not a proof):* sum over h-clusters K of #{k : some block of length >= 2^kh lies at distance <= 2^kh from K} is <= sum_I 8|I|/h <= 8N. So all but a small fraction of the short clusters have only boundedly many scales 2^kh at which a long block is near. At all other scales the noise that comes from longer blocks has to be passed on to much shorter ones, whose own slopes are small, and a fixed proportion of it is lost.

## S3: the pointwise inequalities — PROVED; the accounting (I1) — only in the limit form
*Set-up.* f in L^2(S), int_{R\Sigma}|f^|^2 = 1; blocks I_p (centres c_p), P of them, F_p(z) = e^{2 pi i c_p z}f_p^(z), of exponential type pi|I_p|; lambda_0 = Cl^2, rho = Cl/h, a >= 20 rho; a_p := (log|F_p|-lambda_0)^+ on R (compact support). P_eta = Poisson averages, K[u](x) := average over the circle z = x+rho e^{i phi} of P_{|Im z|}[u](Re z) (convolution with a symmetric probability kernel).
**(O)** a_p <= K[a_p]+2|I_p|rho on R. *Proof.* log|F_p| is subharmonic, and log|F_p(x+iy)| <= P_{|y|}[log|F_p|](x)+pi|I_p||y|, because F_p e^{+-i pi|I_p|z} is in H^2 of the half-planes. The mean of |sin phi| is 2/pi. QED
**(T)** There is a set Exc with |Exc| <= e^{-l} such that for x not in Sigma_a u Exc and every p, with one of the two cuts c at distance h/2 from I_p,
 a_p(x) <= mean over phi of max_q (P_eta[a_q](x+rho cos phi)-pi d(c,I_q)eta)^+, eta = rho|sin phi|,
where q runs over the blocks on the left of c for Im z > 0 and on the right of c for Im z < 0.
*Proof.* f_p^ = L_{c+}-L_{c-}, L_c = sum of the f_q^ with I_q left of c; R_c = f^-L_c. In the upper half-plane e^{2 pi i c z}L_c, in the lower one -e^{2 pi i c z}R_c; the jump on R is j = e^{2 pi i c x}f^. With J in R\Sigma an interval of length 10 rho around x, subtract the Cauchy integral of j1_J: the result is holomorphic in |z-x| < 2 rho, and |Cauchy integral| <= (4 pi|Im z|)^{-1/2}. The boundary values of the Cauchy integrals have total L^2 norm <= C P^{1/2}, so they are <= e^{lambda_0/2} off Exc. The mean value inequality for log| | and |F_q(z)e^{2 pi i(c-c_q)z}| <= exp(lambda_0+P_eta[a_q]-2 pi d(c,I_q)eta) give the claim with 2 pi in place of pi and an additional error C log(P+1). Since d >= h/2 and rho h = Cl, the error is absorbed by half of the last term, after lambda_0 has been raised by C log(P+1). QED
*Consequence (plain balance, PROVED).* With M = max a_p, integration of (T) and (O) over R (int K[u] = int u) gives |{M > 0}| <= C(1+beta/h)(|Sigma_a|+1), beta = max|I_p|; hence by (N) for the pair (S n I, Sigma_a u Exc u {M > 0}): for every block I
 **log(int_I|f|^2 / int_{R\Sigma}|f^|^2) <= C|S n I|(|Sigma_a|+1)(1+beta/h)+Cl^2, a = Cl/h.** (S3_0)
This is S3 without the factor e^{-c Theta}.
*Details for (S3_0).* (1) (T) holds for every radius rho' in [rho/8,rho] with the same constants; averaging over rho' gives M(x) <= CP_eta[M](x) for eta in [rho/2,rho], x not in D_* := Sigma_a u Exc. (2) Integrate: int_{D_*}(M-K[M]) <= 2 beta rho|D_*| by (O), int_{R\D_*}(M-K[M]) <= -int_{R\D_*} mean_phi min(P_eta[M],(pi/2)h eta), and the sum is 0. By translation invariance the last integral is >= c h rho |{M >= C h rho}\D_*|-C h rho|D_*|. So |{M >= Cl}| <= C(1+beta/h)|D_*|. (3) *Tails:* with a smooth cut-off chi_p (= 1 on I_p, = 0 on the other blocks, with T derivatives controlled on the scale h) f_p^ = f^ * chi_p^, so int |f_p^|^2 <= C over the points with distance >= CT/h from Sigma; the remaining set has a measure whose logarithm is <= Cl. So the L^2 norm of f_p^ off W = D_* u {M >= Cl} is <= e^{Cl^2}, and (N) for (S n I_p,W) gives (S3_0).
*Consequence for S4 (PROVED):* **if no h-cluster is longer than rho|S_h|, then every h-cluster K satisfies content(K) <= C(rho N+1)|S n K||Sigma_a|+C l^2.** In particular S4 holds when all h-clusters have length <= N^{1-c}h. So in S4 only the case of at most 1/rho "giant" clusters of length > rho|S_h| next to many short ones is left (see Proposition 3).

## S6 (cleaning) — PROVED, level 2 (not needed for Theorem A)

*Statement.* |S| = 1, S has <= T^{2/5} components with gaps >= T^{-2/5}; Sigma (|Sigma| <= T) lies in N intervals of length <= QT, Q >= 1; 0 < c, e' < 1. For T >= T_0(N,Q,c,e') there is S' in S with E(S,Sigma) <= E(S',Sigma)+e'T+C log^2 T and |S'_h| <= 1+2c for all h <= h_0 := e'c/(C(2+C/c)^NQ).
*Proof.* (1) *Join intervals.* X := C_3/c. As long as two of the intervals that contain Sigma have a distance < X times the length of the longest one, replace them by their hull. This happens < N times and multiplies the largest length by <= 2+X each time. We get N' <= N intervals J_1,...,J_{N'} of length <= b := (2+X)^NQT with mutual distances >= Xb.
(2) f extremal, delta its leak, normalized to delta = 1; F := (f^1_Sigma)^ (inverse transform), so F = f+O(1) in L^2, int_{R\S}|F|^2 <= 1; F = sum F_j, spectrum of F_j in J_j. Use (O), (T) with the roles exchanged (blocks J_j, smallest distance Xb, set S in place of Sigma): a_j := (log|F_j|-lambda_0)^+, lambda_0 = C log^2 T, M := max a_j, step r in [C log T/b, h_0]; Exc has measure <= T^{-1}; D := S_{20r_0} u Exc with r_0 = C log T/T has |D| <= 1+T^{-1/2}. (For steps r > r_0 use (T) only at points with distance >= 20r from S, otherwise with r_0.)
 *Noise:* the plain balance with r = r_0 (gain <= 2br_0 on D, cost >= cXbr_0 on the rest of {M >= C log T}) gives |{M >= C log T}\D| <= (C/X)|D| <= c/2. (*)
(3) *Points near high values.* Let H := {x in S : M(x) >= e'T/4} and h <= h_0. I claim |H_h| <= 1+2c. Put K = K_h, the averages for circles of radius in [h/2,h]. By (O) M <= K[M]+2bh everywhere. If x in H, then K[M](x) >= e'T/4-2bh >= e'T/8, and by the Harnack inequality for Poisson averages P_h[M](y) >= c_4e'T for |y-x| <= h. Let Y := {y : M(y) < C log T} n H_h, outside D. int(M-K[M]) = 0, and M-K[M] <= 2bh on D u {M >= C log T}, a set of measure <= 2 by (*); on Y M-K[M] <= C log T-c_4'e'T <= -c_5e'T; elsewhere M-K[M] <= C log T, but there we need that the set is not too large: replace M by (M-C log T)^+, for which (O) still holds and which vanishes there; then M-K[M] <= 0 there. So c_5e'T|Y| <= 4bh, |Y| <= Cbh/(e'T) = C(2+X)^NQh/e' <= c/2. Hence |H_h| <= |D|+|{M >= C log T}\D|+|Y| <= 1+T^{-1/2}+c < 1+2c.
(4) S' := H. On S\H |F| <= N e^{lambda_0+e'T/4}, so int_{S\H}|f|^2 <= 2int_{S\H}|F|^2+2 <= e^{(e'/2)T+C log^2T}, and Lemma R gives E(S,Sigma) <= E(S',Sigma)+e'T+C log^2 T. QED

## S4 again: a sufficient weak form, reduced to (I1) by a pigeonhole argument (added later, level 2)

**Proposition 3.** Assume (I1) for one k (short blocks against long ones). Let N = |S_h|/h >= C, rho = (log N)^{-1/7}. Then all h-clusters K of length <= 20h, except some of total length <= C rho|S_h|, satisfy content(K) <= C rho N|S n K||Sigma_a|+C l^2, a = Cl/h.
**This is enough for Theorem A:** in the proof of the Claim take log N_0 = (C log(R+2)/e)^7; S1 is then used with rho_1 = C(log N_0)^{-1/7} and costs C(log N_0)^{-1/7}log(R+2)T <= (e/4)T, and R' = C log(M_0N_0) <= C(log R/e)^7 still decreases to a constant R_*(eps). (Exceptional clusters of total length C rho|S_h| <= |S_h|/40 are allowed there.)
*Proof of Proposition 3.* V := |S_h|. (1) *A window without clusters.* The lengths between 20h and rho^2V contain >= c log N/log(1/rho) disjoint windows [u,v), v = C_1rho^{-4}u. The h-clusters have total length V, so in one window they have total length <= C(log(1/rho)/log N)V <= rho^6V. Call blocks of length < u short, the others long; there are <= rho^6V/u medium ones (length in [u,v)).
(2) *Joining long blocks.* For s_j >= v let t_js_j := rho s_j 2^{-(j-j_v)/8}, for u <= s_j < v let t_js_j := rho v = C_1rho^{-3}u, and t_is_i := h for the short classes. As long as two blocks of length >= s_j (s_j >= u) have a distance < t_js_j, join them (with everything between them). A join whose shorter partner is medium lowers the number of medium blocks: there are <= rho^6V/u such joins, and they add <= rho^6(V/u)C_1rho^{-3}u <= rho V. The other joins add <= sum_j rho 2^{-(j-j_v)/8} x (final total length) <= C rho V (argument of Lemma 3). So all blocks have total length <= 2V, and all short h-clusters except some of total length <= C rho V are still blocks.
(3) *Accounting.* The plain balance gives sum_{i>=j}nu_i <= CV|Sigma_a|/(t_js_j), so d_j <= |Sigma_a|(1+CV/(t_js_j)) for s_j >= u. (I1) with s_k = u:
 h sum_{short}nu_i <= C|Sigma_a| sum_{s_j >= u}(s_ju)^{1/2}(1+V/(t_js_j)) <= C|Sigma_a|[(Vu)^{1/2}+V(u/v)^{1/2}/rho] <= C rho V|Sigma_a|,
since u <= rho^2V and v/u = C_1rho^{-4}. The long ties have measure <= CV|Sigma_a|/(rho v) <= rho N|Sigma_a|. So the noise has measure <= C rho N|Sigma_a|, and (N) for the pair (S n K, Sigma_a u noise) gives the claim as in (S3_0). QED
So the case of giant clusters, and with it Theorem A, now depends only on (I1) for one k, with long-long distances >= C_1rho^{-3}u, much larger than the length u of the short blocks.

## Status of part 2 (level 2)

*Proved (own proofs):* Lemma R, Lemmas W, C; S1; S2 with M_0 = (C/eps)R log(R+2); S5; S6; the inequalities (O), (T) and the plain flux bound (S3_0) (S3 without the factor e^{-c Theta}); S4 when no h-cluster is longer than N^{1-c}h; Theorem A from S1, S2, S4, S5 and the published reduction theorem; Proposition 3: (I1) for one k implies a weak form of S4 that is enough for Theorem A.
*Shorter way than the list:* the published theorem "reductions", (i), needs only one compact set and allows any second set, so S6 is not needed. S3 with its factor e^{-c Theta} is not needed either, if (I1) is known. S4 does not give (V') directly, because it treats only one scale h; (V') is not needed any more.
*Not proved: exactly one inequality,* the accounting (I1):
 sum_{i<k} t_is_i nu_i <= C sum_{j>=k}(s_js_k)^{1/2}d_j
(noise of the short blocks <= their own slopes on the set D_k plus the leakage from the long blocks). For Theorem A it is needed only for one k, with long-long distances >= C rho^{-3}s_k. *The argument in the limit form* (step rho -> 0, exact ties; heuristic): where the short blocks take part in the tie, |d/dx|y <= min(pi s_k, K-h), y = maximum over the short blocks, K = leakage of the lead of the long blocks; a long block of class j leads by at most C s_j x (exit time of the set of measure d_j), so K > lambda only on a set of measure <= C(s_j/lambda)^{1/2}d_j; integrate min(s_k,K).
 *What is missing for a proof:* (1) the discretization: (T) has an additive error C log P in every step, so its step has to be >= Cl/h, while the lead of the long blocks can be controlled only with steps Cl/(t_js_j); between these two scales the long blocks may lead slightly on a set whose measure I cannot bound; (2) the weak-type estimate for K for a general set in place of an interval (I have it only for intervals and for well separated intervals).
*Consequences of this one gap:* S3 (factor e^{-c Theta}) and S4 (giant clusters) are NOT PROVED; Theorem A is PROVED modulo (I1). I have no counterexample to S3, S4 or (I1). I did not see how S4 with the power N^{-c_7} and exceptional set N^{-eta} follows from S3; the weak form in Proposition 3 avoids this. No numerical computations were made.
Finished: 31 December 2026, 01:31 Pacific.
