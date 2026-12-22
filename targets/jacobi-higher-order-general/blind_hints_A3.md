Curated by Paata Ivanisvili

# Hints for `blind_statements_A3.md` (read only if stuck)

1. *Why ℓ⁶.* On the circle the functional ∫V log(1+|φ|²) of finitely supported α expands into forms of degree 2, 4, 6, …; those of degree ≥ 6 are ≤ C‖α‖_6^6. So only the quartic form needs work, and any quartic term that is ≤ ε(energy)+C(‖α‖_6) is harmless.
2. *Quartic form.* Its symbol is ⅛{Σa(φ_j)+cot(d/2)cot(d'/2)[a(φ_1)−a(φ_2)+a(φ_3)−a(φ_4)]}, d = φ_1−φ_2, d' = φ_1−φ_4, a(φ) = V(−φ). For slow waves z_k at the zeros: at a zero of order 2 the main term is D∫|z_k|⁴; every other resonant quartic term contains enough derivatives and is ≤ ε‖z_k^{(m_k)}‖_2²+C_ε‖z_k‖_6^q (Bernstein, Gagliardo–Nirenberg with p_i chosen so that Σ1/p_i = 1).
3. *Energy.* So the functional is comparable with Σ_k‖z_k^{(m_k)}‖_2²+Σ_{m_k=1}‖z_k‖_4^4+‖v‖_2² up to a function of ‖α‖_6, v the part of α away from the zeros. This gives Theorem E by truncation.
4. *Line.* Write small x as Γ(α)+r, α without frequencies near 0, π and r only with such frequencies (contraction, also in ℓ⁶). Expand H_A at Γ(α): the gradient at Γ(α) is ≤ Cδ·(energy)^{1/2}+C‖α‖_6³ apart from its linear part, whose product with r is ≥ 0. For its quadratic part use the identity from H_A∘Γ = ½H: the symbol of Γ_1 has simple zeros at 0 and π, and the quadratic symbol is of the form ξ_1^{m_1}f_1+ξ_2^{m_2}f_2 near pairs of zeros.
5. *Quadratic correction.* R(S)dj = α+ℓ³ if dj = Γ(α)+ℓ² (R is an inverse of s to order M at Ω), so Q(dj) is the quadratic part of Γ at α up to ℓ². This gives the equivalence with "dj = Γ(α)+ℓ² with b_A(S)α ∈ ℓ², b_{≥2}(S)α ∈ ℓ⁴".
6. *Lemma.* Integrate by parts to write the four-derivative terms as −Re∫q'''·\overline{(10.8ρq'+1.6q²q̄')} plus a nonnegative form in q̄q'' and (q̄q')²/ρ.
