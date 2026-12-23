Curated by Paata Ivanisvili

# SKETCH — central-section-perimeters-2 (N115: uniqueness from perimeters of central sections; Gardner, Problem 7.6, uniqueness)

Time of this sketch: 22 December 2026, 03:56 PT. Constructor A. Status: proof plan complete, text being written; numerics done.

**Claim.** The answer is NO. There are two different origin-symmetric convex bodies K_1, K_2 in R^3, with C^infty boundaries of positive
curvature, such that per(K_1 ∩ u^⊥) = per(K_2 ∩ u^⊥) for every u in S^2. One can take K_2 = a rotation of K_1 about an axis; one can also take
K_1 to be a body of revolution and K_2 not.

**Idea (bifurcation, not a local construction).**
1. For a gauge function Γ, the linearization of per at Γ is −T_Γ, T_Γ g(u) = ∫_{S^2∩u^⊥} ω_Γ g with a positive smooth weight: an elliptic operator of
   the type of the Funk transform, Fredholm of index 0 on even functions, and block diagonal in the Fourier modes cos jχ if the body is of revolution.
2. If the "sign of the determinant" of one block changes along a path of bodies of revolution, then the nonlinear equation
   per(Γ+g) = per(Γ−g) has small nonzero solutions near some body of the path (Lyapunov–Schmidt + Nash–Moser + Brouwer degree). Only a change of
   sign is needed.
3. The change of sign happens in the mode cos 4χ for long bodies: a cylinder of length 2c with hemispherical ends, whose side is perturbed by
   c^{-2} times a concave profile with second derivative −ψ near the equator. As c → ∞ the mode-4 equation on the infinite cylinder has a
   2-dimensional space of decaying solutions a(z); regularity at the pole gives two conditions (moment conditions of the Radon transform, exact for
   spherical ends), which in the limit read ∫ a dz = 0 and ∫ ψ a dz = 0. Let A_* be the solution with ∫ A_* = 0. It changes sign, so ∫ ψ A_* can be
   given both signs with ψ ≥ 0. Hence the determinant changes sign.

**Numerical confirmation.** Smoothed double cones: the lowest eigenvalue of the mode-4 block changes sign (for the aspect ratio 3 at the
smoothing parameter a_0 = 0.15542059, the same for truncations 60, 90, 130), and a Newton iteration gives a pair K_1 (revolution), K_2 with
fourfold symmetry, distance 3.2e-3, perimeters equal to 4e-9 (the first-order pair: 3e-4), modes 4, 8, 12, 16, 20 of sizes 3e-3, 9e-5, 6e-6, 6e-7, 7e-8.

**Weakest step to be checked first.** The uniform a priori bound for the mode-4 equation on the long side, and the bifurcation theorem in C^infty.
