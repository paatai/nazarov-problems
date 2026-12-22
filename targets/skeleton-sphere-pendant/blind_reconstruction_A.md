Curated by Paata Ivanisvili

# Blind reconstruction (level 1, reader A): a critical-point theorem on the sphere and skeletons without pendant edges (N069)

Input: only `blind_statements_A.md` of this folder (md5 df4d8286223862ccc42595697151f1e8). No other file of the target, no paper on skeletons was opened. Started 22 December 2026, 00:13 PT.

## 0. Verdict table

| Claim | Verdict | Where |
|---|---|---|
| Theorem 1 | **VALID**, including the case of equality ∫ρ = π/2 (the inequality stays strict) | §1 |
| Theorem 2 (i), (ii) | **VALID**, including \|D\| = 2π | §2 |
| Theorem 2′ | **VALID** | §3 |
| Remark (caps with \|D\| > 3π) | **VALID**; it also shows that Theorem 1 is false for areas > 3π | §4 |
| Theorem 3 (a), (b) | **VALID** | §5 |
| Corollary 4 | **VALID** (from the accepted facts); the list of six maps is complete, checked independently | §6 |

---

## 1. Theorem 1

Write A₀(ψ) := ∫_𝔻ρ dA and J(ψ) := ∫_𝔻(1/η+η̄)ρ dA. Claim: |J| < 2A₀ if A₀ ≤ π/2.

### 1.1 Normalisation by an outer function

ψ = h₁/h₂ with h₁, h₂ holomorphic in 𝔻 without common zeros. For 0 < r < 1 let ψ_r(η) = ψ(rη) and h_{j,r}(η) = h_j(rη). In this subsection r is fixed and the index r is dropped; so all functions are holomorphic in a neighbourhood of 𝔻̄, 𝒩 := |h₁|²+|h₂|² > 0 on 𝔻̄, and

  ρ = |h₁′h₂−h₁h₂′|²/𝒩² = ¼Δlog𝒩.

Let E be the outer function with |E|² = 1/𝒩 on 𝕋: E = exp(−½(P[log𝒩]+i·conjugate)), a zero-free function in C^∞(𝔻̄). Put

  Φ := (h₁E, h₂E) = Σ_{n≥0}v_nη^n, v_n ∈ ℂ², so |Φ|² := |Φ₁|²+|Φ₂|² = 1 on 𝕋, Φ₁/Φ₂ = ψ, v₀ ≠ 0.

⟨·,·⟩ is the scalar product of ℂ², linear in the first argument. Let

  a := |v₀| > 0, x_n := |v_n| (n ≥ 1), g_m := ⟨v_{m+1},v_m⟩ (m ≥ 0), σ := Σ_{n≥1}x_n², T := Σ_{n≥1}n x_n².

**Lemma 1.1.** a²+σ = 1, A₀ = πT, J = π[ Σ_{m≥1}(2m+1)g_m − (σ/a²)g₀ ].

*Proof.* The first identity is ∫_𝕋|Φ|²dθ = 2π. Let Λ := log|Φ|² = log𝒩 + log|E|². As log|E|² is harmonic, ΔΛ = 4ρ. On 𝕋: Λ = 0, ∂_rΛ = ∂_r|Φ|² = 2Re⟨ηΦ′,Φ⟩.
So 4A₀ = ∮∂_r|Φ|²dθ = ∫_𝔻Δ|Φ|²dA = 4∫_𝔻|Φ′|²dA = 4πΣn|v_n|².
Let q(η) = 1/η+η̄. It is harmonic in 𝔻∖{0}, q = 2e^{−iθ} and ∂_rq = 0 on 𝕋. Green's formula in {ε < |η| < 1}, with Λ = Λ(0)+2Re(Λ_η(0)η)+O(ε²) on |η| = ε, gives for ε → 0
 4J = ∫qΔΛ dA = 2∮e^{−iθ}∂_rΛdθ − 4πΛ_η(0)
(the inner circle contributes −∮(q∂_rΛ−Λ∂_rq)εdθ → −2πΛ_η(0)−2πΛ_η(0)). From ∂_rΛ = Σ_{n,m}n(⟨v_n,v_m⟩e^{i(n−m)θ}+⟨v_m,v_n⟩e^{−i(n−m)θ}), ∮e^{−iθ}∂_rΛdθ = 2πΣ_{m≥0}(2m+1)g_m, and Λ_η(0) = ⟨Φ′(0),Φ(0)⟩/|Φ(0)|² = g₀/a². So J = πΣ_{m≥0}(2m+1)g_m − πg₀/a², and 1−1/a² = −σ/a². ∎

### 1.2 An elementary inequality

**Lemma 1.2.** Let x_n ≥ 0 (n ≥ 1), T = Σnx_n² < ∞, σ = Σx_n² < 1, a = (1−σ)^{1/2}, β = σ/(2−σ) ∈ [0,1). Then

  2T − Σ_{m≥1}(2m+1)x_mx_{m+1} − (σ/a)x₁ = W/(1−β²) + (x₁−aσ)²/(2a²) + σ²(1−2T)/(2a²),

  W := Σ_{m≥1}(m+½)[(1−β)x_m − (1+β)x_{m+1}]² ≥ 0.

*Proof.* All series converge absolutely. Let S = Σ_{m≥1}(m+½)(x_m−x_{m+1})². From
 Σ_{m≥1}(m+½)(x_m²+x_{m+1}²) = 2T−½x₁², Σ_{m≥1}(m+½)(x_m²−x_{m+1}²) = σ+½x₁²
one gets: the left side is S+½x₁²−(σ/a)x₁, and, expanding the square of (x_m−x_{m+1})−β(x_m+x_{m+1}),
 W = S − 2β(σ+½x₁²) + β²(4T−x₁²−S).
Solve for S:
 S = [W + 2β(σ−β) + β²(2−4T) + β(1+β)x₁²]/(1−β²).
Insert β = σ/(2−σ): (1+β)/(1−β) = 1/a², 2β(σ−β)/(1−β²) = σ²/2, β²/(1−β²) = σ²/(4a²). So the left side equals
 W/(1−β²) + x₁²/(2a²) − (σ/a)x₁ + σ²/2 + σ²(1−2T)/(2a²). ∎

### 1.3 Proof of Theorem 1

By Cauchy–Schwarz |g₀| ≤ ax₁, |g_m| ≤ x_mx_{m+1}. Lemmas 1.1, 1.2 give for each ψ_r

  (1.1) (2A₀−|J|)/π ≥ (σ/a²)(ax₁−|g₀|) + Σ_{m≥1}(2m+1)(x_mx_{m+1}−|g_m|) + W/(1−β²) + (x₁−aσ)²/(2a²) + σ²(1−2T)/(2a²),

and all terms on the right are ≥ 0 if T ≤ ½, i.e. A₀ ≤ π/2. This is the only place where the area hypothesis is used.

*Passage r → 1 and strictness.* A₀(ψ_r) = ∫_{|w|<r}ρ dA ↑ A₀(ψ) ≤ π/2, and J(ψ_r) = ∫_{|w|<r}(r/w+w̄/r)ρ(w)dA(w) → J(ψ) by dominated convergence. So |J(ψ)| ≤ 2A₀(ψ). Suppose there is equality. Take r_k → 1 such that all coefficients converge: v_n^{(k)} → v_n for every n (|v_n^{(k)}| ≤ 1). As Σ_{n>L}|v_n^{(k)}|² ≤ T_k/L ≤ 1/(2L), no mass is lost: a² + Σ_{n≥1}|v_n|² = 1 with a = |v₀|, and σ_k → σ = 1−a² ≤ ½. The left side of (1.1) for ψ_{r_k} tends to 0; hence so does each term on the right.
The functions Φ^{(k)} (bounded by 1) converge locally uniformly in 𝔻 to Φ = Σv_nη^n, and h_{2,r_k}Φ₁^{(k)} = h_{1,r_k}Φ₂^{(k)} gives h₂Φ₁ = h₁Φ₂ in 𝔻.
If σ = 0, Φ = v₀ ≠ 0 is constant, and ψ = h₁/h₂ is constant, a contradiction. If σ > 0, then x₁ = aσ > 0, (1−β)x_m = (1+β)x_{m+1}, so all x_m > 0, and |g₀| = ax₁, |g_m| = x_mx_{m+1} for all m ≥ 1. By the equality case of Cauchy–Schwarz every v_{m+1} is a multiple of v_m, so Φ = φv₀ with a scalar holomorphic φ, φ(0) = 1, and again ψ is constant, a contradiction. **Theorem 1 is proved.** ∎

*Remark.* Injectivity is not used. Neither is the number 2 of components: the proof works for ρ = ¼Δlog(|h₁|²+…+|h_d|²).

---

(Sections 2–6 are being written.)
