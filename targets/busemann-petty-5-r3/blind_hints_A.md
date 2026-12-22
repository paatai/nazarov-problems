Curated by Paata Ivanisvili

# Hints for a reader who is stuck (target busemann-petty-5-r3); no proofs

**B1.** Integrate |K∩u^⊥| against S_K in the position in which S_K is isotropic; replace the section by the projection; bound the double integral of |⟨u,v⟩| by a polynomial of degree 4 in ⟨u,v⟩ that touches |t| at t = 1/√(n+2) and at t = 1 (linear programming bound; equiangular lines, in ℝ³ the six axes of the icosahedron).
**B2.** The case of equality forces a polytope. **B3.** For a solution the density at 0 of ⟨x,u⟩/h_K(u), x uniform in K, is C/|K| for every u, and its square root is concave; compare with the two extremal profiles and get bounds for h_K(u)²/∫_K⟨x,u⟩²dx; use B2.
**A.** Isotropic position. Y = ρ_K², X = the mean of Y over great circles = C/(πh_K). Three steps: (1) at almost every direction ⟨∇h_K,∇ρ_K⟩ ≥ ρ_K(h_K−ρ_K) ≥ 0 (take the point of K with normal w and the normal at ρ_K(w)w); so the gradients of X and Y have a nonpositive scalar product in the mean. (2) The multipliers of the mean over great circles are −1/2, 3/8, −5/16, …; together with (1), and since isotropy makes the part of degree 2 of Y small, ∫|∇X|² ≤ 0.1242∫|∇Y|². (3) |∇ρ_K| = ρ_K tan α and |∇h_K| = h_K tan α, α the angle between a point and its normal; change the variable from the radial direction to the normal, the Jacobian contains f_K.
**C.** Compactness in isotropic position (B3); a sequence of solutions with rotations of growing order converges to a body of revolution; local theorem.
**D1.** Planar Blaschke–Santaló inequality for K∩u^⊥; self-adjointness of the spherical Radon transform. **D2.** From D1. **D3.** From the first inequalities in B1 and C ≥ ¾|K|.
