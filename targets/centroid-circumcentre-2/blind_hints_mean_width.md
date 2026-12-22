Curated by Paata Ivanisvili

# Blind hints, level 2, for `blind_statements_mean_width.md` (target `centroid-circumcentre-2`, problem N121)

Open this file only if you are stuck, and say so in the report. Notation as in the statements; R = 1, o = 0, g = Gv, p_j the contact points with weights λ_j, τ_j = ⟨p_j,v⟩.

**H1 (large d).** For d ≥ 7 Theorem 1 needs no computer. Prove a stability version of Linhart's inequality whose constants do not depend on d (compare Proposition 6 in `targets/centroid-circumcentre-3/blind_statements_A2.md`), and combine it with the inequality of Minkowski and Radon.

**H2 (centroid).** Use polar coordinates with a centre p ∈ K: x = p+ρ(y−p), where y ∈ ∂K is the end point of the ray and ρ has the density dρ^{d−1} and is independent of y. Every test function F gives an identity for the mean of F over K. The function F(x) = x gives Minkowski–Radon. Use test functions of degree 2 and 3 as well, with p = p_j.

**H3 (Theorem 2 (a)).** Take F(x) = |x−p|² for the lowest contact point p, and squares of linear functions in the directions p_j−v for all j. Choose the weights so that the sum of the squares is at most |x−g|².

**H4 (Theorem 2 (b)).** Use functions F_p that depend linearly on p; then Σλ_jF_{p_j} = 0. Take F_p(x) = ⟨p,xH_1(x)+vH_2(x)⟩ with polynomials H_1, H_2 in ⟨x,v⟩ and |x|². The degrees 2 and 3 are enough. One polynomial inequality for all unit vectors p and all |y| ≤ 1 remains. Find the coefficients with a linear program, round them, and verify the inequality.

**H5 (mean width from below).** K contains the points p_j and q_j = ((d+1)g−p_j)/d. For ⟨u,v⟩ > 0 look for a lower bound of w_K(u) of the form ⟨u,v⟩·Σλ_jφ(⟨p_j,u⟩/⟨v,u⟩). As Σλ_j⟨p_j,u⟩ = 0, it is enough to check an inequality for pairs of one positive and one negative value. After integration over u one has Σλ_jJ(τ_j) with a function J of one variable, and Σλ_jτ_j = 0 allows one to subtract a linear function of τ_j.

**H6 (choice of φ).** Let r = (d+1)G/(d−1). For r close to 1 choose φ so that there is no loss if all p_j are ±v. For larger r choose φ so that equality in the inequality for pairs (α,−β) holds along a curve β = β(α); a piecewise linear curve is enough, and then φ is elementary.

**H7 (end of the proof for d = 4, 5, 6).** Theorem 2 (a) shows that no τ_j is close to −1 if r is not close to 1. Theorem 2 (b) bounds r from above. The rest is an inequality for J in the two variables (τ,r) on a compact set.
