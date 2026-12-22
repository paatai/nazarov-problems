Curated by Paata Ivanisvili

# N138: the critical chains (junctions with jump 1/2) — obstruction and a plan. Not a theorem.

Time: written 04:34 PT, 22 December 2026. Continues constructor_A4.md, constructor_A5.md and SKETCH.md (Ideas 12, 13). [numerical] marks
floating-point evidence, [heuristic] marks arguments that are not written out as proofs.

**What is open.** After constructor_A5.md (Theorem 18, Corollary 19) the first open sets for the inequality at length 1 are chains of long runs
which alternate between Z and 1/2+Z at unboundedly many dyadic scales (Question 9.2 of the paper with jump 1/2). For such chains the paper gives
∫_I|f| ≥ (260.1·k)^{-1}Σ|a_j|/j for k runs.

**Why the dual functions of constructor_A4.md stop working.** For a run S = {i+1/2 : 0 ≤ i < L} between integer runs, the functions
Ψ_λ biorthogonal to S with frequencies in the free integers 0, …, L (and vanishing at t = ±1/2) are unique, and the synthesis b ↦ Σb_λΨ_λ has
ℓ² → L² norm 1.48, 1.72, 1.97, 2.23 for L = 16, 64, 256, 1024 [numerical]: growth ≈ 0.12·log_2 L. This is the L² criticality of the jump 1/2
(Ingham, Kadec). Each dyadic distance from the junction costs a constant, and all of them add up with the same sign (SKETCH.md, Idea 12).

**Removing a few points does not help** [numerical, `code_A/removed_points_test.py`]. If one deletes one or two points per dyadic distance near each
junction (this costs only Σ_i (log L_i)/r_i < ∞ in the target sum, so it would be harmless), the best possible norm still grows by the same
amount per dyadic scale: 1.17, 1.35, 1.57, 1.81 for L = 16, …, 1024 with 10 deleted points of S and 10 deleted integers. Reason [heuristic]: to
change the exponent of the weight at a given distance one needs a zero and a pole that are far from each other, and an isolated free
integer in the middle of a rigid run has a large residue.

**Removing a small fraction of the points does help** [numerical, `code_A/zone_test.py`]. If all points within distance δL of both ends are
deleted, so that all integers in [-δL, L+δL] are free, the best norm does not depend on L: 1.20, 1.39, 1.61, 1.85 for δ = 1/4, 1/16, 1/64, 1/256
(L up to 2048). So the critical logarithm is log(1/δ) instead of log L.

**Plan for a quantitative theorem (not proved).** Let Λ ⊂ Z ∪ (1/2+Z) be a chain with J junctions in which every run is at most as long as its
starting rank (times a constant) and every dyadic block of ranks contains a bounded number of junctions. Delete the points within
δ·min(L_i, r_i) of the i-th junction, δ = 1/J. Their total target weight is ≤ CJδ·max|a_j| ≤ 2C∫_I|f| (Ingham). For the rest use the lattice
part F_R of constructor_A4.md and dual functions for the half-integer runs whose generating function has poles at all free integers and zeros
at the half-integers of the runs, with displacements that go to 0 linearly inside the deleted zones. Expected: constants polylogarithmic in 1/δ
for the ℓ² bounds, sup norms, decay and the values at the deleted points, hence
  ∫_I|f| ≥ c (log(2+J))^{-C} Σ|a_j|/j,
which for dyadic chains with N frequencies would be (log log N)^{-C} instead of (log N)^{-1}. Missing: uniform weighted bounds (A_2 constants of
the products over all runs), sup bounds of the Ψ_λ, and the decay for l ≤ m-2 with these weights.

**Why this plan cannot give a uniform constant.** The zones must have total weight O(1), i.e. Σ_iδ_i ≤ C, while the constants grow like
log(1/δ_i). With unboundedly many junctions some δ_i → 0. A uniform constant needs a new, genuinely L¹, estimate at one junction with jump 1/2
in which the leakage onto the other runs decays (Question 9.3 of the paper).

**Jumps f ≠ 1/2.** For the functions with decay the exponents at the two ends of a run are -f and f-1; one of them is below -1/2, and the
loss per zone is a power of 1/δ instead of a logarithm (constructor_A4.md, Section 4; `code_A/bessel_growth.py`). So for these chains this plan
gives at best a power of J, although the L² theory (without decay) is not critical there.
