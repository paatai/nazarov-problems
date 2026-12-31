Curated by Paata Ivanisvili

# N131: hostile audit of THICKENING_FINAL_A, MULTIPLIER_FINAL_D, ANY_PARTNER_FINAL_D, FAR_UNION_FINAL_D and NEAR_MIRRORS_FINAL_A

Frozen texts: `n131_night_audit_version/` (all checksums of MD5.txt verified): [Th] THICKENING dd94552d..., [M] MULTIPLIER 2c5d72e4..., [AP] ANY_PARTNER cfa1ab89..., [FU] FAR_UNION 3d145894..., [NM] NEAR_MIRRORS dac6f6df... . Quoted audited texts: [B] BOUND_FINAL_D, [C] FAR_CONTENTS_FINAL_D, [P] POINT_REFLECTION_FINAL_A, [W] weighted_reflection. No other report on these texts was read.
Hostile auditor, 30 December 2026, started 18:20 PT. Finished 18:41 PT. Status: FINAL.

## 0. Verdict table

| Statement | Verdict |
|---|---|
| [Th] formula (1), Lemma (constant K_0 = 2(1+sqrt 2)^2/pi), Remarks | **VALID** |
| [M] Theorem 1 (function R, heights beta = gamma J(c,b), overlapping zones, uniformity in x and t); Remarks | **VALID** (wording: M4) |
| [M] Corollary 2 | **VALID** |
| [M] Lemma 3 | **VALID WITH FIXES** (M1: one step missing, the passage S -> S_{s'}) |
| [M] Corollary 4 | **VALID WITH FIXES** (M2: uniformity near the end points of K) |
| [M] Section 3 (table, numerical, not used) | heading **FALSE**, in the safe direction (M3: b was restricted to b <= c+p+8) |
| [AP] Lemma 1 | **VALID** (superseded by [Th]) |
| [AP] Theorem 2 (removal of a part of T that is not a union of components) | **VALID WITH FIXES** (AP1: reference for a_0 <= C|S_0|; AP2: one sentence) |
| [AP] Theorem 3, Corollary 4 | **VALID** (with AP2) |
| [FU] Lemmas 1, 2, 3 | **VALID** |
| [FU] Theorems A, A', B (all numbers), Corollary; "good" with h -> 0+ | **VALID** (cosmetic: FU1) |
| [NM] Theorem J++, Corollaries 1, 2, Sections 2, 3 | **VALID** |

No gap that affects a theorem. The exact text of every fix is in Section 6.

## 1. [Th] THICKENING_FINAL_A

| Step | What I checked | Result |
|---|---|---|
| (1) | X_T-1 off T and -1 on T is the boundary function g of Re X_T-1 = P[g] ([B], Section 3), g in L^1 (singularities abs(x-e)^{-1/2}, O(x^{-2}) at infinity); the integral of d/dy P[u] over a line is 0 for y > 0, and it is the integral of g | correct; also checked numerically for 1-4 components (12 digits) |
| Riesz measure | Laplacian of u = 2X dx, so the measure is X dx/pi | correct |
| (2) at a point z off T | z lies in the support of the measure, but u is continuous, so the potential is finite at z and the Riesz-Jensen formula holds with u(z) = 0 | correct |
| Poisson integral | for a subharmonic u >= 0: u(xi) <= ((r+d)/(r-d)) M_z(r) if abs(xi-z) <= d | correct |
| exchange of the integrals | X-1 >= 0, log^+ >= 0 (Tonelli); int log^+(r/abs(s)) ds = 2r; the bracket is <= 2r(abs(N)+abs(T)), abs(N) is finite | correct |
| constant | (rho+1)rho/(rho-1) is minimal at rho = 1+sqrt 2, value (1+sqrt 2)^2; K_0 = 3.71049, K_0/2 = 1.85525 < 1.856 | correct |
| second claim | P+[-d,d] lies in T and N; 1+K_0d/(v-K_0d) = v/(v-K_0d) | correct |
| Remarks (1), (3) | (1) uses [AP] (removal of {u_T < v}); (3): minimum of Hv+1.856a_0 gamma/(v-1.856gamma) is 1.856H gamma+2(1.856 a_0H gamma)^{1/2} | correct |

Test: 4000 random sets (1-8 components), three levels v, three values of d: largest value of abs(N)(v-K_0d)/(d abs(T)) is 0.08 (the text found 0.16); allowed 3.71. **VALID.**

## 2. [M] MULTIPLIER_FINAL_D

**(a) one obstacle.** With the branch R -> 1 at infinity in the upper half-plane: every passage of a zero from the right to the left gives the factor i, of a pole the factor -i. So R > 0 for abs(x) > b, R = i*abs(R) on (c,b), R > 0 on (-c,c), R = -i*abs(R) on (-b,-c), as stated (checked numerically). Phi' = -i gamma R gives d_x v_C = gamma Im R, d_y v_C = gamma Re R >= 0 on the axis. Hence v_C(b) = 0, v_C = -gamma int_x^b on (c,b), v_C = -gamma J = -beta on [-c,c], and v_C(-b) = -beta+gamma J = 0: the height is beta = gamma J(c,b).
Subharmonic: the Laplacian on the axis is 2 d_y v_C(x+i0) dx >= 0, with integrable singularities at +-c and no point masses, because v_C is continuous. R = 1+O(w^{-2}) gives v_C = gamma abs(Im z)+O(1), so the type is exactly gamma and v_C = gamma abs(Im z)-P[psi_i]. All correct. J = b(K-E) and both asymptotics are correct.

**(b) several obstacles, zones that overlap S_0 or each other.** v = gamma u_{S_1}-E^{S_1}psi uses psi only on R minus int S_1, whatever the zones meet. V_0-v is subharmonic in D, bounded above by max psi (V_0 <= gamma abs(Im z) <= gamma u_{S_1}) and has boundary values 0, so V_0 <= v in the whole plane, with equality on R minus int S_1; this gives the mean value inequality for v there. On C_j v = -psi <= -beta_j, since psi is a sum of nonnegative functions. Overlaps do no harm. Correct.

**(c) multiplier, uniformity.** Step 3 of [C] needs only: V subharmonic, V(0) = 0, V <= gamma abs(Im z)+const, and a modulus of continuity. The modulus of v-gamma abs(Im z) = P[v|_R] does not depend on x, so C_delta does not depend on x in R, nor on t >= 1 (the factor (sin(bz)/(bz))^5 has b >= pi(g-gamma)/5 for t >= 1). g/2 < eps gives frequencies in tT_eps. The sums over R minus S and over the C_i give exp(2 pi t(-v(x)+2 delta)). Correct.

**Theorem 1: VALID.** Two remarks on the wording. (i) A_x(S_0,T_eps) is only defined by inequalities; read: if A_x(S_0,T_eps) <= B(x) uniformly on compact subsets of int S_1, then A_x(S,T) <= B(x)+E psi-gamma u_{S_1}(x) uniformly on compact subsets. (ii) The intervals I_i may overlap; nothing changes. Remark (1) is correct: for #T = 1 and b_i -> c_i, (1+gamma/abs(T))abs(T)u-gamma u = abs(T)u (gamma -> infinity cancels exactly). Remarks (2), (3) are correct ((3): v >= V_0 everywhere).

**Corollary 2: VALID.** For N empty A_x(K,T') <= abs(T')u_K(x) for every finite union T' (Theorem P of [P] with the mirrors (y+x)/2). For N not empty Theorem J++ of [NM] with F empty, l = 0, distance 1/3: (a) for abs(x) <= 1/6 with x_1 = x, (b) with x_1 = +-1/6 for abs(x) > 1/6. abs(T_eps) <= abs(T)+2 eps #T.

**Lemma 3: VALID WITH FIXES (M1).** The mirror 1/2 is right-admissible: a point z of S in (1/2,3/2] has 1-z in [-1/2,1/2). But the step from "A_{1-y}(S,T) <= B" to a bound for p_{s',1-y}(e) with s' > 0 is missing. It is (1.5) of [W].

**Corollary 4: VALID WITH FIXES (M2).** The compactness argument at the end points of K does not work as written: the b_i that are good at x may tend to c_i or to infinity for x -> +-1/2. The end points are harmless for another reason.

**Section 3, table: the heading is not correct (M3), in the safe direction.** "with the best b for every x" is wrong: the values belong to b <= c+p+8 (this is the grid in code_D/mtest5.py; with this restriction I reproduce the table). With a free choice of b the test (2.1) allows many more components. Own values for N empty (content = B^+ for the hulls 1 and sigma; double precision, illustration only):

| | sigma = .01 | .05 | .1 | .2 | .3 | .45 |
|---|---|---|---|---|---|---|
| p = .35 | 209 | 60 | 41 | 33 | 30 | 29 |
| p = .5 | 1800 | 330 | 200 | 149 | 141 | 148 |
| p = 1, 2, 5 | > 30 000 in all columns (the best b is of the order 10^4 to 10^5) | | | | | |

The table is no part of a proof.

**Section 4** is a correct reading of (1.2) ("cost" has to include (1/2)abs(S_0)(abs(T_eps)-abs(T))).

## 3. [AP] ANY_PARTNER_FINAL_D

| Step | What I checked | Result |
|---|---|---|
| Lemma 1 | covering: at most 8 of the W_i^+ and 2 of the W_i contain a point (text: 9, 3); Jensen with 2X dx; area means: 144/36 = 4; average over z: int min(2s,k)k^{-1} ds/s = 1+log(24 gamma/k); L_i <= k+3; sum (k+3)2^{-k} = 8; C_1 = 2934 | correct; superseded by [Th] |
| Theorem 2, scaling | the statement is invariant under S -> mu S, T -> T/mu; H >= 1 is not needed | correct |
| T', T_b | P is a finite union of closed intervals and points (u_T is real analytic in int T); T' and T_b are finite unions up to finitely many points | correct |
| removal of T_b | see below | correct |
| multiplier for (S,T') | heights beta_i >= beta_i abs(T'); universal bounds are used for the partner T' | correct |
| choice of v | 300 gamma <= v is gamma <= C_1a_0/(9*10^4 H); v <= 1 needs a_0 <= C abs(S_0) | correct, reference missing (AP1) |
| Theorem 3 (i)-(iv) | beta = zeta sigma/2 (1+o(1)); J(sigma/2,1/sigma) = (2 log(1/sigma)+O(1))/sigma; psi/beta -> 1/2 off (m-d,m+d); exit density of the hull bounded there (larger domain, larger harmonic measure of a set outside of the hull); zeta/4 < 1/2 iff p > h_0/3 | correct |
| Theorem 3, good | S+[-h,h]: a_0(h) = A*_+(S_0+[-h,h]) -> A*_+(S_0), all other quantities are continuous in h for fixed sigma | correct |
| end points | (2.1) is uniform only on compact subsets of int S_0; near the end points A_x(S,T) <= abs(hull T)u_S(x) is small for fixed T, so A(S,T) <= the supremum | correct (AP2, one sentence) |

**Removal of a part of T that is not a union of components (the point of the task).** Let T = T' + T_b up to finitely many points. The splitting F = F'+F_b is made by the indicator of tT_b on the Fourier side, so F' is in PW_{tT'} exactly; no smooth cut-off and no gap is needed. The bound for ||F_b||_2 comes from f = F1_S: F^-f^ has the norm <= 1, hence int over R minus tT of abs(f^)^2 is <= 1, and abs(f^(t xi))^2 <= C exp(2 pi t(Hv+eps)) for xi in T_b by (F3) for the *whole* T. So ||F_b||_2^2 <= 2+C t exp(2 pi t(Hv+eps)). Only the pointwise bound on T_b is used, not that T_b consists of components. **VALID.**

## 4. [FU] FAR_UNION_FINAL_D

**Lemma 1: VALID.** Order of the estimates: (i) removal of {u_T < v} costs Hv (Section 3); (ii) Theorem 1 of [M] for the partner P = {u_T >= v} with S_1 = S_0; the content of G for this partner is <= beta abs(P) <= beta; (iii) v_1 >= V_0 in the *whole* plane and V_0 = -psi on R give E psi-gamma u_{S_0} <= psi(x) at every x in S_0 (this is stronger than the use of the exit expectation in [AP], and it is correct: (b) of [M] proves V_0 <= v also inside S_0); (iv) psi(x) <= gamma b log(2b/r) for abs(x-m) = r, decreasing in r, so r_0 = dist(m,S_0) may be used; psi = 0 if r_0 >= b, in particular if r_0 >= 2b; (v) [Th] with d = gamma/2 and K_0/2 < 1.856. The minimum over v is at v-1.856 gamma = (0.928 abs(S_0) gamma/H)^{1/2}; sum = (3.712 abs(S_0)H gamma)^{1/2}+1.856H gamma. If P is empty, A_x(S,T) <= Hv is smaller.
**Lemma 2: VALID** (derivatives checked). **Lemma 3: VALID** (checked with 80 digits for c/b between 10^{-22} and 10^{-2}: J/b-log(4b/c)+1.001 lies in [.00085,.001]).

**Theorems A, A', B: all numbers** (30 digits; left value computed, right value of the text):

| | A (p = 4) | A' (p = 2) | B (p = 10) |
|---|---|---|---|
| zeta or 1+1/p | 1.11804 <= 1.1181 | 1.22474 <= 1.2248 | 1.1 |
| L_2 | 9.77796 >= 9.77 | 7.98620 >= 7.986 | 10.4711 >= 10.47 |
| gamma H/sigma^2 | 5.718e-5 <= 5.73e-5 | 3.0672e-4 <= 3.07e-4 | 5.2526e-5 <= 5.26e-5 |
| 2nd and 3rd term of (1.1) | .01459+.00011 <= .0146+.0002 | .03376+.00057 <= .0338+.0006 | .01407 <= .0141 |
| lambda or ratio | .81882 <= .8190 | .73975 <= .7398 | .8778 |
| beta lambda/sigma | .45784 <= .4579 | .46235 <= .4625 | .48278 <= .4829 |
| coefficient of sigma on S_0 | .4727 <= .473 | .4969 | .497 |
| on the far part | 8*.05902 = .4722 <= .473 | 4*.11238 = .4495 <= .45 | 8*.05 = .4 |

Monotonicity in p: L_1, N, q, zeta decrease, L_2 increases; q(p) in B increases, since its numerator grows like 1/p and its denominator like 1/(p+2), and the denominator is larger. In ell = log(1/sigma): (L_1+ell)/(L_2+2 ell) lies between L_1/L_2 and 1/2; in B the bound increases with ell, so ell = 11.52 is the worst case. Correct. The number 21.996 in B is 21.991 (harmless: a larger denominator gives a weaker claim).
Scan of (1.1) with exact J for p up to 10^8 and sigma down to 10^{-16}: largest coefficient .466 (A), .471 (A'), .491 (B); all < .5.

**"Good" with the thickening h -> 0+.** To show A*_+(S) <= abs(S)/2 one has to bound A(S_h,T) for S_h = S+[-h,h], h > 0 small, for all T with *one* bound. This works because (1.1) does not contain T: apply Lemma 1 to S_h with S_{0,h} = S_0+[-h,h], G_h, I_h, beta(h), H+2h (H = p+2 is exactly abs(hull S) if sigma = 1, so H has to be enlarged; FU1). In (1.1) goodness of S_0 is used only through A*(S_{0,h}), which tends to A*_+(S_0) <= abs(S_0)/2. In Theorem B beta(h) = (E_h/g_h)A*_+(G_h), and A*_+(G_h) <= A*(G+[-2h,2h]) -> A*_+(G). All other quantities are continuous in h for fixed sigma, p, and the inequalities have a strict margin (.5-.473, .5-.4969, .5-.497). So A*_+(S) <= abs(S)/2. Correct.
In the other direction A*(S_0) <= A*_+(S_0) by monotonicity. At the end points of the components of S see AP2.

**Theorems A, A', B and the Corollary: VALID.** Remark (1) of Section 4 is reproduced: with exact J, exact psi and the best b the worst coefficient (over sigma in [10^{-6},1], abs(S_0) = h_0) is .5029 for p = .94 and .4997 for p = .96. At p = 4 it is .364; so the constant 4 is far from the limit of the method.

**Direct test of (1.2).** S = [-1/2,1/2] and one interval (p = .5, sigma = .3; p = 1, sigma = .2), T with 2 or 3 components, abs(T) = 1. Exponents from the extremal problem (60 digits, t = 6, 9, 12): between .09 and .29 on K. Right side of (1.2) with the best b: .32 to .58. No contradiction (the bound is far from sharp there).

## 5. [NM] NEAR_MIRRORS_FINAL_A

| Step | What I checked | Result |
|---|---|---|
| (1.3) | b_R(u+v) <= b_R[u+h,u+1] for h <= v <= 1; v+2h >= 3h; b_L[u+v+h,u+v+1] <= B_L(u+2h); B_L(u+v+3h) <= B_L(u+2h) | correct |
| 1.2 | z in K: v-z in [v-1/2,c); z = 1/2+s with s <= v: image in K (all of N, since s <= rho <= h <= v); s > v: image -1/2-(s-v), (1.3) or a point of N | correct; both sides |
| 1.3 (i)-(iii) | v = a+s in [h,1]; v = max{h,s-a}, 0 < s-v <= a, second mirror v' = a'+u in [h,1]; v = 1 shortens the distance by 1; mirrors in a compact set, number of steps <= abs(y)+3 | correct |
| (b) | v = x+x_1 >= 2x_1 >= 1/2-x_1 = h iff x_1 >= 1/6 | correct |
| Theorem P | x_1 is an interior point of T_0 because h > 0; l is an upper semicontinuous step function with bounded support | correct |
| Corollary 1 | all of K: abs(x_1) <= 1/6 by (a), the rest by (b) with +-1/6; passage to the supremum by the equicontinuity (1.5) of [W] | correct |
| Corollary 2 | a point with g(z) > 0 has s <= h <= v, its image lies in K | correct |
| Section 2, 3 | weights of one component; (2.1) in the three cases; the row of numbers c^+(q) recomputed | correct (numbers agree) |

Random test: 80 000 mirror conditions and 14 000 steps (N and F random, rho in [0,1/2]), none violated. **VALID.**

## 6. Issues with the exact text of every fix

**M1 ([M], proof of Lemma 3; to be fixed, one step missing).** The hypothesis is on S, the reflection inequality on S_{s'}, s' > 0. *Replace the last sentence of the proof by:* "So y -> 1-y = 1/2-s is an admissible step, and by the proof of Theorem P of [P], for every sequence t -> infinity there are a subsequence and s' = s'(t) in [s_0,2s_0] with p_{s',y}(e) <= e^{o(t)} p_{s',1-y}(e), uniformly in y. If A_{1-y}(S,T) <= B uniformly, then p_{0,1-y}(e) <= C_eps e^{pi t(B+eps)}, and by (1.5) of weighted_reflection.md with s = 0, p_{s',1-y}(e) <= C_eps e^{pi t(B+eps+C s_0^{1/2})}. As p_{0,y}(e) <= p_{s',y}(e) ((1.1) there), s_0 -> 0 gives A_y(S,T) <= B, uniformly in y."

**M2 ([M], Corollary 4, the bracket; to be fixed).** For x -> +-1/2 the parameters b_i(x) may tend to c_i or to infinity, and then the constants of Theorem 1 are not uniform. *Replace the bracket by:* "[Uniformity: let eps > 0. Near the end points of K we have A_x(S,T) <= |hull T| u_S(x) <= eps by (F3). On the remaining compact part of int K finitely many choices of (b_1,...,b_n) suffice, because the right side of (2.1) is continuous in x for fixed b_i. So A_x(S,T) <= |S||T|/2 + eps uniformly on K, and by Lemma 3 on S.]"

**M3 ([M], Section 3; numerical, not used).** *Replace "with the best b for every x in K" by* "with the best b <= c+p+8 for every x in K; larger b allow much larger #T (N empty, p = .5, sigma = .1: 200 instead of 28; p >= 1: more than 30 000 for all sigma of the table)". *And add:* "For N empty the hulls 1 and sigma are used in B^+."

**M4 ([M], Theorem 1; wording).** *Add after (1.2):* "that is: if A_y(S_0,T_eps) <= B(y) uniformly on a compact set Q in int S_1, then A_y(S,T) <= B(y)+E^{S_1}_y psi-gamma u_{S_1}(y) uniformly on Q."

**AP1 ([AP], proof of Theorem 2; reference missing).** "a_0 <= |S_0|" is not proved in the quoted texts. *Replace "a_0 <= |S_0| <= H" by:* "a_0 <= C_3|S_0| <= C_3H with an absolute constant C_3 (Nazarov's inequality; C_3 = 4 log 2/pi < 1 by the constant 8 log 2 of the paper abn-constant; C_3 = 1/2 if S_0 is good)". The rest does not change (v^2 <= C_1C_3 gamma, gamma <= c_1C_3).

**AP2 ([AP], after (2.1); one sentence).** *Add:* "For fixed T and eps > 0 the bound (2.1)+eps holds uniformly on all of S_0, because near the end points A_x(S,T) <= |hull T| u_S(x) <= eps |T|." This is used when A(S,T) is estimated by the supremum over S (Theorem 3, and Theorems A, A', B of [FU]).

**FU1 ([FU], Sections 2, 3, 5; cosmetic).** For S+[-h,h] read H+2h in place of H, p-2h in place of p, hulls longer by 2h. In Section 3 read 21.991 in place of 21.996.

## 7. The question of the sheet; novelty; what was not checked

**(1) The question.** The texts do not decide whether C(S,Sigma) <= C(eps) exp((pi+eps)|S||Sigma|) for all pairs. They give new classes of sets S for which A(S,T) <= |S||T|/2 holds for *every* finite union T, without restriction on the number of components, gaps or hull of T: Theorem 3 and Corollary 4 of [AP] (short intervals at a distance > 1/3 of the hull), Theorems A, A' of [FU] (intervals of comparable length at a distance >= 4, or 2, hulls) and Theorem B (two good sets at a distance >= 10 hulls). [M] alone depends on #T; [Th] removes this dependence.
Still open: components of S at a distance below about one hull from each other (between 1/3 and about 1 only short intervals are covered by [AP]), several far groups at the same time if their contents are not small, and the passage from finite unions with fixed shape to uniform constants (question (B) of the sheet).
A consequence that is worth stating: let S be not good, but all finite unions with fewer components be good, and let S = S_0 u G be separated by a gap >= 10h_0, h_0 = |hull S_0| >= |hull G|. Then |G| < 10^{-5}h_0 or |G| > 8|S_0|.

**(2) Novelty and credit.** The tools are known (subharmonic multipliers with Hoermander's estimate, Jensen's formula, the elliptic integrals of a two-point obstacle); the use for a removal of a part of S at the price "exit expectation minus gamma u" and the thickening lemma seem to be new. In a short search (30 December 2026) I found no other work on the exponent for pairs of finite unions. Neighbours: preprints of 2026 on the eigenvalues of localization operators for finite unions of intervals (number of eigenvalues in the plunge region, arXiv 2603.23832, 2607.23016; eigenvalues before the plunge region for two intervals, 2603.07407); they do not give the exponent of the first eigenvalue for unions.

**(3) Not checked.** [B], [C], [P], weighted_reflection.md, limit_theorem.md (quoted as audited; I read the parts that are used: Lemma 4, Corollary 2, Lemma 5 of [B]; Step 3 of [C]; Theorem P; (1.1)-(1.5) of [W]). The programs of the constructors (except the grid of mtest5.py). The other texts of the folder.
