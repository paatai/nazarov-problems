Curated by Paata Ivanisvili

# Hostile audit: N131, CLOSING_GAPS_FINAL_A (Lemma G, Corollary G1, Lemma E) and SUP_ARGUMENT_FINAL_A (Lemma 1, Theorem R1)

Audited files (md5 checked): CLOSING_GAPS_FINAL_A.md e1208ae17b4350ad155d65e8ca46648e; SUP_ARGUMENT_FINAL_A.md 23279b9a9db921e2bf8660af07bf9c83. 30 December 2026, 14:06-14:42 PT. Programs: folder n131_A5_audit_code.

## Verdict

| Statement | Verdict | Reason in one line |
|---|---|---|
| Lemma G (closing gaps) | VALID | elementary, every step checked; own independent proof; tested |
| Corollary G1 | VALID | special cases of Lemma G |
| Lemma E (a), (b), (c) | VALID | relative to Theorem W; the proof of (b) gives (2.1) for bounds of any size |
| Lemma 1 (homogeneity in theta) | VALID WITH FIXES | S1: one sentence in (B1) |
| Theorem R1 (theta-argument) | VALID WITH FIXES | S2: "b <= 1/2-c_0" in (G4). No circular use, order of constants correct, step (e) takes the pair from the right set |

**Condition for Lemma 1 and Theorem R1:** two quoted statements are in files that I was not allowed to open: (S2) of near_intervals.md, needed for bounds of ANY size and for asymmetric majorants, and [Nz, Theorem 1]. For (S2) I prove from the audited files the symmetric case and the asymmetric case in a range (Section 3.3, Proposition A), found no counterexample with 174 sets Sigma, and give a replacement that needs only audited files (S4). [Nz, Theorem 1] is a black box here.
**Improvement:** the second inequality in (G1), (G2) can be deleted (S3).

## 1. What I read

Read: the two audited texts, their MAIN_READY files, BOUND_FINAL_D.md ("[B]"), one_set.md, weighted_reflection.md ("[WR]"), limit_theorem.md. I checked that they say what the audited texts quote from them; I did not audit them again. No blind reconstruction was opened.

## 2. CLOSING_GAPS_FINAL_A.md

### 2.1 Lemma G, step by step

| Step | What I checked | Result |
|---|---|---|
| Facts (1), (2) | on int T: d/dy u_T = 0 by symmetry, so Lambda u_T = 1; off T: Lambda u_T = -(1/pi) int_T u_T(y)(x-y)^{-2}dy < 0. u_T ~ c\|y-e\|^{1/2} at an end point, so Lambda u_T = O(\|x-e\|^{-1/2}), integrable; no singular part, because d/dy u_T is the Poisson integral of its boundary values | correct |
| Fact (3) | not proved in the text. One line: u_{T_r} - u_T = E_x u_{T_r}(X_tau) (exit from T), which is <= the maximum of u_{T_r} on T_r \ T, and this is <= C r^{1/2} | correct (cosmetic: add the line) |
| Series for U_h^G | q = sup_G int_G k_h(x-y)dy < 1 since G is bounded; K_h has norm q on L^infinity(G); so I - K_h is invertible with inverse sum K_h^n >= 0 | correct |
| Step 1(a) | u_G = 0 off G, so K_h u_G = k_h*u_G; d/ds (k_s*u_G) = -k_s*Lambda u_G; Lambda u_G <= 1 a.e. gives u_G - K_h u_G <= h, hence u_G <= U_h^G | correct |
| Step 1(b) | v = u_{G_r}: (k_s*Lambda v)(x) >= 1 - (2/pi)arctan(s/r) - s\|\|Lambda v\|\|_1/(pi r^2) for x in G, uniformly in x. As v >= 0 on G_r \ G, K_h v <= k_h*v; so v >= (1-eps)U_h^G | correct |
| Order of limits | first h -> 0 with r fixed, then r -> 0 | correct |
| Step 2 | phi preserves the measure; for x in I_i, y in I_j, i < j: 0 <= phi(y)-phi(x) = (y-x)-(s_j-s_i) <= y-x. Needs exactly: order preserved and s_i nondecreasing | correct |
| Touching intervals | T'' is the union of closed intervals, the common point belongs to int T''; the integrals do not see it, and Step 1 is applied to the finite union T'' | correct |
| Degenerate cases | one interval, all s_i = 0, all gaps closed | correct |

Own derivation: I had proved the same lemma independently (Lemma 6 of n131_B_blind_reconstruction.md) with the chain "process observed at 0, h, 2h, ...". Test: 60 random sets T with 2-5 components and random shortenings, discretised operator: u_T(x) - u_{T''}(phi(x)) <= 0 at every point.

**Corollary G1.** (a), (b), (c) follow by choosing the s_i. In (c) the full selection of gaps gives d(T) itself, so only proper selections are of use. Correct.

### 2.2 Lemma E

(a) T in S' gives int_{R\S'}|F|^2 <= int_{R\T}|F|^2 <= 1. Theorem W ([WR], profile 0, |Sigma| = |T'| = 1) bounds sup_{S'}|F|, and T in S'. Correct.

(b) *Point to attack: the beta_i are bounds for T, not for S' u K.* I redid the proof. Let F in PW_{tT'}, int_{R\T}|F|^2 <= 1. (i) By the definition of a universal bound of T, |F| <= C e^{pi t(beta_i+eps)} on K_i; here only int_{R\T}|F|^2 <= 1 is used. (ii) T in S' u K, so int_{R\(S' u K)}|F|^2 <= 1. (iii) With l(x) = L(dist(x,[a,b])) we have l >= beta_i on K_i, so int_{R\S'}|F|^2 e^{-2 pi t(l+eps 1_J)} <= C. (iv) Theorem W for the pair (S',T') gives sup_{S'}|F| <= exp(pi t(max_{[a,b]}[u_{S'}+w]+o(1))), w(x) = E_x l(X), exit from S'. (v) w = l off S', and w <= max L = L(dist(.,[a,b])) on S'\[a,b], because L is constant on [0,e_*]; so w(x) <= E_x L(dist(X,[a,b])), exit from [a,b]. The set S' u K is never used as a set with its own universal bounds. Correct.
K may contain components inside gaps of S' (T_0 need not consist of consecutive components): there l = max L, nothing changes.
What the proof really gives: **(2.1)** A_x(T,T') <= max_{[a,b]}[u_{S'}(y)+E_yL(dist(X,[a,b]))] on T_0, for all universal bounds beta_i and every such L, *without any upper bound on beta_i and L*. The number 1/2 enters only in the last line ("T is good"). This is what (G2) needs.

(c) l' = l+eta+zeta, e_R' = e_R-eta, g_R' = g_R-eta, etc. (W1): (3/2)eta+zeta >= e_R+e_L/2-l/2; (W2): 3e_R-3eta <= l+eta+zeta+2g_R-2eta, i.e. 2eta+zeta >= 3e_R-l-2g_R. Checked also with 2*10^5 random parameters: no disagreement. Correct.

*Issues (cosmetic):* C1: L should be upper semicontinuous at its jumps ([WR] assumes this); take the larger value. C2: fact (3) without proof or reference.

## 3. SUP_ARGUMENT_FINAL_A.md: the logic of the theta-argument

### 3.1 Lemma 1 (homogeneity), rule by rule

Principle behind it: every rule is a function R of the input bounds with R(theta x) <= theta R(x) for theta >= 1 (increasing, affine, constant term >= 0). I checked each rule separately, against the source where it was open to me:

| Rule | What I checked | Result |
|---|---|---|
| theta is well defined | A(cS,Sigma) = A(S,cSigma) = cA(S,Sigma), so 2A/(\|S\|\|Sigma\|) is invariant under both scalings and one may take \|S\| = \|Sigma\| = 1. theta >= 1: two intervals. theta < infinity: quoted from round 3; it also follows from Nazarov's theorem with absolute constants | correct |
| (B1) | [B, Thm 1(a),(b)], [B, Cor. 2 (B+)] contain no A*_+; true universal bounds, theta >= 1. \|hull T\|/2: one-interval bound | correct; see issue S1 for [Nz] |
| (B2) | A*_+(C_j) = lim_h sup_{\|S\|=1}A(S,C_j+[-h,h]) <= (theta/2)\|C_j\|; [B, Thm 1(d)] holds for all clusters, also the longest one | correct |
| (B3) | [B, Lemma 3] with b -> theta b, beta_1 -> theta beta_1; linear. I re-read the proof of Lemma 3: valid for bounds of any size | correct |
| (B4) | u_B+theta E beta~ <= theta(u_B+E beta~); the majorant is homogeneous. Uses (S2) with bounds theta beta_j | correct if (S2) has no restriction on the size of the bounds: Section 3.3 |
| (B5) | int_{R\T^#}\|F\|^2 <= int_{R\T}\|F\|^2 | correct |
| pairs, kinds 1, 2 | true admissible pairs with theta >= 1 | correct |
| pair (\|J\|,beta), i.e. (S1) | own proof: f = F1_S has int_{R\tT}\|f^\|^2 <= 1, so the parts F_j outside J satisfy \|\|F_j\|\|^2 <= C t e^{2 pi t(beta\|S\|+eps)}; F_J = F-sum F_j is in PW_{tJ}, and (F3) gives \|F_J(x)\| <= C e^{pi t(\|J\|u_S(x)+beta\|S\|+2eps)}. No restriction on beta | correct |
| pair (kappa,b+beta_1) | second claim of [B, Lemma 3] | correct |
| kappa is not multiplied by theta | kappa comes only from hulls (one-interval bound), never from A*_+ | correct, and essential for (c), (e) |

The induction is over the length of the derivation of a formal bound; the only place where the unknown theta enters is (B2), through its definition as a supremum over ALL pairs. So there is no circular use: nowhere is A <= 1/2 used for a cluster, only A <= theta/2.

### 3.2 Theorem R1

*Order of the constants:* c_0 (uniform for all T, given) -> theta (a fixed number > 1, by contradiction) -> c_1 = min{c_0,(theta-1)c_0} -> the pair (T,T') -> its condition, B, beta_j, (kappa,beta). For a fixed pair, t -> infinity and eps -> 0; no uniformity in the pair is needed, because the final bound theta/2-c_1 does not depend on it. Correct. Without a uniform c_0 the argument fails, as Remark (1) says.

| Step | What I checked | Result |
|---|---|---|
| (a), u_B(x) > c_0 | u_B+theta E beta~ = theta(u_B+E beta~)-(theta-1)u_B < theta/2-(theta-1)c_0. Here the margin comes only from u_B; so the inequality "<= 1/2" needs no margin | correct |
| (a), u_B(x) <= c_0 | <= theta(1/2-c_0) <= theta/2-c_0 | correct |
| (a), other components | theta beta_j <= theta(1/2-c_0). Finitely many components, bounds uniform on each: so A(T,T') <= theta/2-c_1 | correct |
| (b) | by (2.1) with theta beta_j, theta L (still step, nonincreasing, constant on [0,e_*], >= theta beta_j). K empty: the second condition holds automatically because c_0 <= 1/4 | correct |
| (c) | A(T,T') = A(T',T) <= kappa m(T')+theta beta, m(T') <= 1/2 | correct |
| (d) | the pointwise form of [B, Lemma 3] is what its proof gives. b <= 1/2-c_0 is needed on T_b and is not stated; it follows, because the second inequality of (G1), (G2) holds at the end points of B, where u_B = 0, and in (G3) from b+beta <= 1/2-c_0 | correct; see S2 |
| (e) which set gives the pair | (kappa,theta beta) is a pair of T, so it bounds A_x(S,T) for every S; take S = T': A(T',T) <= kappa m(T')+theta beta. It needs d(T') >= h(T), and this is d(T') >= h' >= h. So: the pair comes from the set with the SMALLER h, the defect d from the other one | correct |
| (e) algebra | 1-d(T') <= (1-2beta)/kappa (kappa > 0), so kappa m(T') <= 1/2-beta; total theta/2-(theta-1)(1/2-beta) <= theta/2-(theta-1)c_0 | correct |
| conclusion | sup of 2A(T,T') over all pairs <= theta-2c_1 < theta: contradiction; theta = 1 | correct |

### 3.3 The quoted bound (S2): the decisive external ingredient

(S2) is quoted from near_intervals.md (Lemma 13) and constructor_A.md (Theorem 3). These files were not among those I was allowed to open. What Theorem R1 needs is exactly:

**(S2-max)** *If B is the hull of consecutive components of T and A_y(T,T') <= b_j uniformly on the components K_j outside B, then A_x(T,T') <= max_B[u_B+E beta~] for x in T n B, beta~ = outward majorant of the b_j,* **for numbers b_j of any size** (they are theta beta_j, so they may be > 1/2) *and for majorants that differ on the two sides of B.*

If the source has a hypothesis such as b_j <= 1/2, then (B4) and step (a) are not proved. So I tried to prove and to refute (S2-max) without the source.

**What follows from the audited files.** (1) *Symmetric majorant:* Theorem W for S = B (then e_R = e_L = 0, and (W1), (W2) are empty) gives (S2-max) with L(dist(.,B)) in place of beta~, L(r) = the larger one of the values of beta~ at distance r on the two sides. No restriction on the size.
(2) *Asymmetric majorant:*

**Proposition A.** Let B = [a,b], l >= 0 an upper semicontinuous step function of bounded support on R\B, nonincreasing on (b,inf), nondecreasing on (-inf,a). For s >= 0 let J(s) = [a(s),b(s)] be the closure of B u {l > s}, c(s) its centre, c_B the centre of B, c_+ = max c(s), c_- = min c(s), D_+ = c_+-c_B, D_- = c_B-c_- (both >= 0). Let F in PW_{tSigma}, int_{R\B}|F|^2 e^{-2 pi t l} <= 1.
(i) If a < x_0 < b and 2c_+-b <= x_0 <= 2c_- -a, then |F(x_0)| <= exp(pi t(|Sigma|u_B(x_0)+E_{x_0}l(X_tau)+o(1))).
(ii) If 2D_+ + D_- <= |B|/2 and D_+ + 2D_- <= |B|/2, then sup_B|F| <= exp(pi t(max_B[|Sigma|u_B+E l(X_tau)]+o(1))).
*There is no condition on the size of l.* For a profile on one side only, of reach q, (ii) says q <= |B|/2.
*Proof.* A mirror c >= c_+ satisfies the hypotheses (i), (ii) of Theorem Rw of [WR]. For (i): the points of B beyond c go to [2c-b,c], and 2c-b >= 2c_B-b = a. For (ii): let x < c, x not in B, y = 2c-x, l(y) > s. Then y > b and y <= b(s). If x > b, then b < x < c < y and l(x) >= l(y). If x < a, then a > x = 2c-y >= 2c(s)-b(s) = a(s), so l(x) > s; let s increase to l(y). By symmetry mirrors c <= c_- are admissible for reflections to the right.
(i) y > b goes to x_0 by the mirror (x_0+y)/2 >= (x_0+b)/2 >= c_+; y < a goes to x_0 by the mirror (x_0+y)/2 <= (x_0+a)/2 <= c_-. So p_y(v) <= e^{o(t)}p_{x_0}(v) for all bounded y outside B and all v. This is the second hypothesis of Lemma 8w, and its proof uses only this one for the bound at x_0 itself (the first one serves to pass from x_0 to other points). Then s_0 -> 0 as in [WR], Section 9.
(ii) Let x in B, x < x_1 := 2c_+-b = a+2D_+. By D_+ + D_- <= |B|/2 the point x_1 is in the range of (i), and the mirror (x+x_1)/2 <= x_1 = 2c_+-b is <= c_-, because 2D_+ + D_- <= |B|/2. It maps x to x_1; so p_x(e) <= e^{o(t)}p_{x_1}(e). The other end is symmetric. On the range of (i) take for x_0 = x_0(t) a maximum point of p_x(e), as in [WR], Section 9; Lemma 8w allows x_0 to depend on t. QED

(3) *Search for a counterexample* (own program, 420-bit ball arithmetic, all 1044 values of the random search with error radius < 10^{-77}, quadrature error < 10^{-11}: sup|F(x)|^2/int_{R\B}|F|^2e^{-2 pi t l} for F in PW_{tSigma}, |B| = |Sigma| = 1). Eleven asymmetric profiles, also one-sided ones of reach up to 2|B| (outside the range of (ii)), heights 0.4 to 3; six chosen and 168 random sets Sigma with 2-4 components; t up to 16. For every profile, every Sigma and every one of 6 points x in B the exponent was smaller than the one of the interval Sigma = (-1/2,1/2), for which (S2) is the Phragmen-Lindeloef principle (F3); largest difference -0.003 (Sigma = two pieces .98+.02). No sign that bounds > 1/2 are special.

**Conclusion.** Theorem R1 is proved from the audited files if in (B4), (G1) the symmetric majorant is used, or if (ii) holds; in the stated generality it depends on (S2) for bounds of any size. The numerical evidence supports this; the source has to be compared (issue S4).

### 3.4 Table of the conditions for two simple sets T

Formal bounds used: beta_2 (short or second component) = min{B+, (B2), |hull T|/2}, improved by (B4) applied alternately to both components (6 rounds). (G1) with B = first component; (G2) with K empty and S' = T enlarged as in Lemma E(c), best value of m(S'); (G3): best kappa/2+beta; (H): smallest h over the pairs (|hull T|,0), (h_1-h_2,B+), (|J|,beta). d(T) from the explicit formula for two intervals. "ok" = condition satisfied.

T = [0,1/2] u [1/2+g,1+g]:

| g | d(T) | beta_2 | (G1) | (G2) | (G3) | h in (H) |
|---|---|---|---|---|---|---|
| 0.001 | 0.269 | 0.5005 | 0.510 no | 0.881 no | 0.5005 no | 0.001 ok (hull) |
| 0.03 | 0.381 | 0.515 | 0.523 no | 0.838 no | 0.515 no | 0.029 ok (hull) |
| 0.1 | 0.431 | 0.387 | 0.441 ok | no | 0.387 ok (kappa = 0) | 0.091 ok (hull) |
| 0.3 | 0.470 | 0.304 | 0.398 ok | no | 0.304 ok | 0.215 ok (J = K_1) |
| 1 | 0.493 | 0.262 | 0.384 ok | no | 0.262 ok | 0.049 ok (J = K_1) |

T = [0,0.8] u [0.8+g,1+g]:

| g | d(T) | beta_2 | (G1) | (G2) | (G3) | h in (H) |
|---|---|---|---|---|---|---|
| 0.001 | 0.104 | 0.5005 | 0.558 no | 0.448 ok | 0.5005 no | 0.001 ok (hull) |
| 0.01 | 0.137 | 0.431 | 0.534 no | 0.432 ok | 0.505 no | 0.010 ok (hull) |
| 0.03 | 0.157 | 0.316 | 0.498 ok | 0.422 ok | 0.515 no | 0.029 ok (hull) |
| 0.1 | 0.178 | 0.218 | 0.471 ok | 0.411 ok | 0.518 no | 0.059 ok (h_1-h_2) |
| 0.3 | 0.192 | 0.159 | 0.459 ok | 0.442 ok (eta = .07) | 0.459 ok | < 0 ok |
| 1 | 0.198 | 0.124 | 0.454 ok | 0.679 no | 0.424 ok | < 0 ok |

So the conditions are not empty and behave as intended: near an interval (g -> 0) only (H) with the hull (and (G2) for the long component) works, because d(T) ~ c/log(1/g) is much larger than h = g/(1+g). Here a uniform c_0 is no problem: in the "hull" pair beta = 0.

**Step (e) on concrete pairs** (own direct computation of log(1/delta(T,tT'))/(2 pi t), t = 8, 16; T = (h_1,g)):

| T, T' | h, h' | d, d' | bound: pair of T (smaller h), defect of T' | the other choice | computed (slope 8 -> 16) |
|---|---|---|---|---|---|
| (.8, .0001), (.5, .3) | .000, .215 | .082, .470 | 0.265 | **0.533** | 0.246 |
| (.8, .05), (.5, .1) | .048, .091 | .166, .431 | 0.299 | 0.458 | 0.243 |
| (.5, .03), (.5, .3) | .029, .215 | .381, .470 | 0.273 | 0.459 | 0.172 |
| (.8, .05), (.8, .05) | .048, .048 | .166, .166 | 0.438 | 0.438 | 0.333 |

The first row shows that the choice matters: with the pair of the wrong set the bound would be > 1/2. The text makes the right choice.

## 4. Issues and complete text of the fixes

No fatal issue.

**S1 (to be fixed, one sentence; rule (B1)).** (B1) is proved by "universal bounds, and theta >= 1". This is correct only for TRUE universal bounds. If a quoted theorem has bounds of other components as input (possible for [Nz, Theorem 1], which I could not read), and somebody inserts formal bounds, the result is not a universal bound and the proof of Lemma 1 does not cover it. *Add to (B1):* "All numbers that enter the quoted theorems here are true universal bounds, proved without A*_+ and without formal bounds. If a quoted theorem gives a bound R(b_1,...,b_k) from bounds b_j of other components, formal bounds b_j may be inserted if R is nondecreasing and R(theta b) <= theta R(b) for theta >= 1; then theta R(b) is a universal bound by the same theorem."

**S2 (to be fixed, one line; condition (G4)).** With K empty the short form in (G2) is "m(S') <= 1/2"; in (G4) it becomes "m(S')+b <= 1/2", and then b may be arbitrarily close to 1/2, while the proof needs theta b <= theta/2-c_1 on T_b. *Add to (G4):* "and b <= 1/2-c_0".

**S3 (simplification, makes the theorem stronger; conditions (G1), (G2), (G4)).** The second inequality ("<= 1/2-c_0 where u_B <= c_0") is not needed. *Replacement:*
"(G1) formal bounds beta_j <= 1/2-c_0 outside B, and u_B+E beta~ <= 1/2 on B. (G2) formal bounds beta_j <= 1/2-c_0 on K, max L <= 1/2-c_0 (true for the smallest L), and u_{S'}+E L <= 1/2 on [a,b]. (G4) the same for T\T_b with b added to the left sides; b <= 1/2-c_0 and b+beta_j <= 1/2-c_0 (b+max L <= 1/2-c_0, b+beta <= 1/2-c_0)."
*Proof of all steps in one line:* in each case the bound is X+theta Y, where X = u_B(x), u_{S'}(x) or kappa m(T') is the part without theta, and Y = E beta~, E L or beta (plus b) is the formal part. If X+Y <= 1/2 and Y <= 1/2-c_0, then
**(4.1)** X+theta Y = (X+Y)+(theta-1)Y <= 1/2+(theta-1)(1/2-c_0) = theta/2-(theta-1)c_0.
Here E beta~ <= max beta_j. So c_1 = (theta-1)c_0, and the case distinction u_B > c_0 disappears. (Random test: 16745 cases with the first inequality, 2115 of them violate the second one, (4.1) holds in all.)

**S4 (to be compared with the source).** *Add after the list of rules:* "(S2) is used for bounds of any size (theta beta_j may be > 1/2) and for majorants that are different on both sides of B." If the source does not give this, *replace in (B4) and (G1) beta~ by L(dist(.,B)), L(r) = max of beta~ at the distance r on the right and on the left*; then Theorem W with S = B proves everything (Section 3.3, (1)), or use Proposition A(ii). In this case (B4) and (G1) also depend on the reflection theorem, and the sentence "nothing depends on it" in the status has to be changed.

**S5 (cosmetic).** [Nz, Theorem 2] is quoted in the status but never used. md5 or paths of NOISE_FINAL_D.md and near_intervals.md are missing. Lemma E(b) is stated for |T| = 1, but is used in (G4) for T\T_b: its proof uses only |T'| = 1; say so. theta < infinity follows already from Nazarov's theorem with absolute constants. C1, C2 in Section 2.2.

## 5. The points named in the MAIN_READY files

| Point | Answer |
|---|---|
| Lemma G, Step 1 (two-sided comparison, integrability, positivity of (I-K_h)^{-1}) | correct, 2.1 |
| touching intervals | correct, 2.1 |
| Lemma E(b): beta_i belong to T, not to S' u K | harmless, 2.2 (i)-(v) |
| homogeneity of every rule, removal, transplantation | correct, 3.1; needs (S2) for bounds > 1/2 |
| role of u_B > c_0 in step (a) | correct, but superfluous: (4.1) |
| step (e): which set gives the pair | correct: the pair of the set with the smaller h, the defect of the other one; 3.2 and table in 3.4 |
| Lemma E(b) with theta L | correct, by (2.1): Theorem W has no bound on the profile |

What decides the validity: (2.1), (4.1) with the principle R(theta x) <= theta R(x), and (S2) for bounds of any size. My derivations are written out in 2.2, 4 (S3) and 3.3.

## 6. Two final paragraphs

**(1) What the theorem answers.** The two texts do not decide whether the exponent is pi|S||Sigma| for all pairs. Theorem R1 reduces A(S,Sigma) <= |S||Sigma|/2 for all finite unions to a statement about ONE set T: every finite union T of measure 1 satisfies one of the conditions with one common c_0. This statement is open here; the texts do not claim it. After it, the step from exponents to a constant C(eps) that is uniform for all sets of finite measure is a separate matter (one_set.md, Remark (1), gives it only for a bounded number of components, or for Sigma contained in a bounded number of intervals). I have not opened the sheet of the problem.

**(2) Novelty and credit (short search).** Lemma G is a contraction principle: relatives are Beurling's shove theorem for slits in the disc (thesis 1933; in Nevanlinna's book), the fact that contractions do not increase logarithmic capacity (textbooks), and the technique of comparing multiple integrals over D^n for killed stable processes (Brascamp-Lieb-Luttinger; Banuelos-Latala-Mendez-Hernandez, Proc. AMS 129 (2001)); polarization for stable processes: Betsakos, Trans. AMS, doi 10.1090/S0002-9947-03-03298-7. I did not find Lemma G itself; it should be presented as a simple consequence of a known method. The argument with the best constant theta is a standard bootstrap; its use here (bounds of clusters by the unknown constant itself) I did not find elsewhere.
