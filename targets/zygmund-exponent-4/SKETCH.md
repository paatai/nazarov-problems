Curated by Paata Ivanisvili

# SKETCH: zygmund-exponent-4 (N133, the optimal exponent β* in the quantitative Zygmund theorem)

Started 09:00 PT, 22 December 2026; interrupted, resumed 11:00 PT. Main problem: N133 (only problem of the task). Known before: 1 ≤ β* ≤ 2; log C ≤ C R²/μ²; exponent 1 (up to a log) for K arcs with log 2K, for spectra of span N with log 2N, for periodic holes at any number of levels; open: general sets, multi-scale dust with holes at irregular (even random) positions, whether log 2K is needed, whether β* > 1.

Notation: n = ⌊8R/μ⌋.

## Ideas and how they fared

1. **Opposite direction: dust as a test for β* > 1 (idea (2) of the task).** Random dust with one hole of relative size about 1/n per cell at n scales was the natural candidate: shifts larger than the finest scale destroy it, and by Dirichlet's theorem the "jump" of a progression over a hole fails for holes of relative size > 2/(n+1). *Result:* no counterexample. Dust with arbitrary placements satisfies log C = O(n log n) if the scale ratios are ≥ n (Theorem 2, Corollary 3), so it cannot give β* > 1. Sums over super-lacunary scales gain nothing (near independence, see the sketch of zygmund-exponent-3).
2. **Turán's lemma once per scale (idea (1)).** The loss in earlier multi-scale arguments came from approximation constants e^{Cn} that multiply from level to level, or from jumps that need all other positions of a progression. *What works:* Lemma 1. In an approximate recurrence of order n, the values at N unknown positions, anywhere, are controlled by the residuals and the known values nearby, with a loss (Cn)^{2N} (Parseval and Turán's lemma for the N unknown values on the set where the symbol is large). So a hole that meets N positions of a progression costs (Cn)^{2N}, a power of n for holes of relative size ≲ 1/n. *Survives:* gives Theorem 2.
3. **Duality (idea (3)).** Not pursued: the primal argument closed first.

## The proof in one paragraph

Attach a hole of scale d_j to coarser holes within distance d_j/4. Fill the resulting clusters from the finest to the coarsest root scale. At scale d_r one relation of order n between shifts by multiples of t ≍ d_r/(An) exists, because the set filled so far loses at most half of its measure under n such shifts (only coarser clusters are left). A cluster meets ≲ An(ρ_r + 1/Q_r) + 2 positions of the progression; apply Lemma 1. After all scales an arc of measure ≥ μ/2 remains.

## What fails

- L ≫ n irregular scales: each scale costs a factor n^C, so the bound is L log n. Batching many thin scales as in zygmund-exponent-3 meets the attached holes near coarser holes.
- Bounded ratios Q: ≈ n/Q positions per scale come from finer holes next to a hole; for L ≍ n this is again n².
- General sets: Proposition 4 fills all points whose missing positions along x + ℤt form clusters of ≤ N elements, at cost (Cn)^{2N}. For β* < 2 one would need, at some admissible step t, many such points with N ≲ n; thick gaps at the scale τ_E prevent this in general.
