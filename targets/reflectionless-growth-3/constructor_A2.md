Curated by Paata Ivanisvili

# Ordered weights as complete parameters, II: two-sided sequences, blow-downs, unweighted hyperplanes (N060)

Problem N060. Constructor A, second report, 22 December 2026, 11:30 - 11:55 PT. It continues `constructor_A.md` (md5 ff431ed535d889378e0f8965f7a5d575), cited as [A]; its notation is kept: k(t) = sign(t)|t|^{-beta}, 0 < beta < 1, configurations, theta-equilibria, F_i - F_{i'}, gap identity (1), gaps g_i, numbers Q_{il}. "The paper" is `paper/reflectionless-products/main.tex`, version 17.

**Status: PARTIAL.** Proved: a sequence of weights is called light if no weight is comparable to the mass between it and the origin (for instance: bounded above and below, or periodic). For two-sided light sequences the k-reflectionless measure sum w_j delta_{p_j} is unique up to increasing affine maps, so with [A], Theorem 2, light two-sided sequences are complete parameters as well. The blow-down of every such measure is Lebesgue measure, and for light half-line sequences it is t_+^{beta/2} dt; so every light sequence gives a half-line measure whose mass is regularly varying of the critical index 1 + beta/2. Consequences: periodic weights force periodic positions, and the reflectionless measures that are surface measures of locally finite families of parallel hyperplanes (all weights equal) are, up to similarity, exactly three: one hyperplane, equally spaced hyperplanes, and one half-infinite family. Not proved: uniqueness for two-sided sequences that are not light.

## 1. Claims

**Definition.** A sequence (w_j), j = 0,1,2,..., of positive numbers with sum w_j = infinity is *light* if w_n/(w_0+...+w_n) -> 0. A sequence (w_j), j in Z, is light if (w_j)_{j>=0} and (w_{-j})_{j>=0} are light.

**Theorem 1 (blow-down).** Let (w_j), j in J, J = {0,1,...} or J = Z, be light, and let nu = sum_{j in J} w_j delta_{p_j} be k-reflectionless, p_j increasing in j, p_j -> infinity as j -> infinity and, if J = Z, p_j -> -infinity as j -> -infinity. Let c(R) = int (1+|t|/R)^{-1-beta} dnu(t) and nu_R(E) = nu(RE)/c(R). As R -> infinity, nu_R converges vaguely to a positive multiple of m_1 if J = Z and of t_+^{beta/2} dt if J = {0,1,...}. In particular, for every s > 0, as R -> infinity,
nu([0,sR])/nu([0,R]) -> s^{1+beta/2} if J = {0,1,...};  nu([0,sR])/nu([-R,0]) -> s if J = Z.

**Theorem 2 (uniqueness).** Let (w_j), j in Z, be light. If sum w_j delta_{p_j} and sum w_j delta_{q_j} are k-reflectionless, p_j and q_j increasing in j with limits +-infinity as j -> +-infinity, then q_j = a + b p_j for all j, for some a in R, b > 0.

**Corollary 3 (periodic weights).** If w_{j+n} = w_j > 0 for all j in Z and some n >= 1, and nu = sum_{j in Z} w_j delta_{p_j} is k-reflectionless, p_j increasing with limits +-infinity, then p_{j+n} = p_j + P for all j, for some P > 0. If all w_j are equal, the p_j form an arithmetic progression.

**Corollary 4 (unweighted hyperplanes).** Let d >= 2, s in (d-1,d), and let L_1, L_2, ... be a nonempty finite or infinite family of distinct parallel hyperplanes in R^d such that every ball meets finitely many of them. The measure sum_i H^{d-1}|_{L_i} is reflectionless for the s-Riesz transform if and only if, for a hyperplane L with unit normal v and some h > 0, the family is {L}, or {L + jhv : j in Z}, or {L + h P_j v : j >= 0}, where 0 = P_0 < P_1 = 1 < P_2 < ... is the solution P(1,1,1,...) of [A], Theorem 1.

## 2. Claim ledger

| Claim | Tag |
|---|---|
| Lemmas 1 - 4 | [proved] |
| Theorem 1 | [proved]; uses the paper: Lemma lem:vague, Corollaries M* and V* (first statements) |
| Theorem 2 | [proved]; uses Theorem 1 and [A] |
| Corollaries 3, 4 | [proved]; Corollary 4 uses the paper, Theorems A and F |
| Monotone response to a dilation of the left exterior, 75 random examples (`code_A/check_left_dilation.py`) | [numerical], not used |
| Uniqueness for two-sided sequences that are not light | open |

## 3. Every two-sided solution compared with one fixed solution

**Lemma 1 (monotone response, two ends).** Let I = {a, a+1, ..., b} be a finite interval of integers, Q_{il} >= 0 (i != l in I), Lambda_i >= 0, R_i >= 0 with Lambda_i + R_i > 0, and suppose Q_{il} <= Q_{i+1,l} for l >= i+2, Q_{il} >= Q_{i+1,l} for l <= i-1, Lambda_i >= Lambda_{i+1}, R_i <= R_{i+1}. Then the system
sum_{l in I, l != i} Q_{il}(rho_i - rho_l) + (Lambda_i + R_i) rho_i = Lambda_i   (i in I)
has exactly one solution, and 1 >= rho_a >= rho_{a+1} >= ... >= rho_b >= 0.

Proof. Let N be the matrix of the system. As in [A], Lemma 7, N is strictly diagonally dominant with nonpositive off-diagonal entries, e^{-tN} has nonnegative entries and tends to 0 exponentially. Let f solve f' = -Nf + Lambda, f(0) = 0. Then f(t) -> N^{-1} Lambda = rho, f >= 0, and 1 - f solves (1-f)' = -N(1-f) + R (because N1 = Lambda + R) with initial value 1, so 1 - f >= 0. Let d_i = f_i - f_{i+1}. With R_i(m) and L_i(m) as in [A], Lemma 7, the same summation by parts gives
d'_i = sum_{m>i} [R_{i+1}(m) - R_i(m)] d_m + sum_{m<i} [L_i(m) - L_{i+1}(m)] d_m - [R_i(i) + L_{i+1}(i)] d_i + E_i,
E_i = Lambda_i(1-f_i) - R_i f_i - Lambda_{i+1}(1-f_{i+1}) + R_{i+1} f_{i+1} = -(Lambda_i+R_i) d_i + (Lambda_i - Lambda_{i+1})(1-f_{i+1}) + (R_{i+1}-R_i) f_{i+1}.
The coefficients of d_m, m != i, are >= 0 and the last two terms of E_i are >= 0, and d(0) = 0. So d(t) >= 0 for all t, and rho_i - rho_{i+1} = lim d_i(t) >= 0. QED

**Lemma 2 (limits of partial equilibria).** [A], Lemma 5 remains true, with theta_n = 0, if the p^{(n)} are only configurations on J_n for which (1) with theta = 0 holds for all gaps i in J_n with i < N_n, where N_n -> infinity.

Proof. The proof of [A], Lemma 5 uses (1), for each fixed i, only for the gaps 0, i and i+1 and for large n; the other particles, whether in equilibrium or not, enter only through the sums over j in (1) and (3). Lemma 4 of [A] is applied to the limit. QED

**Proposition 3.** Let (w_j), j in Z, be positive with infinite sums on both sides. There is a 0-equilibrium P^+ on Z with these weights such that for every 0-equilibrium q on Z with the same weights the sequence i -> g_i(q)/g_i(P^+) is nondecreasing.

Proof. *Step 1.* Fix q, m >= 0 and N > -m. Consider configurations on Z with weights w_j of the following form: z_j = q_j for j >= N; the gaps g_i, i in I = {-m, ..., N-1}, are free positive numbers; and g_l = S(q_{l+1} - q_l) for l <= -m-1, where S >= 1. We look for g(S) = (g_i(S))_{i in I} with g_i(1) = q_{i+1} - q_i and
F_{i+1} - F_i = 0 for all i in I.   (2)
Formula (4) of [A] holds here as well, with sums over all l in Z, l != i, for velocities g'_l = g_l rho_l with bounded rho: the additional sums over j <= -m-1 converge locally uniformly together with their derivatives, since sum w_j |q_j|^{-1-beta} < infinity, and sum_{l<i} Q_{il} = sum_{j<=i-1} w_j A_i(j)(z_i - z_j) < infinity. Lemma 6(i) of [A] holds with the same proof. Put Lambda_i = sum_{l<=-m-1} Q_{il} > 0 and R_i = sum_{l>=N} Q_{il} > 0. By Lemma 6(i), Lambda_i is nonincreasing and R_i is nondecreasing in i in I.
At a solution of (2), the derivative of (F_{i+1}-F_i)_{i in I} with respect to the free gaps, in the direction g'_l = g_l rho_l (l in I), is -g_i (N rho)_i with the matrix N of Lemma 1, which is invertible; the derivative with respect to log S is g_i Lambda_i (rho_l = 1 for l <= -m-1, rho_l = 0 otherwise). So the implicit function theorem gives a C^1 curve near every solution, and along it rho_i = dlog g_i/dlog S solves the system of Lemma 1. Hence
1 >= dlog g_{-m}/dlog S >= ... >= dlog g_{N-1}/dlog S >= 0.   (3)
So the g_i(S) are nondecreasing and at most g_i(1) S; the curve stays in a compact subset of (0,infinity)^I for S in a bounded interval, and it exists for all S >= 1.
*Step 2 (S -> infinity).* By the first inequality of [A], Lemma 2, for i = N-1, N-2, ..., -m (it uses (1) for the gap i only), g_i(S) <= C g_N with C independent of S, where g_N = q_{N+1} - q_N is fixed. So g_i(S) increases to a finite limit y_i. The contribution of the particles j < -m to the right side of (1) for the gap i in I is at most beta g_i sum_{j<-m} w_j (S(q_{-m} - q_j))^{-1-beta}, which tends to 0. So the configuration y^{(N)} on {j >= -m}, with gaps y_i for i in I and y_j = q_j for j >= N, satisfies (1) with theta = 0 for all gaps i in I, and by (3), y_i/g_i(q) is nonincreasing in i in I.
*Step 3 (N -> infinity).* Let P^{(m)} be the only 0-equilibrium on {j >= -m} with the weights (w_j)_{j >= -m} whose points number 0 and 1 are 0 and 1 ([A], Theorem 1, after a shift of the indices and an affine map). Normalize y^{(N)} by an affine map so that its first two points, with the indices -m and -m+1, are 0 and 1. By Lemma 2 (with J = {-m,-m+1,...}, indices shifted) a subsequence converges, point by point, to a 0-equilibrium on {j >= -m} with the weights w_j, which by [A], Theorem 1(b), is an affine image of P^{(m)}. Ratios of gaps do not change under affine maps up to a common factor. So g_i(P^{(m)})/g_i(q) is nonincreasing in i >= -m, for every 0-equilibrium q on Z.
*Step 4 (m -> infinity).* The P^{(m)} are normalized as required in [A], Lemma 5, with J = Z, J_m = {j >= -m} and theta_m = 0. So a subsequence of P^{(m)} converges to a 0-equilibrium P^+ on Z. The subsequence does not depend on q. So g_i(P^+)/g_i(q) is nonincreasing in i in Z for every q. QED

## 4. Blow-downs: proof of Theorem 1

By (C) of [A], p is a 0-equilibrium. A translation changes c(R) by a factor that tends to 1 and does not affect the statement, so let p_0 = 0.

**Step 1: g_i/p_i -> 0 as i -> infinity, and if J = Z, g_{-i-1}/|p_{-i}| -> 0.** Let i >= 1 and W_i = w_0 + ... + w_i. In (1) (theta = 0) keep the terms 0 <= j < i. Since t -> t^{-beta} - (t+g)^{-beta} is decreasing and p_i - p_j <= p_i,
(w_i + w_{i+1}) g_i^{-beta} >= W_{i-1} [p_i^{-beta} - (p_i+g_i)^{-beta}], that is, (w_i+w_{i+1})/W_{i-1} >= zeta(g_i/p_i), zeta(s) = s^beta [1 - (1+s)^{-beta}].
As w is light, the left side tends to 0; zeta is increasing on (0,infinity) with zeta(0+) = 0. So g_i/p_i -> 0. The left side is symmetric.
Consequently, for every A > 0 the largest length eta_k of the gaps of nu_{R_k} (that is, of the points p_j/R_k) that meet [0,A] (J = {0,1,...}) or [-A,A] (J = Z) tends to 0 whenever R_k -> infinity.

**Step 2: set-up.** Let R_k -> infinity, nu_k = nu_{R_k}, x_i = x_i^k = p_i/R_k. Then int (1+|t|)^{-1-beta} dnu_k = 1, so nu_k([-A,A]) <= (1+A)^{1+beta}, and we may assume that nu_k -> nu_* vaguely. All nu_k are k-reflectionless, so
W_k(x_i) := int [k(x_i - t) - k(-t) 1_{|t|>1}] dnu_k(t) = c_k for all i,
with one constant c_k. Constants C below do not depend on k.
*The constants c_k are bounded.* Let U_k(x) = int_{[-4,4]} |x-t|^{-beta} dnu_k(t). By Fubini's theorem int_1^2 U_k dx <= C. For large k there is x in (1+eta_k, 2-eta_k), not a particle, with U_k(x) <= C; let x_i < x < x_{i+1} be the neighbouring particles, both in (1,2). In W_k(x_i), the particles to the left within [-4,4] push with a positive sign, the push from the right within [-4,4] has modulus int_{x_i<t<=4}(t-x_i)^{-beta} dnu_k <= int_{x<t<=4}(t-x)^{-beta} dnu_k <= C, and the remaining terms are bounded by C (nu_k([-4,4]) <= C and |k(x_i-t)-k(-t)| <= C|t|^{-1-beta} for |t| > 4). So c_k >= -C. In the same way W_k(x_{i+1}) <= int_{-4<=t<x}(x-t)^{-beta} dnu_k + C <= C. So |c_k| <= C.

**Step 3: no mass escapes.** Let T_k(A) = int_{|t|>A} |t|^{-1-beta} dnu_k and tau = inf_A limsup_k T_k(A). Claim: tau = 0. Suppose tau > 0. Let B >= 4 and let x_i in (B,2B) be a particle. In W_k(x_i):
- the particles t in [0,x_i) contribute L_i + (at most) int_{(1,2B)} t^{-beta} dnu_k, L_i := int_{[0,x_i)} (x_i-t)^{-beta} dnu_k; the particle x_i itself contributes x_i^{-beta} nu_k({x_i}), which we include in the same integral;
- the particles t > x_i contribute -(t-x_i)^{-beta} + t^{-beta} <= 0, and for t > 4B at most -beta x_i t^{-1-beta};
- the particles t < 0 contribute at most nu_k([-1,0]) <= C for |t| <= 1; for |t| > 1 they contribute (x_i+|t|)^{-beta} - |t|^{-beta} <= 0, and for |t| > 4B at most -c_1 x_i |t|^{-1-beta}, c_1 = beta 2^{-1-beta}.
So c_k <= L_i + int_{(1,2B)} t^{-beta} dnu_k + C - c_1 B T_k(4B). With |c_k| <= C:
L_i >= c_1 B T_k(4B) - C - int_{[1,2B]} t^{-beta} dnu_k.
By vague convergence, limsup_k int_{[1,2B]} t^{-beta} dnu_k <= int_{[1,2B]} t^{-beta} dnu_*, and limsup_k nu_k([0,2B]) <= nu_*([0,2B]). Since int (1+|t|)^{-1-beta} dnu_* <= 1, the first bound is o(B) and the second o(B^{1+beta}) as B -> infinity (split at sqrt(B)). Fix B large and then infinitely many k with T_k(4B) >= tau/2; for these k (large) every particle x_i in (B,2B) has L_i >= c_1 tau B/4. If x in (B+eta_k, 2B-eta_k) is not a particle and x_i < x < x_{i+1}, then int_{[0,x)} (x-t)^{-beta} dnu_k >= L_{i+1} >= c_1 tau B/4. Integrating over x,
(B - 2 eta_k) c_1 tau B/4 <= int_B^{2B} dx int_{[0,x)} (x-t)^{-beta} dnu_k(t) <= (2B)^{1-beta}(1-beta)^{-1} nu_k([0,2B]).
Let k -> infinity and divide by B^2: c_1 tau/4 <= C B^{-1-beta} nu_*([0,2B]), and the right side tends to 0 as B -> infinity. For B large this is a contradiction. So tau = 0.
Since each T_k(A) -> 0 as A -> infinity, tau = 0 gives sup_k T_k(A) -> 0 as A -> infinity. By the paper, Lemma lem:vague, nu_* is k-reflectionless, and int (1+|t|)^{-1-beta} dnu_* = 1.

**Step 4: full support.** Claim: supp nu_* = R if J = Z, and supp nu_* = [0,infinity) if J = {0,1,...}. Otherwise there is a compact interval [a_1,b_1] of positive length, contained in R \ {-1,0,1} and, if J = {0,1,...}, in (0,infinity), with nu_*([a_1,b_1]) = 0; then nu_k([a_1,b_1]) -> 0. Let [a',b'] be contained in (a_1,b_1), l = b'-a' > 0, and
G_k(x) = int_{R \ [a_1,b_1]} [k(x-t) - k(-t)1_{|t|>1}] dnu_k(t), x in [a',b'].
Since |x-t| <= (1+|x|)(1+|t|), G_k'(x) = -beta int_{R\[a_1,b_1]} |x-t|^{-1-beta} dnu_k <= -kappa for large k, with some kappa > 0 independent of k. For a particle x_i in [a',b'],
c_k = G_k(x_i) + L_i - R_i + e_k, L_i = int_{[a_1,x_i)} (x_i-t)^{-beta} dnu_k, R_i = int_{(x_i,b_1]} (t-x_i)^{-beta} dnu_k, |e_k| <= nu_k([a_1,b_1]) -> 0.
D_k = G_k - c_k satisfies D_k(a'+l/4) - D_k(b'-l/4) >= kappa l/2, so either D_k >= kappa l/4 on [a',a'+l/4] or D_k <= -kappa l/4 on [b'-l/4,b'], for infinitely many k the same case. In the first case R_i = D_k(x_i) + L_i + e_k >= kappa l/8 for every particle x_i in [a',a'+l/4] and k large. If x in (a'+eta_k, a'+l/4) is not a particle and x_i < x < x_{i+1}, then int_{(x,b_1]} (t-x)^{-beta} dnu_k >= R_i >= kappa l/8, because the particles to the right of x are those with index > i, and they are closer to x than to x_i. Integrating over x,
(l/4 - eta_k) kappa l/8 <= int dx int_{(x,b_1]} (t-x)^{-beta} dnu_k(t) <= C nu_k([a_1,b_1]) -> 0,
a contradiction. The second case is symmetric, with L_i in place of R_i.

**Step 5: conclusion.** By the paper, Corollary M* (a k-reflectionless measure with support R is b m_1) and Corollary V* (with support [0,infinity) it is b t_+^{beta/2} dt), nu_* is a multiple of the measure in the statement, and the multiple is determined by int (1+|t|)^{-1-beta} dnu_* = 1. So the limit does not depend on the subsequence, and nu_R converges. The limit has no atoms, so nu_R([0,s]) and nu_R([-1,0]) converge to its values, which gives the last statement. QED

## 5. Uniqueness: proof of Theorem 2 and corollaries

*Proof of Theorem 2.* Let q be a 0-equilibrium on Z with light weights w, and P = P^+ the one of Proposition 3; r_i = g_i(q)/g_i(P) is nondecreasing. We show that r is constant; then q is the image of P under an increasing affine map, and Theorem 2 follows. Suppose r_{i-1} < r_i for some i. Shifting the indices, which preserves lightness, and translating q and P, we may assume i = 0 and q_0 = P_0 = 0. Then
q_j/P_j >= r_0 for j > 0,  |q_{j}|/|P_{j}| <= r_{-1} for j < 0.   (4)
For j >= 1 let j' be the least positive integer with w_{-1}+...+w_{-j'} >= w_1+...+w_j. Since w is light, (w_{-1}+...+w_{-j'})/(w_1+...+w_j) -> 1 as j -> infinity. Let mu = sum w_i delta_{P_i} and R = |P_{-j'}|. Then mu([0,P_j])/mu([-R,0]) -> 1. By Theorem 1, mu([0,sR])/mu([-R,0]) -> s for every s > 0. If P_j >= (1+eps)R for infinitely many j, then the limit of mu([0,P_j])/mu([-R,0]) along these j would be at least 1+eps; if P_j <= (1-eps)R, at most 1-eps. So P_j/|P_{-j'}| -> 1. The same holds for q, with the same j', since only the weights enter in the definition of j'. Hence (q_j/P_j)/(|q_{-j'}|/|P_{-j'}|) -> 1, but by (4) it is at least r_0/r_{-1} > 1, a contradiction. QED

*Proof of Corollary 3.* Periodic positive weights are light. Both p and (p_{j+n})_j are 0-equilibria with the weights w, so p_{j+n} = a + b p_j with b > 0 by Theorem 2. If b != 1, then with x = a/(1-b), p_{j+kn} - x = b^k (p_j - x) for all k in Z, so p_{j+kn} -> x as k -> infinity or as k -> -infinity, against p_j -> +-infinity. So b = 1 and P = a > 0. For equal weights take n = 1. QED

*Proof of Corollary 4.* After a rigid motion the measure is m_{d-1} (x) nu, nu = sum_i delta_{t_i} with distinct points t_i without finite accumulation point; by the paper, Theorem A, it is reflectionless if and only if nu is k-reflectionless. If the family is finite, nu is a single atom by the paper, Theorem F, and a single atom is k-reflectionless. If it is infinite and bounded on one side, then, after a reflection if necessary (which preserves k-reflectionlessness; it is absorbed in the choice of v), [A], Theorem 1 with all weights 1 applies. If it is unbounded on both sides, the points form an arithmetic progression by Corollary 3; conversely, an arithmetic progression with equal weights is k-reflectionless (paper, Proposition B; in (C) of [A], the sum of k(p_i - p_j) over the points within distance T of p_i is 0 by symmetry, and changing the centre p_i to p_{i'} changes the index set by a bounded number of points at distance about T, which contribute O(T^{-beta})). QED

## 6. What this says about the question

- The source lists, among its examples, the unweighted family of equally spaced hyperplanes. By Corollary 4, among all unweighted locally finite families of parallel hyperplanes there is exactly one other infinite example, up to similarity: the half-infinite family with positions P(1,1,1,...).
- Which half-line measures have growth near R^{1+beta/2} (sheet, "still open")? By Theorem 1 every light sequence of masses gives one, with nu([0,sR])/nu([0,R]) -> s^{1+beta/2}, and distinct sequences give measures that are not images of one another under increasing affine maps. So this growth class is parametrized, within closed discrete supports, by all light sequences. (Growth comparable to R^{1+beta/2} in the strict sense, with two-sided constants, is not decided for each light sequence.)
- Open: two-sided sequences that are not light; supports with accumulation points or non-atomic parts; measures that are not product measures.

## 7. Literature

As in [A], Section 8. For equal particles on the whole line and summable forces, rigidity (equal spacing) is the subject of Georgakopoulos-Kolountzakis (2017) and of two unrefereed notes of 2026 (for the force d^{-s}, 1 < s <= 2, and for every strictly decreasing summable force; abstracts and introductions read). The case of Corollary 3 with equal weights is the analogous statement for the renormalized force d^{-beta}, 0 < beta < 1, which is not summable; I found no earlier statement of it. Theorem 1 uses the classification of the k-reflectionless measures with full support from the paper.

## 8. Steps an auditor should attack

1. Lemma 1: the formula for E_i, and 0 <= f <= 1.
2. Proposition 3, Step 1: particle N is pinned, the left exterior moves with the block and is dilated; no equilibrium is asked at the gaps outside I. Step 3 uses uniqueness on the half-line.
3. Theorem 1, Step 3: the signs of the dropped terms; the order of choices (B first, then k); the comparison L_{i+1} <= int_{[0,x)}(x-t)^{-beta} dnu_k for x_i < x < x_{i+1}.
4. Theorem 1, Step 4: light particles carry vanishing mass but must balance a force that is bounded below; the integral over x in the gaps makes this impossible because the gaps cover the interval (Step 1).
5. Theorem 2: j' depends only on the weights.

## 9. Proposed sheet text (LaTeX)

\item[(31)] \emph{Two-sided sequences and unweighted hyperplanes} (twentieth pass). Call a sequence of weights light if no weight is comparable to the mass between it and the origin. For light two-sided sequences the $k$-reflectionless measure $\sum_jw_j\delta_{p_j}$ is unique up to an increasing affine map, its blow-down is Lebesgue measure, and periodic weights force periodic positions; for light half-line sequences the blow-down is $t_+^{\beta/2}\dd t$, so $\nu([0,R])$ is regularly varying with the critical index $1+\beta/2$. Consequently, a locally finite family of parallel hyperplanes, all with the same weight, is reflectionless if and only if it is, up to similarity, a single hyperplane, the equally spaced family of the source, or one half-infinite family. The proof compares an arbitrary solution with the limit of half-line solutions: dilating the exterior on one side changes the gaps of a block monotonically, so the ratio of the gaps is monotone, and the blow-down shows that it takes the same value at both ends. New as far as we can tell.

## Errata after the audit (22 December 2026; nothing above was changed)
- G1. The macro \dd in Section 9 is not defined on the sheet: read t_+^{\beta/2}\,dt.
- G2. "Light" means w_n/(w_0+...+w_n) -> 0 (on both sides for two-sided sequences), as in the definition of Section 1.
