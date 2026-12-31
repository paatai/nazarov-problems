Curated by Paata Ivanisvili

# Blind statements for constructor_B3.md (N017, Part B3). Prove or refute. Do not open any file in targets/two-weight-all-exponents/ and no report with n017_B3 in its name.

**Setting.** n ≥ 1, N = n+1, σ, w arbitrary locally finite positive Borel measures on ℝⁿ (common point masses allowed). K: {x ≠ y} → (0,∞) with 0 < K(x,y) ≤ C₀|x−y|^{−N} and |D_x^iD_y^jK(x,y)| ≤ C_{ij}K(x,y)|x−y|^{−i−j} for all i, j ≥ 0 (for example K = |x−y|^{−n−1}). k(x,y) = (x₁−y₁)K(x,y), Tf(x) = ∫k(x,y)f(y)dσ(y), T*g(y) = ∫k(x,y)g(x)dw(x). Cubes R have sides parallel to the axes.

**S1 (main statement).** Let K = |x−y|^{−n−1}, k_{a,b}(x,y) = χ(|x−y|/a)χ(b/|x−y|)k(x,y) with a smooth nondecreasing χ, χ = 0 on [0,1], χ = 1 on [2,∞), and T_{a,b} the corresponding operators (truncations of the first Riesz transform). Suppose that for all 0 < a < b, all cubes R and all q(x) = α+βx₁, α, β ∈ ℂ,
 ‖T_{a,b}(1_Rq)‖_{L²(w)} ≤ C₁‖1_Rq‖_{L²(σ)}, ‖T*_{a,b}(1_Rq)‖_{L²(σ)} ≤ C₁‖1_Rq‖_{L²(w)}.
Then ‖T_{a,b}‖_{L²(σ)→L²(w)} ≤ C(n)C₁ for all a, b.

**S2 (the estimate behind it).** Let K be as in the setting, bounded, with K(x,y) = O(|x−y|^{−A}) at infinity, A large. Let 𝒜² = sup_R∫_R∫(x₁−y₁)²(ℓ(R)+|y−c_R|)^{−2N}dσ(y)dw(x)+sup_R∫_R∫(x₁−y₁)²(ℓ(R)+|x−c_R|)^{−2N}dw(x)dσ(y), and let 𝒯, 𝒯* be the best constants in the two tests of S1 for this T. Then ‖T‖ ≤ C(𝒜+𝒯+𝒯*), C depends only on n and the constants of K.
