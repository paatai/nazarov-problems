Curated by Paata Ivanisvili

# SKETCH, target union-two-spectra-2 (N132); 22 December 2026, started 06:40 PT, first version 07:45 PT, final version 08:00 PT

Problem: is C(E,Λ_1∪Λ_2) bounded by a function of μ(E) and of R(Λ_1), R(Λ_2), for μ(E) ≤ 1/2? Known: yes for μ(E) > 1/2, for translates, anchored
unions, two lacunary sequences, sets of few arcs; weak and strong forms are equivalent (paper `zygmund-union`, target `zygmund-union-2`). The missing
statement named by the reverse audit: a count of the bad directions that is uniform in the pair.
Outcome: PARTIAL. The cluster method cannot give the count in general, already for "lacunary ∪ Sidon" pairs (Theorem 1), but those pairs satisfy the
uniform estimate for all μ(E) (Theorems 3 and 4, Corollary 5), by a small-ball estimate independent of the dimension (Theorem 2). The question for
μ(E) ≤ 1/2 stays open.

## Idea 1 (direction of a counterexample): pairs that admit no clustering — a real obstruction to the method, not a counterexample
NOTE_below_half.md, 3(e), asked whether every pair splits into clusters with bounded R inside and bounded multiplicity between clusters. It does not:
Λ_2 = {r_v}, Λ_1 = {r_u+r_v : uv ∈ edges} for a graph without 4-cycles and fast growing r_v. Every r_v is a difference of Λ_1−Λ_2 deg(v) times, and a double
count of the pairs (r_u+r_v, r_u) shows R′ + 2K ≥ average degree. Incidence graphs of projective planes have degree q+1, so nothing bounded works. This is a
"Hadamard ∪ Sidon" pair, one of the candidates of the task. Attempt to make it a counterexample: a function with this
spectrum is Σa_ve(r_vx) + Σb_{uv}e((r_u+r_v)x), a quadratic chaos in the phases e(r_vx); a counterexample needs such functions with ‖f‖ = 1 that are tiny on
large sets, i.e. a small-ball anomaly of the chaos. Numerically none was found (`code_A/smallball_check.py`, orders 2, 3, 5, 7: the largest
P(|f| ≤ 0.1) found is ≈ 0.02, no trend in the degree), and Theorem 2 excludes it.

## Idea 2 (positive direction): small ball for bounded-order chaos plus independence of digits — worked
Trigonometric polynomials on 𝕋ⁿ whose monomials have at most d active variables of degree ≤ D satisfy P(|f| ≤ ε‖f‖) ≤ Cε^c with constants independent of
n: decoupling (2^d copies, Cauchy–Schwarz), then conditioning block by block, a Gaussian projection to reduce Hilbert-valued sums to scalar
ones, and a one-variable estimate of characteristic functions (van der Corput + compactness). Then x ∈ 𝕋 ↦ (N_jx) is replaced by independent phases with an exact
coupling; the error is ~1/Q in L² for ratio Q. For each fixed m this needs Q ≥ Q(m); for sequences with log(N_{j+1}/N_j)/j^d → ∞ the low digits
are treated by Turán's lemma and all m are covered (Theorem 4). So the graph pairs of Idea 1, embedded in 2^{4^j}, satisfy the uniform estimate
although no clustering exists (Corollary 5). If log(N_{j+1}/N_j) ≥ κ_0j^{d+κ}, the small-ball bound is Cexp(−ct^{κ/(d+κ)}) at height e^{−t}
(Proposition 7): a quantitative estimate, almost polynomial in 1/μ(E), for sets that are Λ(p) for all p but have R = ∞ (relevant for N127, direction (i)). In the cube model: a counterexample needs frequencies with unboundedly many nonzero digits.

## Idea 3 (compactness and a structure theorem for almost-failures) — stops
Take f_n with spectra in unions with R ≤ R, ‖f_n‖ = 1, |f_n| ≤ 1/n on sets of measure ≥ m. Pass to an ultralimit of the joint laws of the characters
e_λ, λ ∈ Λ^{(n)}: the limits are Haar measures of closed connected subgroups of tori (all integer relations between the frequencies, of bounded height, that hold for
almost all n, and their saturation). If the f_n have a fixed number of coefficients, the limit is a non-zero trigonometric polynomial on a torus that vanishes
on a set of measure ≥ m, a contradiction. But if the coefficients of f_n are spread out, the limit of f_n is 0 weakly and the information sits in
the joint law of f_n itself, about which the limit subgroup says nothing: only the relations of bounded length are seen. That is where the argument stops.
A structure theorem would have to control sums with many small coefficients, i.e. the small-ball problem itself. For Σ_{d,D}(N) this is Theorem 2.

## Idea 4 (torsion) — no transfer to ℤ
On 𝕋×ℤ/2 the pair Γ×{0}, Γ×{1} and functions g(x)1_{p=0} vanish on measure 1/2. In ℤ the character of ℤ/2 would have to be imitated by a ±1 function
of a character, sgn cos(2πNx) = Σ_{odd m}c_me(mNx); its truncation needs translates of Γ by many odd multiples of N, i.e. an unbounded number of translates or
unbounded R. Theorem 1.2 of the paper bounds the constants for a bounded number of translates.

## Idea 5 (fixed small ratio) — open
For Λ ⊂ Σ_{2,1}(N) with N_{j+1} ≥ 10N_j and small m, the coupling error does not tend to 0 and the digits e(N_jx), e(N_{j+1}x) are not independent; the
function is a chaos in a Markov chain rather than in independent variables. The proof of Theorem 2 needs independence of the blocks. Not settled.

## Idea 6 (count for the ±1 multiplier near μ(E) = 1/2)
The smallest missing statement of NOTE_below_half.md, Section 5: P_2M_σP_1 has at most N_0(R) singular values ≥ 1−ε_0 for |∫σ| ≤ ε_0. The graph pairs satisfy
the uniform estimate itself (Theorems 3, 4), so they give no evidence against the count; whether the count holds for them was not checked
separately. General pairs: not settled.
