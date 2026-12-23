Curated by Paata Ivanisvili

# Blind statements (constructor A), N051 and N052(b)

Definitions, hypotheses and conclusions only. Do not open `constructor_A.md` or `SKETCH.md` before your own proofs are written.
You may use `paper/reflectionless-higher-codimension/main.tex` ([P]): for all pairs (n,d) its Sections 2 and 3 and Lemmas 5.2, 5.3; for good pairs also the rest of Section 5 and Theorems 3 and 4.
You may use standard facts on Riesz potentials and spherical harmonics, and on varifolds (monotonicity formula, compactness, differentiation of Radon measures).

## Definitions

- 2 ≤ n < d are integers, K(x) = x|x|^{−n−1} on ℝ^d∖{0}. A measure is a nonnegative Borel measure on ℝ^d that is finite on bounded sets.
- 𝓡(d,n,c₀,C₀) is the set of all measures μ ≠ 0 with c₀rⁿ ≤ μ(B(x,r)) ≤ C₀rⁿ for all x ∈ supp μ, r > 0, that are reflectionless for the n-dimensional Riesz transform ([P, (1.1), (1.2)]). Σ = supp μ; u is the potential of μ ([P, Proposition 2.1]).
- S = S(μ) is the set of those points of Σ near which Σ is not an n-dimensional C¹ submanifold. For x ∈ Σ∖S, T_x is the tangent space. μ is *flat* if μ = c𝓗ⁿ⌞L with an affine n-plane L and c > 0.
- (n,d) is *good* if d ≤ 11, or min(n,d−n) ≤ 3, or min(n,d−n) = 4 and d ≤ 15, or min(n,d−n) = 5 and d = 12.
- Let 0 < c₁ ≤ C₁ < ∞. A *weight* on a Borel set G ⊂ Σ is a Borel function ϖ: G → [c₁,C₁]. For V = ϖ𝓗ⁿ⌞G and Z ∈ C_c^1(ℝ^d;ℝ^d) let δV(Z) = ∫_{G∖S}tr_{T_x}(DZ(x))ϖ(x)d𝓗ⁿ(x), and |δV|(U) = sup{δV(Z): Z ∈ C_c^1(U;ℝ^d), |Z| ≤ 1} ∈ [0,∞] for open U. V is *stationary* if δV(Z) = 0 for all Z.

## Statement 1 (kernels)

Let 1 < s < d, d ≥ 2, Φ(x) = −|x|^{1−s}/(s−1), K = ∇Φ (only in this statement K has order s). For α, β ∈ ℝ and distinct y, z ∈ ℝ^d∖{0} let

𝖪_{α,β}(y,z) = α(K(y)−K(z))·K(y−z) + β[|y|^{−s−1}(Φ(y−z)−Φ(z)) + |z|^{−s−1}(Φ(y−z)−Φ(y))] + (α+β)K(y)·K(z).

(i) There are continuous, bounded, even functions b_l on ℝ, l = 0, 1, 2, …, such that for all bounded real ρ with compact support ∬𝖪_{α,β}(y,z)ρ(y)ρ(z)dydz = Σ_{l,m}∫_ℝb_l(τ)|∫|y|^{−s−iτ}Y_{lm}(y/|y|)ρ(y)dy|²dτ, where (Y_{lm})_m is an orthonormal basis of the real spherical harmonics of degree l on S^{d−1}.
(ii) All b_l are nonnegative if and only if α+β = 0, α ≥ 0, and either α = 0 or ψ(s/2)+ψ((d−s)/2) ≤ ψ(3/2)+ψ((d+1)/2), where ψ = Γ'/Γ.

## Statement 2 (cones)

Let 3 ≤ n < d and let (n−1,d−1) be good. If μ ∈ 𝓡(d,n,c₀,C₀) satisfies μ(λA) = λⁿμ(A) for all λ > 0 and all Borel sets A, and μ is not flat, then S(μ) = {0}.

## Statement 3 (first variation of the support, all pairs)

Let 2 ≤ n < d and μ ∈ 𝓡(d,n,c₀,C₀).
(a) If there are a Borel set G ⊂ Σ∖S with 𝓗ⁿ(G) > 0 on which u is constant and a weight ϖ on G such that ϖ𝓗ⁿ⌞G is stationary, then μ is flat.
(b) If ϖ𝓗ⁿ⌞Σ is stationary for some weight ϖ on Σ, then μ is flat.
(c) There is c_* > 0, depending only on d, n, c₀, C₀, c₁, C₁, such that |δ(ϖ𝓗ⁿ⌞Σ)|(B(x,r)) ≥ c_*r^{n−1} for all x ∈ S, all r > 0 and all weights ϖ on Σ.
(d) If R^{1−n}|δ(ϖ𝓗ⁿ⌞Σ)|(B(0,R)) → 0 as R → ∞ for some weight ϖ on Σ, then μ is flat.

## Statement 4 (locally finite first variation, all pairs)

Let 2 ≤ n < d, μ ∈ 𝓡(d,n,c₀,C₀), ϖ a weight on Σ, V = ϖ𝓗ⁿ⌞Σ, and U ⊂ ℝ^d open.
(a) If |δV|(U) < ∞, then 𝓗^{n−1}(S∩U) = 0 and |δV|(S∩U) = 0.
(b) Let δV(Z) = −∫h·Z dV+∫Z·dβ for all Z ∈ C_c^1(U;ℝ^d), where h ∈ L¹_loc(V⌞U;ℝ^d) and β is an ℝ^d-valued measure on U of locally finite total variation with |β|(U∖S) = 0. Then β = 0. If h ∈ Lⁿ_loc(V⌞U), then S∩U = ∅. If U = ℝ^d and h ∈ Lⁿ(V), then μ is flat.

## Statement 5 (good pairs)

Let (n,d) be good, μ ∈ 𝓡(d,n,c₀,C₀) not flat, 0 ∈ Σ. For x ∈ Σ and b ≥ 0 let F_x(b) = 𝒬_x[h_{0,b,1}], the quadratic form of [P, Section 5.1] with the cut-off function h_{0,b,1} defined before [P, (5.6)]. There is C, depending only on d, n, c₀, C₀, such that:
(a) F_x(b') ≥ F_x(b)−C for x ∈ Σ, 0 ≤ b ≤ b', and F_x(b) → ∞ as b → ∞ for every x ∈ Σ;
(b) for every b ≥ 0 there are arbitrarily large R with μ(B(0,R))^{−1}∫_{B(0,R)}F_x(b)dμ(x) ≤ C;
(c) for every x ∈ Σ and l ∈ ℝ^d, ∫_{|y−x|≥1}max(0,l·(y−x)−u(y)+u(x))|y−x|^{−n−1}dμ(y) = ∞.
