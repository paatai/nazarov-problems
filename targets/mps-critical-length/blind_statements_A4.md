Curated by Paata Ivanisvili

# Statements for a blind reconstruction (from constructor_A4.md)

Notation: e(x) = e^{2πix}; weights 1/j with j the rank counted from the smallest frequency; "1-separated": λ_{j+1} - λ_j ≥ 1.

**R8 (Corollary 14).** For every integer K₀ ≥ 0 there is c(K₀) > 0 with the following property. Let λ_1 < … < λ_N be 1-separated real numbers
such that, for some θ ∈ R, every K₀+1 consecutive λ_j contain an element of θ+Z. Then for all a ∈ C^N,
∫_{-1/2}^{1/2}|Σ_ja_je(λ_jt)|dt ≥ c(K₀)Σ_j|a_j|/j. The constant must not depend on θ, N, the lengths or the number of the runs in θ+Z, or on
the positions of the other elements.

**R9 (Theorem 13, more general).** Let K₁, K₂, K₃ ≥ 1, Λ finite and 1-separated, θ ∈ R, R = Λ∩(θ+Z), S = Λ∖R. Suppose there is a strictly
increasing m : S → (θ+Z)∖R with |m(λ)-λ| ≤ K₁, |Σ_{μ∈S, μ≤λ}(m(μ)-μ)| ≤ K₂ for all λ ∈ S, and for every λ ∈ S an element σ of
(θ+Z)∖(R∪m(S)) with |σ-λ| ≤ K₃. Then ∫_{-1/2}^{1/2}|Σ_ja_je(λ_jt)|dt ≥ c(K₁,K₂,K₃)Σ_j|a_j|/j for all a ∈ C^N.

(For orientation, not a hint: for K₀ = 0 this is the theorem of McGehee, Pigno and Smith.)
