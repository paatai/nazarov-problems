Curated by Paata Ivanisvili

# N091 (large nodal components): sketch of ideas

Started 22:47 PT, 21 December 2026. First version 23:40 PT. Main problem of this task: **N091** (upper bound for the mean number
of large components). Second problem: N093 (folder `nodal-domain-tail`).

Notation: wavelength = 1 in the plane (random plane wave F, covariance J_0(|x-y|)), 1/n on the sphere. nu_R = density of nodal
components of diameter >= R. Trivial: nu_R <= C/R (total length). Conjectured: nu_R = R^{-2+o(1)}.

## Idea 1 (survives, main result): a power saving nu_R <= C R^{-1-c} without FKG and without RSW
Saturation of the trivial bound means that a positive proportion of the nodal length sits in curves of length about R and diameter
about R. Such curves are almost straight on most scales. Disjoint, almost straight curves that meet the same small disc must be
parallel. So at a typical scale the field would have a preferred direction in each box of size gamma*l, and this direction would be
the same in most of the sub-boxes of size l that these curves visit. By isotropy the direction of a sub-box is uniform. So one only needs that a
LOCAL observable of the field at scale l decorrelates (on average over the direction of the shift) at distance gamma*l, with a rate that depends on gamma only
and not on l. This is true for the plane wave although its covariance decays only like |x|^{-1/2}, by a one-line spectral
argument: a function of the field in a disc of radius l has chaos kernels phi_q(w_1,...,w_q) which are trigonometric polynomials of degree <= C l in each
w_i on the circle (up to exponentially small errors); so by Nikolskii's inequality the part of |phi_q|^2 on the set {|w_1+...+w_q - z| <= r} is at most C l r times
the total. Hence the variance of the average over a region of width b >> l is at most C(l/b) Var. (In terms of rays: two boxes of size l at
distance d share only the rays in a sector of opening l/d; sectors of different directions are independent; Bessel's inequality.)
Combination: E(number of disjoint almost straight arcs at scale gamma*l)^2 <= C kappa gamma^2 E(number of arcs at scale l)^2, kappa = the angular width, against the
trivial factor C gamma^2. Arcs that are not almost straight on most scales contain more pieces than they should (Aizenman-Burchard), which also gives a gain.
Iteration over scales gives a power. STATUS: complete proof, see constructor_A.md.

## Idea 2 (opposite direction): could nu_R really be of order 1/R?
Tried to build an isotropic, ergodic, smooth (non-Gaussian) field with nu_R ~ 1/(R log R): lamellar patterns with domains of all sizes and
random directions. It exists. So isotropy + ergodicity + smoothness are not enough; the scale-uniform decorrelation of Idea 1 is what excludes it.
For the plane wave a bundle of eps*R parallel lines of length R in a box of size R costs only exp(-CR) and is not excluded by any soft argument, but it is
excluded on average by Idea 1.

## Idea 3 (lower bounds): fails
Barrier: the number of components of diameter in [R/n,2R/n] is >= c n^2 exp(-CR). To replace exp(-CR) by R^{-C} one has to close a loop at scale R with polynomial
probability. Gluing needs positive association or a local finite-energy property. The plane wave has none: a Cameron-Martin shift of size O(1) in a unit disc has a tail
|x|^{-1/2}, which flips many saddles far away. A lower bound R^{-C} is not known to be easier than the exclusion of the treelike alternative. Not attempted further.

## Idea 4 (Burton-Keane / finite energy for unbounded nodal lines): fails for the same reason
But Idea 1 gives new information: the number of disjoint nodal arcs that cross B(0,2R)\B(0,R) has second moment <= C R^{2-2c}, and almost surely every unbounded nodal
line (if there is one) needs length >= R^{1+c'} to reach distance R from any of its points, for all large R. See constructor_A.md, Corollaries.

## Where a power better than R^{-1-c} is blocked
The gain comes either from straightness (then the exponent would be about 3/2) or from tortuosity (tiny). Lines that are slightly tortuous at every scale are the worst case.
The conjectured R^{-2} needs crossing estimates at level 0.
