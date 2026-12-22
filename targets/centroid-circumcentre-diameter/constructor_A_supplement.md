Curated by Paata Ivanisvili

# N121, the diameter in dimension three: supplement to constructor_A.md

22 December 2026, 13:05 PT. `constructor_A.md` (md5 bdc951b2437c5c40af7e0ec666cbd58f) is unchanged; its notation is used.

## S1. The planar inequality at κ = 0 without the sheet

Section 5 of the report quotes one result of the project: M̂(0,ϑ) ≤ c_3 for 0 ≤ ϑ ≤ π/2 (Theorem `t:anti` of the sheet, for d = 3). Here is a proof from Lemma 3 alone. So **Theorem 1 does not depend on earlier results of the project**, except for the bodies that show that the constant is sharp. For d = 3 this is also a new short proof of Theorem `t:anti`.

* *ϑ ≥ 1°.* The nodes (0,ϑ_i), i ≥ 1, of the table are certified without the quoted inequality. By (5.1), M̂(0,ϑ) ≤ max{U_i,U_{i+1}}/cos(0.5°) ≤ 0.5970712 < c_3 for ϑ_i ≤ ϑ ≤ ϑ_{i+1}, 1 ≤ i ≤ 89.
* *0 ≤ ϑ ≤ 1°.* Let κ = 0, g_0 = c_3, and let W(ϑ) be the number V of Lemma 3. Here φ_1 = ϑ−arccos((4c_3+sin ϑ)/3) and φ_2 = ϑ+arccos((4c_3−sin ϑ)/3) are smooth functions with values in (−π/2,π/2). W(0) = 0: for ϑ = 0 the extremal set is symmetric, cos φ_2 = 4c_3/3 = cos θ_0, and V is a multiple of 3(θ_0−sin θ_0cos θ_0)−cos³θ_0 = 0. W is even, because the reflection σ → −σ changes ϑ into −ϑ and exchanges the two end points; so W'(0) = 0. The program `code_A/planar_zero.py` computes the Taylor coefficient ½W''(ϑ) with ball coefficients on 40 intervals that cover [0,1°]; it is < −0.06 on all of them (−0.0691 at ϑ = 0). So W ≤ 0, and Lemma 3 gives M̂(0,ϑ) ≤ c_3. ∎

Output: `code_A/planar_zero_output.txt`.

## S2. Soundness test of the covering program

`code_A/soundness_check.py` compares the bounds that `cover.cpp` computes for a box with values at a random point of the box that are computed in another way (vectors in R³, the planar maximum by bisection, integrals on a fine grid). For 220 boxes of half-width up to 0.01 (643 chords, 459 comparisons of N): the bound for P was never below P, the bound for N never above N, and no window W was missed. The bound for N is on average 0.75 of the true value. This is evidence for the code, not a part of the proof.

## S3. Dimension four: numbers and leads (nothing is claimed)

Let Δ_4 be the best constant in |g−o| ≤ Δ_4·diam K for K ⊂ R⁴. Known: c_4/2 = 0.34482… ≤ Δ_4 < c_4√(2/5) = 0.4362 (from |g−o| < c_4R and Jung's theorem).

1. *Three contact points.* Let 0 be in the triangle T = conv{p_1,p_2,p_3}, E = span T, and let K ⊂ R^d contain T. For a unit vector ζ ⊥ E let K^ζ = {(ξ,z) ∈ E×[0,∞): ξ+zζ ∈ K}. In polar coordinates in E^⊥
 ∫_K(⟨x,v⟩−γ)dx = ∫dζ∫_{K^ζ}(⟨ξ,v⟩+z⟨ζ,v⟩−γ)z^{d−3}dξdz.
So for three contact points the problem in R^d is a problem for *three-dimensional* bodies Q ⊃ T in a half ball with the weight z^{d−3}. The method of the report works for this problem, with the weight r^{d−2} in the half-planes and the exponent 1/(d−1) in Ball's theorem.
2. *How much room there is* (numerical, all numbers divided by D). Regular triangle, v ⊥ E, d = 4: best body found 0.3432; needed 0.34482; if all half-planes bounded by the axis Rv are maximised independently, one gets the upper bound 0.3467. So this simplest bound just fails, and one relation between neighbouring half-planes is needed. For other triangles and all directions v there is more room (`code_A/dimension_four_tilt.py`, `code_A/dimension_four.py`: quotients by c_4/2 below 0.985 as soon as the longest side is > 1.75, and about 0.92 for β = 0.3).
3. *Four contact points* have to be considered for d = 4 as well: the point −av of Section 3 lies in a face of dimension ≤ 3.
4. For d = 4 nothing in the numerics speaks against Δ_4 = c_4/2. A proof needs an exact treatment of the regular triangle with v ⊥ E and of its neighbourhood; the other configurations should be accessible to the method of the report.
