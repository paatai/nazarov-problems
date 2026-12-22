Curated by Paata Ivanisvili

# Statements for a blind reconstruction (level 1) — factorization formula for Brownian polymers in random fields correlated in time

Only definitions, hypotheses and conclusions. No other file of this folder should be opened before the verdict.

## Definitions

d ≥ 3. p_r(z) = (2πr)^{−d/2}e^{−|z|²/(2r)}. E^{y,t}_{x,s} is the expectation for the d-dimensional Brownian bridge (B_r)_{s≤r≤t} with B_s = x, B_t = y.
ξ = (ξ(t,x)), (t,x) ∈ ℝ×ℝ^d (time × space), is a real random field on a probability space with expectation ⟨·⟩. It is jointly measurable in (t,x) and the random parameter, and its law is invariant under all translations of ℝ×ℝ^d. For β ∈ ℝ, s < t:

 Z^{y,t}_{x,s} = p_{t−s}(y−x) E^{y,t}_{x,s} exp(β∫_s^tξ(r,B_r)dr).

Two paths ω, ω′: [0,n] → ℝ^d are ℓ-separated if for some unit vector e and some c ∈ ℝ: e·ω_r ≤ c and e·ω′_r ≥ c+ℓ for all r.

**Class F.** (F1) For some r₀ < ∞ and all a ∈ ℝ the σ-fields σ(ξ(t,·): t ≤ a) and σ(ξ(t,·): t ≥ a+r₀) are independent. (F2) ⟨e^{β₀|ξ(0,0)|}⟩ < ∞ for some β₀ > 0. (F3) There are q > 2, C₀ < ∞, β₂ > 0 such that for all n ∈ ℕ, ℓ ≥ 1, |β| ≤ β₂, all Borel sets S, S′ ⊂ [0,n] and all ℓ-separated continuous paths ω, ω′ on [0,n]
 |Cov(e^{β∫_Sξ(r,ω_r)dr}, e^{β∫_{S′}ξ(r,ω′_r)dr})| ≤ C₀^nℓ^{−q}.

**Class G.** ξ is a centred Gaussian field with |⟨ξ(0,0)ξ(t,x)⟩| ≤ C₀e^{−c₀|t|}(1+|x|)^{−q} for some q > 2, c₀ > 0, C₀ < ∞.

For θ ∈ ℝ^d and T > 0 let Z^{T,(θ)}_{x,s} be ∫e^{θ·(y−x)}Z^{y,s+T}_{x,s}dy divided by its mean, and Ẑ^{T,(θ)}_{y,t} be ∫e^{θ·(y−x)}Z^{y,t}_{x,t−T}dx divided by its mean. For θ = 0 the superscript (θ) is dropped.

## Claims

Let ξ be in class F or in class G. There are β₁ > 0 and constants τ₁, c₁, c > 0, C < ∞, depending on d and the law of ξ only, such that for |β| ≤ β₁:

**(A)** There are real-analytic functions λ and a > 0 on {θ ∈ ℝ^d: |θ| < τ₁} with ⟨∫e^{θ·y}Z^{y,T}_{0,0}dy⟩ = a(θ)e^{Tλ(θ)}(1+O(e^{−cT})) for T ≥ 1. As β → 0, λ(θ) → |θ|²/2 and a → 1 with all derivatives. Put m = ∇λ(0), Σ = ∇²λ(0) (positive definite). If |v−m| ≤ c₁, then ∇λ(θ) = v has exactly one solution θ(v) in |θ| < τ₁; put I(v) = θ(v)·v−λ(θ(v)). For T ≥ 1, |z−mT| ≤ c₁T, v = z/T:
 ⟨Z^{z,T}_{0,0}⟩ = a(θ(v))(2πT)^{−d/2}(det∇²λ(θ(v)))^{−1/2}e^{−TI(v)}(1+O(T^{−1/2})).
In particular ⟨Z^{z,T}_{0,0}⟩ ~ a(0)e^{Tλ(0)}(2πT)^{−d/2}(detΣ)^{−1/2}exp(−(z−mT)·Σ^{−1}(z−mT)/(2T)) as T → ∞, uniformly for |z−mT| = o(T^{2/3}). If the law of ξ is invariant under x → −x or under t → −t, then m = 0 and this holds for |z| = o(T^{3/4}).

**(B)** For |θ| ≤ τ₁ the limits Z^{∞,(θ)}_{x,s} = lim_{T→∞}Z^{T,(θ)}_{x,s} and Z^{y,t,(θ)}_{−∞} = lim_{T→∞}Ẑ^{T,(θ)}_{y,t} exist in L² and have mean 1.

**(C)** There is ϑ₀ > 0 such that for T = t−s ≥ 1, v = (y−x)/T, |v−m| ≤ c₁:
 ⟨|Z^{y,t}_{x,s}/⟨Z^{y,t}_{x,s}⟩ − Z^{∞,(θ(v))}_{x,s}Z^{y,t,(θ(v))}_{−∞}|⟩ ≤ CT^{−ϑ₀}.

**(D)** Define δ^{y,t}_{x,s} by Z^{y,t}_{x,s} = ⟨Z^{y,t}_{x,s}⟩(Z^∞_{x,s}Z^{y,t}_{−∞}+δ^{y,t}_{x,s}). There is ϑ₁ > 0 such that for T = t−s ≥ 1 and |y−x−mT| ≤ c₁T:
 ⟨|δ^{y,t}_{x,s}|⟩ ≤ C(T^{−ϑ₀}+|(y−x)/T−m|^{ϑ₁}).
Hence for every σ < 1 there are ϑ > 0, C_σ with ⟨|δ^{y,t}_{x,s}|⟩ ≤ C_σ(t−s)^{−ϑ} for t−s ≥ 1, |y−x−m(t−s)| ≤ (t−s)^σ.

*Explicit exponents (secondary claim).* Let q̄ ∈ (2,q), q̄ ≠ d, γ = (min{q̄,d}−2)/2. One can take ϑ₀ = min{γ/(2+2γ),1/4}, ϑ₁ = γ/(1+γ), and in (B) the L² distance to the limits is ≤ CT^{−γ/2} for T ≥ 1.

**(E)** (separate, short) Let ξ be in class G with covariance ρ(t)R(x), ρ ≥ 0 continuous and positive definite, ρ(0) > 0, R ≢ 0 with Fourier transform R̂ ≥ 0, ∫(1+|k|)⁵R̂(k)dk < ∞. Then for small β ≠ 0 there are no constant A(T) > 0 and matrix Σ′ with ⟨Z^{z,T}_{0,0}⟩ ~ A(T)exp(−z·Σ′^{−1}z/(2T)) uniformly for |z| ≤ T^σ, if σ > 3/4.

**(F)** (separate, short) (F3) follows from (F1), (F2) if one of the following holds: (a) ξ has a finite range of dependence in space (in the sense of slabs); (b) for half-spaces at distance ℓ ≥ 1 with parallel boundaries the strong mixing coefficient of ξ, restricted to the times 0 ≤ t ≤ n, is at most C₀^nℓ^{−q₀} with q₀ > 2; (c) for every ℓ ≥ 1 there is a field ξ^ℓ on the same probability space that satisfies (F1) with the same r₀, sup_{ℓ,t,x}⟨e^{β₀|ξ^ℓ(t,x)|}⟩ < ∞, has range ℓ in space, and sup_{t,x}‖ξ(t,x)−ξ^ℓ(t,x)‖_{L⁴} ≤ C₀ℓ^{−q}, q > 2.
