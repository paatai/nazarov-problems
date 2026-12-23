Curated by Paata Ivanisvili

# Hints (level 2) for `boltzmann-shock-profiles`

To be opened only after an attempt at level 1 (record the level in the report). Statements of the key steps, without proofs. Notation of `blind_statements_A.md`.

## Theorem 2

**H1.** The flow leaves P exactly through the facets f_k = 0 with xi_k < 0. The point y with y_k = g_k/xi_k lies in Lambda, and the facets visible from y are exactly these. So the exit set is a strong deformation retract of P.

**H2.** Let Z be the set of the points of P whose forward orbit stays in P. Then H_*(P, P\Z) = 0. If M is not connected to any other rest point, then the stable set A of M is open and closed in Z, and H_*(P, P\A) = 0. For a hyperbolic M this group is Z in the degree dim W^u(M).

## Theorem 1

**H3.** nu = 1 without loss of generality. With F = int f dv', G = int |v'|^2 f dv', delta = d-1: xi F' = M - F, xi G' = delta T M - G. Discretize only xi (nodes (i+1/2)/N, |xi| < N) and use discrete Gaussians with the same mean as F, such that the total energy is conserved. All three fluxes j, P, E are then exact. The polytope 0 <= G <= delta Theta F, Theta = P^2/(2 j^2), fluxes = (j,P,E), is compact, on it T < Theta, and Theorem 2 applies.

**H4.** Bounds that do not depend on N: int xi ((xi-u)^2 F + G) = E - P^2/j + j(u - P/j)^2 at every x. The contribution of |xi| > B to int |xi|^3 F is small uniformly (no bound for rho is needed). So rho (T + N^{-2}) >= c > 0.

**H5.** Upper bound for rho: let R be the maximum. For slow particles F <= C R^{3/2}. So rho >= R/16 on an interval of length c R^{-1/2} next to a point where rho >= R/2. On this interval there is a point where (entropy production)/rho <= C R^{-1/2}. At this point the gas is close to a cold Maxwellian in relative entropy, and this contradicts H4 if R is large.

**H6.** For large N there are exactly two rest points, both hyperbolic. Shift the orbits so that rho(0) = (rho_- + rho_+)/2 and let N tend to infinity.

## Theorem 4

**H7.** Replace Q by Q + kappa (M[f] - f), use Theorem 2, and let kappa tend to 0 on a fixed level of h.
