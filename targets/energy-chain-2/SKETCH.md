Curated by Paata Ivanisvili

# SKETCH, target energy-chain-2 (N235), second pass; 22 December 2026, started 02:05 PT, final version 03:55 PT

Main problem: N235 (only problem of the task). Notation: w_k = u_k^2, u_{-1}^2 = f, heights Q_k with Q_k - Q_{k-1} = w_k, Q_k' = -2 w_k u_{k+1}.
Outcome: the uniform bound is proved with an absolute (not explicit) constant; see constructor_A.md.

## Idea 1 (integrability): fails, for a structural reason
On a ring sum u_k^2 is conserved and sum u_k increases strictly (rate (1/2) sum (u_k-u_{k+1})^2) unless u is constant. So every solution on a ring converges to a constant and every closed orbit is a point (Proposition 3 of the report).
A Volterra or Toda type lattice has nonconstant periodic orbits, so there is no substitution. The chain is a *dissipative*, non-monotone scheme with a conserved density and entropies whose production has a sign, not a dispersive one (the theory of Goodman and Lax does not apply).

## Idea 2 (maximum principle for combinations): works, for averages, scale by scale
- A(l) = sup over all times and all windows of length >= l of the average of u^2. A(infinity) <= 1 and u^2 <= l A(l).
- A(l) <= (1 + C l^{-1/100}) max(A(2l), 2) for l >= l_0, all constants absolute. The product over dyadic l converges, hence the uniform bound.
- Errors need only be summable over scales; no functional with production <= 0 at every time is needed (this is what blocked the first pass).
- The heights Q solve a discretization of Q_t + 2 Q_x^{3/2} = 0.
  (P1) cone estimate from above: Q_X(t) <= Q_y(s) + (t-s) L((X-y)/(t-s)) + error, L(q) = q^3/27: averaging over parallel lines, summation by parts, total entropy production is finite.
  (P2) comparison from below with a plane k - 2t (state u = 1): functional J = sum_k phi_k [1 + Lambda (1 - S(u_k))], phi_k = exp(-(Q_k - plane)/kappa).
       Algebra behind it: 2v^3 - 2 = [v^4/2 + 3v^2/2 - 2v] + (3/2)(v^2 - 1) - (1/2)(v-1)^4 (energy flux = mass law + density - fourth power).
  P1 backwards from the right end of a window gives a lower bound for Q on the characteristic line of speed 3; P2 carries it to the left end.
- Difficulties and how they were met: S(u) = u alone fails because a very large neighbour empties a site; S logarithmic above 2, weights that lose a factor exp(-u_{k+1}^2/kappa) next to a large value, and a time-dependent slack whose integral is
  bounded by the gradient estimate. Right end of the last short time interval: change of slope of the comparison plane.
- Boundary k = -1: u_0 <= 3/sqrt2 for all times (first pass, verified, short proof repeated) bounds the energy input.

## Idea 3 (adversarial data, a counterexample)
Not needed any more. The simulations of the first pass (no value above 1.4461) are consistent with the theorem; no attempt was made to find the best constant.
