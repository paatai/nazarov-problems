Curated by Paata Ivanisvili

# Blind statements A — target sqg-gradient-growth-8 (N165)

For a reconstructor: prove or refute the statements from the definitions alone. Allowed: global smooth solutions and the maximum principle for the critical SQG equation, standard facts on Λ and Riesz transforms.

## Notation
Λ = (−Δ)^{1/2}, ∇^⊥ = (−∂_y,∂_x). (SQG_κ): Θ_t+u·∇Θ+κΛΘ = 0, u = (u₁,u₂) = ∇^⊥Λ^{-1}Θ, κ > 0, smooth solutions on a torus. G(M) = supremum of sup_{t≥0}‖∇θ(t)‖_∞/‖∇θ₀‖_∞ over the solutions with κ = 1 and non-constant smooth 2π-periodic data, ‖θ₀‖_∞ ≤ M.

## Statements
**1.** There is an absolute constant C₀: let Θ solve (SQG_κ), Θ odd in x, |Θ| ≤ A, 0 < m ≤ A, 0 < σ ≤ 1, S, T, ρ > 0, 0 < x₁ ≤ ρ, r₀ = ρe^{−σST}. Let η(x,t) be a C¹ function on [0,x₁]×[t₀,t₀+T] and V_η = sup_t∫₀^{x₁}|η_x(x,t)|dx. Suppose that for t₀ ≤ t ≤ t₀+T: (i) sgn(s)(u₂−η_t−u₁η_x)(x,η(x,t)+s,t) ≥ σS|s| for 0 ≤ x ≤ x₁, r₀ ≤ |s| ≤ ρ; (ii) Θ(x₁,η(x₁,t)+s,t) ≥ m for |s| ≤ ρ. Let N_* = sup‖∇Θ(t)‖_∞ on this interval, ℓ = 1+log⁺(N_*ρ/A). Then m²/N_* ≤ C₀A[x₁e^{−σST}+κℓ(1/(σS)+(x₁+V_η)T/ρ)].

**2.** Let β > 0. Suppose that for a sequence κ → 0 there are smooth periodic solutions of (SQG_κ), odd in x, |Θ| ≤ 1, ‖∇Θ₀‖_∞ ≤ N₀(κ) ≤ κ^{−O(1)}, that satisfy (i), (ii) of statement 1 on some time interval with S ≥ κ^{−β}N₀, σ ≥ κ^{o(1)}, m ≥ κ^{o(1)}, σST ≥ log(Sρ/κ), x₁+V_η ≤ ρ/(σST), ρ ≤ κ^{−O(1)}. Then limsup_{M→∞} log G(M)/log M ≥ 1+β.

**3.** There is an absolute constant C: let θ be a smooth periodic solution of (SQG_1), ‖θ₀‖_∞ ≤ M, M ≥ 2, N(t) = ‖∇θ(t)‖_∞, N₀ = N(0) > 0, k ≥ 1, K = kN₀/M, ξ = ∇θ/|∇θ| where ∇θ ≠ 0. Suppose that for 0 ≤ t ≤ T, every x with |∇θ(x,t)| = N(t) and every x' with |x'−x| ≤ 1/(2K), |∇θ(x',t)| ≥ kN₀: |ξ(x',t)−ξ(x,t)| ≤ K|x'−x|. Then N(t) ≤ CkM log(kM)N₀ for 0 ≤ t ≤ T.

**4.** Let A > 0 and let V(y,t) be smooth. For Θ odd in x, non-decreasing in x, Θ = ±A for ±x ≥ h, with the level lines x = γ(q,y,t), 0 < q < A, let v(x,y,t) = V−(1/π)∫log|x−x'|∂_xΘ(x',y,t)dx', and consider the system (LW): γ_t+∂_y∫₀^γ v dx = 0 for all q. Then Θ = (2A/π)arcsin(x/h(y,t)) (|x| ≤ h) solves (LW) if and only if h_t+∂_y(h v) = 0 with v = V+(2A/π)log(2/h). For V = V(t) and h = e^φ, φ(·,0) periodic and not constant, the smooth solution breaks down exactly at t* = π/(2A max φ_y(·,0)), min_y h is constant up to t*, and ∂_yv ≤ 1/t. For V = λy, λ > 0, and φ_y(·,0) bounded, it breaks down if and only if sup φ_y(·,0) > πλ/(2A).

**5.** There are absolute constants ε₀ ∈ (0,1), C: let Θ solve (SQG_κ), odd in x and odd in y, |Θ| ≤ A, N_* = sup‖∇Θ(t)‖_∞, Q = {x,y > 0}, Q_R = Q∩{|z| < R}, 0 < b ≤ A, L > 0, 0 < A_* ≤ L², Λ₀ ≥ 1+log(L²/A_*), R = 32Λ₀L, E = ∇^⊥Λ^{-1}(Θ1_{|z|≥R}) (on the plane, Θ periodic). Suppose for 0 ≤ t ≤ T: −b ≤ Θ ≤ 0 on Q_R, d := 1+Θ/b; E₁ ≥ 0 ≥ E₂, |E| ≤ E_* on Q_{R/8}; ∫_{Q_R∩{y>L/2}}d ≤ A_* and ∫_{Q_R}d ≤ ε₀L². Then ∫_{Q∩{|z|<L}}d ≤ C[e^{−bt/(11L)}ε₀L²+(E_*/b+Λ₀)A_*+κAL²b^{−2}(1+log⁺(N_*L/A))], and if a = ∫_{Q∩{|z|<L}}d ≤ L²/32, then ∂_xu₁(0,t) ≥ (3b/4π)(2a)^{−1/2}.

**6.** (Iteration of 5.) Suppose the first two conditions of 5 hold with L = L₀, R = R₀ = 32Λ₀L₀, Λ₀ = 1+log(L₀/h), ∫_{Q_{R₀}}d ≤ ε₀L₀², h ≥ κAL₀b^{−2}(1+log⁺(N_*L₀/A)), K₁ = CΛ₀(E_*/b+Λ₀), and ∫_{Q∩{y>L/2,|z|<32Λ₀L}}d ≤ 32Λ₀Lh for CΛ₀K₁h ≤ L ≤ L₀, 0 ≤ t ≤ T. Then ∂_xu₁(0,t) ≥ cb/(hΛ₀K₁) for C(L₀/b)Λ₀ ≤ t ≤ T.

**7.** Let Q = {x,y > 0}, N(v) = 1/(2π|v|), G(z,z') = N(x−x',y−y')−N(x+x',y−y')−N(x−x',y+y')+N(x+x',y+y'), V(z,z') = (∂_yG,−∂_xG), W[f](z) = ∫_QV(z,z')f(z')dz' (principal value).
*Setting.* λ, b, κ > 0, 𝓛 ≥ C, X = C_*𝓛b/λ with a large absolute constant C_*, CX ≤ R₀ ≤ e^{𝓛}X, Q₀ = Q∩{|z| < R₀}. For 0 ≤ t ≤ T let u be a smooth divergence free velocity, u₁ odd in x and even in y, u₂ even in x and odd in y. Let ϑ be smooth, odd in x and in y, |ϑ| ≤ b, ‖∇ϑ‖_∞ ≤ e^{𝓛}b/X, ϑ_t+u·∇ϑ+κΛϑ = 0, and suppose
 (H1) −b ≤ ϑ ≤ 0 on Q₀; d = 1+ϑ/b ∈ [0,1];
 (H2) u = E+b(U−W[d1_{Q₀}]) on Q₀, U = ∫_{Q₀}V(·,z')dz', and for z ∈ Q, |z| ≤ R₀/2: E₁ ≥ 0.9λx−τ, E₂ ≤ −0.9λy+τ, |E| ≤ 2λ|z|+τ, where 0 ≤ τ ≤ 0.01b.
Let α(t) = ∫d over {x < R₀/4, R₀/8 < y < R₀/4} (deficit that arrives, far from the wall), a(t) = ∫_{0<x,y<X}d dz.

*Claim.* There are absolute constants C, c₀ > 0 such that for 0 ≤ s ≤ t ≤ T
 (3.4) a(t) ≤ C[ e^{−c₀λ(t−s)/𝓛}𝓛R₀² + 𝓛² sup_{[s,t]}α + κ𝓛³R₀/λ + e^{−𝓛/3}X² ],
and u₁(ρ,0,t) ≥ 0.01b if (20a(t))^{1/2} ≤ ρ ≤ X/2. So for such ρ the mean of ∂_xu₁ over the segment of the wall from O to (ρ,0) is ≥ 0.01b/ρ.

**8.** (Notation of 7, Q_R = Q∩{|z| < R}.) There is an absolute constant C: let ϑ be smooth, odd in x and in y, |ϑ| ≤ b, ϑ_t+u·∇ϑ+κΛϑ = 0, −b ≤ ϑ ≤ 0 on Q_{R₀}, d = 1+ϑ/b, u smooth, divergence free, with the symmetries of 7, and u = E+b(∫_{Q_{R₀}}V(·,z')dz'−W[d1_{Q_{R₀}}]) on Q_{R₀/8} with E₁ ≥ −τ, E₂ ≤ τ, 0 ≤ τ ≤ 0.01b, |E| ≤ E_*. Let I be a time interval, |I| ≥ 3R₀/b, ∫_{Q_{R₀}}d dz ≤ h₀R₀ for t ∈ I, h₀ ≥ (κ/b)R₀(1+log⁺(‖∇ϑ‖_∞R₀/b)), Λ₀ = 2+log(R₀/h₀), K = C(Λ₀+E_*/b)^C, h₀ ≤ R₀/K. Then there are ρ ≤ h₀K^{C log Λ₀} and an interval I' ⊂ I, |I'| ≥ h₀/b, such that u₁(ρ,0,t) ≥ 0.01b for t ∈ I'.

**9.** For every ε ∈ (0,1/40) and all small κ there are a torus and a smooth datum Θ₀ on it with |Θ₀| ≤ 1, ‖∇Θ₀‖_∞ ≤ κ^{−ε}, whose solution of (SQG_κ) has at some time t ≤ κ^{−ε} a point z and a unit vector e with −e·∂_eu(z,t) ≥ κ^{−2/3+4ε}. (Allowed here: Lemmas 7.1, 7.2, 7.4 and formula (7.6) of `sqg-gradient-growth-6/constructor_A.md`.)

**10.** Let H = {y > 0}, z̄ = (x,−y), G_H(z,z') = (1/2π)(|z−z'|^{−1}−|z−z̄'|^{−1}), 𝒢f = ∫_HG_H(·,z')f(z')dz'. (a) Let F ∈ C^∞(ℝ) be odd, non-decreasing, F = 1 on [1,∞). There is ψ ∈ C^∞(ℝ²), odd in x and in y, with ψ = ∫_QG(·,z')F(ψ(z'))dz' on Q, ψ_x > 0 for y > 0, ψ_y > 0 for x > 0, 0 < ψ_xy(0) < ∞. (b) Let F ∈ C¹(ℝ) be bounded and non-decreasing, ψ = 0 on ∂H, v := ψ_x > 0 on H, v = 𝒢(F'(ψ)v), V = F'(ψ). Then ∫_HVg² ≥ ∫_HVg𝒢(Vg) for all g with ∫_HVg² < ∞. (c) If moreover |∇ψ| ≤ C(1+log⁺|z|+log⁺(1/y)), v ≤ Cy(1+log⁺(1/y))(1+log⁺|z|), ∫_HVv² = ∞, g ≠ 0, ∫_HV|g|² < ∞ and e^{μt}g solves g_t+∇^⊥ψ·∇(g−𝒢(Vg)) = 0 on H, then Re μ = 0.

**11.** (Notation and hypotheses of 1.) For every C₁ there is C: suppose in addition V_η ≤ ρ, x₁ ≤ mρ/A and |Θ(x,η(min(x,x₁),t)+s,t)| ≤ C₁m(1+x/x₁)(1+|s|/ρ) for x > 0, s ∈ ℝ, t₀ ≤ t ≤ t₀+T. Then m/N_* ≤ C[x₁e^{−σST}+κℓ'(1/(σS)+(x₁+V_η)T/ρ)], ℓ' = 1+log⁺(N_*ρ/m).
