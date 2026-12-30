Curated by Paata Ivanisvili

# N213, Line P: statements for a blind reader (no proofs, no hints)

Prove or refute each statement. Each one is self-contained.

**S1.** Let R ∈ 𝒮(ℝ^n), ‖R‖_2 = 1 and S_τ = −∫_{ℝ^n}|e^{iτΔ}R|² log|e^{iτΔ}R|² dx (Δ = Σ∂_j²). Then for every σ > 0
 ∫_ℝ S_τ σ/(π(σ²+τ²)) dτ ≤ S_0 + n log(1+4σ‖∇R‖_2²/n) ≤ S_0 + 4σ‖∇R‖_2², with equality in the first inequality for R = c e^{−|x|²/4v}.

**S2.** Let 2 < p < ∞ and δ > 0. There are n and a real Schwartz function f ≠ 0 on ℝ^n whose Fourier transform vanishes on {|ξ| < 1} such that ∫|f|^{p−2}f(−Δf)dx ≤ (1/(p−1)+δ)∫|f|^p dx.

Setting for S3–S5. X finite set with a probability measure π of full support, E the mean, ‖·‖_q the norms of L^q(π). N is the generator of a symmetric Markov semigroup P_σ = e^{−σN}: Nh(x) = Σ_yJ(x,y)(h(x)−h(y)), J ≥ 0, π(x)J(x,y) = π(y)J(y,x). For real f ≠ 0 and 0 ≤ α ≤ 1 let
 M_f(σ) = log sup{E f·(P_σu)^α·P_σv : u ≥ 0, v real, ‖u‖_2 = ‖v‖_2 = 1}, σ ≥ 0.

**S3.** X = {−1,1}^n with the uniform measure, NW_S = |S|W_S for the Walsh functions W_S, p > 2, α = 1−2/p, f real and orthogonal to all W_S with |S| < d, R = |f|^{p/2}sgn f. If M_f is convex on [0,∞), then
 E RNR + α E|R|N|R| ≥ d E R² and E|f|^{p−2}fNf ≥ (2d/p) E|f|^p.

**S4.** If f ≥ 0 and 0 ≤ α ≤ 1, then M_f is convex on [0,∞).

**S5.** Let 0 ≤ α < 1, 2/p = 1−α, f real without zeros, r = |f|^{p/2}, s = sgn f, E r² = 1, 𝓔 = (αNr+sN(sr))/r. Then M_f is smooth near 0 (on some [0,σ_f)), M_f'(0) = −E r²𝓔 and M_f''(0) = (2/(1−α))(E r²𝓔²−(E r²𝓔)²).
If 𝓔 is constant, then M_f'''(0) = α Σ_{x,y}π(x)J(x,y)r(x)r(y)(1+αs(x)s(y))(A(x)−A(y))² with A = Nr/r.
