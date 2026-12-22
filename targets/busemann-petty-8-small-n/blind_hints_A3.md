Curated by Paata Ivanisvili

# Hints A3 (level 2) for `blind_statements_A3.md`

Main idea and order of the lemmas, no proofs. Read them one after the other, and only if you are stuck. Please note in your report which hints you read, and at what time. The frame is that of n = 4, 5 (`blind_hints_A.md`, `blind_hints_A2.md`); here is what is different for n = 6.

1. *Proposition 3.* Integrate the hypothesis. The mean of x·a^{n+1} is known for a solution, the mean of x^{−n} is at most 1. The term with P becomes an integral against S_K; write it as an integral over the boundary. Two inequalities are needed for the last step: E x a^{n+1} ≥ 1, and S(K)/(nκ_n) ≥ v.
2. *The choice of M.* Take a quadratic polynomial δ+βt+C″t² in t = a−1. The linear term is free, because E t = 0. A large section forces a large width (n = 5, hint 2), so only x ≥ Ĥ(a) must be considered; for each cell a small linear program finds δ, β, C″.
3. *The choice of P and γ.* Given M, take for x < 1 the largest P that is allowed, and for x > 1 the largest γ, P = 0 there. Step functions are enough.
4. *The radius in the energy.* At steep points h(ν) = ρ cos α is small, and P(ρ cos α/s₀) is large. So the left side is at least E|∇ω(ρ)|² with ω'(x)² = x^{n−3}r₁/(r₁+x), where r₁ is close to s₀ and not to the inradius, up to a small error that depends on ρ only.
5. *Parts of degree 2.* As before they are bounded through the isotropy (ρ^{n+2} has no part of degree 2). But a function g with rare large values cannot be close to a harmonic of degree 2, because |f| ≤ (dim H₂)^{1/2}‖f‖₂ there. So replace g² by a function that grows only linearly for large |g|.
6. *Large values of ρ force a large h.* If ρ > X on a set of measure μ, then h ≥ X cos θ on its θ-neighbourhood, and this is much larger (Lévy). As a function of μ the lower bound is concave; use the chord. This gives a lower bound for E γ(x) that is linear in the distribution of ρ. It is needed for λ < 1.2 or so.
7. *One variable.* After this everything is linear in the distribution of ρ (for fixed parameters). Use cells for λ = Eρ⁸/Eρ⁶ ∈ [1,8/3] and N = Eρ⁶, and dual certificates: f ≤ m₀+m₁(x⁵−1)+Ση_jH_j(x) on an interval, η_j ≥ 0, where E H_j(ρ) ≤ 0. Often a lower bound for the left side of Proposition 3 is already larger than the upper bound for it.
8. *Near λ = 1* (λ ≤ 1.003) use the argument for n = 5 (hint 6 there): split ρ at a level, Faber–Krahn for the large values.
