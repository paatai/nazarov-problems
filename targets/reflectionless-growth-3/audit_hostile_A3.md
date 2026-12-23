Curated by Paata Ivanisvili

# Hostile audit of `constructor_A3.md` (N060, arbitrary mass structures on a half-line)

Audited file: `targets/reflectionless-growth-3/constructor_A3.md`, md5 a616f5410109547501a382a33063e69f, 139 lines, called [A3]. It rests on `constructor_A.md` ([A], md5 ff431ed535d889378e0f8965f7a5d575), audited in `audit_hostile_A.md`. Audit 22 December 2026, 11:57 - 12:40 PT. "The paper" is `paper/reflectionless-products/main.tex`, version 17. No file `blind_*` for this report was opened. Code: `code_audit_A/` (own programs).

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Lemma 1 (compactness), Lemma 2 (squeezing with an arbitrary exterior) | **VALID** |
| Theorem 1, existence | **VALID** |
| Theorem 1, uniqueness | **VALID WITH FIXES** H1 (one sentence for the use of the paper's Proposition prop:windowdiscrete(c)) |
| Corollary 2 (one-to-one parametrization) | **VALID** |
| Theorem 3 (every mass structure occurs) | **VALID**; the informal phrase "merges no masses" must be defined, H2 |
| Sheet text (32) | **VALID WITH FIXES** H2, H3 |

No gap was found that affects a statement.

## 2. The inputs from the paper

- *Theorem F, Lemma lem:pointwise, Lemma lem:vague:* as in the audits of [A] and [A2]. Lemma 1(ii) needs the proof of lem:vague, not only its statement: that proof uses l_{nu_n}(g_n) = 0 for functions g_n with common support and common bound, inside a limit. For a theta_k-equilibrium l_{nu_k}(g) = -theta_k int g(x) x dnu_k, which is O(theta_k) for such functions. So o(1) replaces 0, and the variant is correct.
- *Theorem thm:IPs (atoms are isolated), Theorem thm:noSC (the non-atomic part is absolutely continuous), Corollary cor:H1all ((H1) always holds):* used as stated, for arbitrary k-reflectionless measures; the parts used carry no one-check marker. (H1) is used only for identity (4), where both points 0 and 1 are isolated atoms.
- *Proposition prop:windowdiscrete:* (a) unique ordered minimizer, equal total force c on the particles inside the open window, only the first and the last particle may sit at a wall; (c) convergence of the position functions to the quantile function in L^1. Hypotheses: nu is k-reflectionless, not a single atom, and the window is good (end points of finite upper density). All are satisfied by nu^r and (-1,b_r]. For (c) see H1.
- *[A], Theorem 1(a), Lemmas 3, 4, 7, Proposition 8:* valid by the first audit.

No circularity: none of these results uses existence or uniqueness for prescribed masses.

## 3. Line by line

**Definition.** Every family S of disjoint bounded intervals (s,s'] occurs (checked for the map given in the report). The quantile function Q satisfies N(Q(m)) = m off the intervals of S and countably many masses, and N(Q(m)) is the right end point on an interval of S.

**Lemma 1, beginning.** (2) is identity (1) of [A] at the first gap, which has length 1. It bounds theta_k and int X_k^{-1-beta} dm, hence the mass of [0,A] uniformly in k. Helly's theorem and the vague convergence nu_k -> nu are correct, also where X = infinity.

**(i)** The identity comes from F_i - F_0 = theta p_i, multiplied by w_i and summed over i <= m; the terms j > m were dropped in [A] and are kept here. The factor beta p_i p_j^{-1-beta} is a lower bound by the mean value theorem. Phi_m <= M_m, because every particle except the first is at distance at least 1 from 0. VALID.

**(iii)** This is the main new point: masses could escape to infinity at a finite mass level M_*. The cell that contains M_*+1 has bounded length (at most 1, or the length of a fixed interval of S), so M_{m(k)} <= C while A_{m(k)} -> infinity; (3) gives theta_k -> 0 and T_{m(k)} -> 0. The tails are then uniformly small, nu is k-reflectionless by (ii), finite, and has at least the two atoms 0 and 1; Theorem F excludes this. The case M_* = 0 is included (nu = a_0 delta_0 + a_1 delta_1). VALID. The two atoms are used here; without them the limit could be a single atom, and Theorem 3 needs a separate argument, which is given.

**(iv)** (3) at the last particle in [0,A], with nu({A}) = 0, passes to the limit; the quotient M(A)Phi(A)/A_1(A) tends to 0 by Chebyshev's inequality as in [A], Lemma 4, since now M(A) -> infinity. VALID.

**(v)** If X were constant on an interval (u,v) contained in no interval of S, there would be end points s_k of cells near a fixed interior point s_0, with mass at least eta on both sides within distance r_k -> 0. The force on H = {m > s_k : X_k(m) <= D_k} is computed twice. Upper bound: theta_k D_k |H| + c_k |H| with c_k = -a_1 (the only particle t with 0 < |t| <= 1 is the one at 1); correct. Lower bound: the interactions inside H cancel, the particles on the left of H push to the right with at least eta^2 r_k^{-beta}, the terms t^{-beta} 1_{t>1} are nonnegative, the particles in (D_k,y+6] cost E_k(D_k) <= C by the choice of D_k (an average over D), and those beyond y+6 cost at most C int t^{-1-beta} dnu_k. H is a union of whole cells, because s_k is an end point of a cell and X_k is constant on cells; this is needed for the cancellation and holds. The case X = 1 on (0,m) is the same with the atom a_1 as the left block. VALID.

**(vi)** The maximal intervals of constancy of X are exactly the intervals of S, with different values. VALID.

**Existence.** Immediate from Lemma 1 with theta_k = 0. VALID.

**Lemma 2.** The identity a(t-z_i) g_i = g_i A_i(t)(t-z_{i+1}) + beta[k(z_{i+1}-t) - k(z_i-t)] and the derivative formula were derived again. kappa_i is finite (A_i(t)(t-z_n) = O(t^{-1-beta})), positive (nu_e != 0) and nondecreasing in i. t - z_n >= delta gives the vanishing of the exterior after the rescaling. The conclusion compares with the harmonic equilibrium of the weights w_0,...,w_n, the last of which is the frozen particle. VALID. (`exterior.py`, part A: 298 random blocks with random frozen exteriors, no violation of the inequality.)

**Uniqueness, Step 1.** Case 1: the left end points of the intervals of S are unbounded along a sequence, because two disjoint intervals cannot both contain a given long interval. A point slightly to the right of an isolated atom has zero density. Case 2: beyond the last interval of S there are no atoms, nu^r is absolutely continuous there, almost every point has finite upper density, and the masses M for which X^r(M) is a bad point form a null set, since X^r_# m_1 = nu'^r. So a common M for r = 1, 2 exists. VALID.

**Step 2.** For large n the first particle is not at the wall -1, because q_0 -> 0; the last one may be at b_r and is put into the exterior. The force differences of the other particles vanish, and the exterior (the last particle and nu^r beyond b_r) lies at a positive distance from q_{N-1} and is not zero. So Lemma 2 applies to the particles 0,...,N-1. The confined equilibrium on the right side depends only on the masses, not on r. Convergence of the step functions in L^1 and q_0 -> 0, q_1 -> 1 give the lower bound for Gamma in measure. VALID with H1.

**Step 3.** L_k = M'_k -> infinity in both cases. Gamma is a theta_k-equilibrium of the weights (n_k,L_k), because M'_k is an end point of a cell of P_{n_k}. Lemma 1 gives a k-reflectionless limit with the same data, Borel-Cantelli gives X >= max(X^1,X^2) almost everywhere, and (4), the identity at the first gap, for the three functions gives equality, since the integrand is strictly decreasing in the position. VALID.

**Corollary 2.** p_0 is isolated, hence an atom; p_1 is an atom by hypothesis, hence isolated. The measure is infinite by Theorem F. The parameters are determined by the measure. VALID.

**Theorem 3 (a).** Escape of all mass from a neighbourhood of the first particle is excluded as follows. e is convex with e(0) = 0; the mean of e over G is at least e(b_n)/(2M_n); a particle in the first part (0,q b_n) therefore needs a push from the right of at least e(b_n)/(4M_n) >= c b_n T_n; averaged over x this costs at most C b_n^{1-beta}. The sign R_i = L_i + e_G - e(x_i) >= e_G - e(x_i) is correct. Every x in (0,q b_n) has a particle of G on its left (the one at 0) and one on its right (b_n <= max G). So T_n -> 0, and the normalization (5) with kappa_0 = a_S + 1 > 0 is violated. VALID.
**(b)** c_n <= 0 by the formula at the particle 0; the lower bound uses the mass eta_0 in [0,A_1] from (a). VALID.
**(c)** With Phi_m <= C + M_m the argument of Lemma 1(iii) applies. The limit would be a finite k-reflectionless measure of mass M_* >= kappa_0 > a_S, hence one atom of mass M_*, which contradicts (e) because no interval of S contains (0,M_*). (e) is proved without (c). VALID. The normalization (5) is chosen exactly so that this last step works.
**(d), (e)** As in Lemma 1; in (e) only an upper bound for c_n is needed, and c_n <= 0. VALID.
**Equivalent formulation.** T(x) = X(N(x)) satisfies T(Q(m)) = X(m) off countably many m. VALID.

**Consistency.** S empty gives t_+^{beta/2} dt (Corollary V\*, up to affine maps), and S = {(0,a]} is realized by the measure of Theorem J of the paper. A locally finite partition gives [A]. The result does not contradict (NS)-type statements of the paper: the non-atomic part is absolutely continuous after the rearrangement, whatever it was before.

**Numerics (evidence only).** `mass_structure.py`: for a mixed structure (atoms (0.5,1.5], (2,4], (3m,3m+1], non-atomic elsewhere) the positions X(m) computed with cells 1/8 and 1/24 and with confinements of length 10, 28, 64 converge, the masses on both sides of an atom stay separated from it, and for S empty the quantile function approaches that of t_+^{beta/2} dt.

## 4. Required fixes

**H1 (Section 5, Step 2).** Proposition prop:windowdiscrete(c) asks that the first n atoms of the list are contained in distinct cells of the n-th partition. P_n(M) has this property only for the first h(n) atoms, in the order of the enumeration of S, with h(n) -> infinity (or h(n) equal to their number if they are finitely many). Add: "Every subsequence contains a further subsequence n_i with h(n_i) >= i; along it the hypothesis holds with i in place of n, and the other cells have length at most max(1/n_i, sup_{j>i} w_j) -> 0, because the masses of the atoms in the window are summable. So (c) holds along the whole sequence."

**H2 (definition).** "T merges no masses (the masses of the atoms of T_# mu are those of mu, in the same order)" is not a precise definition: a map can collapse non-atomic mass into a new atom and still produce the same ordered family of masses (for example if mu has infinitely many atoms, all of mass 1, and non-atomic mass at least 1 between two of them). Define it by S(T_# mu) = S(mu). This is what the proof shows.

**H3 (wording of the summary and the sheet).** (i) "becomes reflectionless by exactly one increasing rearrangement" holds for given positions and masses of the two atoms, and for the image measure (the map is unique only up to null sets). (ii) "This answers the question of the source in the negative direction as far as finite parameter descriptions are concerned": this is already sheet item (4).

Optional: say that P_n has finitely many cells in (0,L] for every finite L ("locally finite partition of (0,infinity)" does not exclude accumulation at 0). "Almost every point has finite upper density" is in the proof of Lemma lem:goodwindow(a), not in its statement. The periodic analogue is in Sections 15 - 18 of the paper.

## 5. Novelty

For equal or unequal finite systems the convexity in the positions is standard, and the periodic analogue (minimizers over monotone rearrangements) is in the paper. For infinite non-periodic systems with prescribed masses, atoms accumulating or not, nothing was found (arXiv listing search, full texts of the closest papers, web search, 22 December 2026). Verdict: **new as far as I can tell.**

## 6. Wording accepted for the sheet

\item[(32)] \emph{Arbitrary mass structures behind two atoms} (twentieth pass). For a measure $\nu'$ of infinite mass on a half-line, finite on bounded sets, with $N(x)=\nu'((-\infty,x])$, call the family of the intervals $(N(x-),N(x)]$, $x$ an atom, its mass structure. For all $a_0,a_1>0$ and every family $S$ of pairwise disjoint bounded intervals $(s,s']\subset(0,\infty)$ there is exactly one such measure $\nu'$ on $(1,\infty)$ with mass structure $S$ for which $a_0\delta_0+a_1\delta_1+\nu'$ is $k$-reflectionless. So the $k$-reflectionless measures whose support begins with two isolated points are parametrized one-to-one by $(a_0,a_1,S)$, a translation and a dilation; the atoms may accumulate and a non-atomic part is allowed. In other words, a measure of infinite mass on a half-line, preceded by two atoms with given masses and positions, becomes reflectionless by exactly one monotone rearrangement that keeps its mass structure. Moreover every mass structure occurs: every measure of infinite mass on a half-line, finite on bounded sets, has a monotone rearrangement with the same mass structure that is $k$-reflectionless (its uniqueness up to affine maps is open in general). The proof passes to the limit in the discrete case, using the discrete window problems and the structure theorems above. New as far as we can tell.
