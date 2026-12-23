Curated by Paata Ivanisvili

# N010, second pass: sketch of the ideas, and what became of them

Started 04:06 PT, Tuesday 22 December 2026. First version of this file 04:55 PT, final version 05:40 PT. Outcome: theorems, see `constructor_A.md`.

Notation. mu = positive operator measure on the disc D with values in B(H), d = dim H (d <= infinity).
C(mu) = best constant in int (dmu f,f) <= C ||f||^2, f in H^2(H).  Int(mu) = sup_I ||mu(Q_I)||/|I| (Carleson intensity).
K = {kernels times vectors}: testing on K is the same as Int(mu), up to absolute constants. Known: Int <= C(mu) <= C log^2(d+1) Int, sharp
(Nazarov-Treil-Volberg 1997, Katz 1997, Goldberg 2002, Nazarov-Pisier-Treil-Volberg 2002).
mirror(mu)(E) = mu({z : conj z in E}).  Up to an antiunitary equivalence this is the transposed measure mu^T.

## Literature, 2023-2026 (checked 04:10-05:20 PT)
No paper found with a characterization by packing or testing, and none with a statement about the size of a test family.
Relevant: Limani-Perfekt-Rydhe, arXiv:2612.24626 (15 Dec 2026, announcement): nu Carleson for H^2(D^2), not for h^2(D^2).
Rydhe, arXiv:1604.05505: mu can embed H^2(H) while its mirror image does not (dim H infinite, no dimension count).
Rydhe, arXiv:1608.06728: rank-one densities, loss >= c log d (squared norms). Blasco-Pott 2010: sweeps and dyadic paraproducts.
Dyakonov 2609.33242 and Colovic 2406.03106: scalar Hankel operators.

## Idea A (positive, direction 2): inner columns — PROVED (Theorem 1), elementary
f = hF, h outer with |h| = ||f|| on the circle, F an inner column. Scalar Carleson theorem for the measure (dmu F,F).
The class is as large as the unit ball; Idea B shows that this cannot be improved much.

## Idea B (opposite direction, direction 1): no small test family works — PROVED (Theorem 2)
Random vectors u_K on nested partitions with a huge ratio of scales, atoms |J| R_J* R_J, R_J = sum_{j<l} (l-j)^{-1} zeta_J^{-n_j} u_{J^(j)}^*.
The analytic function n^{-1/2} sum z^{n_j} u_j sees log^2 n; a function fixed in advance sees O(1) with probability 1 - exp(-L^2), log L ~ d^{1-eps}.
Every family of at most exp(exp(d^{1-eps})) functions loses log^2 d, as much as the kernels; the whole unit ball has exp(exp(Cd)) elements.

## Idea C (direction 3): invariance under reflection or transposition — PROVED (Theorem 3)
Hilbert matrix with lacunary phases: C(mu) >= c log^2 d, C(mu^T) <= 11. So symmetric (packing) conditions lose log^2 d, and Int is optimal among them.
Qualitative form in infinite dimension: Rydhe 2017.

## Idea F: tests of the adjoint operator, as in T(1) theorems — PROVED (Theorem 4)
Adjoint test on boxes: loss exactly log d. Upper bound with the potential of mu; optimality among all small families of direct and adjoint tests
with a second random measure (scales 2^p kept orthogonal). First attempt with the measure of Idea B FAILED: rank-one atoms are detected by the adjoint
test on omega(|z|)x. Attempts to repair it by adding diagonal noise failed for the same reason (Cauchy-Schwarz in the scales); the orthogonal sum works.

## Idea D (bidisc) — PROVED (Theorem 5)
Random version of the tree construction of Limani-Perfekt-Rydhe. (i) Fewer than exp(exp(D^{1-eps})) test functions or open sets lose at least c log D.
(ii) The adjoint test on rectangles loses at least c (log D)^{1/2}. Not decided: small families of adjoint tests in the bidisc.

## Idea E (positive, smaller class): one-parameter groups F(z) = z^N x — FAILS as a sufficient class
They have at most exp(C d^3) members up to small errors, so Idea B applies; the same for products of exp(d^{1-eps}) such groups and for inner
functions of McMillan degree at most exp(d^{1-eps}).

## Not solved
A condition on mu itself that characterizes the embedding. The theorems restrict its form (not symmetric, not a test on a small family fixed in advance).
