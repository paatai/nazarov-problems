Curated by Paata Ivanisvili

# The 96 green disks from before 28 December 2026, read with the stricter rule (31 December 2026)

After the review of pull request #9 every new vote follows a stricter rule: a disk is green only if every class that the statement on the sheet or in the catalogue names is covered, and if earlier objections are removed by a theorem; in doubt half. On 31 December 2026, between 05:30 and 05:45 PT, sixteen automated readers applied this rule to the 96 problems that were solved here before 28 December (six problems each). They read the source, the sheet, the entries and earlier votes; they did not check proofs again. For the eight problems for which the first reader gave at least 60:40 for "back to half" a second reader looked at the sheet without seeing the first report.

**Result of the reading: 66 PASS, 30 DOUBT, no error. No label was changed; Paata Ivanisvili decides.** DOUBT means that a specialist could object to the green disk, not that a proof is in doubt. The odds are "back to half : stays green".

**Afterwards, on the same morning, three of the 30 doubts were removed by theorems, so 27 are left:**

- N095: the doubt came from our own wording: it named all tame ensembles, the source names two, and for both the bound is proved on the sheet; for tame ensembles in general the bound is false, which is proved now (06:21 PT; hostile audit and blind reconstruction passed; `targets/n095-tame-counterexample`).
- N179: the open part of the question, whether the log γ in the delay can be removed, is answered: it can (06:18 PT; hostile audit and blind reconstruction passed; `targets/chemotaxis-delay`).
- N211: for every non-degenerate law of the weights, also with a continuous part and without any integrability, the theorems hold if and only if the law has an atom and an exponential upper moment; the classes that the reader missed are covered (06:35 PT; hostile audit and blind reconstruction passed; `targets/lpp-weights-2`). Since 06:54 PT also without the exponential rate, under a weaker upper moment (part C there, same checks).

## The eight problems with a second reader

| problem | first reader | second reader |
|---|---|---|
| N029 | half (60:40) | half as the sheet is worded (60:40); green (75:25) if the question is only the dependence on the dimension, which is all that the source asks |
| N031 | half (60:40) | half (55:45) |
| N092 | half (70:30) | green (60:40) |
| N095 | half (60:40) | green (70:30); the doubt was removed afterwards, see above |
| N127 | half (60:40) | half (60:40) |
| N179 | half (65:35) | half (60:40); the doubt was removed afterwards, see above |
| N188 | half (60:40) | green (65:35) |
| N214 | half (65:35) | half as the sheet is worded (60:40); a narrower wording, which the source supports, would remove the doubt |

Both readers lean to half for N029, N031, N127 and N214 (and did so for N179 before the new theorem). For N092 and N188 they disagree.

## All 96 problems

| problem | question | result | odds for "back to half", and what is not covered |
|---|---|---|---|
| N002 | Is the strong (A_{p,0}) condition sufficient for anything if dim E = ∞? | PASS | open-ended, but decided as it is worded: yes, for every p (Theorem 1 of the sheet) |
| N004 | Haar multipliers, two weights, L^p: is the p=2 list equivalent? | PASS |  |
| N005 | Are the five two-weight conditions for Haar multipliers independent? | PASS | yes/no question, decided (no for coefficients ±1; for the fixed sequences a_I > 0 of the printed version both cases occur, both proved) |
| N006 | Are the Green-potential sufficient conditions (two-weight Hilbert transform) also necessary? | PASS | (answer no: every condition except (8.1) fails for explicit pairs) |
| N012 | Is solvability of the Bellman equation necessary? Is it sufficient? | DOUBT | 30:70. Restatement: "The question is methodological, with no fixed class of problems." |
| N022 | Does a Bellman function B with the properties (27) exist? | PASS |  |
| N023 | Lerner's inequality for the centered maximal operator: n=1, n=2, p<n/(n−2)? | PASS | (The catalogue asks more, "for which (n,p)", also for bodies K; the range for the cube is open. Not in the source, the title or the restatement.) |
| N024 | Is (p/(p−1))^{1/p} best possible on ℝ and for parallelepipeds? | PASS |  |
| N026 | Do multipliers of modulus at most 1 change the weighted weak-type norm? | PASS | decided (no change), every Q, one- and two-sided level sets |
| N029 | True dependence of eps(n,p,lambda) on n (a) and on lambda (b)? | DOUBT | 60:40 for half. Part (b), named in title, restatement and catalogue: "What is the quantitative behaviour ... as lambda -> 0?" is open for general bodies |
| N031 | Better than A₂^(3/2) for sparse operators with d×d matrix weights? | DOUBT | 60:40; "the exponent for d=2 remains open" |
| N036 | Does any of four definitions of weak boundedness follow from another? | PASS |  |
| N049 | Does unbuffered testing suffice for standard kernels, all p, q in (1,∞)? | PASS | Decided for test functions on the dyadic cubes (Definition 2.3 of the source, restatement on the sheet). The abstract of the source says "Every cube": for all cubes the negative half is not counted as verified if d ≥ 4 and max(p,q) ≥ 2. |
| N056 | Boundedness of all homogeneous odd CZOs ⇒ Wolff energy bound (s non-integer)? | PASS |  |
| N059 | Does every φ-symmetric measure have the expected form (flat pieces)? | PASS | - (precise expectation, decided for every admissible φ: no for d ≥ 2, yes for d = 1) |
| N061 | Does κ(ρ) → 1 as ρ → 0 in Theorem 1.1? | PASS | decided: κ*(ρ) ≥ 1−86ρ, all entire f of order ρ, all sectors at once |
| N064 | Order of decay of P(ℓ_z > R), length of the gradient curve | PASS |  |
| N065 | Prove that the mean number of neighbouring basins is 8/3 | PASS | – (false for both descriptions of N_z in the source) |
| N067 | Basins at a local maximum: is the mean 8? decay of tails? | PASS | (a) no, E⁰M < 8; (b) −log P⁰(M ≥ m) is of order m |
| N068 | Any non-trivial almost sure topological restrictions on finite parts of the skeleton? | DOUBT | 35:65 for half. "The source does not say what a finite part of S is, nor which restrictions count as trivial."; "(induced subgraph). Open." |
| N070 | Is n(R,h) asymptotically normal for every h in C¹₀? | PASS | (yes, for all real h not 0) |
| N071 | Does R^α σ(R,h) → ∞ suffice for normality, h ∈ C^α_0? | PASS |  |
| N072 | Asymptotic normality for test functions in C^α∩L², −1<α<0? | PASS | (The source does not define C^α; all three readings are decided: Besov no, L^p and weak L^p yes.) |
| N073 | Find a version of Theorem 2.1 with weakly correlated perturbations | PASS | (the word "Gaussian" occurs only in a remark, Section 1.4.2; not achieved, the sheet says so) |
| N076 | Existence and value of the limit in the JLM law, α ≤ 2 | PASS | all α in [1/2, 2], all δ > 0. At α = 1 the value is a rate function given by a limit and a variational formula ("no closed formula"); the source calls this case "the classical large deviations principle", so I do not count this against it |
| N077 | Can t log^2 r / r -> 0 be replaced by t/r -> 0? | PASS | yes, all real h in C^2_0, both signs |
| N078 | Deviations of smooth linear statistics of zeros for t ≳ r? | DOUBT | 25:75; "One case is excluded: ±h ≤ 0 and t/r³ → ‖h‖_{L¹}/π" |
| N080 | Best power of the logarithm for Rademacher Fourier series (between 2 and 6)? | PASS |  |
| N081 | Can the factor √(log log λ) be removed on smooth closed surfaces? | PASS |  |
| N083 | Slowest radii for area ratio ≤ C/log λ; possible at wavelength scale? | PASS |  |
| N087 | Reduce the exponent 15 of ε in the concentration of N(f_n)/n² | PASS | - (optimal exponent p_* = 1 with matching lower bound) |
| N092 | Do eigenfunctions on a perturbed sphere follow the random count (Theorem 5.7)? | DOUBT | back to half 70:30; "The statement is vague (``randomly chosen''); two readings are natural"; reading (i): "the upper tail remains open"; reading (ii): "Generic metrics outside 𝒲" |
| N094 | Asymptotic formula, or decent estimate, for the variance of nodal components | DOUBT | back to half 55:45. "Not settled: the exact order for ensembles with a concentrated spectrum (random spherical harmonics, problem N096; monochromatic waves)" |
| N095 | Exponential concentration of the number of nodal components for non-eigenfunction ensembles | DOUBT, removed afterwards | 60:40 for "back to half"; restatement (b): "for the tame parametric ensembles of [NS16] that do not consist of Laplace eigenfunctions" |
| N099 | Is the boundary doubling index bounded in Lipschitz domains? | PASS | decided for every d (no for d ≥ 3, also for small constant and C¹; yes for d = 2) |
| N107 | Other fixed or periodic points of the intersection body operator, d ≥ 3? | PASS | (answer no: every period and every T in GL(d), star bodies) |
| N109 | Do M_K and P_K determine a convex body in odd dimensions? | DOUBT | 55:45. Restatement: "Stronger version […]: can one in addition have A_{K₁} ≡ A_{K₂}?" |
| N115 | Do perimeters of central sections determine symmetric convex bodies in ℝ³? | PASS |  |
| N116 | Two different planar convex bodies with equal chords tangent to the disc? | PASS |  |
| N118 | Busemann's inequality for k-intersection bodies, k ≤ n/2: true? | PASS |  |
| N120 | Best constant in (**); is it 1/12? | PASS | decided: κ = 0.09028…, root of the printed polynomial (checked), so not 1/12 |
| N124 | Do the solutions K_s form a continuum of affinely inequivalent bodies? | PASS | yes, for every l = 4k+1 >= 5, Lipschitz in s, as expected in the source |
| N125 | Absolute δ: never l+n−1 zeros in a disc of radius δl? | PASS | all n, all l, one absolute constant |
| N127 | Conjecture: Lambda(p) and uniform log-integrability imply each other, up to epsilon | DOUBT | 60:40 for half; "(b)_p => (c)_{p-eps}" is open for every p > 2, "(c)_p => (b)_{p-eps}" for p <= 4 |
| N128 | Does some φ → ∞ work, and may one take φ = log(1+x)? | PASS |  |
| N135 | Can L_λ/log²λ converge for some polygon with an irrational slope? | PASS |  |
| N136 | Are the almost-sure liminf and limsup of I_λ(α)/log²λ equal? | PASS | - (yes/no question; yes, common value 2/π³ for almost every α) |
| N137 | Same comparison of Lebesgue constants, absolute constants, for all convex W? | PASS | decided: no (ellipses, upper inequality fails for every absolute C); constants depending on W are a further version |
| N139 | Is U(T) large for Bessel systems with ∫\|ψ_j\| ≥ β? | PASS |  |
| N140 | Is H^∞ of the disc large in H² (Bessel systems)? | PASS |  |
| N143 | How to bound the Bang degree by the degree, the Bernstein degree? | DOUBT | back to half 40:60. "The source does not fix the class or the normalization, and the answer depends on both"; for analytic f only the class M_j = j!/r^j is treated |
| N144 | Rules for the Bang degree in the spirit of the Bernstein degree? | DOUBT | 50:50. The source names "(analytic) quotients"; with zeros of the denominator: "for the other classes closed under division this case is not treated"; "Open: constants; quotients in classes not closed under division" |
| N145 | Is the Bang degree invariant under real-analytic diffeomorphisms? | DOUBT | 55:45. Sheet: for the other logarithmically convex weights "a criterion for them is open" |
| N146 | How long must {u ≤ −cδ} be, given \|E\| and c? | PASS |  |
| N147 | Capacity bound for {u≤−cδ} on the disc ("a similar question")? | PASS | (The source only suggests the question; every reading found is decided, with the exact order.) |
| N148 | New constructive proof of Beurling's theorem; quantitative version "in a sharp form" | DOUBT | 55:45 for half. "its quantitative version in a sharp form" (source, title): not for arbitrary sequences |
| N150 | An approach suitable for both classes of majorants (BM1 and BM2) | PASS | a wish for a method (the sheet says "our judgement"), but both named classes are covered by one theorem with the sharp condition, and its proof uses neither old theorem |
| N151 | Prove the Beurling-Malliavin energy theorem by the elementary real-variable approach? | PASS | yes, for all p in [1, infinity) and all weights omega_eps; real-variable means only |
| N152 | Do respectable matrix functions have nonempty interior in L^p? | PASS | no, for all 2 ≤ p < ∞ and m, n ≥ 2; also for the named function (5.5) |
| N155 | Conjecture 7.1: is Bernstein's extremal function given by a conformal map? | PASS |  |
| N157 | Does the radial multiplier criterion hold for all d ≥ 2, p < 2d/(d+1)? | DOUBT | 50:50 for "back to half". "for every d ≥ 2 and every 1 < p < 2d/(d+1)": two named parts rest only on unrefereed manuscripts of others, d = 2 completely, d ≥ 3 for p ≥ 2(d+1)/(d+3) |
| N159 | Cone multiplier conjecture (a) and weak-type endpoint (b), all d ≥ 2 | DOUBT | 35:65 for "back to half". For d ≥ 3: "For 2(d+1)/(d+3) ≤ p < 2d/(d+1), (a) rests on the preprint [LS26] (see N158), and (b) on the preprints [LS26] and [Te]; for d=2, (b) rests on the preprint [Lai]. None of these three texts is refereed." |
| N160 | For which (p, d) does Hypothesis Sph(p, d) hold? | DOUBT | 50:50. "For 2(d+1)/(d+3) ≤ p < 2d/(d+1) it rests on the preprints [LS26] and [Te]; without them the result for d ≥ 3 is the range p < 2(d+1)/(d+3). For d = 2 the result rests on the preprint [Lai]. None of these three texts is refereed." |
| N161 | Can a function with support of finite measure have uniformly sparse spectrum? | PASS | decided: yes for F ∈ L²(ℝ), as printed; indicator functions are only an addition in the source theorem ("In addition, F can be chosen as the indicator function") |
| N163 | Interpolation formula convergent in the Schwartz space for supercritical pairs? | PASS |  |
| N166 | WAT conjecture: C_φ weakly asymptotically Toeplitz unless φ is a rotation? | PASS |  |
| N167 | Which composition operators with φ(0) ≠ 0 are strongly asymptotically Toeplitz? | PASS | "if and only if" for every φ other than the identity |
| N170 | Is the rough-data solution of critical fractal Burgers (Theorem 5.3) unique? | PASS | (both classes of the source are decided: no among its weak solutions; yes among solutions smooth for t > 0, by a known argument; the open classes between them are named by the sheet only) |
| N171 | Does u(t) → u₀ in H^r, 0 < r < 1/2, for critical fractal Burgers? | PASS | (yes, on the circle, the setting of the source) |
| N174 | Does the upper bound (1.10) have a probabilistic proof? | DOUBT | 30:70. "The answer is yes, if a proof by a supermartingale is accepted as probabilistic." |
| N178 | Is the half-time bound L²/γ+log γ sharp (radial data)? | PASS | (Both meanings of "sharp" are decided for radial data, the setting of the source.) |
| N179 | Is ‖ρ(t)‖_∞ ≤ C‖ρ₀‖₁ true without γ? Is the log γ removable? | DOUBT, removed afterwards | 65:35 for half. Restatement (b): "Can the log γ in the delay t₁ … of the convergence-to-equilibrium estimate … be removed": open |
| N180 | Construct bounded decaying solutions of (1.1) not small in H¹ | DOUBT | 30:70. "Solutions of the bilinear model that are large in L^∞ are not covered, and for them the criterion fails" |
| N181 | Must bounded solutions of (1.1) that agree for large t agree always? | PASS | no: counterexample with C^infinity G satisfying (1.2) and a compact injective positive A |
| N182 | Can backward uniqueness fail for Lipschitz 𝒢 with small constant? | PASS | yes, for every Lipschitz bound γ > 0, with solutions as small as one likes |
| N183 | Do Boltzmann shock profiles of large amplitude exist, and with what structure? | DOUBT | 40:60 for half; "and describe their structure" (sheet), "existence and structure" (source, p. 17) |
| N185 | Conjecture 34: simulation at the rate Δ_n^α for every integer α? | PASS | The fair coin (condition (ii′)) is in the text of the source. |
| N186 | Which f have a Bernoulli factory with finite α-th moment? | DOUBT | 50:50 for "back to half". "It contains a free ranking of the scales. … Open: a criterion without a free choice, for example a formula for the best ranking." |
| N187 | Orthonormal basis of span{e^{iξ_j x}} with a universal L^∞ bound? | PASS | - (yes for all finite sets of real frequencies, in L²(3I) itself; bound on I, as on the sheet and in the catalogue; on all of 3I it is impossible) |
| N188 | Is Theorem 1.1 (correlation dimension) valid for arbitrary self-similar measures? | DOUBT | back to half 60:40; restatement names (N3) "there is no exact relation", and the sheet says "open under (N3)" |
| N196 | Which Cayley graphs have a factor-of-iid perfect matching? Only Z not? | PASS |  |
| N204 | Improved Beckner inequality on the Hamming cube for p ∈ (1,2), p≠3/2? | PASS |  |
| N205 | Is s_p′ the sharp constant in the L^p Poincaré inequality on the cube? | DOUBT | back to half 25:75. The printed question is decided (no, for every p in (1,2)); uncovered is only the wording of the catalogue: "For 1 < p < 2, what is the best constant κ_p", open for 1 < p < 4/3 |
| N209 | Is the two-point Bellman condition necessary for gradient inequalities on the cube? | PASS | (answer no; the extremal problem that the source asks for is identified, too) |
| N210 | Exponentially many maximal self-avoiding paths of length n? | DOUBT | 25:75. Only our catalogue: "(and similarly point to point)" |
| N211 | Do the DKNPS theorems extend to countable or unbounded weights? | DOUBT, removed afterwards | 40:60. Label: "Not covered: a non-integrable lower tail, laws with a continuous part" |
| N214 | Unique global solution for each velocity, random Hamilton–Jacobi equation, weak disorder? | DOUBT | 65:35 for "back to half". "For forcing that is correlated in time the question is open; forcing that is white in time with correlations of infinite range in space is not treated." |
| N215 | Does the factorization formula hold in the fully continuous case? | DOUBT | 45:55 for half. "a stationary random field whose correlations decay sufficiently fast" (restatement): three classes only, "open for general mixing fields" (short title) |
| N216 | Tails of the density of Φ = −ln Z; growth of the moments | DOUBT | 40:60. "Open: densities, and the rest of weak disorder" |
| N217 | Is E tau_{p2}(eps) <= C E tau_{p1}(eps) with an absolute constant C? | PASS | no, already for p1 = 2, p2 = 3, eps = 1/4 |
| N219 | Local smoothing without loss of ε for d ≥ 2, p > 2d/(d−1)? | DOUBT | 30:70; "None of these three texts is refereed" |
| N228 | Does [z^n] f^n tend to 0 for self-maps of the disc? | PASS |  |
| N229 | Must ∫ f ḡ = 0 if the spectra are disjoint and fg is integrable? | PASS |  |
| N231 | f_k(z) almost periodic on the circle ⇒ f_k(0) almost periodic? | PASS |  |
| N235 | Is the forced chain bounded by an absolute constant ("100, say")? | PASS | - (yes, with an absolute constant; the value 100 itself is not proved and is said so on the sheet; catalogue: "an absolute constant C (e.g. 100)") |
| N237 | Weak (1,1) bound with an absolute constant for the fancy maximal function? | PASS | decided: no, already for λ_k = 2^{−k} |

## Notes of the first readers on the doubts

**N094.**
1. Restatement and catalogue name random spherical harmonics as an example of the class. For them there are only bounds of different order (m = 2: n^{1+κ} and C n^{5/2}; m ≥ 3: n^{m−1} and C n^{m+1}), and N096, the same question for S², is half.
2. For all tame ensembles there are no two-sided bounds: the lower bound (Theorem 5) has extra conditions, and Var N = o(L^{2m}) is open for m = 2, 3 without extra smoothness.
3. For green: the source asks for "an asymptotic formula (or even a decent estimate)". The formula is proved for a large class with both examples of Section 2 of the source, and Theorem 4(b) shows that the whole class has none.
4. Two sentences to correct: page 1, "for the class of all tame ensembles nothing better than o(L^{2m}) is true" (by Theorem 4(c) the variance can be infinite for m ≥ 4); Theorem 6(b), N096 "has the same lower" bound (it is n^{1+κ} now).

**N095.** The source (p. 14) speaks of "other ensembles considered here"; the restatement names the whole class of tame ensembles.
The sheet itself says: "still open is the upper tail at this speed for the random real sections of L^d over other real projective manifolds, for band-limited ensembles on closed manifolds other than" the round sphere and the torus "and for the eigenvalue clusters of −Δ+V".
For green: the two examples in Section 2 of the source (trigonometric, Kostlan) are settled for every m ≥ 2, in both directions, at the natural speed. For stationary fields the bound fails under the general hypotheses, so there only "suitable conditions" can be asked for.
If the restatement named only these two examples, this would be a PASS.

**N143, DOUBT, back to half 40:60.**
1. The source asks two open-ended questions: "how to bound from above the Bang degree by the usual degree?", and the same by the Bernstein degree for real analytic f.
2. The label rests on a reading. The sheet: "The source does not fix the class or the normalization, and the answer depends on both"; the project chose "two natural normalizations". The catalogue calls the question vague, literature status UNCLEAR.
3. Uncovered: the Bernstein degree for other classes than M_j = j!/r^j. Polynomials are covered for every class, under the chosen normalization.
4. The upper bound by the Bernstein degree, which is what the source asks for, is "known in substance" (Martin 2022); new is that the factor e^(e/r) is exact.
5. For green: without a normalization there is no bound at all (example on the sheet), so some choice is necessary, and both answers are sharp.

**N205, DOUBT, back to half 25:75.**
1. The source asks only about "the sharpness of the constant s_{p'}"; this is decided for every p in (1,2). By the printed question, the title and the sheet it is a PASS.
2. The catalogue (`catalog/openness/G_prob_comb.md`, P117-Q2) asks more: "what is the best constant κ_p", for all 1 < p < 2. Known is κ_p = 1 for 4/3 ≤ p ≤ 2; for 1 < p < 4/3 it is open.
3. This part has its own number, N207, with the label half. So a new wording of P117-Q2 is enough; its last line (21 December) is also older than the result for p ≥ 4/3.

**N068.** The label needs a reading: "We therefore read a finite part as a finite piece of the partition, a patch" (a finite set of basins with the graph of their boundaries). For finite subgraphs the answer is the opposite one, no restriction (Theorem D); for induced subgraphs it is open.
For green: one restriction is enough for "yes", and Theorem B is on the skeleton itself (almost surely no vertex of degree one). Sheet, status line and short title state all three readings.
What would remove the doubt: the answer for induced subgraphs.

**N144.** The source makes a suggestion and fixes no statement ("It seems to be interesting to get results in that spirit for the Bang degree"); "solved in the natural reading" is a decision of the project.
Not covered: quotients in which zeros of the denominator cancel, unless A(j)/j is nondecreasing (there a remark in the paper), and quotients that lie in a class that is not closed under division; the restatement asks for them ("when the quotient lies in a class").
For green: each of the four operations named in the source has a rule, and examples show that the additional data are needed.
What would remove the doubt: a rule for analytic quotients in every class.

**N109.** Decided: the printed question of Bonnesen (M_K and P_K), in ℝ³ and in every odd dimension.
Not covered: equal central sections A_K in addition, for odd d. The restatement names it, and the catalogue counts it as a question of this problem (P137-Q9, "partly answered").
For green: title, short title and label speak only of M_K and P_K; N055 also stayed green with an open strong form.
Remedy: give P137-Q9 a number of its own. Then PASS.

**N145.** The source prints only "a certain invariance", without a form or a class; the label itself says "solved in the natural reading".
The restatement is for all logarithmically convex {M_j}. Not covered: those with sup A(j)/j = ∞ and liminf A(j)/j < C₁(φ); both answers occur there.
For green: both families that the source names are decided, and a bound by some function of the Bang degree of f always holds.

**N012.** The source says twice "we do not know", for an interpretation that it proposes "for example". For this reading both halves are answered, also for all five problems of the source, and the hypotheses cannot be omitted.
Not covered: for which non-convex state spaces the equation is sufficient. With another notion of solution the answer could change.
Earlier votes: three readers of December, all "keep".

**N210.** The printed sentence speaks of "self-avoiding paths of length n" only; this is proved for all d ≥ 2 and all laws with finite support.
The sheet lists the point-to-point version as an extension that is not claimed, but the statement of P121-Q1 in the catalogue asks for it.
Remedy: delete the parenthesis in the catalogue. Then PASS.

**N174.** All classes are covered (0 < α ≤ 2, the hypotheses of the source). The doubt is only the word "probabilistic", which the source does not define.
Against green, the sheet says itself: "The process is not indispensable", and "The proof does not construct anything path by path."
For green: two proofs work with the conditioned process, one by a supermartingale, one by Hölder's inequality and shells.

**N211.** The source names "unbounded random variables under some mild moment assumptions", and the title "unbounded weights". The theorem is for purely atomic laws with E|ω₀| < ∞.
Open are laws with atoms and a continuous part, for example ½δ₀ + ½Unif[1,2].
For green: the restatement asks only for countable Θ, and for integrable laws of this kind the moment condition is exact (if and only if).

**N214.** Proved: Gaussian forcing that is white in time and of finite range in space (ℝ^d, all β < β_c), and the parabolic Anderson model on ℤ^d in the L² region. This contains the case for which the source announces a proof (d ≥ 3, |β| small).
Not covered: the printed conjecture is about "the random Hamilton-Jacobi equation" and names no class; the catalogue (P131-Q1) says "with stationary forcing in weak disorder", which is wider. Also open: the parabolic Anderson model outside the L² region.
For green: the label names its class in the first sentence; status audit 2 accepted "solved" only for this reason.

**N148.** Part (a), the constructive proof, is done for all sequences. Part (b) is two-sided only for regular sequences; for the Bernstein classes there are recursions from both sides that in general do not fix log(1/M_j) up to a factor; for other irregular sequences nothing two-sided is claimed (sheet and catalogue say so). The label reads "solved in the following sense". Panels 7 and 9 (22 December) voted "partial" because the Bernstein classes of the source were missing; Theorem 5, added later, removes this objection. What remains is the class of all sequences, for which Beurling's theorem is stated; the source does not define "sharp form".

**N179.** Part (a), the bound without γ, is disproved, with the exact order of the loss; the title names only this part. Part (b) stands in the restatement and in the catalogue (P126-Q2 (b)), and the source begins with it: the log γ "is likely not optimal". Only its second half (the half-time bound) is settled; for the delay t₁ it is open. If the label is to stay, part (b) should be moved to the open questions.

**N215.** The source states a belief and leaves the hypothesis open ("sufficiently fast"). For small β and every field with finite range in space and time, whatever its law, the formula is proved; so the belief is confirmed in a definite form, and panels 7 and 9 kept it. Not covered: fields with only a mixing condition in time that are neither Gaussian nor functionals of a noise, and for fields correlated in time the whole weak-disorder region that the catalogue names. The heat kernel had to be replaced by the mean of Z.

**N180.** The request ("to construct L^∞ decaying solutions of (1.1) that are not small in H¹") is fulfilled, with an exact criterion, for all nonlinearities with (1.2) and, for 𝒢(x) = B(x,x), for solutions that are small in L^∞. The bilinear case is "the motivating one", and the label itself restricts it. The sheet says that the source does not fix "the class of nonlinearities and the meaning of 'not small in H¹'"; so the label is a reading. I would keep it green, because the source works with (1.2) or with small solutions.

**N216.** The printed conjecture is about "the left tail of the density for Φ" and the right tail; the catalogue also asks "does the density of Φ decay like …". Proved is the right tail for probabilities on the logarithmic scale, in the L² region (the regime of the source). The parts on the left tail and on the moments are refuted, also for densities. Not covered: the right tail of the density. I would keep it green: for a discrete environment a density need not exist, and tail probabilities are the natural reading.

**N029.** Part (a), the only one that the source leaves open in words ("we do not know what the true dependence should be"), is solved for all bodies, all lambda in (0,1] and all p. Part (b) is solved for balls and ellipsoids. For other bodies the sheet names as open: the order at p = p_0(K), and for p > p_0(K) if K is neither of class C^3 nor a polytope (between lambda^2 and lambda). The label says "solved: question (a)", so it is honest, but it covers one of the two named parts. The doubt would go away if (b) were a separate question, outside of title, restatement and catalogue statement.

**N031.** The restatement and the catalogue speak of d×d matrix weights without a restriction. The answer "no" is proved for every d ≥ 3, in the dyadic setting of the source. For d = 2, the smallest matrix case, only partial results and a conditional lower bound are known; the classical characteristic is open, too.
For green: the source names no d, and one d with a counterexample refutes a bound for all matrix weights. The label names the gap openly.

**N078.** The source has no question, only the remark that there are "no results about large or huge deviations". The restatement asks for all real h and all t with t/r → ∞; there the boundary case above is missing. At t ≍ r the rate is given by a free energy without a closed formula, which the restatement does not demand.
For green: the excluded case is the extreme end of the possible values, and it is named in `short_title`.

**N219.** Every class is covered, but not every one by a refereed or own proof: d = 2 rests on a preprint of Lai, and d ≥ 3 with p ≤ 2(d+1)/(d−1) on two preprints (one of them claims the local smoothing conjecture itself). Own and unconditional: d ≥ 3, p > 2(d+1)/(d−1).
For green: each of the three preprints was read completely at least twice in this project, and the label says on what it rests. So this is a question of policy, not of coverage.

**N127.** The printed conjecture consists of two implications for all 2 < p < infinity. One is refuted for every p > 4, so "disproved as printed" is correct.
Sheet and catalogue name the two parts (i) and (ii). Part (i) is open for every pair of exponents; for p <= 4 nothing is decided.
The author treats them as separate unknowns ("not a single implication of the type ... is known yet"). Panels 1, 2, 3 raised this on 22 December and still voted "disproved"; no theorem removes it.
For green: a conjunction with one false part is false, in substance and not only by a constant, and the short title names the open half.

**N183.** Existence, the title and the catalogue entry, is proved at every Mach number for hard spheres, the equation of the source; page 18 of the source calls exactly this the "structure problem".
Only in part: the structure. Uniqueness, monotonicity, temperature overshoot and stability of strong shocks are open (sheet, "What remains open"); `our_status` says so in its first words.
The restatement also names "more generally hard cutoff potentials" with f -> M_+- as x -> +-infinity; there the convergence is proved only in a weaker sense, and for bounded b.
If the restatement asked for existence for hard spheres, with the structure as a further question, this would be a PASS.

**N157.**
- d = 2 (all p < 4/3): there is no result of this project; the case is a preprint of X. Lai (19 December 2026, not refereed, checked twice here).
- d ≥ 3, 2(d+1)/(d+3) ≤ p < 2d/(d+1): the proof uses the manuscript of N158 (no named authors, not refereed) and a preprint of F. Temur. If the first one fails, this range is open again.
- Proved from refereed theorems only: d ≥ 3, p < 2(d+1)/(d+3). By itself this is a half.
- For green: every class is covered by a complete proof that was checked at least twice, and the label states the dependence. For half: "solved by this project" does not fit d = 2, and N158 itself does not count as ours.
- N159 and N160 have the same dependence; the three should be treated alike.

**N159 (DOUBT).** Every named case (all d ≥ 2, all 1 < p < 2d/(d+1), both parts) has a theorem, so this is not a missing class.
The doubt is only the basis: in the range d ≥ 3, p ≥ 2(d+1)/(d+3) both parts, and for d = 2 part (b), use unrefereed preprints.
The sheet says so openly, and says that each text was read completely by two readers of the project without finding a gap.
If a theorem may rest on such preprints, this is a PASS; if not, the refereed part covers only p < 2(d+1)/(d+3) for d ≥ 3, and (a) for d = 2.

**N186 (DOUBT).** Both versions (at every p, and uniform in p) and all α > 0 are covered by a necessary and sufficient condition.
The question is open-ended ("which functions f", "the precise criterion"), and the condition asks for the existence of a ranking π(n) of the scales, for every m and every point y.
A specialist may say that this is not yet an explicit criterion; the sheet itself lists the criterion without a free choice as open.
For green: the suspected Besov criterion is shown to be wrong in the usual sense, and the condition uses only approximation errors of f.

**N160 (DOUBT).** All cases of the question have an answer (Sph(p, d) holds exactly for 1 ≤ p < 2d/(d+1), d ≥ 2), and the sheet says openly on what it rests.
But with refereed inputs only, the project proves d ≥ 3 and p < 2(d+1)/(d+3). For d = 3 the range 4/3 ≤ p < 3/2 depends on two unrefereed preprints of others ([LS26], [Te]).
The case d = 2 is the theorem of another author (Lai, unrefereed preprint), not of this project.
A strict reader can say: "conditional in the upper part of the range". The doubt disappears when [LS26], [Te] and [Lai] are accepted, or if Paata counts checked preprints as proved.

**N092.** The source says only "It is tempting to expect that Theorem 5.7 models what is happening" for a generic metric close to the round one. Disproved is the reading for individual eigenfunctions (density one), for generic metrics in open sets that reach the round metric and for potentials in an open cone.
Not covered: generic metrics in a full neighbourhood; the later version of the question "(or at least some portion of them)"; in reading (i) exponential concentration (upper tail) and windows of bounded width on perturbed metrics.
For green: the expectation "for generic metrics near the round one" is refuted by an open set with the round metric in its closure.

**N188.** Counterexamples exist under (N1) and (N2); all of them contain an exact relation between the ratios. The restatement asks the question also under (N3), and there only a result with a quantitative form of (N3) and the open set condition is known (2026 preprint of others).
For green: (N1) is the condition that is used for sets in the paper to which the source refers, and the source names no condition itself.

## Second opinions

### N029

1. **Vote: HALF as the sheet is worded, 60:40. With the wording in 4: STAYS GREEN, 75:25.**
2. *The source asks* (arXiv:1602.05895, p. 2, read there) how the gain depends on the dimension: "we do not know what the true dependence should be". This is answered for every symmetric convex body K, every fixed λ in (0,1] and every p: no decay. On λ the source only says that its argument is "essentially qualitative".
   *Named and not covered:* the title has "and on λ", the restatement "(b) What is the quantitative behaviour of ε*(n,p,λ) as λ→0?", both for every K. Open for bodies other than ellipsoids: "the order for p=p₀(K), the question whether the logarithm for polytopes is necessary, and the order for p>p₀(K) if K is neither of class C³ nor a polytope".
3. *For Paata Ivanisvili:* Your paper says that the true dependence on n is not known, and this is answered completely; the doubt comes only from our own title and restatement, which also ask for the dependence on λ, and there the exact order is known for balls and ellipsoids, for other bodies only in part.
4. *What removes the doubt:* a change of wording is enough, because the source does not ask (b). Title: "the true dependence of A(n,p,λ)−1 on the dimension n". Question: only (a), "for fixed λ∈(0,1] and p". After the question: "The source adds that the dependence on λ in its argument is only qualitative; it does not ask for the true order. The order as λ→0 is treated below as a further question." The same in problems.yaml and in catalog/openness/A2_weights.md ("There are two parts").
   By a theorem: the exact order in λ for every body K. It does not look short (for n≥3 the exponent p₀(K) itself is in general not known).

### N031

1. **Vote: HALF, 55:45** (close; by rule 10, in doubt half).
2. *The source* (arXiv:1701.01907, Section 6, (i), read there) makes a remark, not a question: "we still cannot get a better estimate even for a simple sparse operator" than its Lemma 5.6 (exponent 3/2), which is for matrix weights of every size d. Answered: for every d≥3 there is no better exponent.
   *Named and not covered:* the restatement says "For a d×d matrix weight W"; the sheet: "the exponent for d=2 remains open". (The dyadic characteristic is no gap: in Section 5.2 of the source "all our A₂ and A∞ conditions are the dyadic ones".)
3. *For Paata Ivanisvili:* 3×3 weights show that the exponent 3/2 cannot be lowered for all matrix sizes at once, and in this sense the answer "no" is right; but for 2×2 weights, the first matrix case, a better estimate is still possible, and our sheet even suggests one (Q√log Q).
4. *What removes the doubt:* wording helps, but not completely. Restatement: "Is there α<3/2 such that for every d the bound sup‖L_S⊗I_d‖ ≤ C(d)[W]^α holds for all d×d matrix weights, as the source proves it with α=3/2? (The size d=2 alone is a further question.)" Then I would vote GREEN, 60:40.
   A theorem that removes it: for 2×2 weights a bound with an exponent below 3/2, or examples with Q^{3/2}. It does not look short (known: a linear bound for a class of weights; under a lemma of a preprint the lower bound Q√log Q).
   Not needed, but it looks short: the classical characteristic for d≥3, by the iterated remodeling in Section 7 of arXiv:2402.06961 ([W]_{A₂} ≤ 16Q for the new weight), written out for sparse families.

### N092

1. **Vote: STAYS GREEN, 60:40.**
2. *The source asks* (Nazarov, Sodin 2010): an expectation, that the count of nodal components of random spherical harmonics "models what is happening" for "randomly chosen" eigenfunctions of a "generic Riemannian metric" close to the round one, or of a small potential. *Not covered* (label): "Open: generic metrics outside 𝒲; whether some portion of the eigenfunctions behaves like random spherical harmonics; lower bounds for N(φ_j)".
3. *In plain words:* an expectation about all generic metrics near the round one is refuted if it fails for generic metrics in open sets that come as close to the round one as one likes, and this is proved, in substance: up to arbitrarily large energies at least a portion 1−δ of the eigenfunctions has at most δλ_j nodal domains, δ as small as one likes; one can doubt the disk because nothing is known for the other generic metrics, and because the sheet itself quotes later, weaker questions of 2016 and 2020 that are open.
   For the second reading on the sheet, random combinations, the expectation is true (convergence in probability, windows of growing width); there the upper tail is open.
4. *What would remove the doubt:* **wording.** (a) First line of the label: "disproved as an expectation for all generic metrics near the round one and for all small generic potentials: it fails for most single eigenfunctions (up to arbitrarily large energies) of generic metrics in an open set that reaches the round one, and for a positive part of them for all potentials in an open cone; for random combinations in growing windows it is true. Not decided: the weaker questions of 2016 (lim sup N = ∞) and 2020 (at least some portion of the eigenfunctions)." (b) Heading "Later versions of the question": say "later, weaker questions; not part of this problem".
   *Or a theorem:* the law fails for generic metrics in a full neighbourhood of the round one. It does not look short: by the sheet the method needs that most great circles meet the level curves of the averaged perturbation in exactly four points.

Read: sheet, index, catalogue, `second_check_N092.md`. Not opened: first opinions. No proofs checked.

### N095

1. **Vote: STAYS GREEN, 70:30.**
2. *The source asks:* exponential concentration "for other ensembles considered here" (other than spherical harmonics), and in its Theorem 1. Read in the arXiv source: the paper considers two such ensembles ("two examples considered below", Section 2), trigonometric polynomials with frequencies in a cube and Kostlan's ensemble. Both are done for every m ≥ 2 at the natural speed; for m = 1 see the literature on the sheet and its result on real curves. In Theorem 1 the bound holds for large classes and is false under (ρ1)-(ρ3) alone, items (18), (23).
   *Named but not covered:* only a phrase of our own restatement (b), "the tame parametric ensembles of [NS16] that do not consist of Laplace eigenfunctions".
3. *For Paata Ivanisvili:* The authors say that they could not prove this for the two other ensembles that they study, and we have both in all dimensions; one can doubt the disk only because our own restatement speaks of all "tame" ensembles and our list of open points is long, but neither is a question of the paper.
4. *A change of wording is enough.* In (b): "Prove exponential concentration for the two ensembles considered in [NS16, Section 2]: Kostlan's ensemble on S^m and random trigonometric polynomials on T^m (frequencies in a cube). For tame ensembles in general the statement is false: take the field F of (23)(c) and f_L(x) = F(Lx) on a bounded open set U, m ≥ 2. This family is tame, and with probability at least exp(-C L^ε log L) no component of its zero set lies inside U."
   The last two sentences are my own remark: I compared them with the definitions in Section 1.2 of the paper (the scaled kernels do not depend on L); one more reader should check them before they are printed.

### N127

1. **Vote: HALF, 60:40.**
2. *The source asks:* one conjecture for all 2 < p < ∞ with two implications, (b)_p ⇒ (c)_(p-ε) and (c)_p ⇒ (b)_(p-ε), for every ε > 0.
   *Not covered* (our label): "the other implication, from Λ(p)-sets to log-integrability, is open for every pair of exponents, and so is (c)_p ⇒ Λ(q) for 2 < q ≤ 4, q < p". So for 2 < p ≤ 4 neither implication is decided.
3. *For Paata Ivanisvili:* As one printed sentence the conjecture is false, and the counterexample is strong (one set for all p > 4); but the author names the two implications as separate unknowns, and one of them is open for every pair of exponents, even for Sidon sets, so half of the conjecture is still open (rule 3: the weakest part counts).
4. *Wording* helps only as a split: N127 stays green as "the conjecture as printed, for all p > 2: false", and a new open entry takes the rest: "Does Λ(p) imply (c)_q for some 2 < q < p? Does (c)_p imply Λ(q) for some 2 < q ≤ 4, q < p?"
   *Theorem:* a set with (c)_p for every p > 2 that is not a Λ(q)-set for any q > 2 would make the conjecture false for every single p; then I would vote green. This does not look short: a candidate is the Λ(2)-set announced by Lewko, but our small-ball estimate needs a bounded Λ(4)-constant. The implication from Λ(p) to (c)_q looks hard.

### N179

1. **Vote: HALF, 60:40.**
2. *The source asks* (Remark 6.3) for two things: the bound without γ, "we should have ‖f(·,t)e^H‖_∞ ≤ C‖f₀e^H‖₁" (decided: false, with the exact order of the loss), and it believes that "the appearance of log γ in the definition of t₁ is likely not optimal". *Not covered:* this second belief; sheet, part (b): "Can the log γ in the delay t₁ […] be removed"; the same in the catalogue, P126-Q2 (b). Only the half-time part of (b) is settled.
3. *For Paata Ivanisvili:* the bound that the authors expected is false, and we know exactly how false; but the same remark says that the log γ in the delay can probably be removed, and this is still open, so the disk is right for the title and not for the whole statement.
4. *What would remove the doubt:* a theorem, and it looks short (one to two pages): **Theorem 6.2 of the source holds with t₁ = C(1 + log σ⁻¹).** My sketch, checked by nobody:
   - If σ ≤ 1/γ, then log γ ≤ log σ⁻¹ and there is nothing to prove. So let σ > 1/γ.
   - Split the data at |x|² = cγ(t−t₁). As f ≤ ‖f₀‖_∞, the far part is bounded by the second term of (6.15). The near part reaches |x| ≤ 0.9 in time, by the explicit law of the hitting time.
   - On the unit disc e^H is log-concave. So Wang's Harnack inequality bounds the heat kernel there at times ≥ 1 without γ, and the spectral gap is at least π²/4 (Payne, Weinberger). From |x| ≤ 0.9 the disc is left only with probability about e^(−cγ).
   - Own numerical test, radial data that start at the rim: the time until Z ≤ 0.1 e^(−H(0))‖ρ₀‖₁² is 0.032 for γ = 10³, 10⁴, 10⁵, 10⁶.

   A change of wording alone (move (b) to N178) is weaker, because the belief is printed in the source.

### N188

1. **Vote: STAYS GREEN, 65:35.**
2. *The source asks* (Nazarov, Peres, Shmerkin, p. 19): whether Theorem 1.1 (correlation dimension of a convolution without resonance) "is valid for measures on arbitrary self-similar measures". *Not covered* (label): "Still open is the case in which there is no exact relation ∏λ_i^{n_i} = ∏(λ′_j)^{m_j} at all", condition (N3) of the restatement.
3. *In plain words:* the source does not print the condition for several ratios, but it refers to Peres and Shmerkin for sets (their Proposition 6, the main step to their Theorem 2), and this theorem has exactly (N1), "there exist j, j′ such that log(|r_j|)/log(|r′_j′|) is irrational" (read on arXiv); under this condition, and also under the stronger (N2), there are counterexamples, even with Hausdorff measures on strongly separated sets, so the question as it was meant is decided; one can doubt the disk only because our own restatement also asks for (N3), and there the answer is open.
4. *What would remove the doubt:* **wording.** Restatement: "Assume (N1), the condition under which Peres and Shmerkin prove the general theorem for sets (their Theorem 2); the source refers to this case. Is D(μ∗(μ′∘S_λ⁻¹)) = min(D(μ)+D(μ′),1) for every λ ≠ 0?" Then, as a separate paragraph: "Further question, not in the source: the same under (N2) (no) and under (N3) (open; true under the open set condition if (N3) holds in a quantitative form, so for almost all ratios and for algebraic ones, by a preprint of 2026)." The catalogue already states the question with (N1) only.
   *Or a theorem:* the identity under (N3) for strongly separated systems. It does not look short: what is left are ratios that nearly satisfy exact relations, and the sheet has only a criterion for them.

Read: sheet, index, catalogue; the source and Peres, Shmerkin (arXiv:0905.3850, pp. 1-5, 18-19; arXiv:0705.2628, pp. 1-5). No earlier votes exist. Not opened: first opinions. No proofs checked.

### N214

1. **Vote: HALF, 60:40.**
2. *The source asks* for a proof of its "main conjecture" for the random Hamilton–Jacobi equation: for every average velocity exactly one global solution, which attracts the others; for weak disorder it says that "one needs to consider the parabolic Anderson model". *Not covered:* the sheet says "Let ξ^ω(x,t) be a random potential", the catalogue (P131-Q1) "with stationary forcing in weak disorder"; proved is the case of Gaussian forcing that is white in time and of finite range in space. Forcing that is correlated in time is open, infinite range in space is not treated.
3. *For Paata Ivanisvili:* for the model that the authors name for weak disorder, and for its usual continuous version, the conjecture is proved completely; one can doubt the green disk only because our own statement speaks of all random forcings, and by the strict rule a result for a smaller class stays half.
4. *What would remove the doubt:* a change of wording, which the source supports. Sheet, first line of the restatement: "Let ξ be the potential of the parabolic Anderson model on ℤ^d (independent Brownian motions, the model that the source names for weak disorder), or Gaussian forcing on ℝ^d that is white in time and of finite range in space." Catalogue: the same in place of "with stationary forcing". The general conjecture (Bakhtin, Khanin 2018, Conjecture 1: exponentially decaying correlations in space and time) should then get its own line as open.
   A theorem for forcing with correlations in time does not look short: all proofs use that the noise in disjoint time intervals is independent. White in time with rapidly decaying correlations in space looks easier, but technical.
