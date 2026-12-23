Curated by Paata Ivanisvili

# Hostile audit of `constructor_A2.md` (N060, two-sided sequences, blow-downs, unweighted hyperplanes)

Audited file: `targets/reflectionless-growth-3/constructor_A2.md`, md5 822637562de96d8ba66d771c091a24bc, 125 lines, called [A2]. It rests on `constructor_A.md` ([A], md5 ff431ed535d889378e0f8965f7a5d575), which is audited in `audit_hostile_A.md`. Audit 22 December 2026, 11:40 - 12:35 PT. "The paper" is `paper/reflectionless-products/main.tex`, version 17. No file `blind_*` for this report was opened. Code: `code_audit_A/` (own programs).

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Lemma 1, Lemma 2, Proposition 3 | **VALID** |
| Theorem 1 (blow-down of light sequences) | **VALID** |
| Theorem 2 (uniqueness for two-sided light sequences) | **VALID** |
| Corollary 3 (periodic weights force periodic positions) | **VALID** |
| Corollary 4 (unweighted hyperplanes: exactly three families) | **VALID** |
| Sheet text (31) | **VALID WITH FIXES** G1, G2 (Section 4) |

No gap was found in a proof.

## 2. The inputs from the paper

- *Lemma lem:vague.* Exact hypothesis: nu_n k-reflectionless, nu_n -> nu vaguely, sup_n int_{|t|>T} |t|^{-1-beta} dnu_n -> 0 as T -> infinity. No energy condition is needed. The lemma was confirmed by both checks of its pass. In [A2] the hypothesis is Step 3 of the proof of Theorem 1. The reduction from "inf_A limsup_k T_k(A) = 0" to "sup_k T_k(A) -> 0" is correct, because every single T_k(A) tends to 0 and T_k is nonincreasing in A.
- *Corollary M\* (support R) and Corollary V\* (support [0,infinity)).* Only the first statements are used. They hold for every k-reflectionless measure with this support, without the energy condition and without a hypothesis on atoms, and carry no one-check marker. The limit nu_* must have full support; this is Step 4, so the classification is not used in a circular way.
- *Theorem A, Theorem F.* Used in Corollary 4 as stated in the paper. The measures of Corollary 4 are finite or infinite sums of unweighted surface measures, so the density on each hyperplane is constant and fix F1 of the audit of [A] does not concern this corollary.
- *[A], Theorem 1 and Lemmas 2, 5, 6, 7.* Valid by the first audit. [A2] uses Theorem 1(b) for J = {-m,-m+1,...}, which is a shift of the indices.

## 3. Line by line

**Lemma 1.** N is strictly diagonally dominant, since Lambda_i + R_i > 0. With f' = -Nf + Lambda, f(0) = 0, the variation of constants formula and e^{-tN} >= 0 give f >= 0; N1 = Lambda + R gives (1-f)' = -N(1-f) + R and 1 - f >= 0. The formula for E_i was derived again: Lambda_i(1-f_i) - Lambda_{i+1}(1-f_{i+1}) = -Lambda_i d_i + (Lambda_i - Lambda_{i+1})(1-f_{i+1}), and -R_i f_i + R_{i+1} f_{i+1} = -R_i d_i + (R_{i+1}-R_i) f_{i+1}. Both source terms are nonnegative exactly because 0 <= f <= 1. The coefficients of d_m, m != i, are those of [A], Lemma 7. VALID. (`checks.py`, item 2: 200 random cases without violation.)

**Lemma 2.** In [A], Lemma 5, equation (1) is used for the gap 0 (bound (3)), for the gaps i and i+1 (Lemma 2 of [A]) and for the gap i in the limit; for fixed i these are finitely many gaps, so N_n -> infinity suffices. The particles outside the equilibrium block enter only through sums with a sign. Lemma 4 of [A] is applied to the limit, which is an equilibrium at all gaps. VALID.

**Proposition 3, Step 1.** The points z_j, j >= N, are frozen, the exterior on the left is dilated by S and moves with the block. For the velocities g'_l = g_l rho_l with rho_l = 1 for l <= -m-1 and bounded rho, formula (4) of [A] holds with sums over all l: for a gap i in I the sum over the moving particles j <= -m-1 converges locally uniformly with its derivatives, because |z_j - z_i| is comparable to S|q_j|. sum_{l<i} Q_{il} = sum_{j<=i-1} w_j A_i(j)(z_i - z_j) is finite. At a solution of (2) the term -beta(F_{i+1}-F_i) rho_i vanishes, so the linearized system is the one of Lemma 1 with Lambda_i = sum_{l<=-m-1} Q_{il}, R_i = sum_{l>=N} Q_{il}; monotonicity of Lambda and R is [A], Lemma 6(i) (l <= -m-1 <= i-1 and l >= N >= i+2 for i+1 in I). The curve exists for all S >= 1, since 0 <= dlog g_i/dlog S <= 1. VALID.
**Step 2.** The bound g_i(S) <= C g_N uses the first inequality of [A], Lemma 2, for i = N-1,...,-m; it needs equation (1) only at the gap i, and the gap N is frozen. So the g_i(S) have finite limits, and the dilated exterior disappears with a force O(S^{-1-beta}). The limit has the property (3), that is, y_i/g_i(q) is nonincreasing in i. VALID.
**Step 3.** N -> infinity with fixed m and q: Lemma 2 applies with J = {-m,...}, since the block of gaps in equilibrium grows to J. The limit is a 0-equilibrium on {j >= -m}; uniqueness on the half-line identifies it with P^{(m)} up to an affine map, for the whole sequence. Monotone ratios pass to the limit. VALID.
**Step 4.** The subsequence of m that defines P^+ is chosen for the P^{(m)}, which do not depend on q. VALID. The proposition does not use lightness.

**Theorem 1, Step 1.** zeta(s) = s^beta(1-(1+s)^{-beta}) is increasing with zeta(0+) = 0. (w_i + w_{i+1})/W_{i-1} -> 0: for w_i this is lightness, and W_{i-1}/W_i -> 1 and w_{i+1}/W_{i+1} -> 0 give the second part. So g_i = o(p_i), and the largest rescaled gap that meets a bounded interval tends to 0 (gaps near 0 are bounded in the original scale). VALID.
**Step 2.** The bound for c_k compares a typical point x in (1,2) with its two neighbours. The comparison is in the right direction: the particles to the right of x_i are at least as close to x as to x_i, so the push on x_i from the right is at most the one-sided potential at x; the same on the left. VALID.
**Step 3.** Signs of all dropped terms checked: for x_i in (B,2B) a particle t > x_i contributes -(t-x_i)^{-beta} + t^{-beta} < 0; a particle t < -1 contributes (x_i+|t|)^{-beta} - |t|^{-beta} < 0; t in [-1,0) contributes at most 1 per unit mass. The order of the choices is correct: tau is fixed, then B is chosen large by means of the bounds o(B) and o(B^{1+beta}) for nu_*, then k from the infinite set where T_k(4B) >= tau/2. The final inequality c_1 tau/4 <= C B^{-1-beta} nu_*([0,2B]) contradicts the choice of B. The upper bounds by nu_* use closed sets, as they must. VALID.
**Step 4.** On an interval without limit mass the particles are still dense in the limit (Step 1), but carry mass o(1). The external field G_k has a derivative at most -kappa there, so it cannot be close to c_k on both quarters of the interval; the missing force must come from the particles inside, and the integral over x of the one-sided potential of a mass o(1) is o(1). The use of the gaps to pass from particles to almost every x is correct. VALID.
**Step 5.** M\* and V\* identify nu_*; the normalization fixes the factor; the limit has no atoms. VALID. For equal weights this gives p_j ~ C j^{1/(1+beta/2)} up to slowly varying factors, in agreement with the numerics.

**Theorem 2.** If r is not constant, r_{i-1} < r_i for some i, and (4) follows from the monotonicity on both sides of i. The index j' depends only on the weights, and by lightness the masses on both sides of the origin agree up to a factor 1 + o(1). Theorem 1 for J = Z (the blow-down is a multiple of m_1, with the same constant on both sides) gives P_j/|P_{-j'}| -> 1 and q_j/|q_{-j'}| -> 1. So the ratio r cannot have different "limits" at the two ends. VALID. Lightness on both sides is really used here (for non-light weights Theorem 1 fails).

**Corollary 3.** Periodic positive weights are light. The affine map T with p_{j+n} = T(p_j) cannot have a factor b != 1, since it would have a fixed point to which the p_{j+kn} converge at one end. VALID. It contains the uniqueness part of Theorem thm:discreteunique of the paper without assuming periodic positions.

**Corollary 4.** Finite families: Theorem F. Families in a half-space: after a reflection [A], Theorem 1, with all weights equal to 1. Families unbounded on both sides: Corollary 3 with n = 1. The converse for the arithmetic progression is Proposition B of the paper. VALID. A consistency check outside the range of the theorem: for the logarithmic interaction (formally beta = 1) equal charges in equilibrium are the zeros of solutions of f'' = q f with q constant or linear, that is, of the sine and of the Airy function, again one two-sided and one half-infinite family.

**Numerics (own code, evidence only).** `two_sided.py`: for blocks {-m,...,M} of a two-sided sequence in a harmonic confinement, the normalized gaps for m << M, m >> M and m = M approach each other for three light and three non-light families of weights, and the ratios g_i(left)/g_i(right) are nonincreasing in i in every case, as Proposition 3 suggests. The non-light families (geometric weights r^{|j|}, spikes) even converge faster; so uniqueness may hold without lightness (open). `exterior.py`, part B: the response to the dilation of the left exterior (Step 1 of Proposition 3), 600 comparisons without violation.

## 4. Required fixes (sheet text only)

**G1.** The macro `\dd` is not defined on the sheet; write `t_+^{\beta/2}\,dt`.
**G2.** Define "light" by the formula: w_n/(w_0+...+w_n) -> 0, on both sides for two-sided sequences. "No weight is comparable to the mass between it and the origin" can be misread.

Optional: in Section 6 of [A2] the sentence "this growth class is parametrized ... by all light sequences" needs the converse, which is immediate (see 5.2).

## 5. Consequences noted during the audit (mine; a second check is needed before they are used)

**5.1. The "stronger question" of the paper (after Conjecture conj:growth) has a negative answer.** The paper asks whether nu([0,R]) >= c R^{1+beta/2} for all large R and some c > 0 whenever nu is k-reflectionless on a half-line and not a single atom. Take w_j = 2^{2^j} and the measure of [A], Theorem 1. By (1), g_{i+1}^{-beta} - (g_i+g_{i+1})^{-beta} >= beta g_i (g_i+g_{i+1})^{-1-beta} and w_i + w_{i+1} <= 2 w_{i+1},
g_i + g_{i+1} >= (beta w_{i+2}/(2 w_{i+1}))^{1/(1+beta)} g_i.
For large i the factor is at least 2, so g_{i+1} >= c_0 (w_{i+2}/w_{i+1})^{1/(1+beta)} g_i with c_0 = (beta/2)^{1/(1+beta)}/2, and p_{j+1} >= g_j >= c c_0^j w_{j+1}^{1/(1+beta)}. At R = p_{j+1}/2 one has N(R) <= w_0+...+w_j <= 2w_j, and w_{j+1} = w_j^2, so
N(R)/R^{1+beta/2} <= C c_0^{-(1+beta/2)j} w_j^{1-(2+beta)/(1+beta)} = C c_0^{-(1+beta/2)j} w_j^{-1/(1+beta)} -> 0.
By Theorem thm:halfgrowth of the paper, limsup N(R)/R^{1+beta/2} = infinity for the same measure. (`checks.py`, item 4: the ratio falls from about 5 to 1e-5 and below within six steps.)

**5.2. Regular variation.** For the measures of [A], Theorem 1: N(R) = nu([0,R]) is regularly varying at infinity if and only if the weights are light, and then the index is 1+beta/2. "If" is Theorem 1. "Only if": if N has index kappa, the jump of N at R is at most N(R) - N((1-eps)R) = (1-(1-eps)^kappa + o(1)) N(R) for every eps > 0. So the index 1+beta, which Theorem thm:regvar of the paper leaves open, does not occur for closed discrete supports.

## 6. Novelty

Searched on 22 December 2026 (arXiv listing search, full texts of the closest papers, web search): Georgakopoulos-Kolountzakis, arXiv:1604.01649 (their Problem 1, whether every equilibrium of equal particles is equally spaced, is posed for forces that make sense as sums; an extremal gap is assumed attained); arXiv:2610.06944 (2026, unrefereed; force d^{-s}, 1 < s <= 2, summable, equal particles on the line; equal spacing without a hypothesis on the gaps; for s <= 1 the paper says that its hypothesis fails already for arithmetic progressions); a second unrefereed note of 2026 (Zenodo 24794508; only its abstract and introduction could be read), which allows principal values but assumes sum_k F(k) < infinity for the force F throughout, so that F(d) = d^{-beta}, 0 < beta < 1, is excluded; energy minimizers among periodic or screened configurations of Riesz gases (equal particles; arXiv:2505.21768 and the literature on one-dimensional Riesz gases). None treats the renormalized force d^{-beta}, 0 < beta < 1, for all stationary configurations, unequal weights, or the half-infinite family. Verdict: **new as far as I can tell.** The uniqueness of the periodic minimizer is known (paper, Theorem thm:discreteunique, and its credits).

## 7. Wording accepted for the sheet

\item[(31)] \emph{Two-sided sequences and unweighted hyperplanes} (twentieth pass). Call a sequence $w_0,w_1,\dots$ of positive weights with infinite sum light if $w_n/(w_0+\dots+w_n)\to0$, and a two-sided sequence light if both halves are. For light two-sided sequences the $k$-reflectionless measure $\sum_jw_j\delta_{p_j}$, $p_j\to\pm\infty$ as $j\to\pm\infty$, which exists by (30), is unique up to an increasing affine map, and its blow-down is Lebesgue measure; so periodic weights force periodic positions. For light half-line sequences the blow-down is $t_+^{\beta/2}\,dt$, so $\nu([0,R])$ is regularly varying with the critical index $1+\beta/2$. Consequently, the surface measure of a nonempty locally finite family of parallel hyperplanes, all with the same weight, is reflectionless if and only if the family is, up to similarity, a single hyperplane, the equally spaced family of the source, or one half-infinite family. The proof compares an arbitrary solution with a limit of half-line solutions: dilating the exterior on one side changes the gaps of a block monotonically, so the ratio of the gaps is monotone, and the blow-down shows that it takes the same value at both ends. For two-sided sequences that are not light uniqueness is open. New as far as we can tell.

Optional addition to (31), only after a second independent check of 5.1 and 5.2: "For weights such as $w_j=2^{2^j}$ the measure of (30) satisfies $\liminf_{R\to\infty}\nu([0,R])/R^{1+\beta/2}=0$, so a lower bound of the order $R^{1+\beta/2}$ at all scales fails in general; and for the measures of (30) $\nu([0,R])$ is regularly varying if and only if the weights are light, so the index $1+\beta$, left open in (28), does not occur among them."
