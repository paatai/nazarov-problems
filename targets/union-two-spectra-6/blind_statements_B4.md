Curated by Paata Ivanisvili

# N132: statements of constructor_B4.md for a blind reader (no proofs, no hints)
**Setting.** 𝕋 = ℝ/ℤ with Haar probability measure μ, e_k(x) = e^{2πikx}, ‖·‖_q = norm of L^q(𝕋), ‖·‖ = ‖·‖_2. For Λ ⊂ ℤ: L²_Λ = {f ∈ L² : f̂(k) = 0 for k ∉ Λ}, P_Λ = orthogonal projection onto L²_Λ. C(E,Λ) = least C with ‖f‖² ≤ C∫_E|f|²dμ for all f ∈ L²_Λ.
**Definitions.** *𝒵_R*: all Λ ⊂ ℤ in which every r ≠ 0 has at most R representations r = λ−λ', λ,λ' ∈ Λ. *Uniform family*: a non-empty family 𝓜 of subsets of ℤ with sup{C(E,M) : M ∈ 𝓜, μ(E) ≥ m} < ∞ for every m ∈ (0,1]. *Λ(q)-set with constant C* (q > 2): ‖f‖_q ≤ C‖f‖ for all trigonometric polynomials with spectrum in the set. *B_2-set*: sums of two elements are unique up to order.
*Class 𝒢 = 𝒢(R,q,C,H)*, R ∈ ℕ, q > 6, C ≥ 1, H ≥ 0 fixed: all Γ ⊂ ℤ such that (i) Γ ∈ 𝒵_R and Γ is a Λ(q)-set with constant C, or (ii) Γ is a B_2-set and for any a ≠ a' in Γ there are at most H relations a+x+y = a'+z+w, x,y,z,w ∈ Γ, with {a,x,y}∩{a',z,w} = ∅.
*Families of functions*: for orthonormal γ_1,…,γ_N ∈ L²_Λ, Λ finite: ρ(λ,λ') = N^{-1}Σ_lγ̂_l(λ)·conj γ̂_l(λ'), ρ_λ = ρ(λ,λ), ρ(V) = Σ_{λ∈V}ρ_λ, ϱ = N^{-1}Σ_l|γ_l|².
*c(R)* = inf‖α−wβ‖ over disjoint Λ_1,Λ_2 ∈ 𝒵_R, α ∈ L²_{Λ_1}, β ∈ L²_{Λ_2} with ‖α‖ = ‖β‖ = 1 and measurable w: 𝕋 → {1,−1}. *κ(R)* = inf‖α²−β²‖ over disjoint finite Λ_1,Λ_2 ∈ 𝒵_R and α ∈ L²_{Λ_1}, β ∈ L²_{Λ_2} with ‖α‖ = ‖β‖ = 1.

## Statements to prove or disprove
**S1 (Proposition 14).** For every δ ∈ (0,1/2) there are T = T(δ), p_0(δ) and F_δ: (0,1] → [1,∞) such that the following holds. Let p ≥ p_0 be prime, N ≤ p^{1/2−δ}, c_1,…,c_N ∈ 𝔽_p∖{0} different, V_c = {(s,cs,cs²) : s ∈ 𝔽_p}, U_c = {(−t,ct,ct²) : t ∈ 𝔽_p, t ≠ 0}, and let h_c (c = c_1,…,c_N) be independent and uniform in 𝔽_p³. Put Λ_1 = ∪_c(h_c+V_c), Λ_2 = (∪_c(h_c+U_c))∖Λ_1, read in ℤ through (x,y,z) ↦ x+2py+4p²z with representatives in {0,…,p−1}. With probability at least 1−1/p: R(Λ_1), R(Λ_2) ≤ T+1 [that is, Λ_j ∈ 𝒵_{T+1}] and C(E,Λ_1∪Λ_2) ≤ F_δ(μ(E)) for ALL measurable E with μ(E) > 0.
**S2 (Theorem 15).** For every R: c(R)² ≤ κ(R), and c(R) > 0 if and only if κ(R) > 0. Consequently κ(R) > 0 if and only if there is m_0 < 1/2 with sup{C(E,Λ_1∪Λ_2) : Λ_1,Λ_2 ∈ 𝒵_R disjoint, μ(E) ≥ m_0} < ∞.
**S3 (Theorem 16).** Let J ∈ ℕ and let 𝓜 be a uniform family such that every M ∈ 𝓜 is a union of at most J sets from 𝒵_R. Then the family of all M∪Γ, M ∈ 𝓜, Γ ∈ 𝒢, is uniform.
**S4 (Theorem 16').** Let J ∈ ℕ, m, p_0 ∈ (0,1). There are ε_1 > 0 and N_1, depending only on J, m, p_0, R, q, C, H, such that: if Λ is a finite union of J sets from 𝒵_R, μ(E) ≥ m, γ_1,…,γ_N ∈ L²_Λ are orthonormal, N ≥ N_1 and ∫_Eϱ dμ ≤ ε_1, then ρ(Γ) < p_0 for every Γ ⊂ Λ with Γ ∈ 𝒢.

## Known facts that may be used without proof
**(K1) Reduction.** Let 𝓛 be a non-empty family of unions of J sets from 𝒵_R that is closed under subsets. If for every m ∈ (0,1) there are N and ε > 0 with ∫_Eϱ dμ > ε for all finite Λ ∈ 𝓛, all E with μ(E) ≥ m and all orthonormal γ_1,…,γ_N ∈ L²_Λ, then 𝓛 is uniform. *Bad families:* if sup{C(E,Λ_1∪Λ_2)} over disjoint Λ_1,Λ_2 ∈ 𝒵_R and μ(E) ≥ m is infinite, then for every m' < m there are finite disjoint pairs in 𝒵_R, sets E with μ(E) = m' and orthonormal families with N → ∞ and ∫_Eϱ dμ → 0.
**(F) Few frequencies.** For every η > 0 there are τ(η) ∈ (0,1] and N(η), depending only on η, R, q, C, H, such that: if Λ is finite, γ_1,…,γ_N ∈ L²_Λ orthonormal, N ≥ N(η), S, B ⊂ Λ disjoint, S ∈ 𝒢, B ∈ 𝒵_R, then Σ_k|Σ_{a∈S, a−k∈B}ρ(a,a−k)|² ≤ η, where k runs over all integers with ρ({a ∈ S : a−k ∈ B}) < τ(η).
**(T) Turán–Nazarov.** For J ∈ ℕ, m ∈ (0,1) there is B(J,m) with |û(0)| ≤ B(J,m)∫_E|u|dμ for every trigonometric polynomial u with at most J+1 frequencies and every E with μ(E) ≥ m.
**(C) Classes (for S1).** Let Λ_1 = ⊔_{c∈I}A_c, Λ_2 = ⊔_{c∈I}B_c be disjoint sets from 𝒵_R. If every r has at most T representations r = a−b with a ∈ A_c, b ∈ B_{c'}, c ≠ c', and at most T' with a ∈ A_c, b ∈ B_c for each single c, then C(E,Λ_1∪Λ_2) is bounded by a function of R, T, T', μ(E) for all E with μ(E) > 0.
**(D) Threshold (for S2).** c(R) > 0 if and only if there is m_0 < 1/2 with sup{C(E,Λ_1∪Λ_2) : Λ_1,Λ_2 ∈ 𝒵_R disjoint, μ(E) ≥ m_0} < ∞.
**(L)** Every set in 𝒵_R is a Λ(4)-set with constant (1+R)^{1/4}.
