Curated by Paata Ivanisvili

# N093 (tail of the volume of the nodal domain of the origin): sketch of ideas

Started 22:47 PT, 21 December 2026 (second problem of the task; the main one is N091, folder `nodal-large-components`).

## Idea 1 (survives, main result): exact exponents for additive fields F = g_1(x_1)+g_2(x_2)
This is the only class of smooth planar fields with sign-changing covariance for which part (a) of the question is known (Muirhead 2022: bounded nodal domains). The tails, part (b), were not known; Muirhead only conjectures that the exponents differ from those of Bernoulli percolation.
The cluster of 0 is explored by extending its two projections alternately: the horizontal projection grows until g_1 <= - (maximum of g_2 seen so far), the vertical one until g_2 <= - (maximum of g_1 seen so far). So only the extremes of g_1, g_2 matter. By extreme value theory (four independent Poisson
processes for the maxima and minima of g_1 and g_2, with intensity dt dx/x^2 in the scale-invariant coordinate x = exp(u^2/2)) the exploration is, at every scale, close to an explicit scale-invariant Markov chain.
The chain is exactly solvable: with w^2-w = 3+sqrt 5 the function
H = int int [ (U+V')^2 (V+U')^2 - (s_u+V')^2 (s_v+U')^2 ] (U'+V')^{-w-3} dU' dV'
is harmonic, homogeneous of degree eta = 3-w = (5-sqrt(13+4 sqrt 5))/2 = 0.1578, positive, and zero exactly at death. So P(diam > R) = R^{-eta+o(1)}, P(vol > t) = t^{-eta/(2-eta)+o(1)}.
Found by solving a 4th order Fuchsian equation for the Mellin transform; the solution turned out to be a pure power of U+V. STATUS: complete proof, constructor_A.md.
Checks: (1) numerical eigenvalue of the integral equation 0.157765; (2) lattice model with i.i.d. rows and columns: a chain with 6 states (extension of Moseman-Winkler 2008, who treat one quadrant, exponent (3-sqrt5)/2) has top eigenvalue -eta exactly;
(3) simulation of the lattice model, slopes 0.155-0.159 for sizes 2^10-2^16.

## Idea 2 (survives, elementary): lower bounds for every planar field, no correlation inequality
Duality in a square: P(F>0 crosses left-right) + P(F<0 crosses bottom-top) = 1. No symmetry is needed. So the unit ball meets a nodal domain of diameter >= R with probability >= 1/(4R), in every dimension m >= 2. For the plane wave the same with 0 itself and R^{-1-eps}, also for the volume.
Exponent 1 could not be improved for the plane wave: for that one must exclude that the crossing cluster is almost straight; the second-moment method of N091 bounds only the number of long arcs, not their existence.

## Idea 3 (fails): part (a) for the plane wave
Treelike alternative at level 0 (Alexander). Burton-Keane needs local finite energy; perturbations in the Cameron-Martin space of the plane wave have tails |x|^{-1/2}, larger than the critical window R^{-3/4} expected at scale R, so they destroy all distant connections. New but weak information
from N091: every unbounded nodal line needs length >= R^{1+c'} to reach distance R.

## Idea 4 (not pursued): perturbations of positively correlated fields
Done in the separate target `nodal-domain-bounded` for all planar fields whose spectral measure is comparable to that of a nonnegative covariance, by a different method (conditional FKG and reverse hypercontractivity). Note: Beffara-Gayet ("Percolation without FKG") had announced a perturbative class of lattice Gaussian fields; in version 3 (June 2026) this claim is withdrawn.

## Idea 5 (open): unequal variances K_1(0) != K_2(0)
Then the cluster of 0 has sides |J| ~ |I|^{K_1(0)/K_2(0)} and the kernels of the chain involve powers; the harmonic function is no longer a pure power. Exponent not computed.
