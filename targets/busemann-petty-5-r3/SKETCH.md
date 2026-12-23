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
6. **Candidate T1 (gradient form), the best one so far.** H = psi + a. For K with (rho^2)_2 = 0:  T1 = E<grad psi, grad H> > 0 unless K is a ball?  (T1 = 0 for a solution.) Linear regime: sum k(k+1)(1+m_k)|phi_k|^2,
   m_k = 2P_k(0) >= -5/8, so T1 >= (3/8) E|grad psi|^2. Tests (cube, octahedron, 12, 20 facets, balls with 2, 6, 12, 20 caps, cylinder, bicone, 24 random polytopes): T1/E|grad psi|^2 >= 0.265 always,
   the minimum at the ball with 12 caps of 28 degrees. In L^2 that body is a near-solution (|H|^2 = 0.04 |phi|^2), in H^1 it is not: E|grad H|^2 >= 0.30 E|grad psi|^2 for all tested bodies.
   The same with grad phi in place of grad psi is false (-0.07 for the 12 caps).
   Structure: on every great circle v^perp let psi_v = log h, phi_v = log rho; then T1 = 2 E_v E_theta [psi_v'(t)^2 + psi_v'(t) phi_v'(t+pi/2)] (weights ignored). In the plane E psi'^2 = E phi'^2 exactly
   (du - dw = d alpha), so for a planar body this is a square; it vanishes for Radon curves.
7. Near-solution (icosahedral, degree 6): D_phi/D_psi = 1.74, where D_psi = E_u tan^2 alpha = E|grad psi|^2, D_phi = E_w tan^2 alpha = E|grad phi|^2; T1/D_psi = 0.25; <grad psi,grad phi>/D_psi = 1.07.
8. **Candidate B (smoothness).** For a solution psi = -M phi + const (linearized), M = 2R with multipliers m_k, so sum m_k^(-2) k(k+1)|psi_k|^2 = D_phi. m_k^(-2) = 1.78, 2.56, 3.34, 4.13, ... = 0.393 (k+1/2).
   For convex bodies one expects ">": it is trivial if D_phi < 1.78 D_psi (position: no degree 2), and D_phi/D_psi is at most about 3 (caps). At the near-solution the left side is 1.77 times the right side.
9. **GL-invariant candidate.** I(K) = mean of log(hA) for the cone measure of K° minus mean for the cone measure of K; second order sum (k(k+1)-6)(1+m_k)|phi_k|^2; I = 0 for solutions. I > 0 for all 50 tested bodies.
   Numerically the mean over K° is always >= log(3|K|/4), the mean over K always <= log(3|K|/4) + 0.0007.
10. **New necessary conditions for a solution** (C = h A): (a) I(K°) is contained in (pi^2/C) K, so C^2 |K°| <= pi^2 |K|;
   (b) C <= rho(x) |K|x^perp| for all x (because IK is contained in Pi K). So C <= min_x rho_K(x)|K|x^perp|. With Fei's C >= 3|K|/4:
   **(Z2)** if min_x rho_K(x)|K|x^perp| <= 3|K|/4 for every K = -K in R^3, Problem 5 is solved in R^3. Equality for ellipsoids and for the octahedron. To be tested first.
11. (Z2) is false: icosahedron 0.785. The relaxed system "IK in lambda K° in Pi K" is almost solved by the dodecahedron (log-margin 0.007), so (10b) alone cannot settle the problem.
12. **Exact energy identity.** With (rho^2)_2 = 0 a solution satisfies E_w|grad rho^2|^2 = sum_k lambda_k^(-2) k(k+1)|X_k|^2, X = c/h = R(rho^2), lambda_k = P_k(0). Left side: E_w rho^4 t^2 (times 4), t = tan alpha.
    Convexity (radius of curvature >= 0) gives E_w t^2 <= 2E_u[(sec a - 1) + t^2 sec a], about 3 E_u t^2, equality for caps. So the spectral mean of m_k^(-2) for the energy of log h is <= 3:
    a solution has at least (large) part of its energy in degrees 4, 6 (8). In the class of bodies with icosahedral symmetry (degrees 6, 10, 12, 16, ...) this leaves 2.56 <= D_phi/D_psi <= 3, energy in degree 6 >= 72 %,
    and the space of invariant harmonics of degree 6 is one-dimensional. **Plan: a complete proof for icosahedral symmetry** (first result without continuous symmetry); the near-solution of item 4 is in this class.
