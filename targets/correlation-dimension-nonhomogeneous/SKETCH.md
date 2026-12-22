Curated by Paata Ivanisvili

# N188: the correlation-dimension identity fails for non-homogeneous self-similar measures under the usual non-resonance condition (coordinator's sketch, unverified)

## Idea
The correlation dimension sees exponentially small parts of the measure. If the two systems contain sub-systems that are in exact resonance (equal contractions λ_u = λ′_v for some words), these sub-systems can dominate 𝒞_ν although log λ_i/log λ′_j is irrational for some pair, or even for all pairs. For the Hausdorff dimension such sub-systems are invisible (they carry no mass), which is why the identity is true there.

## Lower bound used everywhere
If ν ≥ Σ_h q_h hν with affine maps h (finite family, exact overlaps already added up: q_h = total weight of all words giving the same map h) of ratios ρ_h, then for the stopping-time words H at scale r: 𝒞_ν(Cr) ≥ Σ_H q_H². Hence D_+(ν) ≤ τ*, where Σ_h q_h² ρ_h^{−τ*} = 1.

## Theorem 1
Use only the two maps of ratio 1/3 of the first system (mass (1−ε)^n on level n, ε = 1/20). For ν = μ ∗ μ′: ν ≥ (1−ε)^n Σ_s P(S_n = s)·(copy of ν of size 3^{−n} at s), S_n = (2/3)Σ_{j<n} d_j3^{−j}, d_j ∈ {0,1,2} with probabilities 1/4, 1/2, 1/4; different sequences d give different s. So 𝒞_ν(2·3^{−n}) ≥ (1−ε)^{2n}(3/8)^n and D_+(ν) ≤ (log(8/3) + 2 log(1/(1−ε)))/log 3 = 0.98617 for ε = 1/20. D(μ) = τ with 2p²3^τ + ε²4^τ = 1, τ = 0.718…; D(μ′) = log 2/log 3 = 0.6309….
For q > 1: replace 3/8 by 2·4^{−q} + 2^{−q}; at ε = 0 the bound is < 1.

## Theorem 2
Natural weights: 2·3^{−s} + c^s = 1, ε = c^s ≤ 0.0452 for c ≤ 1/100; the condition is ε < 1 − (8/9)^{1/2} = 0.0572.

## Theorem 3
L²-tilted letters: p_i²λ_i^{−τ} = 1/4 for each of the four maps (τ = 2σ), so a-letters (ratio 1/16) and b-letters (ratio 1/36) have tilted probability 1/2 each. The difference (#a − #b) performs a simple random walk; at its returns to 0 the contraction of the word of length n is (16·36)^{−n/2} = 24^{−n}, equal to the contraction of every word of length n of the second system. Take the return blocks (w, v), |v| = |w| = n, w = first return at time n. These are homotheties of ℝ² of ratio 24^{−n}, so ν ≥ Σ p_wp′_v h_{w,v}ν. Without overlaps Σ(p_wp′_v)²24^{n(τ+τ′)} = Σ_n P(first return at n) = 1. In the first letter there is an exact overlap: the digits of the two a-maps differ by 1/2, the digits of the two b-maps differ by 1/2, the digits of the second system differ by 1/2. So the four choices of the first letters (for a given type) give only three maps with multiplicities 1, 2, 1, and the sum of squares is multiplied by 3/2. With Σ_n P(first return at n)z^n = 1 − (1−z²)^{1/2}: (3/2)(1 − (1−z²)^{1/2}) = 1 gives z² = 8/9, and τ* = τ + τ′ − log(1/z)/log 24. (Truncate to n ≤ N and let N → ∞.)

## Context
- Shmerkin–Usuki (2026 preprint): the identity holds for every λ ≠ 0 and all L^q, 1 < q < ∞, under the open set condition and a Diophantine condition on (log λ_i, log λ′_j), which excludes every exact relation Πλ_i^{n_i} = Πλ′_j^{m_j}. They write that it is plausible that the absence of exact relations suffices. The examples show that something of this kind is needed: incommensurability of some pair, or of all pairs, does not suffice. Check whether they (or others) already say this.
- For the Hausdorff dimension the identity holds in the examples (Hochman–Shmerkin; Bárány–Käenmäki–Pyörälä–Wu): dim_H(μ ∗ μ′) = 1 in Theorems 1 and 2.

## Optional
(a) A general statement: for natural measures of strongly separated sets with s + s′ ≤ 1, if there are words u₁ ≠ u₂ and v₁ ≠ v₂ with λ_{u₁} = λ_{u₂} = λ′_{v₁} = λ′_{v₂}, then for a suitable λ the L^q identity fails for all large q (and for q = ∞, the Frostman exponent).
(b) A characterization, for given ratio lists, of when failure is possible (recurrence of the offset walk; "pinning").
(c) Can the Diophantine condition be replaced by the absence of exact relations?
