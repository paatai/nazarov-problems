Curated by Paata Ivanisvili

# Blind statements for `constructor_A4.md` (statements only; for a blind reconstruction)

**Notation.** S = S^{n−1}, σ the uniform probability measure on S, E the mean over S. K ⊂ ℝⁿ is an origin-symmetric convex body, h_K and ρ_K are its support function and radial function on S. K *solves Problem 5* if h_K(u)·|K∩u^⊥|_{n−1} does not depend on u ∈ S (ellipsoids do). B is the unit ball, d_BM(K,B) = min{λ ≥ 1: B ⊂ TK ⊂ λB for some T ∈ GL(n)}.

**Theorem 6.** Let n ≥ 3 and let K ⊂ ℝⁿ solve Problem 5.
(a) Assume that E[ρ_K(w)^{n−1}w⊗w] is a multiple of the identity and that max ρ_K/min ρ_K ≤ R_n, where
 R_3 = 1.0036, R_4 = 1.0185, R_5 = 1.0335, R_6 = 1.044, R_n = (1+n²/140)^{1/(n−1)} for n ≥ 7.
Then K is a ball.
(b) Assume that d_BM(K,B) ≤ 1+ε_n, where ε_3 = 0.0013, ε_4 = 0.0062, ε_5 = 0.0099, ε_6 = 0.0116, ε_n = 3/(5n²) for n ≥ 7. Then K is an ellipsoid. In particular d_BM(K,B) ≤ 1+1/(90n²) is enough for every n ≥ 3.

**Lemma 9** (used for (b)). Let n ≥ 3, τ₀ ≥ 0, x₀ > 0 and 1−e^{−2x₀} > (2(n+2)/(π(n−1)))·(e^{(n−1)τ₀}−1). Let K₀ be an origin-symmetric convex body with max ρ_{K₀}/min ρ_{K₀} ≤ e^{τ₀}. Then there is T ∈ SL(n) such that K = TK₀ satisfies: E[ρ_K^{n−1}w⊗w] is a multiple of the identity, and max ρ_K/min ρ_K ≤ e^{τ₀+x₀}.

A reconstruction with other explicit numbers (of any size, but written out) would also confirm the method; the numbers above can then be checked with the criterion in `blind_hints_A4.md`.
