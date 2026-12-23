Curated by Paata Ivanisvili

# Statements for a blind reconstruction (level 1), part A2 — fields with an infinite range of dependence in time that are not Gaussian

Read `blind_statements_A.md` first (definitions of Z^{y,t}_{x,s}, Z^{T,(θ)}_{x,s}, Ẑ^{T,(θ)}_{y,t}, and the claims (A)–(D)). Do not open other files of this folder before the verdict.

## Definition

A *noise* on ℝ×ℝ^d is a family of σ-fields 𝒲(Q), Q ⊂ ℝ×ℝ^d Borel, on one probability space such that 𝒲(Q₁),…,𝒲(Q_n) are independent for pairwise disjoint Q₁,…,Q_n and 𝒲(Q∪Q′) = 𝒲(Q)∨𝒲(Q′) up to null sets.

**Class M.** ξ = Σ_{i≥0}ξ_i with jointly measurable random fields ξ_i(t,x), (t,x) ∈ ℝ×ℝ^d; the law of the sequence (ξ_i)_{i≥0} is invariant under translations of ℝ×ℝ^d; and there are a noise 𝒲 and β₀ > 0, c₀ > 0, q > 2 such that for all i ≥ 0, ℓ ≥ 1, (t,x):
- (M1) ξ_i(t,x) is measurable with respect to 𝒲([t−i−1,t+i+1]×ℝ^d);
- (M2) ⟨exp(β₀e^{c₀i}|ξ_i(t,x)|)⟩ ≤ 2;
- (M3) there is a jointly measurable field ξ_i^ℓ such that ξ_i^ℓ(t,x) is measurable with respect to 𝒲([t−i−1,t+i+1]×{w: |w−x| < ℓ/2}) and ⟨exp(β₀e^{c₀i}ℓ^q|ξ_i(t,x)−ξ_i^ℓ(t,x)|)⟩ ≤ 2.

## Claims

**(M)** Let ξ be in class M. Then the claims (A)–(D) of `blind_statements_A.md` hold for ξ. (Secondary: with the explicit exponents given there, for every q̄ ∈ (2,q], q̄ ≠ d.)

**(X)** (separate, short) Let g: ℝ×ℝ^d → ℝ be measurable, |g(t,x)| ≤ Ce^{−c|t|}(1+|x|)^{−p}, p > 2+d/2, and let Ŵ be a Gaussian white noise or a compensated Poisson random measure on ℝ×ℝ^d. Then ξ(t,x) = ∫g(t−t′,x−x′)Ŵ(dt′,dx′) and ξ = F(∫g(t−t′,x−x′)Ŵ(dt′,dx′)), F a Lipschitz function, are in class M.
