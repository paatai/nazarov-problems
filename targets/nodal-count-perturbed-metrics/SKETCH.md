Curated by Paata Ivanisvili

# Sketch: N092, eigenfunctions of metrics close to the round one (22 December 2026, 03:30 PT)

**Aim.** For potentials the project has: for an open cone of small V most eigenfunctions of −Δ+V have at most δλ nodal domains. The source asks first about *generic metrics* close to the round one. Aim: the same for metrics.

**Why the proof for potentials does not carry over.** There the clusters of eigenvalues stay separated, so an eigenvalue determines n and the level E of the averaged potential, and the limit measure is unique. For a fixed metric g ≠ round the clusters have width ~ ελ^{1/2} and overlap as λ → ∞. About ελ^{1/2} different tori have (nearly) the same energy.

## Ideas

1. **Zoll metrics.** Clusters of bounded width; the proof for potentials should carry over with the averaged invariant of the Zoll metric. Survives, but Zoll metrics are far from generic (closed set of infinite codimension). Not the main line.
2. **Averaging to finite order in ε.** Works for λ ≤ ε^{−K} only, not for fixed g and λ → ∞. Fails as a stand-alone tool; useful as preparation for KAM.
3. **Integrable metrics (revolution, Liouville).** Separable eigenfunctions, but the two waves at a point have equal amplitudes and the nodal lines form a grid. (Remark found on the way: if the two sheets of an invariant torus over an open set have equal densities, then the metric is a Liouville metric there.) A perturbation is needed anyway.
4. **KAM + quasimodes + counting (chosen).** For g = e^{2εf}g₀ with small fixed ε the reduced Hamiltonian on the sphere of oriented geodesics is the mean f̄ over great circles. After averaging, all but a small part of the unit cosphere bundle is filled by invariant tori T with Diophantine frequencies, one pair ±T for each level of f̄. For most lattice points k there is a quasimode u_k on one torus T with quasi-eigenvalue Λ_k and error O(λ^{−1}).
   - *Resonances.* Two quasi-eigenvalues can coincide. Vary the metric in the direction f: dΛ/dt = −2Λ·(mean of f over T), and this mean separates the pairs ±T. So for almost every parameter most Λ_k have distance ≥ λ^{−1/2} from all others (idea of Hassell and Gomes–Hassell).
   - *Part of the phase space without tori.* Nothing is known about eigenfunctions there. Counting helps: the intervals around the isolated Λ_k are disjoint and each contains at least two eigenvalues (u_k and its complex conjugate). Since the tori fill a proportion 1−η of the phase space, Weyl's law leaves room for at most ηN further eigenvalues. So for most k the interval contains exactly two, and both real eigenfunctions are ≈ √2 Re(e^{iθ}u_k).
   - *Real eigenfunctions.* T and −T are different and disjoint; both carry half of the mass. A great circle C_x meets the level curve ±Γ in 4 points for most x, so there are 2 real plane waves at x, with amplitudes ∝ |∂_τ f̄|^{−1/2}, different for f̄ ≈ cos 2(longitude). Then the count of nodal domains is the one for potentials.
5. **All metrics in an open set?** Not reached: for special metrics a positive proportion of the Λ_k may be (nearly) degenerate, and the eigenfunctions could mix several tori (4 or more waves). Expected results: almost every parameter; dense G_δ (Baire).

## Points to be careful about

- KAM for a properly degenerate system: frequencies (1, ε). Use an m-fold covering of the fast angle, m ≈ 1/ε; there the limit system is J₁ − B(J₂), with a twist of size one.
- Measure of the tori, Lipschitz dependence on the torus and on the parameter t: derive them from a KAM theorem for single tori (Salamon 2004) by comparing neighbouring tori in normal coordinates.
- The mean of f over T as a function of T must be bi-Lipschitz on the Cantor set, uniformly.
- Maslov twist: one Fourier integral operator per annulus, fixed for all tori and parameters.

**Status (04:15 PT).** Idea 4 is carried out in constructor_A.md (complete proof). Idea 3 left a remark there (equal densities on an open set force a Liouville metric), not used.
