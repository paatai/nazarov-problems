Curated by Paata Ivanisvili

# Hostile audit: N131, REFLECTION_RANGES_FINAL_A (Theorem J*, Corollaries 1-5) and SHARP_THICKENING_FINAL_A (Theorems 1, 2, formula (3.1))

30 December 2026, 20:46 - 21:17 PT. Frozen folder n131_v6_audit_version; md5 checked: 19ba3bf8852a00f5ea49bce41a9bfd18 (J*, version 3), 6551f426b12051251e1b6c7b2bfd3c20 (thickening, version 2). Used as black boxes: Theorem P of POINT_REFLECTION_FINAL_A.md, Theorem 1 of MULTIPLIER_FINAL_D.md, (Q1) and the removal step of ANY_PARTNER_FINAL_D.md. No blind report was opened.

## 0. Verdict

| Statement | Verdict | Reason in one line |
|---|---|---|
| Theorem J* | VALID | (W1)-(W3), both families of mirrors, all six steps and the covered set are correct, end points included |
| Corollaries 1, 2, 3 | VALID | algebra and coverage checked |
| Corollary 4 | VALID if K is a component of T; VALID WITH FIXES in the hull version K = J of Section 0 | the proof uses that K is contained in T; for a hull J the literal statement is false (example in F1), a short addition repairs it |
| Corollary 5 | VALID | r° is upper semicontinuous; the hypothesis A >= s_0 is not even needed |
| Theorem 1 (flux inequality) | VALID | Herglotz formula, signs and crossing argument correct; constant 1 optimal |
| Theorem 2 (thickening) | VALID | disjoint windows with one end point in P; no condition on T |
| (3.1), 0 < gamma <= 2, every T | VALID | only P is thickened, P has at most one interval per component of T; for empty P the estimate used in the text is good exactly for gamma <= 2 |

No fatal error. One short addition is needed (F1); the other remarks are cosmetic.

## 1. Theorem J* and Corollaries 1-5: line by line

| Step | What I checked | Result |
|---|---|---|
| Section 0 | reduction A_x(T,T') <= A^l_x(T_0,T') for l >= beta_i on K_i; version with a hull J of several components (only the bound of \|F\| on K_i is used, T_0 grows; A, u and beta scale in the same way if lengths are measured in units of \|J\|) | correct |
| (W1) A <= v <= 1+s_0 | b_R(u+v): the point u+v lies in [u+A,u+1+s_0]. b_L[u+v+A',..] <= B_L(u+v+A') <= B_L(u+A+A'). B_R(u+v+A+A') <= B_R(u+2A+A'). B_L(u+v+A+2A') <= B_L(u+A+A') | correct, closed end points included |
| (W2) A' <= v' <= 1 | b_L(s+v'): s+v' lies in [s+A',s+1], which is contained in [s+A',max{s,s_0}+1]. b_R[s+v'+A,..] <= B_R(s+A+A'); B_L(s+v'+A+A') <= B_L(s+A+2A'); B_R(s+v'+2A+A') <= B_R(s+A+A') | correct |
| (W3) 0 < t < s < s_0 | b_R = 0 on (0,s_0) (this is the only place where T must have no point there); max{s,s_0} = max{t,s_0} = s_0, so the range for t contains the range for s; B_R, B_L are nonincreasing | correct |
| 2.2 (alpha), v > 1 | z = 1/2+s > v/2 means s > (v-1)/2; the image has the distance t = v-1-s with 0 < t < s < v-1 <= s_0. So both points lie in the free interval, neither lies in T_0, and (W3) is exactly what is needed | correct |
| (beta), (gamma) | v-1 <= s <= v: image in K. s > v >= A: z is not in N_R; image in N_L or (W1). N_R has v-1 <= s_0 <= s <= A <= v, so it is always in case (beta), also for s = s_0 and s = A | correct |
| left mirrors | u <= v': image in K, and N_L has u <= A' <= v'; u > v': (W2) | correct |
| (i), (iii) | v = a+s in [a,1+s_0]; image v-1/2-s = x_1; y > v/2. (iii): v = 1 is allowed, because A <= a < 1 | correct |
| (ii) | v = s-a gives v' = 1. v = A gives v' = a'+s-A > 2a'+s_0-A >= A' (third condition of (1.1), used only here) and v' <= 1 because s-a <= A. 2z_1+v' = v-a-s < 0 because v <= max{a,s-a} < s+a. Second image -v'-z_1 = 1/2-a' = x_1 | correct |
| (i'), (iii') | v' = a'+u in [a',1]; image x_1; (iii') reduces the distance by 1 | correct |
| (ii') | v' <= 1 because u <= 2+s_0-a. v = 1+s_0, or v = a+u-A' > 2a-A' >= 1-A' >= A (here x_1 >= 0 is used) and v <= 1+s_0. 2z_1-v = a'+u-v' > a'+a-1 = 0. Image v-z_1 = a-1/2 = x_1 | correct |
| termination | every point with a distance > 3 loses 1 per step; all 2\|c\| lie in [min{A,A'},1+s_0] | correct |
| points of K | x >= max{x_1,A-x_1}: v = x+x_1 in [A,1), v/2 <= x. x <= -x_1-A': v' = -(x+x_1) in [A',1), -v'/2 = (x+x_1)/2 > x. For the other x in K the two mirrors have v < A or v' < A' and need not be admissible | correct, the covered set is exactly as stated |
| points of N | they are right or left points y; the steps (i)-(iii') never use y not in T_0 | correct |
| Corollaries 1, 2 | a+2a' = 3/2-x_1, 2a+a' = 3/2+x_1; (1.1) holds with equality for s_0 = 2x_1, A = a, A' = a'; s_0 = 0, A = A' = a' gives weights and covered set of J++ | correct |
| Corollary 3 | a point of N is covered by every scheme in which it belongs to N, in the others it is bounded by beta_i; the passage from points to the supremum is the equicontinuity remark of [P] | correct |
| Corollary 4 | for c < 0 a point z < c of T lies in K, and then 2c-z lies in K; c = (x'-x)/2 < 0 carries -x to x'; eps_s -> 0 because u_{T_s} -> u_T uniformly and u_T = 0 on the boundary of T | correct if K is a component of T; for a hull K = J see F1 |
| Corollary 5 | see 1.1 below | correct |

**1.1. Corollary 5 in detail.** Off (0,s_0) nothing changes. (W3) for r°: t < s gives sup over [t,s_0) >= sup over [s,s_0). (W2): r° >= r. (W1): the values r(u+v) with u+v > A >= s_0 are the old ones. Case (alpha): z and its image are not in N (hypothesis on N) and not in K; they may lie in F, but F belongs to the complement of T_0, so phi = l there and only r°(t) >= r°(s) is needed. In (beta), (gamma) and for the left mirrors only the position of N is used. r° is upper semicontinuous: on (0,s_0) it is nonincreasing and continuous from the left (r has finitely many steps and is upper semicontinuous), and at s_0 r(s_0) >= limsup of r°(t) for t -> s_0 from the left [r°(t) = max of r over the last step for t close to s_0]. l >= beta_i on the pieces inside (0,s_0), because r° >= r >= b_R. Correct.

**1.2. Two hypotheses are superfluous (cosmetic).** (a) A >= s_0 in Corollary 5: for u+v < s_0 all four terms of r at a point s of [u+v,s_0) are bounded by lambda(u) in the same way [b_R(s): s in [u+A,u+1+s_0]; b_L[s+A',s_0+1] <= B_L(u+A+A'); B_R(s+A+A') <= B_R(u+2A+A'); B_L(s+A+2A') <= B_L(u+A+A')], so (W1) holds for r° also if A < s_0. (b) s_0 <= 2x_1 in the theorem: it is never used in Section 2 (for s_0 > 2x_1 the third condition of (1.1) follows from the first two). Nothing is gained by larger s_0, so no change of the text is necessary.

## 2. SHARP_THICKENING_FINAL_A.md: line by line

| Step | What I checked | Result |
|---|---|---|
| 1.1, function M | positive harmonic in D, zero on K_1; M <= Re(z-p+delta)^{1/2} because D lies in the plane without (-inf,p-delta], so \|M\| <= C\|z\|^{1/2}, and N as well (gradient bound after reflection). N = 0 on (max E,inf), N constant between the pieces of K_1, d_xN = -d_yM < 0 on int K_1; so N >= 0 and N(p-delta) = J_M | correct |
| 1.1, extension | f^2 = (M+iN)^2 is real on the real line for large \|x\|; reflection gives a holomorphic function near infinity with \|f^2\| <= C\|z\|: a pole of order one at most, coefficient lim M(x)^2/x = 1 for x -> +inf | correct |
| 1.1, sign and support | Im f^2 = 2MN >= 0 on the line, zero on K_1 (M = 0) and on (max E,inf) (N = 0); so rho >= 0 lives on L. f^2-z is bounded in the half-plane with boundary imaginary part rho: Schwarz formula with the constant c_0 | correct |
| (1.3) | difference of the values at p (M(p)^2, all t in L are < p) and at p-delta (-J_M^2, all t in L are > p-delta). Both terms (p-t)^{-1}, (t-p+delta)^{-1} are positive and enter with the sign -. The integral at p-delta converges, because rho = O(distance^{1/2}) | correct |
| (1.4) | on E: (d/dx)f^2 = 1+(1/pi)int rho(t-x)^{-2} >= 1 and f^2 = -N^2; N is constant on the gaps of E, zero at max E; summation gives N(p-delta)^2 >= m, then M(p)^2 <= delta-m = s | correct; equality iff L is empty |
| 1.2, function w | on K_1: w = 0 on E, w = u >= 0 on (-inf,p-delta]. In D: subharmonic, harmonic off [p,inf), because D and the line without int T meet only in (p,inf) | correct |
| 1.2 (i) | maximum principle for the subharmonic w in U; the end point x_1 has u(x_1) > 0; folding into the closed upper half-plane is allowed by symmetry | correct |
| 1.2 (ii), second case | zero Cauchy data on an interval: w = 0 in the half-plane, then in the connected set D without [p,inf), then w(p) = 0 by continuity: contradiction | correct |
| 1.2 (ii), first case | end points x_1 <= p-delta < x_2 < p < q interlace: two curves in the closed half-plane meet. If Gamma goes to infinity: half-disc of radius R_0 > max\|sigma\|; the order on its boundary is x_2, p, q, arc: the curves meet. On Gamma w > 0, on sigma w <= 0: contradiction. So V does not meet [p,inf), and w is harmonic in V | correct |
| 1.2, V unbounded | u >= \|Im z\| and w < 0 give \|Im z\| < kappa M <= C(1+\|z\|)^{1/2}, so V is thin and Re z^2 >= \|z\|^2/2 far out; -w <= max_{\|z\|=R}kappa M+epsilon Re z^2; so -w is bounded, zero on the boundary, hence zero | correct |
| optimality of (1.1) | T = [0,L]: the quotient of the two sides is ((L-s)/(L+m))^{1/2} -> 1 | correct |
| Theorem 2, windows | between b_i and a_{i+1} two windows of length min{delta,D_i/2}, disjoint, their union is the whole part of P+[-delta,delta] there; each has ONE end point in P, where u_T >= v; (1.2) is used with the length of the window <= delta. Whole light components of T inside a window are allowed in Theorem 1 | correct |
| Theorem 2, sum | int_N(X_T-1) <= int over the complement of T = \|T\|; \|N\|(2v-delta) <= delta\|T\|; \|T\|+\|N\| <= \|T\|2v/(2v-delta) | correct |
| (3.1), split of T | u_T <= v on the closure of T without P, cost Hv by (Q1). [M] is used for (S,P): PW_{tP} lies in PW_{tT}, so the contents of C_i are <= beta_i\|T\|; P has at most one interval in each component of T (u_T is concave there), so P and P+[-gamma/2,gamma/2] have at most as many components as T | correct |
| (3.1), algebra | delta = gamma/2 < 2v always; \|P+[-gamma/2,gamma/2]\| <= v/(v-gamma/4); with v-gamma/4 = (1/2)(a_0gamma/H)^{1/2} the thickening costs (1/2)(a_0Hgamma)^{1/2} and Hv = Hgamma/4+(1/2)(a_0Hgamma)^{1/2} | correct, (3.1) follows |
| (3.1), P empty | right side - Hv >= a_0(1-gamma+(gamma/2)^{1/2}), decreasing for gamma > 1/8 and zero at gamma = 2. Needs max u_{S_0} <= a_0 (partner = interval) and H >= 2a_0 (one-interval theorem for hull S_0). In the induction with a_0 = \|S_0\|/2 both hold too | correct |
| scaling | gamma = beta/J is invariant under S -> lambda S, T -> T/lambda; so 0 < gamma <= 2 is the right condition for every \|T\| | correct |
| "gamma > 8 may be false" | for H = 2a_0 = 2u_{S_0}(x) and small E psi the bracket is < a_0 exactly if (2gamma)^{1/2} < gamma/2, that is gamma > 8 | correct |

**2.1. What decides Theorem 1 (own derivation).** Everything rests on two facts. (a) *Comparison:* among all functions with the boundary behaviour of u, the quotient u(p)/int_E X_T is largest for the function M of the domain in which all of (-inf,p-delta] and E is "grounded" and the ray to the right of p is free. The only danger is a set {w < 0} that touches the ray (p,inf), where w is not harmonic. It is excluded by the crossing argument, and this uses that E lies between the possible end points x_1 of Gamma and p, and that ALL points of W outside T are counted in E (no other grounded points between E and p); so the hypothesis E = W without T is needed for the argument. (b) *Computation of M:* h = f^2 maps the half-plane into itself, h(z) = z+c_0+int d mu(t)/(t-z), mu >= 0 on L in (p-delta,p). So h(p)-h(p-delta) <= delta, and h grows on E at least with slope 1 from h(p-delta) = -J_M^2 up to h(max E) = 0. This is the whole proof of M(p)^2 <= s, J_M^2 >= m, and I confirmed both numerically with a separately computed M (3.3).

## 3. Brute-force tests (own programs, folder n131_jstar_audit_code; nothing of the programs of line A was used)

**3.1. Theorem J*, Corollary 5: the inequalities behind the proof, in integers (`jt1.py`).** Unit |K|/60, all end points integers, the points z and the mirrors on the half grid (so closed end points are tested). For random (x_1,s_0,A,A',N,F,beta) with (1.1): phi(2c-z) >= phi(z) for every mirror of the two ranges and every z behind it; l >= beta_i on K_i; and by a breadth-first search: every point outside K, every point of N and every covered point of K is carried to x_1. 1500 configurations for Theorem J*: 220 486 003 conditions, none violated, no point missed; 1500 for Corollary 5: 199 715 914 conditions, none violated, no point missed. Mutations (150 configurations each): B_R missing in r: 87 bad configurations; B_L missing in lambda: 80; b_R[u+A,u+1] instead of b_R[u+A,u+1+s_0]: 14; A+A' > 2a'+s_0: 150 (some points are not carried to x_1); Corollary 5 without the majorant: 1; Corollary 5 with A < s_0: 0 (see 1.2). Replacing max{s,s_0}+1 by s+1 in r was not detected by the random cases (0 of 150); the directed example x_1 = .1, s_0 = .2, A = .6, A' = .4, F = -1/2-[1.1,1.3] (`directed.py`) shows that (W3) then fails, so the term is needed.

**3.2. Theorem J*, Corollary 5: the conclusion (`jt2.py`, `jt2b.py`).** For an interval T' of length 1 the left side A^l_x(T_0,T') is the largest function h with h <= l off T_0 and (-Laplace)^{1/2}h <= 1, that is an optimal stopping problem. I solved it exactly (policy iteration) for the random walk with the jump kernel 1/(pi h((i-j)^2-1/4)), which is symmetric and decreasing, so that the reflection principle holds without discretisation error for mirrors of the lattice. The weights beta_i are arbitrary (not only the values of u_T), N has 0-4, F 0-6 components. 12000 + 12000 random configurations, all covered x, all points of N and all points off T_0: no violation. Local search over all parameters (240 000 evaluations): the largest value of (A_x-bound)/bound is -0.0018, no violation. With one term of the weights removed: B_R(s+A+A') in r: 1462 of 6000 configurations violate the conclusion; B_L(s+A+2A'): 770; b_L[..] in r: 10; B_L(u+A+A') in lambda: 542; B_R(u+2A+A'): 220; b_R[..] in lambda: 0 (needed for the admissibility, but its absence is not seen in the conclusion for an interval T'); Corollary 5 without the majorant: 2. At the points of K that the theorem does not cover, the bound fails (difference up to .33). So the test sees the terms and the restrictions of the theorem.

**3.3. Theorem 1 and its proof (`tt1.py`, `tt2.py`).** Exact formulas u_T' = Q/|prod(x-a_i)(x-b_i)|^{1/2}, X_T = |Q|/|prod|^{1/2} (Q monic, mean zero on each component), tanh-sinh quadrature; checks: one interval, int(X_T-1) = |T|. 1500 random (T,p,delta) with 1-6 components: largest quotient of the two sides of (1.1) .968; for the function M, computed from its own formula: M(p)^2+J_M^2 <= delta, J_M^2 >= m, M(p)^2 <= s without exception (equality to 10^{-9} if L is empty). Local search over all parameters, 1-5 components: for (1.1) (131 000 evaluations) and for the stronger comparison claim u(p)J_M <= M(p)int_E X_T of 1.2 (114 000 evaluations) the supremum is 1.000000, reached only in the limit of a half-line; never exceeded.

**3.4. Theorem 2 (`tt1.py`, `comb.py`).** 1500 random (T,v,delta), 1-7 components, P computed by bisection: largest v|N|/((delta/2)int_N X_T) = .984; largest |P+[-delta,delta]|/(|T|2v/(2v-delta)) = .951. No violation. Comb: for the periodic comb of period a and gaps 2w delta one has exactly v = (a/pi)arccosh(sin(pi delta/a)/sin(pi w delta/a)); v|N|/(delta(|N|+|T|)) is largest for delta/a -> 0, with the value .4219 at w = .552 (text: .42, .55; correct). Finite combs with 31 and 81 periods give 95 % and 98 % of the periodic value.

**3.5. True exponents (`jt3.py`, `tt3.py`; ball arithmetic, slope of log K_t(x,x)/(2 pi t), not rigorous).** Theorem J*: T = K u F with one or two components of F, T' an interval and three partners with 2 and 3 components, 11 points x of K, beta_i = largest exponent on K_i: bound - A_x >= .029 for the interval, >= .165 for the others. (3.1): S = [-1/2,1/2] u C, four partners T with 1, 2, 4, 8 components, beta = true content of C, gamma optimal (.0014-.0032) and gamma = .5, 1, 2 (P empty in most cases): (3.1) - A_x >= .065 in all cases.

**3.6. Numbers of Section 3 of the J* text (`jbound.py`, `nums.py`; exit law of K by the arctan formula).** All entries of the table are confirmed, with J++ at x_1 = +-.16 as well: q = 1: .336, .336 (.657, .678); [.6,1.06]: .539, .539 (.729, .735); [.6,.8]: .310, .310 (.543, .590); [.7,1.3]: .707, .707 (.800, .798); q = 1.5: .401, .564 (.789, .794), or .537 if A is optimised; q = 2: .757, .766 (.845, .847). Only the four values in the parenthesis belong to another length, see issue C1.

**3.7. N not empty (`jt4.py`, not rigorous).** K, N = [.6,.7], F = [1.2,1.5] with T' an interval and T' = [0,.6] u [.8,1.2]; K, N = [-.75,-.6], F = [1.3,1.5] with T' = [0,.5] u [.6,1.1]; exit problem from K u N discretised with 1/200: on K bound - A_x >= .058, .206, .168; on N the exponents are <= .104, the SMALLEST bound over all schemes is >= .348.

## 4. Issues with new texts

**F1 (to be fixed by a short addition; Theorem J* and Corollaries 1-3, 5 are not touched). Corollary 4 for a hull.** Section 0 allows K = J, the hull of several consecutive components of T. The proof of Corollary 4 uses the weight +inf on T, 0 off T, and "a point z < c of T lies in K, and then 2c-z lies in K"; but 2c-z may lie in a gap of T inside J. The literal statement is then false: T = [-.5,-.1] u [.1,.5] u [1.1,1.4], J = [-.5,.5], T' an interval of length 1 (A_x = u_T(x)), x = .3, x' = .12: A_{-x} = .2153, A_{x'} = .0975. What is true, and enough for Corollary 3, is the statement for the bounds of the theorem. *Text to be added at the end of the bracket of Corollary 4:*
"If K = J is only the hull of several components of T, the corollary holds for the bounds that Theorem J* gives for A_{x'}: let phi = +inf on T_0 = J u N, phi = beta_i on K_i, phi = 0 elsewhere. All mirrors c < 0 are left-admissible for phi, because a point z < c lies in J (then 2c-z lies in J) or phi(z) = 0. With T_0 and this weight b in the place of T the same proof gives A_{-x}(T,T') <= A^b_{-x}(T_0,T') <= A^b_{x'}(T_0,T') [eps_s -> 0, because the components of F have a positive distance from T_0]; and since r, lambda >= b, every bound of Theorem J* for A_{x'} is a bound for A^b_{x'}(T_0,T')."
(`hull.py`: the example, and the weighted inequality for an interval T' in 3000 random configurations, no violation. If the beta_i are bounds for T u J as well, one may simply replace T by T u J. Uses elsewhere in the frozen folder: Proposition 3 of HULLS_12_E.md works with a window J, but it fills J first and does not use Corollary 4, so it is not affected.)

**C1 (cosmetic, J*, Section 3).** The values in the parenthesis "At x_1 = 1/6, q = 1: .217 instead of .660; at -1/6: .465 instead of .682" belong to a component of length .01, not .04. *New text:* "(At x_1 = 1/6, q = 1: .220 instead of .663; at -1/6: .467 instead of .684.)"

**C2 (cosmetic, J*).** The hypothesis A >= s_0 of Corollary 5 may be deleted (1.2 (a)). It is useful only for the sentence after the corollary: if A is at least the outer distance of the small component, it forces no weight on the left. The sentence about code/jopt.py (nothing better for components on one side) was not checked.

**C3 (cosmetic, thickening, 1.1).** "M(z)/Re z^{1/2} -> 1 at infinity" is unclear near the negative axis, where both functions vanish; and the growth of M is used without a word. *New text:* "Let M be the positive harmonic function in D with M = 0 on K_1 and M(x)/x^{1/2} -> 1 for x -> +inf; explicitly M(z) = Re(z-p+delta)^{1/2}-int_E (t-p+delta)^{1/2}d omega_z(t), omega_z the harmonic measure of D. So 0 < M(z) <= Re(z-p+delta)^{1/2} and |f(z)| <= C|z|^{1/2} for large |z|."

**C4 (credit, thickening, 1.2).** *Sentence to be added:* "The crossing argument is of the same type as in A. Volberg, P. Yuditskii, Mean type of functions of bounded characteristic and Martin functions in Denjoy domains, arXiv:1406.7737, Lemmas 4-6 and Theorem 6, where quotients of harmonic measures are compared with the Martin function, normalised at a point instead of by the flux."

**C5 (optional, thickening, Theorem 2).** The FIRST inequality of (2.1) is sharp: T = [0,L], P = [s,L-s], delta = 2s, L -> inf gives the quotient ((L-s)/(L+s))^{1/2} -> 1. Only the last step loses (comb: .4219 instead of 1/2).

**C6 (cosmetic, reproducibility).** The programs in code_energy cannot be run from the frozen folder: jstar.py, jstar2.py, jstar3.py import jq, jq2 and flux2.py imports flux, one_set_test from a temporary directory; jopt.py, quoted in Section 3, is missing. Add these five files and use relative paths. My own tests do not depend on them.

## 5. The points named in the task

| Point | Answer |
|---|---|
| (W1)-(W3) | correct for closed ranges, with the same A, A' in all terms |
| case (alpha), v > 1 | both points lie in the free interval on the right; the monotonicity (W3) is the only thing needed, and max{s,s_0}+1 in r is what gives it |
| steps (ii), (ii') | both mirrors in the allowed ranges, the order of points and mirrors is right, the image is x_1; the third condition of (1.1) is needed exactly in (ii) (without it points are not reached, 150 of 150 tests) |
| which x are covered | x_1, all of N, x >= max{x_1,A-x_1}, x <= -x_1-A'; and all points off T_0. The other x of K are not covered, and there the bound is false in general |
| Corollary 5 | correct; the majorant r° is really needed (2 of 6000 random cases fail without it) |
| 1.1, pole and signs | correct: pole of order one with coefficient 1, rho >= 0 on L only, both integrals in (1.3) with the sign - |
| 1.2, topology, unbounded V | correct in both cases for Gamma; V is thin at infinity, comparison with Re z^2 is legitimate |
| Theorem 2, midpoint | correct: windows disjoint, length <= delta, one end point in P |
| Section 3, only P is kept | correct: the light part costs Hv, contents of (S,P) are not larger than those of (S,T); at most as many components as T |

## 6. Two final paragraphs

**(1) What is answered.** The two texts are tools; they do not decide whether A(S,T) <= |S||T|/2 for all finite unions. Theorem J* removes the weak points x_1 near +-1/6 of J++: one far component at the distance about 1 on one side costs .22 beta or .47 beta instead of .66 beta, .68 beta there. Components that reach beyond the distance 1 stay expensive ([.7,1.3]: .71 beta, outer distance 2: .77 beta), and for far components on both sides the text gives no numbers. (3.1) makes the price of a removal explicit for EVERY partner, but the price (a_0 H gamma)^{1/2} is positive, so it can be used only where the removed part leaves a reserve. As always in this project the result concerns exponents for finite unions; I have not opened the sheet of the problem.

**(2) Novelty and credit (short search, authors checked on the pages).** Reflection and polarization for symmetric stable processes: D. Betsakos, Trans. AMS 356 (2004), doi 10.1090/S0002-9947-03-03298-7, and Some properties of alpha-harmonic measure, Colloq. Math. 111 (2008), doi 10.4064/cm111-2-8 (polarized domains). There the SET is changed by polarizations; here the set stays and the starting POINT is moved by admissible reflections. I found no source for the closure of the weights under two families of mirrors with different ranges. Flux inequality: closest relative Volberg-Yuditskii (C4); I found neither (1.1) nor Theorem 2. Explicit exit times for finite unions of intervals (used in my tests): H. Widom, A two-sided absorption problem, Proc. AMS 12 (1961) 862-869, last remark. For one interval as partner L. D. Abreu, M. Speckbacher, arXiv:2607.19192, claim the exact inequality; not checked by me.
