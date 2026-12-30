Curated by Paata Ivanisvili

# N132, constructor A, round 4: the form on light frequencies
Started 30 December, 06:44 PT. Checked only by the author. Notation: Ê(r) = Fourier coefficient of 1_E, m = μ(E), φ_η = Σ_{0<|Ê(r)|<η}Ê(r)e_r, B_η(α,β) = ⟨φ_ηα,β⟩ for α ∈ L²_{Λ_1}, β ∈ L²_{Λ_2}, ω = e(1/p).

**Statement (2) of the brief.** ‖B_η‖ → 0 as η → 0, uniformly over disjoint Λ_1, Λ_2 ∈ 𝒵_R and all E. **Decision: FALSE**, also with arbitrary signs ε_rÊ(r), and also if one allows a bounded number of exceptional dimensions (then for the true signs).

**Proposition 1 (one row; Hamming type sets; all signs).** Λ_2 = {0}, Λ_1 = {n_1,…,n_n} with n_j = M^j, M = M(n) → ∞ fast, X = n^{-1/2}Σ_j cos(2πn_jx), E = {X > 0}. Then μ(E) → ½, sup_{r≠0}|Ê(r)| → 0, and ‖P_2φP_1‖ ≥ 1/(2√π)−o(1) for φ = Σ_{r≠0}ε_rÊ(r)e_r and every choice of signs ε_r.
*Proof.* X → N(0,½) with all moments. For δ > 0 take a polynomial P with E|1_{G>0}−P(G)|² < δ², G ~ N(0,½); then ‖1_E−P(X)‖ < 2δ for large n. If r ≠ 0, a solution of ε_1n_{j_1}+…+ε_qn_{j_q} = r (ε_i = ±1) has an uncancelled term, which is determined by r and its place; the others cancel in pairs or are determined. So |(X^q)^(r)| ≤ C_qn^{-1/2}, and |Ê(r)| ≤ 2δ+C_Pn^{-1/2}. With α = n^{-1/2}Σ_jε_{−n_j}e_{n_j}, β = 1: Re⟨φα,β⟩ = n^{-1/2}Σ_jRe Ê(−n_j) = ∫_EX dμ → ½E|G| = 1/(2√π). ∎

**Proposition 2 (many singular values).** In 𝔽_p³ let α_c(y) = p^{-1/2}Σ_sω(sy_1+csy_2+cs²y_3), β_c(y) = p^{-1/2}Σ_tω(−ty_1+cty_2+ct²y_3), c ≠ 0. For y_3 ≠ 0 the Gauss sum gives α_cβ̄_c = ω(−y_1y_2/y_3) for every c. Let E = {y_3 ≠ 0, −y_1y_2/y_3 ∈ J}, J an interval of residues around 0, |J| ≈ mp. Then μ(E) = m+O(1/p), and
 (a) |Ê(r)| ≤ C(log p)/p for all r ≠ 0; (b) ⟨1_Eα_c,β_c⟩ = sin(πm)/π+O(1/p) for all p−1 classes c.
*Proof.* (b) Each value v ≠ 0 of −y_1y_2/y_3 is taken (p−1)² times, so the mean is p^{-1}Σ_{v∈J}ω(v)+O(1/p). (a) 1_E = 1_{y_3≠0}Σ_jF̂(j)ω(−jy_1y_2/y_3), |F̂(j)| ≤ 1/(2|j|) for 0 < |j| < p/2; the coefficient of 1_{y_3≠0}ω(−jy_1y_2/y_3) at ξ is p^{-1}1{ξ_1ξ_2 = jξ_3}−p^{-2} for j ≠ 0. ∎
With free characters χ_c of a further factor the classes are orthogonal blocks and R(∪V_c×χ_c) = R(∪U_c×χ_c) = 1. In ℤ this is item (xix) of the sheet (Proposition 8.3): all |Ê(r)| ≤ 1/M and at least M singular values ≥ min{m,1−m}/150.

**Numerical check:** p = 7, 13, 31 (p = 31, μ(E) = 0.243: max|Ê| = 0.024, all 30 classes 0.2257, sin(πμ)/π = 0.2199); n = 200: 0.2820 against 1/(2√π) = 0.2821.

**Proposition 3 (independent random signs: true up to boundedly many dimensions).** Let Λ_1, Λ_2 ∈ 𝒵_R be finite, D = #Λ_1+#Λ_2, σ > 0, I = ⌈2m/σ²⌉ and I²Rη² < 2m. Then one can remove fewer than I points from each Λ_j such that for the remaining sets E‖P_2(Σ_rε_rφ̂_η(r)e_r)P_1‖ ≤ Cσ(log 2D)^{1/2}. So the form is o(1) up to a bounded number of dimensions if η·log D → 0.
*Proof.* Row b uses the frequencies S_b = {b−a : a ∈ Λ_1}. For b ≠ b' an r ∈ S_b∩S_b' gives a representation of b'−b as a difference in Λ_1, so #(S_b∩S_b') ≤ R. If I rows had Σ_{r∈S_b}|φ̂_η(r)|² ≥ σ², Bonferroni's inequality would give m ≥ Iσ²−½I²Rη² > m. The same holds for columns. After removal of these rows and columns all row and column square sums are < σ², and the noncommutative Khintchine inequality gives the bound. For the last claim take σ⁴ = η/log D. ∎
So the failure in Proposition 2 comes from coherent signs, not from the sizes |Ê(r)|. In Proposition 1 only one dimension is bad, which is harmless.

## What this means for the ideas of the brief
- **(2)** The light part cannot be dropped: in Proposition 2 ALL frequencies are light, and the level on unboundedly many dimensions is sin(πm)/π = m(1−π²m²/6+…), close to the critical level m for small m. A reduction to sets E with few heavy frequencies is therefore not available. These are examples in 𝔽_p³ (torsion, p → ∞); in ℤ only the level min{m,1−m}/150 is known. They are NOT counterexamples to the main question, since sin(πm)/π < m.
- A statement that agrees with all examples [conjecture, not proved]: for E with sup_{r≠0}|Ê(r)| → 0 only boundedly many singular values exceed (1−δ(m,R))m. This is the main question for light E, not a smaller question.
- **(1)** Yes, both can happen at once: V_c and U_c have sixth moments ≥ c·p (|α_c| = p^{1/2} on a set of density p^{-2}), and all p² differences V_c−U_c are popular. So the dichotomy leads to the quadratic type and does not end there. Separated classes are settled by Corollary 17; dense classes are open.
- **(3)** α_c, β_c in Proposition 2 are the chirps; they reach the level sin(πm)/π and not m.
