Curated by Paata Ivanisvili

# SKETCH, target busemann-petty-5-r3 (N112, Problem 5 in R^3); started 22 December 2026, 10:26 PT

Notation: rho = radial, h = support, phi = log rho, psi = log h, a = log R(rho^2), R = mean over great circles; Problem 5: psi + a = kappa. alpha = angle between boundary point and normal.

## Facts collected in the first hour
1. **All exact identities of the type E_w F(rho,h) = E_u G(rho,h)** (w = direction of the boundary point, u = its normal): with l(rho,h), (rho^2-h^2) l_{h rho} = h l_rho - 3 rho l_h
   (Euler-Poisson-Darboux), k = l h - l_h (rho^2-h^2):  E_u[2hk - k_h(rho^2-h^2)] = E_w[(2l + (l_rho/rho)(rho^2-h^2)) rho^3/h].
   Elementary solutions l_s = (s-rho^2)^(-3/2)(s-h^2)^(-1/2). s = infinity: surface area, E_w rho^3/h = E_u (3h^2-rho^2)/2; s = 0: the same for the polar body.
   One identity for every function Theta of one variable: E_w[Theta(phi)+Theta'(phi) tan^2(alpha)/4+...] = E_u[Theta(psi)-Theta'(psi) tan^2(alpha)/4+...].
2. **Derivative form.** For every matrix N, q_N(x) = <u,Nx>/<u,x> satisfies q_N(x(u)) + 2 (mean of q_N over the section curve in u^perp, cone measure) = tr N. For a solution that is not an ellipsoid the space
   {q_N : tr N = 0} has dimension >= 7, for ellipsoids it has dimension 5. (Eigenvalue -1/2 of the averaging operator with multiplicity >= 7.)
3. **Energy alone cannot work.** Near the ball E(psi-phi) = (E_w tan^2 + E_u tan^2)/4; Bessel gives E_u tan^2 <= (9/16) E_w tan^2 for degrees >= 4; but for a ball with small caps cut off E_u/E_w = 1/3.
   So the energies of a solution are not contradictory; the near-solution (ball cut by 12 planes) lives exactly there.
4. **How close can a body come to a solution?** Minimizing |psi+a-mean|^2/|phi-mean|^2 over convex bodies with icosahedral symmetry (8 coefficients, degree <= 24): minimum 0.0276, i.e. relative residual 0.166,
   attained at a body with |phi| = 0.027, R/r = 1.10, 98.7 % of phi in degree 6, on the boundary of convexity. (12-fold cut ball at 28 degrees: 0.0395.) So a proof may lose at most 17 % there.
5. **Flat model** (small deviations of small size t = tan alpha, phi ~ t^2): E_w[phi^2+phi t^2/2-t^4/32] = E_u[psi^2-psi t^2/2-t^4/32]; E(psi-phi) = (E_w t^2+E_u t^2)/4.
