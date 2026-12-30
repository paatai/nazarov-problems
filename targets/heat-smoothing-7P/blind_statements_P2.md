Curated by Paata Ivanisvili

# N213, Line P: statements for a blind reader (no proofs; please do not open constructor_P.md or notes_P.md)

Prove or refute each statement. Each one is self-contained.

**S1.** Let R ∈ 𝒮(ℝ^n), ‖R‖_2 = 1 and S_τ = −∫_{ℝ^n}|e^{iτΔ}R|² log|e^{iτΔ}R|² dx (Δ = Σ∂_j²). Then for every σ > 0
 ∫_ℝ S_τ σ/(π(σ²+τ²)) dτ ≤ S_0 + n log(1+4σ‖∇R‖_2²/n) ≤ S_0 + 4σ‖∇R‖_2², with equality in the first inequality for R = c e^{−|x|²/4v}.
Hint (optional): for z = σ+iτ consider |(e^{zΔ}R)(y+iη)|²(2πσ)^{−n/2}e^{−|η|²/2σ} as a probability density on ℝ^{2n} and its entropy as a function of z.

**S2.** Let 2 < p < ∞ and δ > 0. There are n and a real Schwartz function f ≠ 0 on ℝ^n whose Fourier transform vanishes on {|ξ| < 1} such that ∫|f|^{p−2}f(−Δf)dx ≤ (1/(p−1)+δ)∫|f|^p dx.

Setting for S3–S5. X finite set with a probability measure π of full support, E the mean, ‖·‖_q the norms of L^q(π). N is the generator of a symmetric Markov semigroup P_σ = e^{−σN}: Nh(x) = Σ_yJ(x,y)(h(x)−h(y)), J ≥ 0, π(x)J(x,y) = π(y)J(y,x). For real f ≠ 0 and 0 ≤ α ≤ 1 let
 M_f(σ) = log sup{E f·(P_σu)^α·P_σv : u ≥ 0, v real, ‖u‖_2 = ‖v‖_2 = 1}, σ ≥ 0.

**S3.** X = {−1,1}^n with the uniform measure, NW_S = |S|W_S for the Walsh functions W_S, p > 2, α = 1−2/p, f real and orthogonal to all W_S with |S| < d, R = |f|^{p/2}sgn f. If M_f is convex on [0,∞), then
 E RNR + α E|R|N|R| ≥ d E R² and E|f|^{p−2}fNf ≥ (2d/p) E|f|^p.

**S4.** If f ≥ 0 and 0 ≤ α ≤ 1, then M_f is convex on [0,∞).

**S5.** Let 0 ≤ α < 1, 2/p = 1−α, f real without zeros, r = |f|^{p/2}, s = sgn f, E r² = 1, 𝓔 = (αNr+sN(sr))/r. Then M_f is smooth near 0 (on some [0,σ_f)), M_f'(0) = −E r²𝓔 and M_f''(0) = (2/(1−α))(E r²𝓔²−(E r²𝓔)²).
If 𝓔 is constant, then M_f'''(0) = α Σ_{x,y}π(x)J(x,y)r(x)r(y)(1+αs(x)s(y))(A(x)−A(y))² with A = Nr/r.

**S6** (added later). Let p > 2 and α = 1−2/p. There are n and a real function f on {−1,1}^n (P_σ as in S3) for which M_f is not convex on [0,∞).
Hint (optional): functions of (x_1+…+x_n)/√n with n → ∞, and u with P_σu proportional to cosh.

**S7.** Let X(y) = [[0,e^{iy}],[e^{−iy},0]], f: {−1,1}^n → ℂ, F(y) = Σ_S f̂(S)⊗_{j=1}^nX(y_j)^{1_{j∈S}}, y ∈ (ℝ/2πℤ)^n, values in 2^n×2^n matrices, tr = normalised trace. Then ∫tr|F(y)|^pdy = E|f|^p (normalised Haar measure), −ΔF belongs to Nf in the same way, and f̂(S) = 0 for |S| < d implies that all frequencies ξ ∈ ℤ^n of F satisfy |ξ|² ≥ d.

**S8.** Let 𝒮 ⊂ (0,∞), c > 0; for φ: 𝒮⁴ → ℝ let φ'(s_1,s_2,s_3,s_4) = φ(s_2,s_3,s_4,s_1), S = Σs_i, and read φ as a kernel in p = (s_1,s_2), q = (s_4,s_3); δ_p = (s_1−s_2)/2, δ_q = (s_4−s_3)/2. Let a, β be invariant under (s_4,s_3,s_2,s_1) and (s_2,s_1,s_4,s_3), β'' = β, a+a' = S/2−2c. Suppose that for every u > 0 the kernels β and a+(β'+½β)u−½βS+2βδ_pδ_q/u are positive semidefinite on the pairs with δ_p² ≤ u((s_1+s_2)/2−u/4), and a−½βS on the pairs (s,s). Then Re∫tr|F|²F*(−ΔF) ≥ c∫tr|F|⁴ for every matrix valued trigonometric polynomial F on (ℝ/2πℤ)^n with |ξ|² ∈ 𝒮 for all its frequencies ξ.

**S9.** Let 𝒮 ⊂ {1,2,…}, c > 0, a, β, γ: 𝒮⁴ → ℝ with the symmetries of S8, a+a' = S−2c, γ+γ' = 0. Suppose that for every integer t ≥ 0, on the pairs with |s_1−s_2| ≤ t ≤ s_1+s_2, s_1+s_2−t even: β ⪰ 0 (t ≥ 1), 2β+γ−1 ⪰ 0 on those with s_1+s_2 ≥ t+2, a+(β'+½β)t−½βS+2βδ_pδ_q/t ⪰ 0 (last term absent for t = 0). Then for all n and all matrix valued f on {−1,1}^n with |S| ∈ 𝒮 whenever f̂(S) ≠ 0: Σ_jE tr|E_jf|⁴ ≤ (n−c)E tr|f|⁴ (E_j = mean over x_j) and Re E tr|f|²f*Nf ≥ (c/2)E tr|f|⁴.

**S10.** Let 0 ≤ s_0 < 1, c > 0, and let a, β: (s_0,∞)⁴ → ℝ be real-analytic functions that satisfy the hypotheses of S8 for 𝒮 = [1,∞) and c. Then they satisfy them for 𝒮 = (s_0,∞) and the same c. Consequently c ≤ s_0; in particular no functions that are real-analytic on (0,∞)⁴ satisfy the hypotheses of S8 for 𝒮 = [1,∞) with some c > 0.

**S11.** Let σ = s_1+s_2, δ = (s_1−s_2)/2, τ = 2δ/σ for positive s_1, s_2, and σ', δ', τ' the same for a second pair. For ε, u > 0, 0 ≤ θ < 1, E = εττ'/(1−θττ') the kernel ½uE+2Eδδ'/u−½E(σ+σ')+(2ε/u)δδ' is positive semidefinite on (0,∞)².
