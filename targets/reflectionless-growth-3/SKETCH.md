Curated by Paata Ivanisvili

# SKETCH (target reflectionless-growth-3, problem N060)

22 December 2026, first entry 09:40 PT. Main (and only) problem: N060.

## Aim
A parametrization of the reflectionless measures on the line (= reflectionless product measures in R^d, by the reduction theorem of the paper), instead of further examples:
"ordered weights" <-> reflectionless measures modulo increasing affine maps.

Known before (paper `reflectionless-products`, version 17): for periodic configurations with finitely many atoms per period, existence and uniqueness for given cyclic weights; for general measures only a variational characterization and rigidity. Nothing on existence or uniqueness for prescribed weights in the non-periodic case.

## Three ideas (first 40 minutes)

1. Universality by exhaustion. For ANY positive weights w_0, w_1, ... with infinite sum take the finite equilibrium of the first n particles in a harmonic confinement, normalize the first gap to 1, let n -> infinity.
   - Force difference on two neighbours gives an identity with positive terms ("gap identity"), hence neighbouring gaps are comparable with constants that depend only on the weights: compactness is free.
   - Danger: in the limit a linear confining force Theta x may survive from infinity. Virial identity (sum of the forces on the first m particles) plus Chebyshev's sum inequality seems to give Theta = 0 as soon as the total mass is infinite. SURVIVES (looks complete).
2. Uniqueness modulo affine maps by the maximum principle for ratios of gaps (compare p with a dilation of q at an extremal gap). Works at once if the extremal ratio is attained; the problem is at infinity (Liouville theorem for a jump chain on the gaps). OPEN, main difficulty.
3. Opposite direction / other parametrizations: Herglotz functions. Omega(z) = int (z-y)^{-beta} dnu(y) takes values in a sector, so -Omega^{1/beta} is a Herglotz function; atoms are zeros of Omega^{-1/beta} with derivative w^{-1/beta}. Not every Herglotz function occurs and the equilibrium condition is not local in this picture. Martin boundary of the complement of a given support: prescribing the support is over-determined for atoms (one equation per atom and one unknown weight; positivity fails in general, see the threshold r_* of the paper). So "prescribe the support" is the wrong data; "prescribe the ordered weights" is the right one.

## State at 11:35 PT
- Idea 1 is complete (Theorem 1(a), Theorem 2 of `constructor_A.md`): virial inequality theta A_m <= M_m Phi_m and Chebyshev's sum inequality exclude a residual confinement.
- Idea 2 is complete for half-lines (Theorem 1(b)). First attempts that failed or were not needed: (i) energy (displacement convexity) with cut-offs: the boundary term is of the size of the main term, since the jump kernel |x|^{-1-beta}, beta < 1, is transient; (ii) a barrier for the gap chain with a smooth cut-off in space: the drift of the chain at a microscopic gap is not controlled without density bounds. What works: squeeze a finite block; the chain on the gaps is stochastically monotone, so the relative response is monotone and the extremal ratio sits at the first gap. A numerical test (code_A/test_monotone.py) suggested the monotonicity.
- Two-sided uniqueness: open at this point, see the addendum if there is one.
- Literature: two unrefereed notes of 2026 on equal particles with a summable force on the whole line; see Section 8 of the report.

## State at 11:55 PT (final)
Three reports: `constructor_A.md` (discrete half-line: existence and uniqueness for arbitrary weights; existence on the line), `constructor_A2.md` (light weights: blow-downs, uniqueness on the line, unweighted hyperplanes), `constructor_A3.md` (arbitrary mass structures on a half-line).

How the ideas ended:
- Two-sided uniqueness. Comparing two arbitrary solutions gives no monotonicity. Comparing an arbitrary solution with the limit of half-line solutions does: dilate the left exterior of a finite block. The ratio of gaps is then monotone on Z, and it remains to exclude different limits at the two ends. For light weights the blow-down (Lebesgue measure on both sides) does it.
- Without lightness: a direct force comparison shows that, if the ratio has a positive limit alpha < r at -infinity, the influence of the right side on the far left particles is negligible compared with the influence of the left side, and symmetrically if it has a finite limit at +infinity. These two statements contradict each other when the ratio is bounded above and below. Missing: a proof that the ratio of the gaps of the two extremal solutions is bounded (a Harnack inequality for the gap chain across the origin). Not written up, nothing is claimed.
- General mass structures: the first gap between two atoms gives both the compactness and the final equality. Without two leading atoms existence survives with another normalization (Theorem 3 of the third report); for uniqueness one gets from the squeezing argument that every solution is a concave function of one fixed solution, and what is missing is the equality case.

Exact missing statements:
(M1) For every two-sided sequence of weights with infinite mass on both sides the extremal solutions P^+ and P^- (limits of half-line solutions from the two sides) have comparable gaps.
(M2) If X and phi(X), phi concave and increasing, are the position functions of two k-reflectionless measures on a half-line with the same mass structure, then phi is affine.
