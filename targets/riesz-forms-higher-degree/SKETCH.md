Curated by Paata Ivanisvili

# Sketch: forms of higher degree, growth condition, mixed forms (N037, N041, N045, N050, N056)

22 December 2026. What was tried, what survives. Proofs are in `constructor_A.md`.

1. **Add positivity of the measure to three-point identities (N ≥ 0).** Fails. A dual certificate can be made non-negative by adding V_3^{−(d−s)}, the three-point function of an "s-plane"; it dominates all monomials of the certificates and has no force and constant density.
2. **Add the growth condition, weights, squares of mixed degree.** Fails for three points, by the same object: it is a pseudo-random measure of degree three. (Theorem 1.)
3. **Forms with more points, for the Wolff energy.** Fails for k < s+2: the k-point functions vol^{−(d−s)} have constant density and no force. (Theorem 2.) So five points can only help for s ≤ 3 in this direct way.
4. **Forms with more points, for the density oscillation.** Open. We have neither a proof nor a dual object. A dual object needs positivity for two base points.
5. **Give away the radial part completely.** Idea: allow an arbitrary quadratic error in the density profile. Search for certificates with zero l = 0 part: none on finer and finer grids; they cannot exist (leading singularity with mean zero and non-negative Fourier transform). This is no gain: with arbitrary errors in the density everything is trivially bounded by the Wolff energy.
6. **Near-maximal density, stopping, compactness.** Survives and gives Theorem 4: for non-integer s the Wolff energy is controlled by the density oscillation alone. The Riesz transform is not needed for this step. So the conjecture is reduced to one implication: bounded Riesz transform ⟹ Carleson condition for the density oscillation.
7. **Ascent (s_0,d_0) → (s_0+j,d_0+j).** Fails for three-point kernels in the range of Theorem 1. The dual object ascends: products with j-planes (also for real j > 1).
8. **Another method.** The solution of the AD-regular case of N046 (blow-up and energy of the heights over a plane) works for all pairs, but it needs a flat ball to start with. Without lower regularity: if at almost every point one tangent measure is flat (or AD-regular), the flatness estimate there uses only upper regularity, so one can hope to prove that E is rectifiable; the missing step is a square-summable control of the slow decrease of the density along the scales. Not done here; a possible separate target for N050 and all pairs (n,d).
