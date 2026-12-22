Curated by Paata Ivanisvili

# Blind statements (constructor A), N051 and N052(b)

Definitions, hypotheses and conclusions only. Do not open `constructor_A.md` or `SKETCH.md` before your own proofs are written.
You may use the results of `paper/reflectionless-higher-codimension/main.tex` ([P]), in particular for good pairs its Theorem 3, and for all pairs its Sections 2–4 and Lemma 5.3.

## Definitions

- 2 ≤ n < d are integers, K(x) = x|x|^{−n−1} on ℝ^d. A measure is a nonnegative Borel measure on ℝ^d, finite on bounded sets.
- μ ≠ 0 is *n-AD-regular* with constants 0 < c₀ ≤ C₀ if c₀r^n ≤ μ(B(x,r)) ≤ C₀r^n for all x ∈ supp μ and r > 0. *Reflectionless*: as in [P, (1.2)]. 𝓡(d,n,c₀,C₀) is the set of all n-AD-regular reflectionless measures on ℝ^d with these constants. For μ ∈ 𝓡 let Σ = supp μ, and let u be its potential, the Lipschitz function of [P, Proposition 2.1].
- μ is *flat* if μ = c𝓗^n⌞L, L an affine n-plane, c > 0. μ is *conical* if μ(λA) = λ^nμ(A) for all λ > 0 and all Borel sets A. S(μ) is the set of the points of Σ near which Σ is not an n-dimensional C¹ submanifold.
- The pair (n,d), 2 ≤ n < d, is *good* if d ≤ 11, or min(n,d−n) ≤ 3, or min(n,d−n) = 4 and d ≤ 15, or min(n,d−n) = 5 and d = 12.

## Statement 1 (kernels)

Let 1 < s < d, d ≥ 2, Φ(x) = −|x|^{1−s}/(s−1), K = ∇Φ. For α, β ∈ ℝ and distinct y, z ∈ ℝ^d∖{0} let

𝖪_{α,β}(y,z) = α(K(y)−K(z))·K(y−z) + β[|y|^{−s−1}(Φ(y−z)−Φ(z)) + |z|^{−s−1}(Φ(y−z)−Φ(y))] + (α+β)K(y)·K(z).

(i) There are continuous, bounded, even functions b_l, l = 0, 1, 2, …, on ℝ such that for all bounded ρ with compact support
∬𝖪_{α,β}(y,z)ρ(y)ρ(z)dydz = Σ_{l,m}∫_ℝ b_l(τ)|∫|y|^{−s−iτ}Y_{lm}(y/|y|)ρ(y)dy|²dτ,
where (Y_{lm})_m is an orthonormal basis of the real spherical harmonics of degree l on S^{d−1}.

(ii) All functions b_l are nonnegative if and only if α+β = 0, α ≥ 0, and either α = 0 or
ψ(s/2)+ψ((d−s)/2) ≤ ψ(3/2)+ψ((d+1)/2), ψ = Γ'/Γ.

## Statement 2 (cones)

Let 3 ≤ n < d and let (n−1,d−1) be good. Let μ ∈ 𝓡(d,n,c₀,C₀) be conical and not flat. Then S(μ) = {0}.

## Statement 3 (cones over minimal submanifolds, all pairs)

Let 2 ≤ n < d and let μ ∈ 𝓡(d,n,c₀,C₀) be conical. If Σ∖{0} is an n-dimensional C² submanifold of ℝ^d with mean curvature 0, then μ is flat.

## Statement 4 (good pairs)

Let (n,d) be good, μ ∈ 𝓡(d,n,c₀,C₀) not flat, 0 ∈ Σ. For x ∈ Σ and b ≥ 0 let F_x(b) = 𝒬_x[h_{0,b,1}] be the quadratic form of [P, Section 5.1] with the cut-off h_{0,b,1} of [P, before (5.6)]. There is C, depending only on d, n, c₀, C₀, such that:
(a) F_x(b') ≥ F_x(b)−C for x ∈ Σ, 0 ≤ b ≤ b', and F_x(b) → ∞ as b → ∞ for every x ∈ Σ;
(b) for every b ≥ 0 there are arbitrarily large R with μ(B(0,R))^{−1}∫_{B(0,R)}F_x(b)dμ(x) ≤ C;
(c) for every x ∈ Σ and l ∈ ℝ^d, ∫_{|y−x|≥1}max(0,−(u(y)−u(x)−l·(y−x)))|y−x|^{−n−1}dμ(y) = ∞.
