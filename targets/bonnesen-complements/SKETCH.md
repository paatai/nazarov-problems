Curated by Paata Ivanisvili

# SKETCH: complements to the counterexample for N109

Started 02:10 PT, 22 December 2026. **Main problem: the stronger version of N109** (can one have equal central sections in addition when d is odd?), and the question how
sharp the counterexample of `targets/constant-sections-projections` is.

## Ideas and what came out

1. *Stronger version by the same mechanism (critical latitude, Nash–Moser).* **Fails.** Central sections and projections are both local conditions for bodies of revolution (radial function to the power d-1 at opposite
   points; radius of the parallel to the power d-1 at opposite normals). At second order at the ball they force a'b' = 0, where a, b are the difference and the sum of the odd parts. Maximal sections then
   give (mean a')(mean b') = 0. In odd dimensions this is impossible for smooth a, b different from zero (analytic continuation of Abel integrals). So near the ball no counterexample to the stronger version
   can be found among bodies of revolution whose differences are not wildly oscillating. **Result: Theorem 4.**
2. *Real-analytic pairs.* The expansion of M_K for hyperplanes nearly orthogonal to the axis determines the Taylor series of the support function at the equator, up to reflection and translation. So
   real-analytic bodies of revolution are determined by M_K and P_K. **Result: Theorem 3** (the smoothness class C-infinity in the counterexample is sharp).
3. *Other dimensions of sections and projections.* For bodies of revolution the k-dimensional problem in R^d is the hyperplane problem in R^{k+1} with the same meridian. **Result: Theorems 1, 2.**
4. *Stronger version with less symmetry in odd d >= 5* (bodies over a two-dimensional base with SO(d-2)-symmetry, where the kernels have integer exponents). **Fails near the ball:** for every direction in the base the two
   perturbation zones are seen partially by a common hyperplane, and in odd dimension C_u has odd dimension, so balanced perturbations with local support do not exist.
5. *The same mechanism for N112, N114, N115.* Does not apply: for origin-symmetric bodies the two ends of a central section have antipodal normals (T = identity). For bodies of revolution these
   problems have positive answers (sheets of N112–N115).
6. *N110.* See the last section of `constructor_A.md`.
