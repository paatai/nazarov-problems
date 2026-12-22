Curated by Paata Ivanisvili

# Hostile audit of `constructor_A.md` (N060, ordered weights as complete parameters)

Audited file: `targets/reflectionless-growth-3/constructor_A.md`, md5 ff431ed535d889378e0f8965f7a5d575, 202 lines, called [A] below. Audit 22 December 2026, 11:30 - 12:30 PT. "The paper" is `paper/reflectionless-products/main.tex`, version 17. No file `blind_*` of the target other than the statements named in the task was opened. Code: `code_audit_A/` (own programs; the programs of `code_A/` were read but not used).

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Lemmas 1 - 7, Proposition 8 | **VALID** |
| Theorem 1 (a), (b), (c), (d) and the bijection | **VALID** |
| Theorem 2 (two-sided existence) | **VALID** |
| Corollary 3 (hyperplanes, one constant density per hyperplane) | **VALID** |
| Status paragraph, Section 7 and the sheet text (30) | **VALID WITH FIXES** F1 - F3 (Section 4): as written they speak about all reflectionless measures carried by families of parallel hyperplanes; proved is the case of a constant density on each hyperplane, and the general sentence is false |

No gap was found in a proof. The fixes concern only the wording.

## 2. The definition and the normalization at infinity

This was the first point of attack: the sums sum_j w_j k(p_i - p_j) diverge in general, so the meaning of "reflectionless" depends on how the interaction with infinity is defined.

- The source defines the pairing for test functions f with int f dmu = 0; the far part is int R(f mu)(x)[1 - psi(x)] dmu(x) and converges absolutely, since int f dmu = 0 gives |R(f mu)(x)| = O(|x|^{-s-1}). No principal value at infinity and no choice of a constant enters. The paper uses the same definition for k (Section 1.2).
- For a locally finite atomic nu of restricted growth, every test function g has finitely many relevant values g(p_j). With sum g(p_j) w_j = 0 the definition gives l_nu(g) = - sum_j g(p_j) w_j (F_j - F_{j'}) for any fixed j', where F_j - F_{j'} is the absolutely convergent sum in (C). The values g(p_j) at finitely many atoms are arbitrary. So l_nu = 0 on all admissible g if and only if all differences F_j - F_{j'} vanish. This is a direct proof of (C); it is Corollary cor:discrete of the paper, which is the exact reference (the report cites Lemma lem:pointwise, from which it follows).
- So (C) is correct, and the normalization is the one of the source.

## 3. Line by line

**Lemma 1.** Signs checked: j = i gives w_i g_i^{-beta}, j = i+1 gives w_{i+1} g_i^{-beta}, the terms j > i+1 and j < i enter with the signs stated. The series converge absolutely by restricted growth. VALID.

**Lemma 2.** With g_i >= g_{i+1}, (g_i + g_{i+1})^{-beta} <= 2^{-beta} g_{i+1}^{-beta}, so the bracket is at least (1 - 2^{-beta}) g_{i+1}^{-beta}. Both bounds hold; the first uses (1) only for the gap i, the second only for the gap i+1 (this matters for report [A2]). VALID.

**Lemma 3.** The energy is continuous, coercive (1 - beta < 2) and strictly convex on the open cone, because t -> -t^{1-beta} is strictly convex and the quadratic term is strictly convex. No collision: moving the last point of a block of equal points to the right by delta changes the energy by -c delta^{1-beta} + O(delta) with c = (1-beta)^{-1} w_b (w_a + ... + w_{b-1}) > 0. A minimizer in the interior is the unique critical point. Scaling: b p is a b^{-1-beta} theta-equilibrium. VALID.

**Lemma 4.** For J = {0,1,...} and J = Z all dropped terms have the stated sign (0 <= i <= m): for j > m, p_j^{-beta} - (p_j - p_i)^{-beta} <= 0; for j < 0, (p_i + |p_j|)^{-beta} - |p_j|^{-beta} <= 0; the term j = 0 contributes nothing to Phi_m. Summation over i <= m with the weights w_i cancels the double sum. If theta > 0, then A_m/M_m -> infinity (p_i -> infinity and M_m -> infinity), so Phi_m -> infinity; this is needed for Phi_m/Phi' -> 1, and it is available. Chebyshev's inequality is applied to two increasing sequences with the weights a_j = w_j p_j^{-1-beta}, whose sum over j > N is at most eps: M' Phi' <= eps sum_{N<j<=m} w_j p_j <= eps A_m. VALID.

**Lemma 5.** (3) follows from (1) at i = 0 with g_0 = 1: (t-1)^{-beta} - t^{-beta} >= beta t^{-1-beta} and t^{-beta} - (1+t)^{-beta} >= beta (1+t)^{-1-beta}. By Lemma 2 every gap with a fixed index stays in a compact subset of (0,infinity): no collision and no escape at a fixed index. Fatou's lemma gives restricted growth of the limit, and infinite mass on a side forces p_j -> +-infinity on that side (the total mass in a bounded set is finite). The tail |j| > N contributes g_i tau_{n,N}(1 + O(eta_{n,N})) with the same number tau_{n,N} for every i, because each term is beta g_i w_j |p_j|^{-1-beta} times ((p_j - xi)/p_j)^{-1-beta} with bounded xi and |p_j| >= |p_{+-N}|. So the limit is a Theta-equilibrium with one constant Theta, and Lemma 4 gives Theta = 0. The order of the limits (n first, then N) is correct. VALID.

**Theorem 1(a), Theorem 2.** Lemma 5 with the finite equilibria of Lemma 3, theta_n > 0 after the normalization. If sum w_j < infinity, the measure is finite with infinitely many atoms, against Theorem F of the paper. In Theorem 2 the hypothesis of infinite mass on both sides is used exactly where p_j -> +-infinity is needed. VALID.

**Lemma 6.** (4) was derived again and tested against difference quotients (`checks.py`, item 1: relative error below 1e-8 for 200 random configurations). Monotonicity of Q in i for l >= i+2 and l <= i-1 is the monotonicity of |z_j - x|^{-2-beta} on the two sides of z_j; the excluded cases l = i+1 and l = i are not used later. The exchange of the sums over j and l is justified, since only finitely many points move. VALID.

**Lemma 7.** N is strictly diagonally dominant with nonpositive off-diagonal entries. The summation by parts was checked: the coefficient of d_i in d_i' is -(R_i(i) + L_{i+1}(i) + K_i), the coefficients of d_m, m != i, are nonnegative by the monotonicity of Q, and the source term (K_{i+1} - K_i) f_{i+1} is nonnegative. So d >= 0. VALID. (`checks.py`, item 2: no violation in 200 random cases.)

**Proposition 8.** Only the gaps 0,...,n-1 are kept in equilibrium with the confinement theta; the particle n is fixed and the exterior is frozen, so no equation is asked at the gaps i >= n. K_i = (1+beta) theta + sum_{l>=n} Q_{il} is nondecreasing by Lemma 6(i) (for i+1 <= n-1 and l >= n one has l >= i+2). The curve exists for all theta: the gaps decrease, and they are bounded below on bounded intervals of theta by (8). As theta -> infinity, h_i = theta^{1/(1+beta)} g_i is nondecreasing and at most (w_i + w_{i+1})^{1/(1+beta)}, the exterior contributes O(theta^{-beta/(1+beta)} g_i), and the limit solves the n equations for the n gaps of the n+1 particles 0,...,n; so it is gamma^{(n)}. The ratio g_i/g_0 is nondecreasing along the curve. VALID.

**Theorem 1(b).** (6) for an arbitrary 0-equilibrium q and the limit along the subsequence that defines p give g_i(q) <= g_i(p), so q_j <= p_j for all j >= 2. Equation (1) at the first gap has the same left side w_0 + w_1 for p and q, all weights are positive, and t -> (t-1)^{-beta} - t^{-beta} is strictly decreasing on (1,infinity); so q = p. The half-line enters here: the first gap has no particles on its left. This is the point that does not extend to J = Z, and the report says so. VALID.

**Theorem 1(c), (d), bijection.** (c) is Lemma 5 with theta_n = 0 and J_n = J, plus (b). The continuity is for termwise convergence of the weights; no uniformity in j is claimed. (d) is (6) for q = P(w) plus Lemma 5 and (b). The measure determines the ordered weights, the first point and the first gap. VALID.

**Corollary 3.** Theorem A of the paper. VALID.

**Consistency with known results.** Theorem F (finite measures), Theorem K, Theorem thm:regvar and Theorem thm:halfgrowth of the paper are consistent with Theorem 1: for equal weights the numerical growth exponent of p_j is near 1/(1+beta/2) (`exponent.py`). For periodic two-sided weights Theorem thm:discreteunique of the paper gives the same measures as Theorem 2. There is no overlap with `paper/reflectionless-growth` (power growth of measures with upper density bounds for 1 < s < d-1); there is no contradiction with sheet items (1) - (29), and Theorem 1 contains the infinite-dimensional strengthening of item (4) for half-line families.

## 4. Required fixes (wording only)

**F1 (overclaim).** The status paragraph ("all reflectionless measures ... that are carried by a locally finite infinite family of parallel hyperplanes in a half-space"), Section 7 ("a full description of one natural class, families of parallel hyperplanes") and the sheet text ("the reflectionless measures carried by locally finite infinite families of parallel hyperplanes in a half-space") must be restricted to measures sum_j w_j H^{d-1}|_{L+p_jv} with **one constant w_j > 0 on each hyperplane**. Corollary 3 is stated correctly.
The sentence without this restriction is false. *Example (mine).* Let L = {x_d = 0}, sigma = (1+beta)/2 and mu = (x_1)_+^sigma H^{d-1}|_L. Then mu is reflectionless for R^s, s = d-1+beta, it is carried by one hyperplane, and its density is not constant.
*Proof.* mu is diffuse, because s-1 = d-2+beta < d-1 and the density is locally bounded; it has restricted growth, because sigma-(s+1)+(d-1) = sigma-1-beta < 0. In the definition of the pairing <R(f mu),1>_mu the antisymmetrized near part converges absolutely, so it may be computed as the limit eps -> 0 over the pairs with |x_1-y_1| > eps. For x, y in L the kernel has no e_d-component, and integrating K(x-y) over the d-2 variables y_2,...,y_{d-1} gives c kappa(x_1-y_1) e_1 with kappa(t) = sign(t)|t|^{-1-beta}, c > 0. So the pairing is -c e_1 lim int f(y) W_eps(y_1) dmu(y), where W_eps(t) = int_{|t-u|>eps} [kappa(t-u) - kappa(-u)1_{|u|>1}] u_+^sigma du. For t > 0 let W be the principal value (eps -> 0). By Beta integrals W(t) - W(1) = (t^{sigma-beta}-1) C(sigma) with C(sigma) = Gamma(-beta)[Gamma(sigma+1)/Gamma(sigma+1-beta) - Gamma(beta-sigma)/Gamma(-sigma)], and for sigma = (1+beta)/2 both quotients are equal to (1+beta)/(1-beta) Gamma((1+beta)/2)/Gamma((1-beta)/2), so W is constant (this is the sigma-harmonicity of t_+^sigma). By scaling W_eps(t) - W(t) = -eps^{sigma-beta} h(t/eps), where h, the principal value over |t-u| < 1, is bounded on (0,infinity) because sigma > beta. So W_eps -> W uniformly on (0,infinity), up to the edge, and the pairing is a multiple of int f dmu = 0.
(`checks.py`, item 3: the field differences vanish for this exponent and agree with the formula for others; `half_plane.py`: the pairing for a test function that does not vanish at the edge.)
This example also answers two questions that the paper leaves open after Problem prob:nonproduct: mu(B(0,R)) = c R^{d-1+(1+beta)/2} has its exponent in (d-1,d), and mu is invariant neither under the translations parallel to a hyperplane nor under all orthogonal maps fixing a point. It needs a second independent check before it is used. For infinite families with every hyperplane charged I have no counterexample; there the sentence is unproved.

**F2 ("up to similarity").** The push-forward of H^{d-1}|_E under a dilation also multiplies the density. Say instead: the masses are arbitrary, and they determine the positions up to a translation and a dilation.

**F3 (comparison and credit).** "No description by finitely many parameters exists, and none by growth": the first part is sheet item (4); the second is vague and should be deleted. The credit should name Theorem thm:discreteunique of the paper for periodic families and Georgakopoulos-Kolountzakis for the comparison of forces at an extremal gap.

Optional: cite Corollary cor:discrete for (C); say in Theorem 1(c) that the convergence is termwise.

## 5. Numerical checks (own code, evidence only)

- `half_line.py` -> `half_line.txt`: harmonic, convex and concave confinements of the first n+1 particles approach the same normalized gaps (relative differences below 1e-5 for growing weights at n = 40; 1 to 9 percent and decreasing for bounded weights at n = 120), the normalized gaps decrease in n in all cases, as (d) says, and theta_n (for g_0 = 1) decreases.
- `exterior.py` -> `exterior.txt`, part A: Proposition 8 for 298 random blocks with random frozen exteriors, no violation.
- `checks.py` -> `checks.txt`: items 1 - 3 quoted above.
- `two_sided.py` -> `two_sided.txt`: two-sided blocks (see the audit of report [A2]).

## 6. Novelty

Sources searched on 22 December 2026, 11:46 - 12:20 PT: arXiv (listing search and full texts of the closest papers), web search. No result came from a copy of this repository. Closest: Georgakopoulos-Kolountzakis, arXiv:1604.01649 (identical particles, summable forces, extremal gap); pile-ups, arXiv:2105.07163 and the papers cited there (identical particles at a barrier); two unrefereed notes of 2026 named in the report (identical particles on the whole line). None treats prescribed unequal weights in an infinite system, or existence for all weights. Verdict: **new as far as I can tell**; the variational treatment of the finite problem is standard, and the comparison at the first gap is the known extremal-gap mechanism.

## 7. Wording accepted for the sheet

\item[(30)] \emph{Ordered weights as complete parameters} (twentieth pass). For every sequence $w_0,w_1,\dots$ of positive numbers with $\sum_jw_j=\infty$ there are points $p_0<p_1<\dots\to\infty$ such that $\sum_jw_j\delta_{p_j}$ is $k$-reflectionless, and they are unique up to an increasing affine map; if $\sum_jw_j<\infty$, there are none. Normalized by $p_0=0$ and $p_1=1$, they depend continuously on the weights (termwise), and they are the limits of the normalized equilibria of the first $n$ particles in a harmonic confinement. So the $k$-reflectionless measures whose support is infinite, bounded below and without finite accumulation points are parametrized one-to-one by such sequences, a translation and a dilation. In $\R^d$ this describes all reflectionless measures $\sum_jw_j\mathcal H^{d-1}|_{L+p_jv}$ with one constant weight $w_j>0$ on each hyperplane and $p_0<p_1<\dots\to\infty$: the weights are arbitrary with infinite sum, and they determine the positions up to a translation and a dilation. For two-sided sequences with infinite mass on both sides existence holds. Existence: neighbouring gaps are comparable with constants depending only on the weights, and a virial inequality with Chebyshev's sum inequality shows that no confining force survives in the limit. Uniqueness: when a finite block of particles is squeezed by a growing confinement, the logarithmic derivatives of its gaps are monotone along the block, because the associated jump chain on the gaps is stochastically monotone; so among all solutions the constructed one has the largest gaps relative to the first gap, and comparing the forces at the first gap gives equality (for equal particles the comparison at an extremal gap is due to Georgakopoulos and Kolountzakis). New as far as we can tell.

## 8. Optional text for the example in F1 (only after a second independent check)

\item[(33)] \emph{Half-hyperplanes}. Let $L$ be a hyperplane, $e$ a unit vector parallel to $L$ and $\sigma=\frac{s-d+2}2$. Then $(x\cdot e)_+^{\sigma}\,\mathcal H^{d-1}|_L$ is reflectionless for $R^s$: integration along $L\cap e^\perp$ leaves the kernel $\operatorname{sign}(t)|t|^{-2\sigma}$ on the line, whose field of $t_+^\sigma\,dt$ is constant on $(0,\infty)$, because $t_+^\sigma$ is $\sigma$-harmonic there. This measure is neither a product measure of (1) nor rotation invariant, its density on the hyperplane is not constant, and its mass in $B(0,R)$ is a multiple of $R^{(s+d)/2}$; so growth exponents in $(d-1,d)$ occur.
