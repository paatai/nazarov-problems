Curated by Paata Ivanisvili

# Ordered masses as complete parameters, III: arbitrary mass structures on a half-line (N060)

Problem N060. Constructor A, third report, 22 December 2026, 11:45 - 12:15 PT. It continues `constructor_A.md` (md5 ff431ed535d889378e0f8965f7a5d575), cited as [A]. Notation: 0 < beta < 1, k(t) = sign(t)|t|^{-beta}, k(0) = 0, a(t) = beta|t|^{-1-beta}, theta-equilibria, F_i - F_{i'}, gap identity (1) of [A]. "The paper" is `paper/reflectionless-products/main.tex`, version 17.

**Status: PARTIAL (a complete description of a large class, with accumulation points of atoms and non-atomic parts allowed).** Proved: let nu be a k-reflectionless measure on the line whose support has a first point p_0 and a second point p_1, both isolated (two leading atoms), the rest being arbitrary: atoms accumulating anywhere, non-atomic parts, nowhere dense supports. Such measures are parametrized one-to-one by the masses a_0, a_1 > 0 of the two atoms, an ARBITRARY family of pairwise disjoint bounded intervals (s,s'] of the half-axis (0,infinity) of masses (each interval is an atom of mass s'-s; the complement is the non-atomic part), a translation and a dilation. In other words: every locally finite measure of infinite mass on a half-line becomes, after two extra atoms are placed in front of it, reflectionless by exactly one increasing rearrangement that does not merge masses. Moreover (Theorem 3) every mass structure occurs on a half-line, without any condition at the left end: every locally finite measure of infinite mass on a half-line has an increasing rearrangement, merging no masses, that is k-reflectionless. This answers the question of the source in the negative direction as far as finite parameter descriptions are concerned, and gives the full description for the class with two leading atoms. NOT claimed: uniqueness for half-line measures whose support does not begin with two isolated points (it is known for locally finite supports, [A]), general mass structures on the whole line, measures that are not product measures.

## 1. Claims

**Definition.** Let mu be a locally finite positive Borel measure on [0,infinity) or on (1,infinity) with infinite total mass and N(x) = mu((-infinity,x]). The *mass structure* of mu is the family S(mu) of the intervals (N(x-), N(x)], x an atom of mu. It is a family of pairwise disjoint bounded intervals (s,s'] of (0,infinity).

(Every such family S occurs: take the image of Lebesgue measure on (0,infinity) under the map that sends (s,s'] to s for (s,s'] in S and is the identity elsewhere. Two measures have the same mass structure if and only if one is the image of the other under a nondecreasing map that merges no masses.)

**Theorem 1.** Let a_0, a_1 > 0 and let S be a family of pairwise disjoint bounded intervals (s,s'] of (0,infinity). There is exactly one positive measure nu' on R, finite on bounded sets, of infinite mass, carried by (1,infinity) and with mass structure S, such that
nu = a_0 delta_0 + a_1 delta_1 + nu' is k-reflectionless.

**Corollary 2.** The map (a_0,a_1,S,p,b) -> image of the measure nu of Theorem 1 under x -> p + bx is a bijection from (0,infinity)^2 x {families S} x R x (0,infinity) onto the set of the k-reflectionless measures nu for which supp nu has a smallest element p_0, supp nu \ {p_0} has a smallest element p_1, and p_1 is an atom, p_0 < p_1 (nu is then not finite, and both points are isolated in supp nu). In R^d, d >= 2, s in (d-1,d), beta = s-d+1, the measures m_{d-1} (x) nu with these nu are reflectionless for the s-Riesz transform.

**Theorem 3 (every mass structure occurs).** For every family S of pairwise disjoint bounded intervals (s,s'] of (0,infinity) there is a k-reflectionless measure nu of infinite mass with supp nu contained in [0,infinity) and mass structure S. Equivalently: for every locally finite positive measure mu of infinite mass on [0,infinity) there is a nondecreasing function T such that T_#mu is k-reflectionless and T merges no masses (the masses of the atoms of T_#mu are those of mu, in the same order).

## 2. Claim ledger

| Claim | Tag |
|---|---|
| Lemma 1 (compactness), Lemma 2 (squeezing with an arbitrary exterior) | [proved] |
| Theorem 1, existence | [proved]; uses [A], Theorem 1(a), and from the paper Theorem F, Lemmas lem:pointwise and lem:vague |
| Theorem 1, uniqueness | [proved]; uses moreover from the paper Proposition prop:windowdiscrete, Theorems thm:IPs (atoms are isolated), thm:noSC (no singular continuous part) and Corollary cor:H1all ((H1) holds for every k-reflectionless measure) |
| Corollary 2 | [proved]; uses Theorem A of the paper |
| Theorem 3 | [proved]; uses the same facts as the existence part of Theorem 1 |
| Uniqueness up to affine maps for a general mass structure S | open; known if the intervals of S form a locally finite partition ([A]) and if S begins with two adjacent intervals (0,a_0], (a_0,a_0+a_1] (Theorem 1) |

## 3. Partitions and a compactness lemma

Fix a_0, a_1 and S, and enumerate S = {J_1, J_2, ...} (finite, infinite or empty). For n >= 1 let P_n be a locally finite partition of (0,infinity) into intervals (s,s'] ("cells") such that J_1, ..., J_n are cells and all other cells have length <= 1/n.

*Discrete measures.* Let L in (0,infinity] be an end point of a cell of P_n, or infinity. The weights a_0, a_1, followed by the lengths of the cells of P_n contained in (0,L], in their order, are called the weights (n,L). Let a theta-equilibrium of these weights be given, normalized so that its first two points are 0 and 1. We write X(m) for the position of the particle that belongs to the cell containing m in (0,L); X is a nondecreasing left-continuous step function with values in (1,infinity), different on different cells. The measure is a_0 delta_0 + a_1 delta_1 + X_#(m_1 on (0,L)).

**Lemma 1 (compactness).** Let n_k -> infinity, L_k -> infinity, theta_k >= 0, and for each k let a theta_k-equilibrium of the weights (n_k,L_k) be given, normalized by 0 and 1, with position function X_k and measure nu_k. Then a subsequence of X_k converges almost everywhere on (0,infinity) to a left-continuous nondecreasing function X : (0,infinity) -> (1,infinity), nu' = X_#m_1 is locally finite, has infinite mass and mass structure S, and a_0 delta_0 + a_1 delta_1 + nu' is k-reflectionless.

Proof. C denotes constants that do not depend on k. Identity (1) of [A] for the first gap reads
theta_k + int_0^{L_k} [ (X_k - 1)^{-beta} - X_k^{-beta} ] dm = a_0 + a_1.   (2)
So theta_k <= C and int X_k^{-1-beta} dm <= C; hence nu_k([0,A]) <= C(1+A)^{1+beta} for A >= 1. By Helly's theorem, after passing to a subsequence, X_k(m) -> X(m) for all m > 0 outside a countable set, X nondecreasing with values in [1,infinity], and we take X left-continuous. Then nu_k -> nu := a_0 delta_0 + a_1 delta_1 + X_#(m_1 on {X < infinity}) vaguely (dominated convergence, since {X_k <= A} is contained in an interval (0,C(1+A)^{1+beta}]).

*(i) An inequality.* The proof of [A], Lemma 4 gives, before any term is dropped, for a theta-equilibrium with first point p_0 = 0 and every index m >= 1,
theta A_m + sum_{i<=m} w_i sum_{j>m} w_j[(p_j-p_i)^{-beta} - p_j^{-beta}] = M_m Phi_m.
Since (p_j-p_i)^{-beta} - p_j^{-beta} >= beta p_i p_j^{-1-beta}, with T_m = sum_{j>m} w_j p_j^{-1-beta}:
(theta + beta T_m) A_m <= M_m Phi_m,  M_m = sum_{i<=m} w_i, A_m = sum_{i<=m} w_i p_i, Phi_m = sum_{1<=j<=m} w_j p_j^{-beta} <= M_m,   (3)
the last bound because p_1 = 1.

*(ii) A variant of the limit theorem.* If theta_k -> 0 and sup_k int_{t>A} t^{-1-beta} dnu_k -> 0 as A -> infinity, then nu is k-reflectionless. Indeed W_{nu_k}(x) = theta_k x + c_k at the particles x, so by the paper, Lemma lem:pointwise, ell_{nu_k}(g) = -theta_k int g(x) x dnu_k(x) for all Lipschitz g with compact support and int g dnu_k = 0; this tends to 0 for functions g with common support and common bound. The proof of Lemma lem:vague of the paper uses ell_{nu_k}(g_k) = 0 only for such functions g_k and only in the limit k -> infinity; it applies without change if ell_{nu_k}(g_k) -> 0.

*(iii) X is finite.* Let M_* = sup{m : X(m) < infinity} (0 if the set is empty) and suppose M_* < infinity. Then X_k(m) -> infinity for every m > M_*. Let m(k) be the index of the particle that belongs to the cell containing M_*+1. The length of this cell is at most 1 or the length of the interval of S containing M_*+1; so M_{m(k)} <= C. As A_{m(k)} >= int_{M_*+1/2}^{M_*+1} X_k dm -> infinity, (3) gives theta_k -> 0 and T_{m(k)} -> 0. The particles that belong to masses between M_*+delta and the end of that cell are at distance at least X_k(M_*+delta) -> infinity and have total mass <= C. So for every delta > 0 and A >= 1, limsup_k int_{t>A} t^{-1-beta} dnu_k <= (M_*+delta) A^{-1-beta}. By (ii), nu is k-reflectionless. But nu is finite, of mass a_0 + a_1 + M_*, and has atoms at 0 and at 1, against Theorem F of the paper. So X < infinity on (0,infinity), and nu has infinite mass.

*(iv) nu is k-reflectionless.* Let A > 1 with nu({A}) = 0. Apply (3) to the last particle in [0,A] and let k -> infinity; all functions involved are continuous on [1,A]:
limsup_k (theta_k + beta int_{t>A} t^{-1-beta} dnu_k) <= M(A) Phi(A)/A_1(A), M(A) = nu([0,A]), Phi(A) = int_{[1,A]} t^{-beta} dnu, A_1(A) = int_{[0,A]} t dnu.
The right side tends to 0 as A -> infinity. This is the last part of the proof of [A], Lemma 4: int_{t>=1} t^{-1-beta} dnu <= C, M(A) -> infinity, hence A_1(A)/M(A) -> infinity; if Phi is bounded we are done; otherwise, for eps > 0 choose D with int_{t>D} t^{-1-beta} dnu <= eps; Chebyshev's inequality for the increasing functions t^{1+beta} and t and the measure t^{-1-beta} dnu on (D,A] gives nu((D,A]) int_{(D,A]} t^{-beta} dnu <= eps A_1(A), and M(A)/nu((D,A]) -> 1, Phi(A)/int_{(D,A]} t^{-beta} dnu -> 1. So theta_k -> 0 and the tails are uniformly small, and (ii) applies.

*(v) No merging.* We claim: X > 1, and if X is constant on an interval (u,v), u < v, then (u,v) is contained in an interval of S. Suppose first that X = y on (u,v) and that (u,v) is contained in no interval of S. Then some s_0 in (u,v) is not an interior point of an interval of S (otherwise the connected set (u,v) would be covered by the disjoint open sets int J_j, hence contained in one of them). For large k there is an end point s_k of a cell of P_{n_k} with s_k -> s_0: the cell containing s_0 has length <= 1/n_k or is some J_j = (s,s'] with s_0 = s'. Choose eta > 0 with u+2eta < s_0 < v-2eta such that X_k -> X at u+eta and v-eta. Then r_k = X_k(v-eta) - X_k(u+eta) -> 0, and for large k the masses in G_- = (u+eta,s_k] and G_+ = (s_k,v-eta) are at least eta, with 0 < X_k(m') - X_k(m) <= r_k for m in G_-, m' in G_+.
For D in (y+1,y+2) let E_k(D) be the integral of (X_k(m')-X_k(m))^{-beta} over X_k(m) <= D < X_k(m') <= y+6. Then int_{y+1}^{y+2} E_k(D) dD <= int int (X_k(m')-X_k(m))^{1-beta} over X_k(m) <= X_k(m') <= y+6, which is <= C. So there is D_k in (y+1,y+2) with E_k(D_k) <= C. Let H = {m > s_k : X_k(m) <= D_k}; for large k it contains G_+. We integrate W_{nu_k}(x) = theta_k x + c_k over the particles of H. Here c_k = W_{nu_k}(0) = int_{|t|<=1} k(-t) dnu_k(t) = -a_1, so the integral is at most C. On the other hand W_{nu_k}(x) = int [k(x-t) - k(-t)1_{|t|>1}] dnu_k(t), and -k(-t) = t^{-beta} >= 0 for t > 0. The interactions inside H cancel. The particles to the left of H push to the right, and those of G_- push G_+ with a total force at least eta^2 r_k^{-beta}. The particles t > D_k contribute at least -E_k(D_k) - C, because for t > y+6 and x <= y+2, -(t-x)^{-beta} + t^{-beta} >= -C t^{-1-beta}. So the integral is at least eta^2 r_k^{-beta} - C -> infinity, a contradiction.
If X(m) = 1 for some m > 0, then X = 1 on (0,m), and the same argument applies with s_k replaced by 0, G_+ = (0,m-eta), and the atom a_1 delta_1 in place of G_-: the push is at least a_1 (m-2eta) r_k^{-beta}, r_k = X_k(m-eta) - 1 -> 0. This proves the claim.

*(vi) Mass structure.* For k large, J_j is a cell, so X_k and hence X is constant on J_j. By (v) the maximal intervals of constancy of X are exactly the J_j, and X takes different values on different J_j. These intervals are the mass structure of nu' = X_#m_1. nu' is locally finite, since int X^{-1-beta} dm <= C by Fatou's lemma, and is carried by (1,infinity). QED

**Existence in Theorem 1.** By [A], Theorem 1(a), the weights (n,infinity) (their sum is infinite) have a 0-equilibrium with the first points 0 and 1. Apply Lemma 1 with n_k = k, L_k = infinity, theta_k = 0.

## 4. Squeezing with an arbitrary exterior

**Lemma 2.** Let n >= 2, z_0 < ... < z_n, w_0, ..., w_n > 0, and let nu_e != 0 be a positive measure on [z_n+delta, infinity), delta > 0, with int (1+|t|)^{-1-beta} dnu_e < infinity. Suppose that for 0 <= i <= n-1
F_{i+1} - F_i := sum_{j<=n} w_j[k(z_{i+1}-z_j) - k(z_i-z_j)] + int [k(z_{i+1}-t) - k(z_i-t)] dnu_e(t) = 0.
Then (z_{i+1}-z_i)/(z_1-z_0) <= gamma_i/gamma_0 for 0 <= i <= n-1, where gamma_0, ..., gamma_{n-1} are the gaps of the 1-equilibrium of the weights w_0, ..., w_n ([A], Lemma 3).

Proof. This is [A], Proposition 8, where the frozen exterior was a sequence of particles; we indicate the changes. For t > z_n let A_i(t) be the mean of beta(1+beta)(t-x)^{-2-beta} over the gap i. Keep z_n and nu_e fixed and let g'_l = g_l rho_l, l <= n-1. A mass at t contributes to (F_{i+1}-F_i)' the term g_i A_i(t) sum_{l=i+1}^{n-1} g_l rho_l - a(t-z_i) g_i rho_i, and
a(t-z_i) g_i = g_i A_i(t)(t-z_{i+1}) + beta[k(z_{i+1}-t) - k(z_i-t)], t - z_{i+1} = sum_{l=i+1}^{n-1} g_l + (t-z_n).
Hence, with Q_{il} = g_l( sum_{l<j<=n} w_j A_i(j) + int A_i dnu_e ) for i < l <= n-1, Q_{il} as in [A] for l < i, and kappa_i = int A_i(t)(t-z_n) dnu_e(t) in (0,infinity),
(F_{i+1}-F_i)' = -g_i { sum_{l != i, l <= n-1} Q_{il}(rho_i-rho_l) + kappa_i rho_i } - beta(F_{i+1}-F_i) rho_i.
A_i(t) <= A_{i+1}(t) for i+1 <= n-1 and t > z_n, so Q_{il} <= Q_{i+1,l} for l >= i+2 and kappa_i <= kappa_{i+1}; for l <= i-1 nothing changes. So Lemma 7 of [A] applies with K_i = (1+beta)theta + kappa_i, and the rest of the proof of Proposition 8 is the same; in the limit theta -> infinity the exterior contributes at most theta^{-beta/(1+beta)} g_i int a(t-z_n) dnu_e -> 0, because t - z_n >= delta. QED

## 5. Uniqueness in Theorem 1

Let nu^1 = a_0 delta_0 + a_1 delta_1 + X^1_#m_1 and nu^2 = a_0 delta_0 + a_1 delta_1 + X^2_#m_1 be two measures as in Theorem 1, X^r : (0,infinity) -> (1,infinity) nondecreasing and left-continuous (the quantile functions of the measures nu'). By Corollary cor:H1all and Lemma lem:pointwise of the paper, W_{nu^r} is constant nu^r-almost everywhere, in particular W_{nu^r}(1) = W_{nu^r}(0), that is,

int_0^infinity [ (X^r - 1)^{-beta} - (X^r)^{-beta} ] dm = a_0 + a_1.   (4)

**Step 1: common good levels.** Call M > 0 good if for r = 1, 2 there is b_r > 1 of finite upper density for nu^r (limsup_{h->0} nu^r([b_r-h,b_r+h])/h < infinity) with nu^r((1,b_r]) = M. There are arbitrarily large good M, with the following additional property: the last cell in (0,M] of every partition considered below begins at a point M' with M' -> infinity as M -> infinity. *Case 1: S is not contained in a bounded interval.* Take M = s' for (s,s'] = J_j in S; since the J_j are disjoint, s -> infinity along a subsequence. The atom of nu^r that belongs to J_j is an isolated point of supp nu^r (paper, Theorem thm:IPs), so a point b_r slightly to the right of it has no mass nearby, and nu^r((1,b_r]) = s'. *Case 2: all intervals of S lie in (0,s_*].* On (X^r(s_*),infinity), nu^r has no atoms, so it is absolutely continuous there (paper, Theorem thm:noSC). Lebesgue-almost every point has finite upper density for nu^r (paper, Lemma lem:goodwindow(a)), so nu^r-almost every point beyond X^r(s_*) has it; hence, for almost every M > s_*, b_r = X^r(M) has it, and nu^r((1,b_r]) = M because there are no atoms. So almost every M > s_* is good.

**Step 2: an upper bound by confined equilibria.** Let M be good. For n >= 1 let P_n(M) be the partition of (0,M] by the cells of P_n contained in (0,M] and, if M is interior to a cell, the remaining piece of that cell (in Case 1, for n >= j, M is an end point of a cell; in Case 2, for n large, the piece has length <= 1/n). Fix r. Omega = (-1,b_r] is a good window for nu^r in the sense of the paper, Section 19.1. Consider the discrete window problem for nu^r and the partition of the mass interval of Omega into the cells of the atoms 0 and 1 and the cells of P_n(M). By the paper, Proposition prop:windowdiscrete: (a) it has a unique minimizer q_0 < q_1 < ... < q_N, whose particles in the open interval (-1,b_r) feel the total force c^r, and only the first particle can lie at -1 and only the last one at b_r; (c) as n -> infinity, the step function of the positions converges to X^r in L^1(0,M), and q_0 -> 0, q_1 -> 1. (The hypothesis of (c) holds: every fixed finite set of atoms consists of cells for large n, and the largest length of the other cells tends to 0.) So for large n the particles 0, ..., N-1 feel the same total force c^r, that is, the hypothesis of Lemma 2 holds for z_i = q_i (0 <= i <= N-1), with the exterior nu_e consisting of the last particle at q_N > q_{N-1} and of nu^r restricted to (b_r,infinity). Let Gamma_{n,M}(m), for m in (0,M'), M' the left end point of the last cell of P_n(M), be the position function of the equilibrium of the weights a_0, a_1 and the lengths of the cells of P_n(M) other than the last one, in a harmonic confinement, normalized by an affine map so that its first two points are 0 and 1. It does not depend on r. Lemma 2 gives
(q_i - q_0)/(q_1 - q_0) <= the corresponding value of Gamma_{n,M}.
Hence for every eps > 0 the measure of {m in (0,M') : Gamma_{n,M}(m) < X^r(m) - eps} tends to 0 as n -> infinity, for r = 1, 2.

**Step 3: conclusion.** Let M_k -> infinity be good levels as in Step 1 and choose n_k >= k such that, with L_k = M'_k -> infinity,
|{ m in (0,L_k) : Gamma_{n_k,M_k}(m) < max(X^1(m),X^2(m)) - 2^{-k} }| <= 2^{-k}.
The functions Gamma_{n_k,M_k} are the position functions of theta_k-equilibria of the weights (n_k,L_k), theta_k > 0, normalized by 0 and 1. By Lemma 1 a subsequence converges almost everywhere to a function X for which nu = a_0 delta_0 + a_1 delta_1 + X_#m_1 is k-reflectionless and X_#m_1 is locally finite, of infinite mass, carried by (1,infinity), with mass structure S. By the Borel-Cantelli lemma X >= max(X^1,X^2) almost everywhere. (4) holds for X as well. As t -> (t-1)^{-beta} - t^{-beta} is strictly decreasing on (1,infinity), X^1 = X = X^2 almost everywhere, hence everywhere by left-continuity. This proves the uniqueness in Theorem 1. QED

*Proof of Corollary 2.* For every S and a_0, a_1 the measure nu of Theorem 1 has the stated form: 0 is an isolated point of supp nu, 1 is an atom, hence an isolated point of supp nu (paper, Theorem thm:IPs). Conversely, let nu be as in the corollary. It is not finite (Theorem F), p_0 is an isolated point of the support, hence an atom, and after an affine map p_0 = 0 and p_1 = 1; the rest nu' of nu is carried by (1,infinity), is locally finite and has infinite mass; with its mass structure S, Theorem 1 says that nu' is the measure of Theorem 1. The parameters are determined by nu. Affine maps preserve k-reflectionlessness (paper, Remark rem:dilation), and the statement in R^d is Theorem A of the paper. QED

## 6. Every mass structure occurs: proof of Theorem 3

Let S = {J_1, J_2, ...}, let P_n be the partitions of Section 3, and let a_S be the length of the interval of S that begins at 0, a_S = 0 if there is none. By [A], Theorem 1(a), the lengths of the cells of P_n, in their order, are the weights of a 0-equilibrium with first point 0; let X_n(m) be its position function (X_n = 0 on the first cell) and nu_n = (X_n)_#m_1. We dilate it so that
int (1+t)^{-1-beta} dnu_n = kappa_0 := a_S + 1.   (5)
This is possible for large n: as a function of the dilation factor the left side decreases continuously from infinity to the length of the first cell, which is a_S or at most 1/n. C denotes constants independent of n. By (5), nu_n([0,A]) <= C(1+A)^{1+beta}. After passing to a subsequence, X_n -> X in [0,infinity] outside a countable set, X nondecreasing and left-continuous, and nu_n -> nu := X_#(m_1 on {X < infinity}) vaguely. We write W_{nu_n} = c_n on the particles; c_n = W_{nu_n}(0) = -int_{(0,1]} t^{-beta} dnu_n <= 0.

**(a) X(m) < infinity for some m > 0.** Suppose X = infinity on (0,infinity); then a_S = 0. Let G be the set of the particles that belong to the cells up to the one containing the mass 1; its mass M_n is between 1 and C. Let e(x) = int_{outside G} [(t-x)^{-beta} - t^{-beta}] dnu_n(t) for x at most the largest position in G; e is convex and increasing, e(0) = 0, e(x) >= beta x T_n, T_n = int_{outside G} t^{-1-beta} dnu_n. The equations F_i - F_0 = 0 for i in G read sum_{j in G} w_j k(x_i-x_j) = e(x_i) + C_n with a constant C_n, and multiplying by w_i and summing over G gives C_n = -e_G, e_G the mean of e over G. So the push R_i on the particle i in G from the particles of G to its right satisfies R_i >= e_G - e(x_i). Let b_n = X_n(1/2) -> infinity. The masses in (1/2,1) are at positions >= b_n, so e_G >= e(b_n)/(2M_n). By convexity e(x) <= (x/b_n) e(b_n) for x <= b_n. With q = 1/(4M_n), therefore, R_i >= e(b_n)/(4M_n) >= c b_n T_n whenever x_i <= q b_n, where c > 0 does not depend on n. If x in (0,q b_n) is not a particle and x_i < x < x_{i+1} (there is a particle at 0), then int_{G, t>x} (t-x)^{-beta} dnu_n >= R_i. Integrating over x in (0,q b_n),
q b_n c b_n T_n <= int_G dnu_n(t) int_{0<x<min(t,q b_n)} (t-x)^{-beta} dx <= C b_n^{1-beta}, so T_n <= C b_n^{-1-beta} -> 0.
For every delta > 0 the masses between delta and the end of G are at positions >= X_n(delta) -> infinity. So the left side of (5) is at most delta + o(1), a contradiction.

**(b) c_n is bounded.** By (a) there are A_1 >= 1 and eta_0 > 0 with nu_n([0,A_1]) >= eta_0 for large n. As in Lemma 1(v), there is D in (A_1,2A_1), depending on n, for which the integral of (t-x)^{-beta} over x <= D < t <= 6A_1 with respect to nu_n x nu_n is at most C. Integrate W_{nu_n} = c_n over [0,D]: the interactions inside cancel, the terms t^{-beta} 1_{t>1} are >= 0, the particles in (D,6A_1] contribute at least -C, and so do those beyond 6A_1. So c_n nu_n([0,D]) >= -C, and c_n >= -C. Hence int_{(0,1]} t^{-beta} dnu_n = -c_n <= C.

**(c) X < infinity on (0,infinity).** Let M_* = sup{m : X(m) < infinity} > 0 and suppose M_* < infinity. The inequality (3) holds with theta = 0 and Phi_m <= int_{(0,1]} t^{-beta} dnu_n + M_m <= C + M_m. So the argument of Lemma 1(iii) applies: the tails of nu_n are uniformly small, nu is k-reflectionless and finite, and int (1+t)^{-1-beta} dnu = kappa_0 > 0. By Theorem F of the paper, nu = M_* delta_y, and M_* >= kappa_0 > a_S. So X = y on (0,M_*), and (0,M_*) is contained in no interval of S. This contradicts (e) below, whose proof does not use (c).

**(d) nu is k-reflectionless.** As in Lemma 1(iv), with Phi(A) replaced by C + int_{[1,A]} t^{-beta} dnu, which bounds limsup_n int_{(0,A]} t^{-beta} dnu_n; the right side still tends to 0, because M(A)/A_1(A) -> 0.

**(e) No merging.** If X = y on (u,v), 0 <= u < v, y in [0,infinity), then (u,v) is contained in an interval of S. The proof of Lemma 1(v) applies: it uses only that nu_n([0,y+6]) <= C, int t^{-1-beta} 1_{t>y+6} dnu_n <= C, and that c_n is bounded above; here c_n <= 0.

As in Lemma 1(vi), the mass structure of nu = X_#m_1 is S. The equivalent formulation follows by taking for S the mass structure of mu and T(x) = X(N(x)), N(x) = mu([0,x]) (T = X(0+) where N = 0): if Q is the left-continuous quantile function of mu, then N(Q(m)) is the right end point of J if m lies in an interval J of S, and N(Q(m)) = m for all other m, with countably many exceptions (left end points of intervals of S); so T(Q(m)) = X(m) for all but countably many m > 0, and T_#mu = X_#m_1. QED

## 7. Remarks

1. (Size of the class.) The parameter S is an arbitrary family of disjoint intervals: for instance the atoms may have the order type of the rational numbers, with arbitrary summable masses in every bounded mass interval, together with a non-atomic part of arbitrary amount between them. By the paper the resulting support is then nowhere dense where atoms are dense in the order, every atom is isolated, and the non-atomic part is absolutely continuous, whatever measure one starts from.
2. (Relation with [A].) If the intervals of S form a locally finite partition of (0,infinity), the measures are those of [A], Theorem 1.
3. (What the two atoms are for.) They fix the scale: the identity (2) at the first gap gives compactness, and (4) gives uniqueness. For a half-line measure whose support begins differently, for example with a non-atomic part as for t_+^{beta/2} dt (S empty), existence is Theorem 3. Uniqueness up to affine maps should hold as well, but (4) is not available; for S empty it is Corollary V* of the paper.

## 8. Steps an auditor should attack

1. Lemma 1 (iii): the case M_* = 0, and the use of (3) with Phi_m <= M_m.
2. Lemma 1 (ii): the modification of Lemma lem:vague.
3. Lemma 1 (v): c_k = -a_1 (the cut-off in W is |t| > 1, and the only particle in 0 < |t| <= 1 is at 1); the signs of the omitted terms; H contains G_+.
4. Section 5, Step 1: in Case 2 the good levels have full measure; this uses that nu^r is absolutely continuous beyond its last atom.
5. Section 5, Step 2: only the last particle may sit at the wall b_r; it is put into the exterior, so all force differences used are zero. The confined equilibrium does not depend on r.
6. Step 3: L_k -> infinity in both cases.
7. Section 6 (a): the direction of the inequality R_i >= e_G - e(x_i), and that every x in (0,q b_n) has a particle on its left (the one at 0); (c) uses (e), and (e) does not use (c).

## 9. Literature

As in [A], Section 8. The periodic analogue (minimizers over monotone rearrangements of a reference measure) is in the paper, Sections 16 - 18; existence and uniqueness for prescribed ordered masses in a non-periodic setting are new as far as I can tell.

## 10. Proposed sheet text (LaTeX)

\item[(32)] \emph{Arbitrary mass structures behind two atoms} (twentieth pass). The mass structure of a measure on a half-line is the family of the intervals of the mass axis that are atoms. For all $a_0,a_1>0$ and every family $S$ of pairwise disjoint bounded intervals of $(0,\infty)$ there is exactly one locally finite measure $\nu'$ of infinite mass on $(1,\infty)$ with mass structure $S$ such that $a_0\delta_0+a_1\delta_1+\nu'$ is $k$-reflectionless. So the $k$-reflectionless measures whose support begins with two isolated points are parametrized one-to-one by $(a_0,a_1,S)$, a translation and a dilation: every locally finite measure of infinite mass on a half-line, preceded by two atoms, becomes reflectionless by exactly one increasing rearrangement that merges no masses. Moreover every mass structure occurs: every locally finite measure of infinite mass on a half-line has an increasing rearrangement, merging no masses, that is $k$-reflectionless. The proof passes to the limit in the discrete case, using the discrete window problems and the structure theorems above. New as far as we can tell.

## Errata after the audit (22 December 2026; nothing above was changed)
- H1 (Section 5, Step 2). Proposition prop:windowdiscrete(c) of the paper asks that the first n atoms of the list are contained in distinct cells of the n-th partition. P_n(M) has this property for the first h(n) atoms, in the order of the enumeration of S, with h(n) -> infinity or h(n) equal to their number. Every subsequence contains a further subsequence n_i with h(n_i) >= i (if there are infinitely many atoms); along it the hypothesis holds with i in place of n, and the other cells have length at most max(1/n_i, sup_{j>i} w_j) -> 0, because the masses of the atoms in the window are summable. So (c) holds along the whole sequence.
- H2. "T merges no masses" means S(T_# mu) = S(mu).
- H3. "Exactly one increasing rearrangement": for given positions and masses of the two atoms, and for the image measure. That no finite list of finitely parametrized families suffices is sheet item (4).
- The partitions P_n have finitely many cells in (0,L] for every finite L. The periodic analogue is in Sections 15 - 18 of the paper.
