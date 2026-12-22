Curated by Paata Ivanisvili

# Sketch: AD-regular reflectionless measures for the n-Riesz transform, 2 <= n <= d-2 (N051, N052(b))

Started 22 December 2026, 00:07 PT. Main problem: N051 for 2 <= n <= d-2. m = d-n >= 2 is the codimension.

Notation: K(x)=x|x|^{-n-1}; mu is n-AD-regular and reflectionless, normalized so that R mu = 0 on Sigma = supp mu; U = int |x-y|^{1-n} dmu(y) (renormalized), grad U = -(n-1) R mu; U is Lipschitz; L f(x) = int (f(x)-f(y)) |x-y|^{-n-1} dmu(y) on Sigma.

## Reductions (00:20-01:00 PT)
R1. Coordinates are L-harmonic, and L|x|^2 = -U (renormalized): U is the energy density of the harmonic map x: Sigma -> R^d.
R2. The square-function identity (good pairs (n,d)) is a Bochner formula: for x in Sigma, int (U(y)-U(x))|x-y|^{-n-1}dmu(y) = Q_x/2 >= 0, "=0" only if mu is n-homogeneous about x. The integral is logarithmically divergent at infinity.
R3. Hence: if U - (linear function) attains its supremum on Sigma, mu is flat (generalizes Theorem 3 of constant-potential-flat). All reflectionless cones are flat.
R4. If limsup (U(y)-U(0))/|y| <= 0 on Sigma (or after subtracting a linear function), then mu is flat (Ekeland's principle + R3 + Theorem 2).
R5. For non-flat mu: for every x in Sigma and all scales above the regularity scale rho(x), the mean of (U-U(x))/r over the sphere of radius r is positive on average in log r. So flatness follows if one excludes linear growth of U on Sigma.
R6. (Identity (*)) At a regular point x with tangent plane T, normal space N: f.p. int |x-y|^{-n-1}dmu(y) = (n+1) int |(x-y)_N|^2 |x-y|^{-n-3} dmu(y) >= 0, "=0" only if mu is flat. So the smoothed density P(x,rho) = rho int (|x-y|^2+rho^2)^{-(n+1)/2}dmu(y) increases at rho = 0+ at every regular point.
R7. Consequence of R6 and an exit-scale argument: if there is a continuous functional of density type whose maximum over the class is attained only at flat measures, then the class contains only flat measures.
R8. n = 1, all d: the Menger curvature kernel is pointwise non-negative, and the identity at one fixed centre gives finite total curvature, hence a flat blow-down. For n >= 2 the corresponding form is indefinite on conical measures.

## New tools found (01:00-02:00 PT); u := -U
T1. (all n,d) u is (n+1)-plurisubharmonic: for every (n+1)-plane E, tr_E D^2 u(X) = (n-1)(n+1) int |w_{E^perp}|^2 |w|^{-n-3} dmu(y) >= 0 (w=X-y), "=0" at one point only if Sigma lies in X+E. So u is subharmonic on every (n+1)-plane and on every (n+1)-dimensional minimal surface, and for Gamma = union of gradient lines the flux |grad u| J_n is non-decreasing upwards.
T2. Near regular points u = u(x) + c kappa dist + ..., so a compact minimal (n+1)-surface M with boundary a smooth closed part of Sigma on which u is constant contradicts the maximum principle: Sigma has no compact smooth component; properly embedded smooth sheets have mass >= c r^n in B_r.
T3. (ACF lemma, all n,d) If for some level c and some (n+1)-plane E the set {X in E : u(X) > c} is disconnected, then the Alt-Caffarelli-Friedman product on E is monotone and bounded, so one blow-down is flat and mu is flat (Theorem 2).
T4. (good pairs) S = singular set (non-flat at all small scales). At x in S, U takes values above U(x) at all scales (R5). With T2: S has no compact relatively open subset; if H^{n-1}(S)=0 (or the (n-1)-boundary mod 2 of Sigma has locally finite mass), then S is empty for every measure of the class, every blow-down is regular at its centre, and mu is flat.
Open point: exclude "edges" (an (n-1)-dimensional boundary mod 2 of infinite mass inside S).

## Direction 1 (counterexample): symmetric configurations
In R^4 with n = 2 the orbits of the torus T^2 (|z_1|=a, |z_2|=b) are 2-dimensional. A union of orbits p_i=(a_i,b_i), geometric in scale, is 2-AD-regular, and the density on each orbit is constant. Reflectionless = two scalar equations per orbit; unknowns: two radii and one density per orbit. So the count of parameters allows solutions. To be tested.

## Direction 2 (proof): a maximum principle
Look for a functional as in R7.

## Direction 3 (proof): exclude linear growth of U on Sigma.
