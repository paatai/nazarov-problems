Curated by Paata Ivanisvili

# N133-C: statements for a blind reconstruction (setting and claims only)
𝓕_n: functions f(x)=Σ_jp_j(x)e^{iλ_jx}, λ_j real and distinct, p_j polynomials, Σ(deg p_j+1) ≤ n.
Known tool (Nazarov 1993, Theorem 1.5): f ∈ 𝓕_n, G ⊂ S (interval), |G| ≥ η|S| ⇒ sup_S|f| ≤ (C_0/η)^n sup_G|f|.
**Claim 1.** For every θ ∈ (0,1] there is A(θ): if I=[a−ℓ,a+ℓ], H ⊂ I measurable, |H| ≤ ρ|I|, 0<ρ≤¼, f ∈ 𝓕_n, |f| ≤ 1 on I∖H, then log|f(a)| ≤ A(θ)n^θ(nρ+1).
**Claim 2.** For every θ ∈ (0,1] there is B(θ): if Λ ⊂ ℤ, R(Λ)=sup_{r≠0}#{(λ,λ') ∈ Λ² : λ−λ'=r} ≤ R, R ≥ 1, E ⊂ 𝕋 measurable, |E|>0, spec f ⊂ Λ, then ‖f‖²_{L²(𝕋)} ≤ exp(B(θ)(R/|E|)^{1+θ})∫_E|f|². (So β* = 1.)
**Claim 3 (local exponential sums with polynomial loss).** f ∈ L²(𝕋) with finite spectrum Λ, 0<σ≤1, ν=dt/σ on a measurable set 𝒜 ⊂ [0,σ], V ⊂ L²(𝕋) of dimension k with ∫dist(f(·+t),V)²dν ≤ κ². Then there are k frequencies λ_j ∈ Λ and functions a_j with ∫_𝕋∫|f(x+t)−Σ_ja_j(x)e^{2πiλ_jt}|²dν(t)dx ≤ (k+1)κ².
