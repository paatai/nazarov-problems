Curated by Paata Ivanisvili

# N082: three variants of Theorem 1 of constructor_C.md (Tuesday 29 December 2026, 19:31 PT)

Notation and numbering as in constructor_C.md (version 1.1). All proofs below assume Theorem 2 / Lemma 4.1 of that file; none of this has been audited.

| Variant | Status |
|---|---|
| (a) h ∈ C^{1,α}(𝔻̄), ‖h−id‖_{C^{1,α}(𝔻̄)} ≤ C‖q‖ | **proved for one absolute α > 0** (small); for a prescribed α, e.g. α = ½, not decided |
| (b) div(A∇F)+qF = 0 | **proved** if ‖A−I‖_{C^{1,1}} is small, and if det A ≡ 1 and ‖A−I‖_{C^{0,γ}} is small (any γ > 0); **sketch** for ‖A−I‖_{C^{1,β}} small, β > 2/3; **false** if A is only continuous (‖A−I‖_∞ small, q = 0, det A = 1); not decided for A ∈ C^{0,γ} or Lipschitz with variable determinant |
| (c) eigenfunctions, every disc of radius cλ^{-1/2} on a compact surface | **proved** (from (b), because det A ≡ 1 for metrics in dimension 2) |

## (a) Hölder continuity of Dh up to the circle

**Theorem a.** There are absolute constants α ∈ (0,1/12], ε₀, C such that in Theorem 1 one can choose φ ∈ C^{0,α}(𝔻̄), φ = 1 on ∂𝔻, and h ∈ C^{1,α}(𝔻̄), h(𝔻̄) = 𝔻̄, with ‖φ−1‖_{C^{0,α}(𝔻̄)}+‖h−id‖_{C^{1,α}(𝔻̄)} ≤ C‖q‖.

*Proof. Step 1 (a power of the size of the cell can be added to the weights).* In 5.8 choose Λ, R, r with 1/12 in place of 1/6. Then (4.3) holds with ¼ in place of ½. In one step from Q, all cells x with ρ'_x ≠ 0 or (ψ,μ) ≠ 0 on D_x satisfy d_x ≥ (r/3)d_Q (Lemma 5.1 (i) and Lemma 2.3 (b)). Fix α ∈ (0,1/12] with (3/r)^α ≤ 2; this is an absolute constant. So, for all z ∈ ℂ,
 Σ_xd_x^{-α}‖ρ'_x‖_xΦ_x(z) ≤ ½d_Q^{-α}‖ρ‖_QΦ_Q(z), Σ_xd_x^{-α}‖(ψ,μ)‖_{(x)}Φ_x(z) ≤ 2C₇d_Q^{-α}‖ρ‖_QΦ_Q(z).
Let 𝒳^α, 𝒴^α be the spaces with the norms sup_zΣ_xd_x^{-α}‖·‖Φ_x(z). They are smaller than 𝒳, 𝒴 (d_x ≤ 1), and as in Section 4 the operator 𝒮 is bounded from 𝒳^α to 𝒴^α.
*Step 2 (fixed point in 𝒴^α).* The quadratic part: d_x^{-α}‖Y‖²_{(x)} ≤ ‖Y‖_𝒴·d_x^{-α}‖Y‖_{(x)}. The source qF: as α ≤ 1/6, Φ_x(z) ≤ (d_x/(d_x+|z−z_x|))^α, so
 Σ_xd_x^{2−α}Φ_x(z) ≤ Σ_xd_x²(d_x+|z−z_x|)^{-α} ≤ (100/π)∫_𝔻|z−w|^{-α}dA(w) ≤ C,
because |z−w| ≤ d_x+|z−z_x| on the disjoint discs D(z_x,d_x/10) ⊂ 𝔻. So for small ‖q‖ the fixed point exists in 𝒴^α, ‖Y‖_{𝒴^α} ≤ C‖q‖, and with z = z_x
 ‖Y‖_{(x)} ≤ C‖q‖d_x^α for every cell x. **(a1)**
*Step 3 (ψ, μ ∈ C^{0,α}).* Put ψ = μ = 0 on Z and outside 𝔻. *Claim:* [ψ]_{C^{0,α}(ℂ)}+[μ]_{C^{0,α}(ℂ)} ≤ C‖q‖. Let t = |z−w|, z ∈ D(z_x,d_x/4). If t ≤ d_x/2, then w ∈ D_x and |μ(z)−μ(w)| ≤ ‖Y‖_{(x)}(t/d_x)^{1/2} ≤ C‖q‖d_x^α(t/d_x)^α = C‖q‖t^α; the same for ψ. If t > d_x/2, then |μ(z)| ≤ C‖q‖d_x^α ≤ C‖q‖(2t)^α. The same alternatives hold for w if w ∈ 𝔻∖Z. If w ∈ Z or w ∉ 𝔻, then μ(w) = 0 and t > d_x/2, because d is 10^{-4}-Lipschitz, d = 0 on Z, d(z) ≤ 10^{-7}(1−|z|). This proves the claim, and φ = 1/(1+ψ) has the stated properties.
*Step 4 (the map; classical Hölder theory only).* Fact: if ν ∈ C^{0,α}(ℂ), ν = 0 outside D(0,3), ‖ν‖_{C^{0,α}} = κ small, then the principal solution of g_z̄ = νg_z satisfies ‖Dg−I‖_{C^{0,α}(ℂ)} ≤ Cκ, |g(z)−z| ≤ Cκ (solve ω = ν(1+𝖡ω) in C^{0,α}; 𝖡 is bounded from the functions in C^{0,α} with support in D̄(0,3) to C^{0,α}(ℂ)).
 Let χ₁ be a smooth radial cut-off, χ₁ = 1 for |z| ≤ 0.55, χ₁ = 0 for |z| ≥ 0.65, μ^{(1)} = χ₁μ, μ^{(2)} = (1−χ₁)μ. Since μ = 0 on ∂𝔻, the function which is μ^{(2)} in 𝔻̄ and (z/z̄)²conj(μ^{(2)}(1/z̄)) for |z| > 1 is in C^{0,α}(ℂ) with norm ≤ C‖q‖ and support in D̄(0,2). As in the proof of Lemma 6.2 its normalized solution G₂ maps 𝔻̄ onto 𝔻̄, and ‖G₂−id‖_{C^{1,α}(𝔻̄)} ≤ C‖q‖. The coefficient ν = [μ^{(1)}(1−conj(μ^{(2)})μ)^{-1}(G₂)_z/conj((G₂)_z)]∘G₂^{-1} is in C^{0,α} with norm ≤ C‖q‖ and support in D(0,0.7). Steps 3 and 4 of 6.3 (the Möbius map M, reflection as above, back with M^{-1}, normalization h(0) = 0) give h with coefficient μ and ‖h−id‖_{C^{1,α}(𝔻̄)} ≤ C‖q‖. The rest of the proof of Theorem 1 is unchanged. ∎

*Remarks.* (1) This is also a second, shorter proof of Proposition 3.3 for the solution Y constructed here: Lemma 6.1 and Section 7.2 (C¹ at the critical zeros) are not needed; one only needs (a1). (2) The proof gives a small α, because in 5.4 (B) an isolated group of small cells is hit with a probability that decreases only like 1/log(1/r). For a prescribed α (for instance ½ or every α < 1) I have neither a proof nor an obstruction.

## (b) Operators div(A∇F)+qF = 0

A(z) symmetric, positive definite. Put a = (det A)^{1/2}, A₁ = A/a (det A₁ = 1), b = a^{1/2} = (det A)^{1/4}.

**Theorem b.** For every γ ∈ (0,1) there are ε(γ) > 0, C(γ) such that: if ‖A₁−I‖_{C^{0,γ}(𝔻̄)} ≤ ε, |b−1| ≤ ε, |div(A₁∇b)| ≤ ε a.e. and ‖q‖ ≤ ε ≤ ε(γ), then every solution F ≢ 0 of div(A∇F)+qF = 0 in 𝔻 is F = φ·(U∘h), U harmonic in 𝔻, h a C¹ diffeomorphism of 𝔻 onto 𝔻, h(0) = 0, ‖Dh−I‖ ≤ C(γ)ε, |φ−1| ≤ C(γ)ε. The hypotheses hold in particular if ‖A−I‖_{C^{1,1}(𝔻̄)}+‖q‖ ≤ cε, and if det A ≡ 1, ‖A−I‖_{C^{0,γ}}+‖q‖ ≤ ε.

*Proof.* (Isothermal coordinates.) Extend A₁ to ℂ with A₁−I of compact support and C^{0,γ}-norm ≤ Cε. The principal solution of the corresponding Beltrami equation is ε-close to the identity in C^{1,γ}; the image of 𝔻 is a C^{1,γ} domain, ε-close to 𝔻; by the theorem of Kellogg and Warschawski (with the obvious perturbation bound) its Riemann map onto 𝔻 is ε-close to the identity in C^{1,γ}. So there is a C^{1,γ} diffeomorphism χ of 𝔻̄ onto 𝔻̄, χ(0) = 0, ‖Dχ−I‖ ≤ Cε, with A₁ = J_χDχ^{-1}Dχ^{-T}, i.e. div(A₁∇(v∘χ)) = J_χ·(Δv)∘χ. Let tilde denote composition with χ^{-1}. In the new coordinates F̃ satisfies div(b̃²∇F̃)+(q/J_χ)~F̃ = 0. For F₁ := b̃F̃ we get div(b̃²∇(F₁/b̃)) = b̃ΔF₁−F₁Δb̃, so
 ΔF₁+q₁F₁ = 0, q₁ = b̃^{-2}(q/J_χ)~ − b̃^{-1}Δb̃, Δb̃ = (J_χ^{-1}div(A₁∇b))~, |q₁| ≤ Cε.
By Theorem 1 F₁ = φ₁·(U∘h₁). Hence F = b^{-1}(φ₁∘χ)·(U∘h₁∘χ), h = h₁∘χ. ∎

**Sketch for ‖A−I‖_{C^{1,β}} ≤ ε, β > 2/3.** After isothermal coordinates A = b²I with ‖b−1‖_{C^{1,β}} ≤ Cε; now Δb is only a distribution. Define the cells with F (interior estimates, growth lemma and maximum principle hold for div(b²∇·)+q). Let b_*(z) be the mean of b over a disc of radius ~ d(z) (smooth in z). Then G₀ := b_*F satisfies |ΔG₀| ≤ C(εd^{β−1}+‖q‖)S on the cells: the terms with Δb cancel, |Δb_*| ≤ Cεd^{β−1}, |∇(b_*/b)| ≤ Cεd^β. So one looks for G = (1+ψ)G₀ with sources of strength e_x ≤ C(εd_x^{1+β}+‖q‖d_x²) instead of ‖q‖d_x². The weights Φ_x work with every exponent < 1/3 in place of 1/6 (see the errata file), and Σ_xd_x^{1+β}Φ_x(z) ≤ C as soon as 1+β > 2−1/3. To be written: Section 5 for G₀ (|G₀| is almost subharmonic in T with an error C_*εS_Q). For Lipschitz or Hölder b with variable determinant the sources have strength d_x or d_x^γ; then this sum diverges (cells of equal size 1/N give N^{1−1/3}), and the method would need better weights. Not decided.

**False for continuous A.** Let ρ(s) = s(log(e/s))^ε, χ(z) = zρ(|z|)/|z|, χ(0) = 0, a homeomorphism of 𝔻 (0 < ε < ½). Its Beltrami coefficient is (z/z̄)·(−ε')/(2−ε'), ε' = ε/log(e/|z|), which is ≤ ε in modulus, smooth off 0 and tends to 0 at 0. So the matrix A = J_χDχ^{-1}Dχ^{-T} is continuous in 𝔻̄, A(0) = I, det A = 1, ‖A−I‖_∞ ≤ Cε, and F := Re χ solves div(A∇F) = 0. Suppose L^{-1}|F| ≤ |U∘h| ≤ L|F| with U harmonic and h L-bi-Lipschitz. Then U(h(0)) = 0, because F(0) = 0; hence |U(h(z))| ≤ C|h(z)−h(0)| ≤ C'|z| near 0, and |F(z)| ≤ C''|z|. But max_{|z|=s}|F| = ρ(s) and ρ(s)/s → ∞ as s → 0, a contradiction. So a condition of Dini type on A cannot be avoided.

## (c) Eigenfunctions on a compact surface at the wavelength scale

**Theorem c.** Let (S,g) be a compact surface without boundary, g ∈ C^∞. There are c₀ > 0, C, depending only on g, such that: let Δ_gf+λf = 0, λ > 0, f ≢ 0 real, p ∈ S, 0 < c ≤ c₀, ϱ = cλ^{-1/2}, and let κ_p(z) = exp_p(ϱI_pz), z ∈ 𝔻, with an isometry I_p: ℝ² → T_pS; κ_p is a chart of the geodesic disc B(p,ϱ). Then there are U harmonic in 𝔻, a C¹ diffeomorphism h of 𝔻 onto 𝔻, h(0) = 0, and a continuous φ > 0 with
 f(κ_p(z)) = φ(z)·U(h(z)), ‖Dh−I‖ ≤ Cc², |φ−1| ≤ Cc² for z ∈ 𝔻.

*Proof.* λ ≥ λ₁(S) > 0, so ϱ ≤ c₀λ₁^{-1/2} is below the injectivity radius if c₀ is small. In normal coordinates κ_p^*g = ϱ²(I+E), ‖E‖_{C¹(𝔻̄)} ≤ C(g)ϱ². F := f∘κ_p satisfies div(A∇F)+qF = 0 with A = (det(I+E))^{1/2}(I+E)^{-1} and q = λϱ²(det(I+E))^{1/2} = c²(1+O(ϱ²)). In dimension 2, det A ≡ 1. And ‖A−I‖_{C^{0,1/2}} ≤ Cϱ² ≤ C'c², ‖q‖ ≤ 2c². Apply Theorem b (det A ≡ 1, γ = ½, ε = Cc²). ∎

*Remarks.* (1) So at the wavelength scale every eigenfunction is, up to a factor 1+O(c²) and a C¹ change of variables 1+O(c²), a harmonic function; the constants do not depend on λ, f, p. With (a) and γ ≥ α one also gets h ∈ C^{1,α}(𝔻̄), ‖h−id‖_{C^{1,α}} ≤ Cc². (2) For metrics g ∈ C^{0,γ} the same proof works for coordinate discs of radius ϱ in linear coordinates with g(p) = I, with ϱ^γ+c² in place of c². (3) With Theorem 4.1 of the source (doubling exponent ≤ a√λ) this gives Lemma 5.3 and Theorem 1.4 of the source without √loglog λ, along the route that the authors proposed. (4) c₀ cannot be replaced by an arbitrary constant: for large c an eigenfunction can have closed nodal lines in the disc, a harmonic function cannot.
