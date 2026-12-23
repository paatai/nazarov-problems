Curated by Paata Ivanisvili

# Statements for a blind reconstruction: target volume-product-intersection-body (N113, N112)

Definitions, hypotheses and conclusions only. Do not read `constructor_*`, `SKETCH.md` or `code_A/` of this target.

## Part 1 (Problem 8 in ℝ³)

Notation. |·| is the volume in the respective dimension. A body is an origin-symmetric convex body K ⊂ ℝ³ (compact, convex, K = −K, nonempty interior). du is the Lebesgue measure on the unit sphere S² (total mass 4π). For u ∈ S², A_K(u) = |K∩u^⊥| is the area of the central section orthogonal to u. S_K is the surface area measure of K, a Borel measure on S²; S(K) = S_K(S²) is the surface area. K is in isotropic position if ∫_K⟨x,u⟩²dx does not depend on u ∈ S².

**Statement 1.1.** Let K ⊂ ℝ³ be an origin-symmetric convex body and C > 0 a constant such that S_K is absolutely continuous with respect to du with the density C·A_K(u)⁴ (for almost every u). Then

S(K)³·(∫_{S²}A_K³du)⁴ ≤ 144π²·|K|²·(∫_{S²}A_K⁴du)³.

**Statement 1.2.** Let K ⊂ ℝ³ be an origin-symmetric convex body in isotropic position. Then

S(K)³·(∫_{S²}A_K³du)⁴ ≥ 144π²·|K|²·(∫_{S²}A_K⁴du)³,

with equality only if K is a ball.

**Statement 1.3.** Let K ⊂ ℝ³ be an origin-symmetric convex body and C > 0 a constant such that S_K is absolutely continuous with respect to du with the density C·A_K(u)⁴. Then K is an ellipsoid.

A computer-assisted verification of an explicit elementary inequality in one or two real variables is acceptable in the proof of 1.2, if it is made rigorous (interval arithmetic or a table that can be checked by hand).

## Part 2 (the volume product and the intersection body near ellipsoids)

Notation. n ≥ 3, B is the Euclidean unit ball of ℝⁿ, κ_n = |B|. A body is an origin-symmetric convex body K ⊂ ℝⁿ; K° is its polar body, h_K its support function, A_K(u) = |K∩u^⊥| for u ∈ S^{n−1}. The intersection body IK is the star body whose radial function on S^{n−1} is A_K; by Busemann's theorem it is convex. d_BM(K,B) is the infimum of the t ≥ 1 for which there is an ellipsoid 𝓔 centred at 0 with 𝓔 ⊂ K ⊂ t𝓔. Put 𝒟(K) = log(κ_n²/(|K||K°|)). (By the Blaschke–Santaló inequality 𝒟(K) ≥ 0, with equality only for ellipsoids.)

**Statement 2.1.** Let c > (3/(n+1))². There is δ > 0, depending on n and c, such that 𝒟(IK) ≤ c·𝒟(K) for every body K ⊂ ℝⁿ with d_BM(K,B) ≤ 1+δ. For c < (3/(n+1))² and every δ > 0 there is a body K with d_BM(K,B) ≤ 1+δ and 𝒟(IK) > c·𝒟(K).

**Statement 2.2.** Let (3/(n+1))² < c < 1, let δ be as in 2.1, let d_BM(K,B) ≤ 1+δ and 0 < C₁ ≤ C₂. Suppose that (i) C₁ ≤ h_K(u)A_K(u) ≤ C₂ for all u ∈ S^{n−1}, or (ii) the surface area measure of K has a density f_K with respect to the Lebesgue measure of S^{n−1} and C₁A_K^{n+1} ≤ f_K ≤ C₂A_K^{n+1} almost everywhere. Then 𝒟(K) ≤ (n/(1−c))·log(C₂/C₁).

**Statement 2.3.** For every c > (3/(n+1))² there is δ' > 0 such that d_BM(K,B) ≤ 1+δ' implies 𝒟(I^mK) ≤ c^m𝒟(K) for all m ≥ 1.

**Statement 2.4.** For fixed n ≥ 3 the following are equivalent. (a) |IK||(IK)°| ≥ |K||K°| for all bodies K ⊂ ℝⁿ, with equality only for ellipsoids. (b) There is c_n < 1 such that 𝒟(IK) ≤ c_n𝒟(K) for all bodies K ⊂ ℝⁿ.
