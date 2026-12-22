Curated by Paata Ivanisvili

# Hints A3 (level 2) for `blind_statements_A3.md` (Theorem 10)

Written by the constructor. Main idea and order of the lemmas only, no proofs. Read the hints one after the other, and only as far as you need them. Please note in your report which numbers you read, and at what time.

Notation: o = 0, R = 1, n = d−1, γ = c_d, h = (d+1)γ/d, ε = d(1−h), P a finite set of points of K on the unit sphere with 0 ∈ conv P, v a unit vector, y_v = ⟨y,v⟩, y_h = y−y_v v.

1. *What to prove.* ∫_K(⟨x,v⟩−γ)dx < 0 for **every** unit vector v, not only for the direction of g. If K has a point y with ⟨y,v⟩ ≤ −ε, the elementary inequality (d+1)⟨g,v⟩ ≤ d·h_K(v)+⟨y,v⟩ is enough. In polar coordinates only the directions u with ⟨u,v⟩ > h can give a positive contribution.

2. *The constant.* With n = d−1 and cos a₀ = h, the equation of c_d is equivalent to nd∫₀^{a₀}cos^{d−2}a (cos a−h)da = h^d.

3. *Main idea.* Cut K into finitely many convex pieces K_j, one for each of certain contact points p_j ∈ P, such that 0, p_j ∈ K_j, and prove the inequality of hint 1 for each piece separately. In a piece use half-planes bounded by the line Rp_j. This gives a planar inequality with the weight y^{d−2} and only **one** contact point.

4. *How to choose the points and the pieces.* Use the indefinite form 𝔹(y,y') = ⟨y_h,y'_h⟩−ρ y_v y'_v with a number ρ = ρ(d) > 0 (hint 8), and the cone {y_v ≤ 0, |y_h|² ≤ ρy_v²}. Let x be the point of conv P in this cone for which −𝔹(x,x) is largest, and write x as a convex combination of points p_j ∈ P. Look at a_j = p_j−x and at the cones 𝒞_j = {u: 𝔹(n_j,u) ≥ 𝔹(n_i,u) for all i}, n_j = a_j/𝔹(a_j,a_j)^{1/2}. If conv P does not meet the interior of the cone, separate the two sets and take a_j = p_j.

5. *Lemma on the pieces.* (i) p_j ∈ 𝒞_j. (ii) If u ∈ 𝒞_j, |u| = 1 and ⟨u,v⟩ ≥ h, then 𝔹(p_j,u) ≥ 0. For (ii) one needs 1/h²−1 < ρ. (The case in which the separating vector of hint 4 is a null vector of 𝔹 needs a little care.)

6. *Planar lemma, extremal sets.* M is a convex set in the upper half of the unit disc, M∩{y = 0} = [0,1]×{0}, ℓ(x,y) = sx+τy with s = ⟨p_j,v⟩, and (ii) restricts the directions in which M can reach the height h. Compare M with the part of the half disc between two supporting rays, one from 0 and one from (1,0), of the set M∩{ℓ ≥ γ}. The extremal sets are bounded by [0,1]×{0}, a chord from (1,0) and an arc.

7. *Reduction to one variable.* The value of an extremal set is monotone in τ if the condition from (ii) is moved along with τ; so τ = √(1−s²) is the worst case. The best end point of the arc is explicit. What remains is one function 𝔈(s) of the height s of the contact point, on an interval around 0.

8. *The number ρ.* 𝔈(0) = 0 is the equation of c_d. For s of both signs near 0 the inequality can hold only if 𝔈'(0) = 0, and this determines ρ:
 1+ρ = (1/n − hⁿ(1−√(1−h²))/d)/(1−h). (d = 3: ρ = 1.04317…; d = 10: ρ = 0.51376….)

9. *The sign of 𝔈.* 𝔈''(s) < 0 near 0, and 𝔈 < 0 elsewhere. The constructor verifies this in ball arithmetic, for each d < 1000 separately. For large d use tan ψ = r₀x with r₀ = √(1/h²−1) as the variable: then the dimension enters only through the bounded parameters dr₀²/2, r₀² and 1/(d−2), and one computation covers all d ≥ 1000.
