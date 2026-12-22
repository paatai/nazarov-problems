Curated by Paata Ivanisvili

# N010, second pass: sketch of the ideas

Started 04:06 PT, Tuesday 22 December 2026. First version of this file 04:55 PT.

Notation. mu = positive operator measure on the disc D with values in B(H), d = dim H (d <= infinity).
C(mu) = best constant in int (dmu f,f) <= C ||f||^2, f in H^2(H).  Int(mu) = sup_I ||mu(Q_I)||/|I| (Carleson intensity).
T = {kernels times vectors}: testing on T is the same as Int(mu), up to absolute constants. Known: Int <= C(mu) <= C log^2(d+1) Int, sharp
(Nazarov-Treil-Volberg 1997, Goldberg 2002, Nazarov-Pisier-Treil-Volberg 2002).
mirror(mu)(E) = mu({z : conj z in E}).  Up to an antiunitary equivalence this is the transposed measure mu^T.

## Literature, 2023-2026 (checked 04:10-04:50 PT)
No paper found with a characterization by packing or testing, and none with a statement about the size of a test family.
Relevant: Limani-Perfekt-Rydhe, arXiv:2612.24626 (15 Dec 2026, announcement): nu Carleson for H^2(D^2), not for h^2(D^2).
Rydhe, arXiv:1604.05505 (v4, Aug 2026): mu can embed H^2(H) while its mirror image does not (dim H infinite, no dimension count).
Rydhe, arXiv:1608.06728: rank-one densities, loss >= c log d (squared norms). Dyakonov 2609.33242 and Colovic 2406.03106: scalar Hankel.

## Idea A (positive, direction 2): inner columns — proof found
f = hF, h outer with |h| = ||f|| on the circle, F an inner column. Scalar Carleson theorem for the measure (dmu F,F):
C(mu) ~ sup over inner columns F and arcs I of |I|^{-1} int_{Q_I} (dmu F,F), absolute constants, every dimension.
Equivalent: C(mu) ~ sup of Int(Phi* mu Phi) over contractive analytic Phi. Elementary; the class is as large as the unit ball.

## Idea B (opposite direction, direction 1): no small test family works — proof found, to be written out
Random construction. Levels j = 1..n, n = d^{small power}; nested partitions A_j of the circle, ratio L^2 between levels, L = exp(d^{1-eps});
independent random vectors u_K, K in A_j; atoms at the centres z_J of the boxes, J in A_l, equal to |J| R_J* R_J with
R_J = sum_{j<l} (l-j)^{-1} zeta_J^{-n_j} u_{J^(j)}^*.  The analytic function n^{-1/2} sum_j z^{n_j} u_j sees log^2 n.
A test function that is fixed before the choice of the vectors sees O(1), with probability 1 - exp(-L^2).
Union bound: every family T of at most exp(exp(d^{1-eps})) functions (up to small errors) loses log^2 d, as much as the kernels.
On the scales used here the whole unit ball has exp(exp(Cd)) elements, so the double exponent is sharp.

## Idea C (direction 3): invariance under reflection — proof found
R_l = sum_{j<l} b_{lj} zeta^{-n_j} e_j^*, b = Hilbert matrix, circles r_l between the scales of n_{l-1} and n_l. For this mu: C(mu) >= c log^2 d,
C(mirror(mu)) <= C. Hence a quantity S which does not distinguish mu from mu^T (norms, traces, positivity, the numbers (mu(I)e,e), ...)
and which is comparable to C(.) up to a factor L(d) has L(d) >= c log^2 d; the box condition already has L(d) <= C log^2 d.
Qualitative form in infinite dimension: consequence of Rydhe's example. New: the sharp order and the conclusion on conditions.

## Idea D (bidisc version of B): random Carleson quilts — to be examined
Critical tree percolation with random digits; for a fixed function only the bits of common ancestors matter; symmetrization gives H^2(D^2).

## Idea E (positive, smaller class): one-parameter groups F(z) = z^N x — FAILS as a sufficient class
They have at most exp(C d^3) members up to small errors, so Idea B applies; the same for products of d^A such groups.
