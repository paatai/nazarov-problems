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
