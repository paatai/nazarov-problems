Curated by Paata Ivanisvili

# Blind statements Q: the largest level sets for the Bernstein classes of an arbitrary sequence of degrees

Notation. 𝕋 = ℝ/2πℤ, supremum norm; 𝒯_n: trigonometric polynomials of degree ≤ n; E_n(f) = dist(f, 𝒯_n); |·| is the length. Let 0 < β ≤ 1, n₁ ≥ 480, βn₁ ≥ 5, n_{j+1} ≥ 2n_j, R_j = n_{j+1}/n_j. 𝓕 is the set of all real f ∈ C(𝕋) with ‖f‖ = 1 and E_n(f) ≤ e^{−βn_j} for all n ≥ n_j and all j ≥ 1. M_j is the supremum of |{|f| ≤ e^{−βn_j}}| over f ∈ 𝓕, and a_j = log(1/M_j).

You may use without proof: Theorem 1 and Theorem 4 of the sheet `problems/N148-*/problem.tex` (statements only), and (S1): in Theorem 4 also log(1/m′) ≥ cβ·min(n′/n, 1/m). Do not read "What remains" of the sheet.

**Q1 (examples for every sequence).** There is an explicit recursion that gives numbers ρ_j > 0 with M_j ≥ 2ρ_j for all j and all sequences (n_j) as above, such that b_j = log(1/ρ_j) satisfies for every j one of: b_{j+1} ≤ R_j b_j, or b_{j+1} ≤ b_j + C + Cβe^{b_j}; the second one is used only if R_j ≥ cβ/ρ_j. (Find the functions and the recursion; other absolute constants are as good.)

**Q2 (bounds from the other side).** There is an absolute c > 0 such that: if M_j ≤ cβ² and R_j ≥ 8, then a_{j+1} ≥ cβR_j a_j for R_j ≤ e^{a_j/2}, and a_{j+1} ≥ cβ·min(R_j, e^{a_j}) in all cases.

**Q3 (moderate gaps).** If n_{j+1} ≤ n_j^K for all j with a fixed K, then log(1/M_j) = n_j^{1+o(1)} as j → ∞.

**Q4 (consequence).** So the recursion for M_j is known at each step up to a factor that depends on β only, except in the window e^{a_j/2} ≤ R_j ≤ Ce^{a_j}, where it is known up to a factor of order log R_j. Is this a correct summary of Q1 and Q2?
