# Blind reconstruction B — statements only (target lattice-lebesgue, problem N223)

Setting: `NOTE.md` §§1–5 only (do not read `NOTE.md` §6, `constructor_A.md`, any audit file, `code_A/`, or `blind_statements_A.md`).
Notation: e(t) = e^{2πit}, 𝕋 = ℝ/ℤ. For finite A ⊂ ℤⁿ, ‖A‖ = ∫_{𝕋ⁿ} |Σ_{k∈A} e(k·x)| dx. Λ_λ(W) = ℤⁿ ∩ λW, L_λ(W) = ‖Λ_λ(W)‖. A vector π ∈ ℤⁿ is
primitive if its coordinates are coprime.

Known tools you may use without proof: invariance of ‖A‖ under integer translations and under A ↦ UA, U ∈ GL_n(ℤ) (every primitive π is the
first row of some U ∈ GL_n(ℤ)); the McGehee–Pigno–Smith inequality (Ann. of Math. 113 (1981)): ∫₀¹ |Σ_j u_j e(a_j t)| dt ≥ C₀ Σ_{j=1}^m |u_j|/j
for integers a₁ < ⋯ < a_m (and with the reverse order), hence ‖A‖ ≥ C₀ ln(1 + |A|) for finite A ⊂ ℤ; Hanson's fibre inequality
(arXiv:2003.01561, Thm 1.2): for finite A ⊂ ℤ × ℤ^{n−1} with nonempty fibres A_{m₁}, …, A_{m_J} (m₁ < ⋯ < m_J), ‖A‖ ≥ C₀ Σ_j ‖A_{m_j}‖/j; Yudin's
theorem for convex bodies (with a precise reference, and stating exactly which uniformity you use); standard facts on Lipschitz domains
(uniform cone property) with references.

## Claims to reconstruct (prove or refute each, with your own proof)

**B1 (fat extreme, n = 2).** Condition (H) for a bounded W ⊂ ℝ² and a primitive π ∈ ℤ²: with u₋ = inf_W π·x, there are κ ∈ (0,1], γ ≥ 1,
s₀ ∈ (0,1] such that for every s ∈ (0, s₀] the set W ∩ {π·x = u₋ + s} contains a segment of length ≥ κ s^γ.
Claim: if W satisfies (H), then for all real λ ≥ λ₀(κ, γ, s₀, |π|) and all b ∈ ℝ²: ‖ℤ² ∩ (λW + b)‖ ≥ (C₀²/(48γ)) ln² λ. (W need not contain a ball.)

**B2 (classes satisfying (H)).** Each of the following bounded W ⊂ ℝ² satisfies (H) (with γ = 1 in (a)–(c)) in every lattice direction, hence
L_λ(W) ≥ c ln² λ for λ ≥ λ₀(W), uniformly in translations:
(a) W star-shaped with respect to every point of a closed disc contained in W;
(b) Ω ⊂ W ⊂ Ω̄ for a bounded Lipschitz domain Ω;
(c) polygons (closed, bounded, equal to the closure of their interior, boundary a finite union of segments);
(d) W whose extreme in some lattice direction π is the tip of a polynomial cusp {π·x = u₋ + s, transversal coordinate ∈ [g₁(s), g₂(s)]},
0 < s ≤ s₀, with g₂ − g₁ ≥ κ s^γ.

**B3 (locally convex extreme, n ≥ 2).** Let W ⊂ ℝⁿ be bounded, π ∈ ℤⁿ primitive, u₋ = inf_W π·x, and suppose W₋ := W ∩ {π·x < u₋ + s₀} is convex
and contains a closed ball. Then L_λ(W) ≥ c lnⁿ λ for λ ≥ λ₀, uniformly in translations, with c > 0 independent of λ.
