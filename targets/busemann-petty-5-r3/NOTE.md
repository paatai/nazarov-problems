Curated by Paata Ivanisvili

# N112, n = 3: why the proof is not complete, and which inequality is missing

22 December 2026 (PT). Problem 5 in ℝ³ stays OPEN. Proved partial results: `constructor_A.md`. Everything in Sections 2–4 marked [num] is floating point.

**Notation.** φ = log ρ, ψ = log h, a = log A_K, H = ψ+a (constant for a solution); t = tan α, α the angle between a boundary point and its normal; E_u, E_w means over normals and over radial directions. D_ψ = E_ut² = E|∇ψ|², D_φ = E_wt² = E|∇φ|². m_k = 2P_k(0) = −1, 3/4, −5/8, 35/64, … (k = 2, 4, 6, 8, …). Linear approximation of the equation: ψ_k = −m_kφ_k.

## 1. Where the obstruction lies
There are bodies that solve the equation up to 17 % in L²: icosahedral symmetry, R/r = 1.10, 98.7 % of φ in degree 6, on the boundary of convexity [num]; the ball with 12 caps of 28° is similar (20 %). Every inequality of zero order in φ, ψ (volume products, C ≥ ¾|K|, S_K-averages, L² covariances of ρ² and 1/h) has only this margin. For gradients the same bodies are far from solutions: E|∇H|² ≥ 0.30·D_ψ for all 50 tested bodies [num].

    10|## 2. What a solution satisfies on the level of gradients
(1) Spectral: D_φ = Σm_k^{−2}k(k+1)‖ψ_k‖², and with ⟨∇h,∇ρ⟩ ≥ 0: D_φ ≥ 2.13·D_ψ (exact version: `constructor_A.md`, 3.2; with ⟨∇ψ,∇φ⟩ ≥ 1−ρ/h and (2) even 2.36). The parts of degree 4, 8, 12, … are dominated by those of degree 6, 10, 14, ….
(2) For every convex body E log(h/ρ) = E_u[(sec α−1)−(1−cos α)∂_nt], ∂_n the derivative along ∇ψ/|∇ψ|; near the ball this is ¼(D_ψ+D_φ).
(3) For every convex body D_φ = E_u[2(sec α−1)−2t²cos α·∂_nt], and convexity says ∂_nt ≥ −(1+t²). So **D_φ ≤ 2E_u[(sec α−1)+t²sec α]**, that is D_φ ≤ 3D_ψ(1+O(max t²)); equality in the limit of small caps cut off from a ball. [Proof: write the area forms dσ_w, dσ_u in the moving frame (normal u, direction of ∇ψ); the terms with dα are exact. Checked for 7 polytopes, `code_A/check_identities.py`.]
So for a solution D_φ/D_ψ lies between 2.13 and about 3. **No contradiction follows, because both bounds are attained by some convex functions.** By (1), D_φ ≤ 3D_ψ forces at least about half of the energy of ψ into degrees ≤ 6 (or 10), while D_φ/D_ψ > 2 needs edges and cones, i.e. high degrees. This incompatibility is the missing step.

## 3. Candidates for the missing inequality (each one would solve the problem)
- **(B)** For K with (ρ²)₂ = 0: D_φ < Σ_{k≥4}m_k^{−2}k(k+1)‖ψ_k‖². [num] quotient ≥ 1.58 for all tested bodies except the ball with 6 caps of 45° (1.03, R/r = 1.41, impossible for solutions by (B3)).
- **(T)** In the same position E⟨∇ψ,∇H⟩ > 0 unless K is a ball. [num] ≥ 0.25·D_ψ for 60 bodies and in a search with polytopes; for bodies of revolution ≥ 0.37. On great circles v^⊥: E⟨∇ψ,∇H⟩ ≈ 2E_vE_θ[ψ′(θ)²+ψ′(θ)φ′(θ+π/2)], a complete square for planar bodies.
    20|- **(I)** Invariant under GL(3): the mean of log(h_KA_K) for the cone measure of K° is larger than for the cone measure of K, unless K is an ellipsoid. (Equivalently: |K||K°| increases to first order if h_K is moved towards the support function of (IK)° geometrically.) [num] ≥ 0.28 × Santaló deficit. Moreover the mean over K is ≤ log(¾|K|)+0.0007 for all tested bodies, so a proof with an error of about 1 % would combine well with C ≥ ¾|K|.

## 4. Tested and false
- min_xρ_K(x)|K|x^⊥| ≤ ¾|K| (it would finish the proof, because C ≤ ρ_K(x)|K|x^⊥|): icosahedron 0.785.
- "IK ⊂ λK° ⊂ ΠK only for ellipsoids": the regular dodecahedron misses it by 0.65 % only; so the relaxed conditions carry no margin.
- E⟨∇φ,∇H⟩ > 0: −0.07·D_φ for the ball with 12 caps. Gradient energies alone: E_ut²/E_wt² = 1/3 for small caps, no contradiction with the spectral factors 9/16, 25/64.
- Uniform mean of H against (3π²|K|²/(4|K°|))^{1/3}: false for a ball with two small caps (as in the notes of the coordinator). Comparison of h_KA_K at the largest and the smallest value of h: false for a ball with a chain of caps along a great circle.

## 5. Suggestion
Icosahedral symmetry is the critical class and is accessible: only degrees 6, 10, 12, 16, … occur, each of the first ones with a one-dimensional space, and (1), (3) give 2.56 ≤ D_φ/D_ψ ≤ 3(1+small) and at least about 60 % of the energy in degree 6. A computer-assisted proof of (B) with three explicit modes and a bound for the rest should be possible there. For all bodies one needs (B) or (T) with an error below 30 %.
