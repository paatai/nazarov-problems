Curated by Paata Ivanisvili

# Blind reconstruction, target `busemann-petty-5-r3` (N112, Problem 5 of Busemann and Petty in ℝ³): statements only

|·| is the volume in the respective dimension, du the Lebesgue measure on the unit sphere. For an origin-symmetric convex body K ⊂ ℝⁿ (compact, convex, interior points) let h_K be the support function, ρ_K the radial function, S_K the surface area measure on S^{n−1}, K° the polar body, ΠK the projection body (h_{ΠK}(u) = |K|u^⊥|), IK the intersection body (ρ_{IK}(u) = |K∩u^⊥|). A *solution* is an origin-symmetric convex body K ⊂ ℝ³ such that h_K(u)|K∩u^⊥| = C for all u ∈ S², C a constant. All ellipsoids centred at 0 are solutions with C = ¾|K|.

**A.** Let K be a solution such that S_K has a density f_K with respect to du, and let f_K(u)h_K(u)⁴ ≤ (3/2)·(C/π)² for almost all u. Then K is an ellipsoid. (For ellipsoids f_Kh_K⁴ = (C/π)².)
**B1.** For n ≥ 2 and every origin-symmetric convex body K ⊂ ℝⁿ: min_{u∈S^{n−1}}h_K(u)|K∩u^⊥| ≤ ((2+(n−1)√(n+2))/(2(n+1)))·|K|. In ℝ³ the constant is (1+√5)/4.
**B2.** C < ((1+√5)/4)·|K| for every solution K ⊂ ℝ³.
**B3.** For every solution K ⊂ ℝ³ there is an ellipsoid 𝓔 centred at 0 with 𝓔 ⊂ K ⊂ 1.285·𝓔.
**C.** There is a constant N₀ such that for every solution K ⊂ ℝ³ that is not an ellipsoid the group {T ∈ GL(3): TK = K} is finite with at most N₀ elements.
**D1.** For every solution K ⊂ ℝ³: I(K°) ⊂ ΠK° ⊂ (π²/C)K and C²|K°| ≤ π²|K|, with equality in the second statement only for ellipsoids.
**D2.** For every solution whose S_K has a density f_K: ∫f_Kh_K du ≥ (C/π)²∫h_K^{−3}du.
**D3.** For every solution whose surface area measure is isotropic (∫⟨u,v⟩²dS_K(v) does not depend on u ∈ S²): ∬|⟨u,v⟩|dS_K(u)dS_K(v) ≥ ½S_K(S²)², with equality only for ellipsoids.

*You may use:* the classical inequalities of Brunn–Minkowski, Blaschke–Santaló, Busemann; every convex body has a linear image with isotropic S_K; solutions are mapped to solutions by linear maps; no polytope is a solution; C ≥ ¾|K| for every solution K ⊂ ℝ³, with equality only for ellipsoids; if IL = ΠL for an origin-symmetric convex body L ⊂ ℝ³, then L is an ellipsoid; every solution that is a body of revolution is an ellipsoid; there is ε > 0 such that a solution K with (1−ε)B ⊂ K ⊂ (1+ε)B is an ellipsoid (B the unit ball).
Say for each claim: PROVED (with a complete proof), FALSE (with a counterexample) or OPEN. Do not open `constructor_A.md`, `NOTE.md`, `SKETCH.md`, `blind_hints_A.md`, `MAIN_READY.txt` or `code_A/` of this folder. Report: `blind_reconstruction_A.md`.
