Curated by Paata Ivanisvili

# Sketch — N134, fourth pass (semi-one-sided-4)

Started Tuesday 22 December 2026, 02:15 PT; last update 04:40 PT. **Main problem: N134** (remove the logarithm in Theorem 2.4, or show that
it is needed). No second problem was taken. Result: PARTIAL, see `constructor_A.md`; the general case is blocked at the point described
under "Where it is blocked".

## Setting (lemma form)
f(x) = Σ_{k∈K}a_ke(−kx)+c_0+Σ_{m≥1}c_me(mx), |K| = n, ‖f‖_2 ≤ 1, ∫_F|f|² ≤ ρ², |F| ≥ ν. Wanted: |c_0| ≤ C^nρ^ϑ (for one fixed ν < 1;
paper, Proposition 8.1(c)).

## Idea 1. Exact formula and telescoping of single costs (survives as a reduction)
Let Ω be outer with |Ω| = 1/ρ on F and 1 off F, δ = Ω/Ω(0), r_k = (δ_k, …, δ_0). Up to constants, sup|c_0| = ρ^ν·cost(K) with
cost(K) = 1/dist(e_0, span{r_k : k ∈ K}) = min{‖v‖_2 : v(0) = 1, (δv)^(k) = 0 on K}. For one term cost({k}) = P(k)/P(k−1), P(x) = ‖δ_{≤x}‖,
so the single costs telescope: Π_{k∈K}cost({k}) ≤ ‖δ‖ ≤ ρ^{−(1−ν)}. If cost(K) ≤ C^n·‖δ‖^{O(1)} for all K, then N134 has a positive answer.

## Idea 2. Counterexample mechanism (opposite direction; nothing found)
By Idea 1 a counterexample must use interactions of the terms. Candidates: additive resonances (Fibonacci distances) and threshold sets
𝕋∖F = {Σ_scos(2πk_sx+φ_s) > τ}, whose Fourier coefficients at the k_s are ~ (|𝕋∖F|/n)^{1/2}. Fibonacci distances turned out to be harmless
for every F of measure > 3/4 (Idea 6). Exact computations for threshold sets and for heads with several terms per scale (n ≤ 20) show no
growth of the cost per term with the number of scales.

## Idea 3. Sawtooth region (does not close)
If |𝕋∖F| = β, the harmonic measure of 𝕋∖F is ≤ ε at points w with 1−|w| ≥ 2β/ε, so |h(w)| ≤ Cρ^{1−ε} there, and coefficients at
positions ≤ cL/β are small without any head cost. The positions in question are usually ≫ L.

## Idea 4. Approximate shifts (fails)
For lacunary distances without divisibility a translation can remove the far terms only approximately, and Jensen's inequality then loses
a factor in the exponent at each of n steps (ρ^{ν^n}). Exact removal (Theorem G of the paper) needs arithmetic.

## Idea 5. Other information in the original problem (nothing usable found)
Several periods ω give heads with the same scale structure; the tail of f̂ at −∞ is small, but without a rate.

## Idea 6. Dual certificate with corrections in the gaps (SURVIVES — main result)
Build v = 1 + ΣW_i in the order k_1 < k_2 < …; W_i has frequencies only in (k_{i−1}, k_i], so it does not disturb the earlier conditions,
and it is weighted with conj(δ_p), 0 ≤ p ≤ k_i−k_{i−1}−1. The residual at k_i involves only δ_q with q ≥ k_i−k_{i−1}, so
‖v_i‖/‖v_{i−1}‖ ≤ P(k_i)/P(k_i−k_{i−1}−1), with no constant per step. If k_i−k_{i−1} > k_{i−r} for all i, the product telescopes to
P(k_n)^r ≤ ρ^{−r(1−ν)}, independent of n. Consequences: (L*) for all θ-lacunary heads and |F| > R(θ)/(R(θ)+1), in particular
⌊(3/2)^j⌋ for |F| > 4/5; Problem Q without the logarithm when the far part of the spectral set consists of any number of intervals of
length ≤ c(θ)/a at θ-lacunary distances; uniqueness for L² functions with spectrum in −Q ∪ ℤ_{≥0}, Q lacunary, on sets of measure
> R(θ)/(R(θ)+1). The iterated dual corrections in constructor_B.md (semi-one-sided), §7, failed because the corrections were not confined
to the gaps.

## Where it is blocked
Heads with several terms per scale at unboundedly many scales (in Problem Q: spectral intervals much longer than 1/a at many
lacunary distances, or many pieces per scale). One step for a block of s terms costs sup_c‖(cδ)_{≤A+s}‖/‖(cδ)_{≤A+s−κ−1}‖ over polynomials c
of degree < s (Proposition 6 of the report). Missing: a bound C^{Σs}·ρ^{−O(1−ν)} for the product of these factors over all blocks. A
heuristic (F refined at s far apart places, one after the other at s scales) suggests that the one-step factors can count the same growth
about s times, so a one-step lemma may be false and an argument over all scales at once may be needed.

## After MAIN_READY (04:40–05:00 PT): why blocks resist, in terms of prediction errors
* Clean form of the exact cost: cost(K) = 1/min{‖(qδ)_{≤N}‖ : q = z^N + Σ_{k∈K}c_kz^{N−k}}, i.e. the head positions and the target
  carry a polynomial q with coefficient 1 at the target, and one needs ‖(qδ)_{≤N}‖ ≥ C^{−n}‖δ‖^{−τ}. If the growth of P is finished
  before the smallest head distance (‖δ_{>k_1}‖ ≤ e^{−An}ρ^{ν−1}/(2√(n+1))), Nazarov's Turán lemma for the sparse polynomial q on F gives
  this at once, so the difficulty is exactly the head distances at which P still grows.
* Block {Y+1,…,Y+s}: det Gram(r_{Y+1},…,r_{Y+s}) = Π_{j<s}σ_j(Y+1+j)², with σ_j(X) = min{‖(cδ)_{≤X}‖ : deg c ≤ j, c(0) = 1}
  (non-decreasing in X, σ_j(X) = 1 for X ≤ j, σ_j(∞) = j-step prediction error of the weight |δ|², which tends to G(|δ|²) = 1). The
  one-step factor of a block is at most Π_jσ_j(A+1+j)/σ_j(A−κ+j). For one block far away this is about 1 (numerics: P^{0.04}), but
  telescoping over many blocks of length s only gives Π_{j<s}σ_j(∞)^r = det T_s(|δ|²)^{r/2}. For a weight with a jump of size
  2 log(1/ρ) the Verblunsky coefficients satisfy |α_i| ≈ 1 for i ≲ log(1/ρ) (Fisher–Hartwig), so det T_s ≈ ρ^{−cs}: useless. The loss
  comes from layers j < s whose growth in X is counted once per block. For an arc F only the layers j ≤ 1 grow at large X (locally δ_q is
  a sum of two geometric sequences); for F with M components about 2M layers do. A proof for blocks must therefore use that the layers
  j ≥ 2 grow only at X ≲ (number of components of F visible at resolution 1/X)·log(1/ρ), or a different construction.
* Combs F = T_g^{−1}(G) turn two head terms at gap g into two consecutive terms of the compressed problem; so spread pairs are not
  easier than blocks in general.

## Numerics
See `constructor_A.md`, Section 6. Note: the first runs of this pass computed the power series of δ only up to order 10 (default
setting of the library); they were discarded and all runs were repeated after the fix.
