Curated by Paata Ivanisvili

# Reverse status audit, group 3: N037 N041 N045 N050 N056, N162 N165 N189 N190 N191 N193 N210 N213 N223 N225 N230 N233 N234

FINAL, 22 December 2026, 06:48 PT (work from 06:11 PT).

Read for every problem: the sheet, the entry in `problems.yaml`, the open parts of the audit records, and the sketches and reports of today in `targets/`. No proof was checked again. No progress is claimed. Reports of today without an audit are marked "unaudited".

Grades: A = nothing missing in a fair reading of the source; B = one lemma away, with a concrete idea; C = serious open problem, no idea that would settle it; K = only constants or exact values. If a source has several parts or readings, each one has its own grade.

## Table

| Problem | Grade | The missing statement in one line |
|---|---|---|
| N037 | **A** in the setting of the source (codimension one); other m: C | Nothing for m = n−1, solved in the literature. All other m are our extension, open for the pairs of N041 |
| N041 | C | A bounded s-Riesz transform implies the Wolff energy bound for s > 13, d−s > 13, d ≥ 52 |
| N045 | C | The same pairs: no nonzero s-dimensional measure has a bounded s-Riesz transform |
| N050 | C | n ≥ 14, d−n ≥ 14, d ≥ 54: no set with 0 < H^n(E) < ∞, bounded R^n and lower density zero almost everywhere |
| N056 | **B** | The pairs of N041, but all homogeneous odd kernels may be used. A three-point form seems to exist where the Riesz kernel alone fails (numerical test below) |
| N162 | **B** | Every uniformly perfect K ⊂ ℂ: abs(w_n'(x_k)) ≥ n^(−C) max_K abs(w_n) for all k < n. First case: the boundary of a square |
| N165 | **A** in the yes/no reading; true growth: C | "Is the double exponential sharp?" No (literature) |
| N189 | C | Absolute continuity of μ_a∗μ_b when a and b are both in the exceptional set, for example (1/3, 1/4) |
| N190 | (b) **A**; (a) C | (b): nothing, both answers occur. (a): positive measure of C_a+C_b for the pairs of N189 |
| N191 | C | Positive packing measure for every pair with irrational ratio and d_a+d_b < 1 |
| N193 | **A** in the asymptotic reading; single degrees: K | Nothing: the number is (1+o(1)) d/log d (literature) |
| N210 | **B** | Maximal paths have linearly many edges along an empty block of any fixed size |
| N213 | C for real functions and p > 2 | (D): Σ_j dist(R, R^(2/p) P_j)² ≤ C E RΔR for all R ≥ 0 on the cube. For 1 < p < 2, and for K-convex targets and every p, the answer is known (no) |
| N223 | C | Every R with [0,N)² ⊂ R ⊂ [−CN,CN]² has L¹ norm at least c log² N |
| N225 | Questions 2 and 6: **A**; Question 5: C | The nodal lines of the random plane wave are bounded |
| N230 | C | The set of all n; first of all, is 7 possible? |
| N233 | C | The bound for sets E that depend on the random spectrum |
| N234 | C | A central estimate for exceptional sets that reach the ends of the window |

**Changes of status that I propose** (the decision is not mine): N193 "solved asymptotically, exact values open"; N165 "answered: not sharp; true growth open"; N037 "solved in codimension one, the setting of the source"; N190 (b) and N225 Questions 2, 6 marked as answered parts.

**Best targets for today:** N056 first (programs for exact certificates exist), then N210 for one law (Bernoulli weights with a small parameter). N162 is in work.

## Paragraphs

In every paragraph "ours" means: proved in this project and recorded on the sheet.

### N037, N041, N045, N050, N056

*What is proved.* All five follow for a pair (s,d) if ∫|R^sμ|²dμ is a sum of non-negative square functions. Recorded: s ≤ 13, or d−s ≤ 3, or d ≤ 50 (integers d ≤ 52). A report of today (`square-function-sio-direct/constructor_A4.md`, unaudited) uses the Fourier transform, which exchanges s and d−s, and gets all pairs with min(s,d−s) ≤ 13 and all pairs with d ≤ 51 (integers d ≤ 53). So the open pairs are s > 13, d−s > 13, d ≥ 52 (integers d ≥ 54). A second report of today (`riesz-forms-higher-degree/constructor_A.md`, unaudited) shows: for s ≥ 62, d−s ≥ 36 and for s ≥ 32, d−s ≥ 60 no argument with three points works for the Riesz kernel alone, also not with growth, weights or non-negative remainders.

*N037, grade A in the setting of the source.* The source has no question, only the remark that "the multi-dimensional analogs of criterion (1.6) … are not known now". The multidimensional form of its other criterion (Theorem 6.2 there) is about the (n−1)-dimensional Riesz transform. In this setting the analogue is known: Dąbrowski–Tolsa and Tolsa characterize the bounded (n−1)-dimensional Riesz transform by β-numbers, for all measures with growth of degree n−1. The range 1 < m < n−1 on the sheet is our extension. There the necessity is missing for the open pairs above.

*N041, grade C.* One precise conjecture for all non-integer s ("We believe that this is the case"). Missing: the open pairs. No method for large s and d−s.

*N045, grade C.* A precise conjecture, weaker than N041 (qualitative). Other known routes are the absence of reflectionless measures (N052) and a maximum principle (N047). Both are known only for s < 4/3 (and a little more) and for s > d−1. They do not reach the open pairs.

*N050, grade C.* "We do not know if Theorem 1.1 can be extended to codimensions higher than 1." After the solution of N046 only sets with lower density zero almost everywhere are left, for the open pairs. The flatness step in the solution of N046 works for all pairs. According to `riesz-forms-higher-degree/SKETCH.md`, item 8, it uses only upper bounds for the density (I did not check this). To use it one needs two more statements: a flat tangent measure at almost every point, and a control of a slow decrease of the density along the scales. So it is more than one lemma.

*N056, grade B.* Question: "An interesting intermediate problem would be to show that the L²(μ) boundedness of all homogeneous CZOs is enough". Missing: the open pairs.
Idea: all odd homogeneous kernels are bounded now. So the sum over the three vertices may be any real combination of the forms of the kernels cos^m(angle)·|x−y|^(−s)|x−z|^(−s), m odd, with coefficients of any sign. In the multipliers this changes only the frequency zero in odd degrees. The linear programme becomes larger than for the Riesz kernel alone.
Numerical test of today (floating point, grid, no proof). All dimensions at once: for s = 15 and s = 21 the programme with the Riesz kernel alone has margin 0, as known. With m = 3 (and 5, 7) added it has a positive margin, and the margin grows with the class: 0.004, 0.028, 0.068 for s = 15 and 0.0001, 0.0016, 0.011 for s = 21 (powers K = 1, 2, 3 of D/PQR). For s = 31 it is positive for K = 3, but small (0.00003). In dimension 91 with s = 31 the Riesz kernel alone is proved to be impossible (`riesz-null-forms-integer/constructor_A2.md`); with the other kernels the margin is positive (0.0006 for K = 2). The proved obstruction does not apply, because its dual object is positive in degree 3 at frequency zero. For s = 15, K = 1 there are only 18 unknowns. This solution was tested in two more ways: the vertex identity at random triangles with 60 digits, and the sign of the multipliers by direct integration of the kernel in dimensions 18, 20, 30 (degrees 0 to 5).
First steps: exact certificates for s = 15, 17, 19, … with the existing programs. The descent lemma should hold for this class too: integrating out extra variables turns the terms with exponent m into terms with exponents m, m−2, … (my short computation, not checked by anybody else). Then one certificate for s_0 gives all s ≤ s_0−1 in every dimension, and with the Fourier transform (report A4, unaudited) all d−s of this size. For non-integer s only the oscillation of the density is needed (N222).
Missing for all pairs: one family of forms for all odd s. It may fail if a dual object appears for large s. A simple subfamily, sums of area^(2j) times the known kernel of order s+2j, is not enough (tested for s = 5 to 15); null forms are needed as well. A counterexample to the statement itself is not plausible. Programs: `catalog/recheck/code_reverse_audit_3/`.

### N162, grade B

*Source.* "It is unclear how to generalize it to the complex setting. The main obstacle is that the Key Lemma (Lemma 2) fails for complex points and we do not know a good substitute for it." This is open-ended. The two goals on the sheet are ours; they are the results of the source on the line: subexponential growth for regular K (solved, Totik), polynomial growth for uniformly perfect K.
*Proved.* Polynomial growth for convex arcs of turning at most π/4 with corners, smooth outer boundaries, sets between a circle and its disc; exp(C√n log n) for all uniformly perfect sets.
*Missing.* For every uniformly perfect K there is C with |w_n'(x_k)| ≥ n^(−C)‖w_n‖_K for all n ≥ 2, k < n. This is equivalent to polynomial growth. A fair reader will not accept less, because squares are not covered.
*Idea.* (1) In work (`leja-complex-4`): two reference points near x_k gain at the near nodes and lose at the far nodes; the loss is paid by the number of near nodes. (2) For larger turning: choose the reference point at random, with the harmonic measure seen from x_k, on a set E. The mean cost of a node y is g(y,x_k)−g(∞,x_k), g the Green function of the complement of E. So nodes that are screened by E cost nothing. A change of E may cost a constant factor; so there may be only O(log n) changes. This may fail at cusps and narrow openings, where harmonic measure is tiny.
*Intermediate goal.* Λ_n ≤ exp(C log² n), since ‖w_n‖ ≤ c^n exp(C log² n) is known for all these sets.
*Counterexample?* Not plausible for polygons, possible for cusps. Test: boundary of a square and an L-shaped polygon, n up to some thousands, the minimum over k of |w_n'(x_k)|/‖w_n‖.

### N165, grade A in the yes/no reading, C for the true growth

*Source.* "At this moment we do not know how sharp the upper bound (1) is." (1) is the double exponential bound. There is no further question.
*Known.* The bound can be replaced by Ce^(CM) (Miao–Xue 2012 on the plane; the torus follows). So (1) is not sharp. Ours: G(M) ≥ c(M/log M)^(1/2).
*Missing.* In the yes/no reading: NOTHING MISSING. The function G and its true growth are our formulation. For it one needs bounds of the same type from both sides, for example G(M) ≤ M^C or G(M) ≥ exp(M^c). No idea for either. The plan in `sqg-gradient-growth-3` aims at an exponent near 4/7; this would only improve a constant.
*Strictness.* A reader will accept "not sharp, a single exponential is enough". He will not accept that we know the size of the gap.

### N189, grade C

*Source.* "It is still possible that μ_a∗μ_b is absolutely continuous whenever d_a+d_b>1 and log b/log a∉ℚ": yes or no, for all pairs, without a scaling.
*Known.* Yes if a or b is outside a set E of dimension zero (Shmerkin). Ours: a computable a outside E; computable scalings for pairs of integers; a zero-one law for the scalings.
*Missing.* The same for all a, b in E; these include all reciprocals of Pisot numbers.
*Why C.* For Pisot pairs singular scalings are dense, so no argument that is stable under small changes of the scaling can work. One has to use the arithmetic of the scaling 1, for example the base 3 digits of 4^n. For "no" one singular pair would be enough. But the Fourier transform always tends to zero here (Senge–Straus), so the usual mechanism is not available, and sums of measure zero are not known for the scaling 1 (N190).

### N190, part (b) grade A, part (a) grade C

*Source.* (a) "it was asked whether C_a+C_b has positive Lebesgue measure whenever d_a+d_b>1 and log b/log a∉ℚ". (b) Theorem 4.1 "suggests that C_a+λC_b may have zero Lebesgue measure for some nonzero values of λ if 1/a and 1/b are Pisot numbers, but we do not have a proof".
*(b): NOTHING MISSING.* It is true for all independent integers 1/a, 1/b ≥ 3 (unrefereed preprints; for the pair (1/4, 1/3) of the source it also follows from a refereed theorem), and for infinitely many other Pisot pairs (ours). It is false for other Pisot pairs, for example 1+√2 and (3+√5)/2 (Newhouse, Astels). So the general statement is decided. The full list of Pisot pairs, for example 1+√2 with 5, 6, 7, is our own goal.
*(a): missing.* Positive measure for a, b in E below the thickness line, for example (1/4, 1/3). Weaker than N189, the same difficulty.

### N191, grade C

*Source.* "We do not know whether C_a+C_b has positive d_a+d_b-dimensional packing measure when log b/log a is irrational", after a statement for all pairs with d_a+d_b ≤ 1.
*Known.* Yes for almost every pair, for generic b, and for some badly approximable ratios. No for every pair with d_a+d_b = 1.
*Missing.* Positivity for every pair with irrational ratio and d_a+d_b < 1, or one such pair with measure zero.
*Why C.* As printed (≤ 1) the answer is no, because of the critical line. I would not call the problem solved for this reason. For d_a+d_b < 1 positivity follows from a statement on one orbit of a rotation. The functions in it are not semicontinuous, so density of the orbit does not help. For algebraic pairs Baker's theorem controls each single near-coincidence, but their number grows exponentially with their length.

### N193, grade A in the asymptotic reading

*Source.* "What is the minimum number of colors for a proper coloring that is an IID factor? For large degree d, it is at least d/(2 log d) … at most d+1."
*Known.* The number for the d-regular tree is (1+o(1)) d/log d: upper bound Bernshteyn, lower bound Rahman–Virág. Bernshteyn's abstract says that his bound, then tight up to a factor 2, "answers a question of Lyons and Nazarov" (checked today).
*Missing.* The source gives only bounds for large d. In this reading NOTHING IS MISSING, and the literature says so itself. Exact values for single degrees are our goal, grade K: known for d = 3, 4, 6, 7, 10; first open d = 5 (3 or 4).
*Strictness.* A reader can insist on every single d. This is of the type of the chromatic number of random regular graphs. So the wording should be "solved asymptotically".

### N210, grade B

*Source.* "It also seems very likely that the theorem can be generalized to the non-directed case." So: exponentially many maximal self-avoiding paths, with exponentially small failure probability, for every finite law and every d ≥ 2.
*Proved.* A weak form for d = 2 and a top value of probability ≥ 0.99; a reduction to a statement (Sat) if the top value percolates.
*Missing.* (V) For every fixed block size there is c > 0 such that, with probability close to one, the maximisers below have at least cn edges that run along a block which the path does not visit.
*Idea* (extends idea I2 of `saw-maximal-paths-2/SKETCH.md`; a sketch, nothing is proved). Values in [0,1], largest value 1. Divide the lattice into boxes. X(s) is the number of boxes that the path s can fill in a second way with the same ends, length and weight. One maximal path with X ≥ ρn gives 2^(ρn) maximal paths. Let M_n be the maximal weight and M_n^h the maximum of (weight − hX). If all maximal paths have X < ρn, then M_n − M_n^h < hρn. Both maxima are concentrated with error exp(−ct²/n). So a lower bound in the mean is enough: EX(s) ≥ 3ρn for one maximiser s of weight − hX.
Change one box. Let the maximiser of length n−k run along an empty block. Put a pocket into the block: k sites of value 1, two gates at an edge of the path, value 0 elsewhere. Then the maximum for length n is at least M^h_(n−k)+k−C. Paths that do not use the pocket have at most M^h_n+C. On average over n the mean of M^h_n−M^h_(n−k) is at most μk, μ = lim M_n/n. If μ < 1 and k is large, then with positive probability every maximiser must use the pocket, and there it has a second filling. The increment does not depend on the box, so (V) gives EX ≥ cn.
*Where it may fail.* (V) for laws whose maximal paths fill almost all of the region they visit. If the top value percolates, then μ = 1 and the pocket has no price; for (Sat) one has to charge closed sites instead of fixing the length. This is a second lemma.
*First case.* Bernoulli weights with small parameter in d = 2: most blocks are empty, so (V) should be easy. This would be the first law with the full exponential count. *Counterexample?* Not plausible. Test for (V): simulated annealing for parameters 0.1, 0.3, 0.5 and n about 10^4, the share of path edges along an unvisited 6×6 block.

### N213, grade C for real functions and p > 2

*Source.* "They asked if α_p(X) in the inequalities (1.4) and (1.5) can be replaced by 1. The question is open even for X=ℝ and is known as the heat smoothing conjecture", for each p > 1.
*Known.* For X = ℝ and 1 < p < 2 the answer is no (preprint, checked twice by us). Hence for K-convex X it is no for every p (X = ℓ_q; remark on our sheet). For p > 2 the rate is d/(log d)² (preprint).
*Missing.* X = ℝ, p > 2: E|f|^(p−2)fΔf ≥ c_p d E|f|^p for all tail functions of level d. It would follow from inequality (D) in the table.
*Why C.* The question for all K-convex X is answered; the real case for p > 2 is what most readers mean, so the status should stay partial. For (D) the best constant grows in the tests with n (from 0.37 to 0.73 for p = 4), and I know no way to prove it. The certificates of today (`heat-smoothing-p4`, p = 4) concern Gauss space and single windows of degrees; the cube is the harder case.

### N223, grade C

*Source.* The conjecture is "that the only, in a sense, assumption should be the one that a ball is contained in a generating set".
*Proved.* The bound c lnⁿN for all classes of sets with some regularity (cones, corkscrews, Hölder boundaries, tame sets) and for all sets with one good exposed point.
*Missing.* For every C there is c > 0 with ‖R‖ ≥ c lnⁿN for all R between [0,N)ⁿ and [−CN,CN]ⁿ. This is equivalent to the conjecture.
*Why C.* All methods count rows. They lose if in every direction many short rows stand outside of the cube. The words "in a sense" could be read as "for all reasonable sets". But the text calls further assumptions unnatural, so this reading is too weak. A counterexample cannot be excluded; it needs a set with norm o(log²N).

### N225, Questions 2 and 6 grade A, Question 5 grade C

*Source.* Sodin's lecture notes. Question 2: "Find the asymptotics of the variance … It is likely that under some assumptions, similar to those of Theorem 1, the variance … also grows as vol B(R)." Question 5: "Show that with probability one the zero set Z(F) has no infinite component" (random plane wave). Question 6: large components of {F > ε}. Question 4 is not a precise question.
*Question 6* is solved in the literature. *Question 2:* for all fields with a bounded spectral density (Theorem C of the sheet) the variance is σ² vol B(R) with σ² > 0, and there is a central limit theorem; the assumptions of Theorem 1 alone are not enough. This is the expected statement, so nothing is missing. The order at the nodal level of the random plane wave (between R and R^(5/2)) is our own specialization.
*Question 5: missing.* The nodal lines of the random plane wave are bounded.
*Why C.* It would be enough that four alternating arms between the radii R and KR have probability below c/K, for one K and infinitely many R (`nodal-whole-plane`). This needs an exponent larger than 1. An average over the levels gives only the exponent 1 (`nodal-variance-general/constructor_A4.md`, unaudited). Symmetry, ergodicity and duality alone cannot suffice (uniform spanning tree).

### N230, grade C

*Source.* "For which integer n is it possible to divide an equilateral triangle into n congruent polygons (not necessarily connected)?" A classification.
*Proved.* Every square class occurs; k², 2k², 3k², 5k², 6k², 10k², 15k², 30k² for all k, and 7j² for j ≥ 36.
*Missing.* The set of all n. First: is 7 possible?
*Why C.* No integer is known to be impossible, so there is no invariant, and there is no construction for 7, 11, 13. Even an answer for 7 would leave the classification open. Test: a SAT search for n = 7 and side 14 with pieces of 28 cells, not connected, with a prescribed rotation symmetry of the seven motions.

### N233, grade C

*Source.* "Is it true that there exists a positive function F independent of n such that, with probability 0.99, for any trigonometric polynomial P with spectrum A and for any measurable subset E …": yes or no.
*Proved.* Fixed sets, sets with few arcs, Bohr type sets of bounded rank. For all E at once only a bound that depends on n.
*Missing.* The bound for sets E chosen after the random spectrum. The smallest form found so far, (ML-3) in `random-sparse-zygmund-3/NOTE.md`, is equivalent to the question.
*Why C.* Four passes without a tool. A union bound over the sets fails for p > 1/2. The expected answer is yes.

### N234, grade C

*Source.* "Does there exist a function B(x) tending to 0 as x tends to 0 such that for any exponential polynomial …": yes or no.
*Proved.* Many classes of frequencies, few intervals, sets in the middle of the interval; today also sets with a small neighbourhood and spread Λ|E|² = o(n) (`turan-small-sets-3`, audit valid).
*Missing.* The central estimate: |f(0)| ≤ exp(B(|X|)n+o(n)) sup over [−1,1]∖X of |f|, B(0+) = 0, for all sums f of n exponentials and all measurable X ⊂ [−1,1]. It is equivalent to the question. It is known if X keeps away from the ends.
*Why C.* The lattice inequality needs about 8n outer points without holes. A small share of holes there costs a factor that cannot be absorbed. No counterexample mechanism is known; all tests point to yes.
