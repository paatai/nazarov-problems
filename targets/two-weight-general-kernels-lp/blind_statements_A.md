Curated by Paata Ivanisvili

# Statements for a blind reconstruction (n = 1, all p)

**Setting.** σ, w locally finite positive Borel measures on ℝ (common point masses allowed). k: {x ≠ y} → ℂ (or ℝ^m), continuous derivatives in x and in y up to order 2, |D_x^jk|+|D_y^jk| ≤ C₀|x−y|^{−1−j}, j = 0,1,2; k(x,x) := 0. k_{a,b}(x,y) = χ(|x−y|/a)χ(b/|x−y|)k(x,y), χ ∈ C^∞ nondecreasing, 0 on [0,1], 1 on [2,∞). T_{a,b}(fσ)(x) = ∫k_{a,b}(x,y)f(y)dσ(y), T*_{a,b}(gw)(y) = ∫k̄_{a,b}(x,y)g(x)dw(x). For an operator T of this kind 𝒯_p(T) is the least constant with
  ‖(Σ_i|c_i|²1_{I_i}|T(1_{I_i}σ)|²)^{1/2}‖_{L^p(w)} ≤ 𝒯_p‖(Σ_i|c_i|²1_{I_i})^{1/2}‖_{L^p(σ)} (finite families of bounded intervals of positive length),
𝒯*_{p′}(T) the same for T*, with (w,σ,p′) in place of (σ,w,p).

**Fact that may be used (p = 2).** If k satisfies the bounds above, is bounded and has bounded range, then ‖T‖_{L²(σ)→L²(w)} ≤ C(C₀)(𝒜_h+𝒯_2(T)+𝒯*_2(T)), with
  𝒜_h² = sup_Iw(I)∫_{ℝ∖I}dσ(y)/(|I|+|y−c_I|)²+sup_Iσ(I)∫_{ℝ∖I}dw(x)/(|I|+|x−c_I|)². (No lower bound for |k| is assumed.)

**Claim.** Let 1 < p < ∞ and |k(x,y)| ≥ c₀|x−y|^{−1} for x ≠ y. Then
  sup_{a,b}‖T_{a,b}‖_{L^p(σ)→L^p(w)} ≤ C sup_{a,b}(𝒯_p(T_{a,b})+𝒯*_{p′}(T_{a,b})), C = C(p,m,C₀,c₀).

**Rules.** Textbook facts may be used (maximal functions, Hardy's inequality with two measures, Marcinkiewicz-Zygmund, minimax theorems). NOT allowed: the preprints of Li, Sawyer, Shen, (Volberg,) Wick of December 2026, any two-weight T1 theorem for p ≠ 2, and the other files of this folder.
