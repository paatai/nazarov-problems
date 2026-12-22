Curated by Paata Ivanisvili

# SKETCH, target energy-chain-2 (N235), second pass; 22 December 2026, started 02:05 PT, this version 02:59 PT

Main problem: N235 (only problem of the task). Notation: w_k = u_k^2, u_{-1}^2 = f, heights Q_k with Q_k - Q_{k-1} = w_k, Q_k' = -2 w_k u_{k+1}.

## Idea 1 (integrability): fails, for a structural reason
On a ring sum u_k^2 is conserved and sum u_k increases strictly (rate (1/2) sum (u_k-u_{k+1})^2) unless u is constant. So every periodic orbit is constant and every solution on a ring converges to a constant. A Volterra/Toda type lattice has quasi-periodic orbits. The chain is a *dissipative*, non-monotone scheme with one entropy, not a dispersive one (Goodman-Lax theory does not apply).

## Idea 2 (main line): maximum principle for averages, scale by scale
- A(l) = sup over all times and all windows of length >= l of the average of u^2. A(infinity) <= 1 and u^2 <= l A(l).
- CLAIM (*): A(l) <= (1 + C l^{-alpha}) max(A(2l), C_b) with absolute alpha > 0, C, C_b. Product over dyadic l converges => uniform bound.
- Errors need only be summable over scales; no functional with production <= 0 at every time is needed (this is what blocked the first pass).
- Proof of (*): the heights Q solve a discretization of Q_t + 2 Q_x^{3/2} = 0.
  (P1) cone estimate from above: Q_j(t) <= Q_y(s) + (t-s) L((j-y)/(t-s)) + error, L(q) = q^3/27. Jensen + dissipation in a moving strip.
  (P2) comparison from below with a plane k - 2t (state u = 1): functional J = sum_k phi_k [1 + Lambda (1 - u_k)], phi_k = exp(-(Q_k - plane)/kappa).
       Algebra behind it: 2v^3 - 2 = [v^4/2 + 3v^2/2 - 2v] + (3/2)(v^2 - 1) - (1/2)(v-1)^4 (energy flux = mass law + density - fourth power).
  P1 backwards from the right end of a bad window gives a lower bound for Q on the characteristic line of speed 3; P2 carries it to the left end.
- Boundary k = -1: u_0 <= 3/sqrt2 for all times (first pass, C2(a), verified) bounds the energy input by an absolute constant.
Status: all steps to be checked in detail (terms with u_k != u_{k+1}, large values, strip ends).
