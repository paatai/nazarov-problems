Curated by Paata Ivanisvili

# Second check: the constant 2π in Theorem 1.12(b) is sharp (Question 13.4 of the draft of version 3)

22 December 2026, started 03:49 PT. Draft read: `main.tex`, md5 10a062aca26d7f8357bb91f1690e4d29 (Question 13.4, Theorem 1.12, Section 8.1 and Lemma 8.2 only).

## 1. My own proof (on file at 03:56 PT, before `AUDIT_paper_1_v3.md`, Section 4, and the diff were opened)

**Claim.** For every ε > 0 there are a simply connected domain D ⊂ S² with 2π < Area(D) < 2π+ε and a boundary point for which the function V of Theorem 1.12 has a critical point in D. So α = 2π.

*Construction.* On the upper half-plane ℍ put s = log(t/i) = σ+iτ, |τ| < π/2 (strip S), and for small κ, δ > 0

 ψ(t) = (i/t)^{1+δ} exp(κ i/(t+i)) = e^{w(s)}, w(s) = −(1+δ)s+κg(s), g(s) = 1/(1+e^s), D = ψ(ℍ).

D is a slightly deformed hemisphere with a corner of angle π(1+δ) at p = ψ(∞) = 0. The sink is at t = 0.

1. *Univalent.* 4|cosh²(s/2)| = 2(cosh σ+cos τ) ≥ 2, so |g′| ≤ ½ and Re w′ < 0: w is injective on the convex set S. Re g ∈ (0,1), |Im g| ≤ ½, so |Im w| < π and exp is injective on w(S). The area is ∫_S q dσdτ, q = |w′|²sech²(Re w), and tends to ∫_S sech²σ = 2π as κ, δ → 0.
2. *The solution on the axis.* Let μ be the pull-back of the area measure. After a Möbius map 𝔻 → ℍ the kernel of the paper gives V(t) = −(k/2π)∫(log|t−t′|+log|t−t̄′|)dμ(t′)+(k/π)Area(D)log|t|+const. For t = iy this is
 V(iy) = c−(k/2π)∫log|1+t′²/y²| dμ(t′).
 V(iy) → −∞ for y → 0. The density of μ is O(|t|^{−4−2δ}) at ∞, so ∫|t|²dμ < ∞, and for y → ∞: V(iy) = c−(k/2π) m y^{−2}+o(y^{−2}), m = ∫Re(t²)dμ.
3. *If m < 0, there is a critical point.* Then V(iy) > c for large y, V(iy) → c for y → ∞ and → −∞ for y → 0; so V has a maximum on the axis at some iy_*. The map t ↦ −t̄ preserves μ and V, so the derivative across the axis vanishes as well.
4. *m < 0 for suitable small κ, δ.* We have t² = −e^{2s}, m(δ,κ) = −∫_S e^{2σ}cos 2τ q dσdτ. For κ = 0, q depends on σ only and m = 0. For σ ≥ 0, g and g′ are O(e^{−σ}); so e^{2σ}(q_{δ,κ}−q_{δ,0}) = O(κe^{−|σ|}) uniformly in δ, and m(δ,κ) → m_0(κ) for δ → 0, m_0(κ) = κI+O(κ²). With a(σ) = ∫_{−π/2}^{π/2}cos 2τ Re g dτ and one integration by parts
 I = ∫e^{2σ}sech²σ(2a′−2a tanh σ)dσ = −2∫a(σ)W(σ)dσ, W(σ) = e^{2σ}sech²σ(2−tanh σ).
 Re g = ½−½ sinh σ/(cosh σ+cos τ), so a(σ) = −½ sinh σ ∫cos 2τ/(cosh σ+cos τ)dτ. On (0,π/2) cos 2τ decreases and has mean zero, 1/(cosh σ+cos τ) increases; so the integral is negative. Hence a is odd and positive for σ > 0. Moreover W(σ) > W(−σ) for σ > 0, because log((2+T)/(2−T)) < 2 artanh T = 2σ < 4σ for T = tanh σ. So I < 0. Choose κ small with m_0(κ) < 0, then δ small with m(δ,κ) < 0. ∎

*Consequence for Proposition 8.1.* Let Φ : 𝔻 → D be conformal, Φ(0) the critical point. ∇V(Φ(0)) = 0 means ∫(1/η+η̄)ρ_Φ dA = 2s̄_0∫ρ_Φ dA. So the strict inequality (8.2) fails for ψ = Φ, although ∫ρ_Φ dA = Area(D)/4 is as close to π/2 as we like. So π/2 is sharp, even for univalent functions.

*Why a reflex corner.* At a corner of angle π(1+δ) the first symmetric term of V is d·r^{2/(1+δ)}cos(2φ/(1+δ)), and it dominates −(k/4)r² for small r; at a smooth boundary point both have the order r², and d must be larger than a fixed positive number.

*Numerical test (`own2.py`, not in the repository).* Area/(2π) = 1.0500, 1.0628, 1.1018, 1.0226, 1.0075, 1.0045 for (δ,κ) = (.05,0), (.05,.05), (.05,.2), (.01,.05), (.005,.01), (.002,.01); m = 0, −0.0661, −0.2704, −0.0762, −0.01544, −0.01561; κI with I = −1.570796 (so apparently I = −π/2): 0, −0.0785, −0.3142, −0.0785, −0.0157, −0.0157.
