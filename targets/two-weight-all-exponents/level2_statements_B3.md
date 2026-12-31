Curated by Paata Ivanisvili

# N017, Part B3, level 2: the statement of the key estimate

Setting and S1, S2 as in blind_inputs/n017_B3_blind_statements.md.

**S3 (the key estimate).** Let K, T, 𝒜, 𝒯 be as in S2, 𝒜+𝒯 ≤ 1, 𝒟 a dyadic grid, S ∈ 𝒟, μ ≥ 1 an integer. d(B,P) is the number of generations between B ⊆ P in 𝒟; for x ∈ P let P[x] be the child of P that contains x, and Z_P(x) = ∫_{P∖P[x]}|x₁−y₁|K(x,y)dσ(y). Let G ⊂ S be a Borel set, and for x ∈ G let there be given (measurably) a cube B(x) ∈ 𝒟, x ∈ B(x) ⊊ S, an integer j(x) ≥ 0 and a number 0 ≤ α(x) ≤ 2^{−j(x)/4}, such that
 dist(x, ℝⁿ∖P[x]) ≥ c₀2^{−γ(d(B(x),P)+j(x))}ℓ(P) for all P ∈ 𝒟 with B(x) ⊊ P ⊆ S.
For R ∈ 𝒟, R ⊆ S put η_R² = w(R)^{−1}sup_{δ≥1}2^{−2μδ}∫_{{x∈G : B(x)⊂R, d(B(x),R)=δ}}α dw.
Claim: there are θ, ε₁, γ > 0, which depend only on n, μ and the constants of K, such that Σ_{R∈𝒟,y∈R⊆S}η_R^θ ≤ 1 for all y ∈ S implies
 ∫_Gα(x)Σ_{B(x)⊊P⊆S}2^{−(2μ−ε₁)d(B(x),P)}Z_P(x)²dw(x) ≤ C(σ(S)+∫_Gα(x)|T1_{B(x)}(x)|²dw(x)), C = C(n,μ,c₀,K).
(Without the hypothesis K > 0 the statement cannot be expected; an abstract analogue is false.)
