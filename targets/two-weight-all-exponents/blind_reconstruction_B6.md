Curated by Paata Ivanisvili

# N017-B6, blind reconstruction (level 1)

Input: `blind_inputs/n017_B6_blind_statements.md` (md5 b1570e6b090dcb0cfd7cb621c9b18b54), nothing else on the subject.

## 0. Verdict table

| statement | verdict | level | constants |
|---|---|---|---|
| S1 (square functions with different truncations) | **PROVED** | 1 | C = C(n,χ), independent of p, of the C_j and of σ, w |
| S2 (equivalence) | **PROVED**, both directions | 1 | "if": sup‖T_{a,b}‖ ≤ C₁C₂; "only if": C₂ ≤ √2 C(n,χ)M (no use of C₁, 𝒬) |

Conventions: χ ∈ C^∞ nondecreasing, χ = 0 on [0,1], χ = 1 on [2,∞); k_{a,b}(x,x) := 0. σ, w are arbitrary locally finite Borel measures, common point masses are allowed. k_{a,b} is bounded and vanishes for |x−y| ≥ b, so T_{a,b}f(x) is an absolutely convergent integral for every x if f ∈ L^p(σ) (or f ∈ L²(μ), μ locally finite). The measure is written as an upper index if necessary: T^μ_{a,b}f = ∫k_{a,b}(·,y)f(y)dμ(y). Functions are complex-valued. Of the kernel only measurability and local boundedness off the diagonal are used.

(MZ) If L: L^p(σ) → L^p(w) is linear and bounded, then ‖(Σ_i|Lg_i|²)^{1/2}‖_{L^p(w)} ≤ ‖L‖‖(Σ_i|g_i|²)^{1/2}‖_{L^p(σ)} for finite families (Marcinkiewicz–Zygmund). *Proof:* let ζ_i be independent standard complex Gaussian variables; 𝔼|Σζ_iz_i|^p = c_p(Σ|z_i|²)^{p/2}. Apply the bound of L to Σζ_ig_i, raise to the power p, take 𝔼 and divide by c_p. ∎

## 1. S1

**1.1 The truncations as averages of modulations.** Put G(z) := χ(1/|z|) (G(0) := 1) and H(z) := 1−χ(|z|). G = 1 for |z| ≤ ½, G = 0 for |z| ≥ 1, H = 1 for |z| ≤ 1, H = 0 for |z| ≥ 2; both are in C_c^∞(ℝⁿ) and depend only on χ. So G(z) = ∫e^{iξ·z}Ĝ₀(ξ)dξ, H(z) = ∫e^{iξ·z}Ĥ₀(ξ)dξ with Schwartz functions Ĝ₀, Ĥ₀. For 0 < a < b

φ_{a,b}(z) := χ(|z|/a)χ(b/|z|) = G(z/b)−G(z/b)H(z/a) (also for z = 0, with the value 0).

Dilation does not change the L¹ norm of the Fourier transform, and a product corresponds to a convolution. Hence φ_{a,b}(z) = ∫e^{iξ·z}m_{a,b}(ξ)dξ with

(1.1) ‖m_{a,b}‖_{L¹(ℝⁿ)} ≤ C₀ := ‖Ĝ₀‖₁(1+‖Ĥ₀‖₁) = C(n,χ) for all 0 < a < b.

**1.2 One large truncation.** Let a_i < b_i, f_i ∈ L^p(σ), i = 1,…,I. Put A := ½min a_i, B := 2max b_i, L := T_{A,B}; ‖L‖ ≤ M. If φ_{a_i,b_i}(x−y) ≠ 0, then 2A ≤ a_i ≤ |x−y| ≤ b_i ≤ B/2, so φ_{A,B}(x−y) = 1. Therefore k_{a_i,b_i}(x,y) = k_{A,B}(x,y)φ_{a_i,b_i}(x−y) for all x, y, and with e_ξ(y) := e^{iξ·y}, m_i := m_{a_i,b_i}, Fubini's theorem (∫|k_{A,B}(x,y)f_i(y)|dσ(y) < ∞, m_i ∈ L¹) gives for every x

(1.2) T_{a_i,b_i}f_i(x) = ∫m_i(ξ)e_ξ(x)L(e_{−ξ}f_i)(x)dξ.

**1.3 End.** We may assume m_i ≠ 0. Let ξ₁,…,ξ_I be independent random vectors, ξ_i with the density |m_i|/‖m_i‖₁, and s_i := m_i/|m_i| (:= 0 where m_i = 0). By (1.2) the vector (T_{a_i,b_i}f_i(x))_i is the expectation of the vector with the components ‖m_i‖₁s_i(ξ_i)e_{ξ_i}(x)L(e_{−ξ_i}f_i)(x). The norm of L^p(w;ℓ²) of an expectation is at most the expectation of the norm (Minkowski), and |s_ie_{ξ_i}| ≤ 1, so by (1.1) and (MZ) for the functions g_i := e_{−ξ_i}f_i, |g_i| = |f_i|,

‖(Σ|T_{a_i,b_i}f_i|²)^{1/2}‖_{L^p(w)} ≤ C₀𝔼‖(Σ|L(e_{−ξ_i}f_i)|²)^{1/2}‖_{L^p(w)} ≤ C₀M‖(Σ|f_i|²)^{1/2}‖_{L^p(σ)}.

**S1 is proved** with C = C₀(n,χ). ∎

## 2. S2

Let 2 < p < ∞, r = p/(p−2) = (p/2)′ ∈ (1,∞), M := sup_{a,b}‖T_{a,b}‖_{L^p(σ)→L^p(w)}. For weights u > 0, v ≥ 0 put μ := u^{−1}σ, ν := vw. Since u is finite and positive σ-a.e.,

(2.1) T^σ_{a,b}f = T^μ_{a,b}(uf), ∫|uf|²dμ = ∫|f|²u dσ.

**2.1 "If": M ≤ C₁C₂.** Let v ≥ 0, ‖v‖_{L^r(w)} ≤ 1, and let u belong to v. ν = vw is locally finite (v ∈ L^r(w) ⊂ L¹_loc(w)), μ = u^{−1}σ is locally finite by the assumption u^{−1} ∈ L¹_loc(σ). So the hypothesis on k applies to (μ,ν): ‖T^μ_{a,b}‖_{L²(μ)→L²(ν)} ≤ C₁𝐭(μ,ν) ≤ C₁C₂. Let f ∈ L^p(σ). By Hölder ∫|f|²u dσ ≤ ‖f‖²_{L^p(σ)}‖u‖_{L^r(σ)} ≤ ‖f‖²_{L^p(σ)}, so uf ∈ L²(μ) and by (2.1)
∫|T_{a,b}f|²v dw = ∫|T^μ_{a,b}(uf)|²dν ≤ (C₁C₂)²∫|f|²u dσ ≤ (C₁C₂)²‖f‖²_{L^p(σ)}.
Take the supremum over v (duality of L^{p/2}(w) and L^r(w)): ‖T_{a,b}f‖_{L^p(w)} ≤ C₁C₂‖f‖_{L^p(σ)} for all a < b. ∎

**2.2 Lemma (one weight for all pairs).** Let φ_i ∈ L^p(w), ψ_i ∈ L^p(σ) (i in an arbitrary index set 𝓘) satisfy ‖(Σλ_i|φ_i|²)^{1/2}‖_{L^p(w)} ≤ Γ‖(Σλ_i|ψ_i|²)^{1/2}‖_{L^p(σ)} for all finitely supported λ_i ≥ 0. Let v ≥ 0, ‖v‖_{L^r(w)} ≤ 1. Then there is u₀ ≥ 0, ‖u₀‖_{L^r(σ)} ≤ 1, with ∫|φ_i|²v dw ≤ Γ²∫|ψ_i|²u₀dσ for *all* i ∈ 𝓘.

*Proof.* U := {u ∈ L^r(σ): u ≥ 0, ‖u‖_r ≤ 1} is convex and weakly compact (1 < r < ∞). F_i(u) := ∫|φ_i|²v dw−Γ²∫|ψ_i|²u dσ is affine and weakly continuous on U, because |ψ_i|² ∈ L^{p/2}(σ) = L^{r′}(σ). The sets {u ∈ U: F_i(u) ≤ 0} are weakly compact, so it is enough that finitely many of them, i = 1,…,k, have a common point. If not, the compact convex set {(F_1(u),…,F_k(u)): u ∈ U} ⊂ ℝ^k does not meet the closed convex cone (−∞,0]^k, and strict separation gives λ ∈ ℝ^k with Σλ_iF_i(u) > sup{λ·z: z ∈ (−∞,0]^k} for all u ∈ U; so λ_i ≥ 0, the supremum is 0 and Σλ_iF_i > 0 on U. But by Hölder and the hypothesis
Σλ_i∫|φ_i|²v dw ≤ ‖Σλ_i|φ_i|²‖_{L^{p/2}(w)} ≤ Γ²‖Σλ_i|ψ_i|²‖_{L^{p/2}(σ)} = Γ²∫Σλ_i|ψ_i|²u dσ for a suitable u ∈ U (duality), i.e. Σλ_iF_i(u) ≤ 0, a contradiction. ∎

**2.3 "Only if": C₂ ≤ √2 C₀M, C₀ = C₀(n,χ) from (1.1).** Let M < ∞, v ≥ 0, ‖v‖_{L^r(w)} ≤ 1.
*Choice of u.* Take as index set all triples (a,b,f), 0 < a < b, f ∈ L^p(σ), φ := T_{a,b}f, ψ := f. By S1, applied to the functions λ_i^{1/2}f_i, the hypothesis of 2.2 holds with Γ = C₀M; here it is essential that S1 allows different truncations. So there is u₀ ≥ 0, ‖u₀‖_{L^r(σ)} ≤ 1, with
(2.2) ∫|T_{a,b}f|²v dw ≤ (C₀M)²∫|f|²u₀dσ for all a < b and all f ∈ L^p(σ).
Let ψ₀ := Σ_{j≥1}c_j1_{{j−1≤|x|<j}} with c_j > 0, Σc_j^rσ{j−1 ≤ |x| < j} ≤ 1 (possible since σ is locally finite). Then ψ₀ > 0, ‖ψ₀‖_r ≤ 1, and ψ₀^{−1} is locally bounded. Put u := ½(u₀+ψ₀). Then u > 0, ‖u‖_{L^r(σ)} ≤ 1, u^{−1} ≤ 2ψ₀^{−1} is locally bounded, hence in L¹_loc(σ), and u₀ ≤ 2u.
*The L² bound for μ = u^{−1}σ, ν = vw.* Both are locally finite. Let g be bounded with bounded support. Then f := u^{−1}g is bounded with bounded support, so f ∈ L^p(σ), and T^μ_{a,b}g = T^σ_{a,b}f. By (2.2)
∫|T^μ_{a,b}g|²dν = ∫|T_{a,b}f|²v dw ≤ 2(C₀M)²∫|f|²u dσ = 2(C₀M)²∫|g|²dμ.
For g ∈ L²(μ) let g_n := g1_{{|x|≤n,|g|≤n}}; T^μ_{a,b}g_n → T^μ_{a,b}g at every point (dominated convergence), and Fatou's lemma gives the same bound for g. So ‖T^μ_{a,b}‖_{L²(μ)→L²(ν)} ≤ √2C₀M for all a < b.
*The tests.* 1_Rq ∈ L²(μ)∩L²(ν) for every cube R and every polynomial q. For T^μ_{a,b} the test constants are at most the norm. The operator h ↦ ∫conj(k_{a,b}(x,·))h(x)dν(x) is the Hilbert space adjoint of T^μ_{a,b} on functions h = 1_Rq (Fubini with bounded g of bounded support, which are dense in L²(μ)), so its test constants have the same bound. Hence 𝐭(u^{−1}σ,vw) ≤ √2C₀M, for every v, with a constant independent of v. ∎

**S2 is proved.** If C₂* denotes the least constant C₂ (infimum over all admissible constants), then

C₁^{−1}M ≤ C₂* ≤ C₀(n,χ)M,

where on the right √2 was removed by taking u = (u₀+εψ₀)/(1+ε), ε → 0. Both sides are infinite at the same time.

## 3. Remarks

1. S1 is used only in 2.3, and the hypothesis on k and 𝒬 only in 2.1. The space 𝒬 and its dimension play no role in the proof.
2. For 1 < p < 2 the same equivalence holds with the roles exchanged: apply S2 to the adjoint operators T*_{a,b}: L^{p′}(w) → L^{p′}(σ), p′ > 2. The hypothesis is symmetric, because the norm of the adjoint and 𝐭 are the same. It then reads: for every ϖ ≥ 0, ‖ϖ‖_{L^{r₁}(σ)} ≤ 1, r₁ = p′/(p′−2), there is ρ > 0, ‖ρ‖_{L^{r₁}(w)} ≤ 1, ρ^{−1} ∈ L¹_loc(w), with 𝐭(ϖσ,ρ^{−1}w) ≤ C₂.
3. Quoted results: duality and weak compactness in L^r, separation of convex sets in ℝ^k, Minkowski's inequality. (MZ) is proved in Section 0. No numerical work was needed.
