Curated by Paata Ivanisvili

# SKETCH: Bonnesen's uniqueness question in odd dimensions (N109), with a look at N110

Started 00:55 PT, 22 December 2026, after N118 was blocked (see `targets/busemann-k-intersection-2/NOTE.md`).

**Main problem of this folder: N109.** Do there exist non-congruent convex bodies K_1, K_2 in R^d, d odd (first d = 3), with
M_{K_1} = M_{K_2} (maximal sections) and P_{K_1} = P_{K_2} (projections)? Earlier record: uniqueness at second order for spherical
polynomials; "smallest missing step": the bilinear form B has no zero divisors on smooth odd functions (Lemma U).

Direction tried here: the opposite one. Lemma U is false, and its failure is the seed of a counterexample.

## Ideas

1. **Zero divisors of B among zonal functions.** For a = a(y), b = b(y) odd, y = <theta,e>, A = a', H = b' (even),
   B(a,b) = 0 means Cov(A(rho X), H(rho X)) = 0 for 0 < rho < 1 (X arcsine for d = 3). For given A this is a homogeneous Volterra
   equation of the third kind for H; its principal coefficient is delta(rho) = A(rho) - mean of A over the circle. If delta has a double
   zero at rho_0 in (0,1) and the sign of (mean A)'(rho_0) agrees with that of delta'', the equation has a singular point of irregular type and a
   non-trivial solution H, C-infinity, supported in {|y| >= rho_0} and flat at rho_0. So a can even be a polynomial (degree 9) and Lemma U'
   (one polynomial factor) fails too. **Survives**; checked numerically to 13 digits.
2. **From second order to exact pairs.** For bodies of revolution the condition P_{K_1} = P_{K_2} is local and can be solved in closed form
   (r^{d-1}(y) + r^{d-1}(-y) is preserved, r = radius of the parallel with normal latitude y). Remaining: one scalar equation for one function,
   M_{K(zeta)} = M_{K_1}. Its linearization is a functional equation E(T(z)) = nu(z) E(z) + (Volterra term), where T compares the
   normal latitudes at the two ends of the maximal section. T(z) = z + eps X(z)+..., and the double zero of delta becomes a parabolic fixed point of T with
   nu > 1 there. The pole is the other fixed point (T' < 1, nu = 1). Both ends are favourable: the linearized equation is solvable with a
   one-dimensional kernel. **Survives.**
3. **Loss of derivatives.** The maximal plane and the normal latitudes depend on the unknown body, so the nonlinear equation is quasi-linear. Plan:
   Nash-Moser (inverse function theorem in tame Frechet spaces); the linear problem has a maximum principle when rho_0 is close to 1, which gives all bounds.
4. *Causal construction (as in the construction of bodies with constant maximal sections), starting from the critical latitude and marching to the pole.*
   **Fails** as stated: it leaves a log-periodic oscillation at the pole. The solution has to be built from the pole backwards.
5. *Pair swapping / moment matching (the even-dimensional method).* **Fails** in odd dimension (half-integer exponent), as recorded earlier.
6. *N110 (M and P both constant).* No body of revolution can work (mirror symmetry forces M = P at horizontal directions), so the zonal mechanism does not
   apply. Left aside.

## Plan

Theorem: for every d >= 3 there are C-infinity convex bodies of revolution, arbitrarily close to the unit ball, with equal M and P and not congruent.
Files: `blind_statements_A.md`, `constructor_A.md`, numerical checks in `code_A/`.
