Curated by Paata Ivanisvili

# Hints, level 2 (target volume-product-intersection-body, constructor A)

For a blind reader who is stuck after an honest attempt from `blind_statements_A.md`. Main ideas and the order of the lemmas; no proofs. Written 22 December 2026, 10:35 PT. If you use a hint, say so in your report.

## Part 1 (Problem 8 in ℝ³)

**Main idea.** For a solution the surface area measure is known, so one can test it with *any* function. Testing with constants and with h_K gives S(K) and 3|K|. Statement 1.1 comes from these two numbers. It holds for all linear images of K at once, so one is free to choose the position; in isotropic position the inequality can be shown to go the other way. After taking logarithms, 1.2 compares an *isoperimetric deficit* (an energy of the radial function ρ) with a *Jensen gap* of A_K (a variance of A_K, and A_K is an average of ρ² over great circles). On spherical harmonics of degree ≥ 4 the energy wins by a large factor; isotropy removes the degree 2.

**Order of the steps.**

1. (1.1) Hölder's inequality for ∫A_K³, with h_K inserted, and one classical inequality for |K°|.
2. Check that the hypothesis of 1.3 is invariant under GL(3); so 1.1 and 1.2 give 1.3.
3. (1.2) Normalize the mean of ρ² over S² to 1. Write S(K)/4π as a mean of ρ² sec α, where α is the angle between the radius and the normal. Argue by contradiction: assume that 1.2 fails or is an equality, and show ρ = 1.
4. One-dimensional lemma for the density of ⟨x,u⟩, x uniform in K: it is even and its square root is concave. Compare with two extremal profiles. This gives two-sided bounds for h_K(u) and for A_K(u) in terms of the second moment, which does not depend on u.
5. Consequence: ρ lies between two explicit constants times λ^{1/2}, where λ is a quotient of two moments of ρ; bounds for λ, for the mean of (ρ−1)², and for t = A_K/π − 1. Isotropy also says that a certain power of ρ has no harmonic part of degree 2. Which power?
6. Lower bound for the isoperimetric side: find a function ω with |∇ω(ρ)|² ≤ ρ²(sec α − 1) pointwise (use that sec α is at most ρ divided by the smallest value of h_K), then use the spectral gap on even functions. The part of degree 2 of ω(ρ) does not change if a multiple of the power from step 5 is subtracted.
7. Upper bound for the other side: expand the Jensen gap in t, with a constant that uses the upper bound for t; then use the eigenvalues of the averaging over great circles, again with the same subtraction for degree 2.
8. Everything is now of the form "mean of (ρ−1)² times an explicit function of ρ and of one parameter". Compare the two explicit functions on the range of ρ by a table (monotone bounds on about a dozen intervals). The logarithm of S(K)/4π is replaced by a linear function after a first crude bound.

## Part 2 (volume product and intersection body near ellipsoids)

**Main idea.** Put φ = log ρ_K, ψ = log h_K on the sphere, and e(K) = mean of ψ − φ ≥ 0. Near the ball 𝒟(K) is n·e(K) minus (n²/2) times the two variances, up to a factor 1+o(1). So 2.1 is a comparison of e(IK) with e(K), at the level of the energy ½‖∇φ‖². Argue by contradiction and compactness: take K_j → ball violating 2.1, normalize by ‖∇φ_j‖ and pass to a weak limit f in H¹.

**Order of the steps.**

1. Elementary facts for a body that is ε-close to the unit ball: the angle between radius and normal is O(ε^{1/2}); log ρ_K is Lipschitz and one-sidedly semiconcave along great circles; radial projections are bi-Lipschitz.
2. Lower bound e(K) ≥ c_n‖∇φ_K‖², with some c_n > 0. (Evaluate ψ − φ at a direction between the radius and the normal; use monotonicity of the normal map for the change of variables.)
3. Upper bound for e(L) by ½ of an average of |∇φ_L|² along the arcs from the normal to the radius. The end of the arc must be treated separately, with the semiconcavity.
4. The averaging operator over great subspheres: eigenvalues, the bound 3/(n+1) for degrees ≥ 4 after multiplication by n−1, and compactness on even functions in H¹ (this is where n ≥ 3 enters).
5. The position: a linear image for which φ has mean 0 and no part of degree 2, and which is still close to the ball. (Minimize a functional on SL(n).)
6. In the limit: log ρ of the (normalized) intersection bodies converges *strongly* in H¹ after division by ‖∇φ_j‖; with step 3 this gives limsup of e(IK_j)/‖∇φ_j‖². For K_j itself only weak convergence is available, and one needs a liminf (test with maps exp(r_j∇g), g smooth).
7. Two cases: f ≠ 0 (compare the quadratic forms degree by degree) and f = 0 (here step 2 is needed).
8. Sharpness: log ρ = t·(harmonic of degree 4), t → 0.
9. (2.2) The quotient |IK||(IK)°|/(|K||K°|) is at most (C₂/C₁)ⁿ: in case (i) by inclusions, in case (ii) by Hölder's inequality and Minkowski's first inequality with the test body (IK)°.
10. (2.3), (2.4) Compactness modulo linear maps (John's theorem), and the invariance of 𝒟.
