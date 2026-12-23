Curated by Paata Ivanisvili

# Statements for a blind reconstruction (target busemann-petty-5-r3, pass A2)

Notation. E is the mean over the unit sphere S^2 in R^3 (rotation invariant probability measure), grad, Delta, div belong to S^2. For a convex body K in R^3 with 0 in the interior let h be the support function and rho the radial function on S^2. For almost every u let x(u) = h(u)u + grad h(u) be the boundary point with outer normal u, and R(u) = |x(u)|.

**Theorem E.** Let K be a convex body in R^3 with 0 in its interior.
(a) For every smooth function L on S^2 and every Omega >= (max h)^3,
 E|grad log rho|^2 <= E[2(R-h)/h + 2R|grad h|^2/h^3] + 2 E[R^2 Delta L] + 2 Omega E[h (|grad L|^2 + div div(grad L x grad L))].
 (x = tensor product.) For L = 0 the right-hand side is at most 3E|grad log h|^2 + E|grad log h|^4.
(b) E log(h/rho) <= E|grad log h|^2 and E log(h/rho) <= E|grad log rho|^2; the constant 1 cannot be improved.

**Theorem F.** Let K = -K be a convex body in R^3 such that h_K(u) |K cap u^perp| = C for all u in S^2 (| | = area). If there is an ellipsoid Q with centre 0 such that Q is contained in K and K is contained in 1.001 Q, then K is an ellipsoid. (No smoothness is assumed.)

**Proposition F'.** Let K be as in Theorem F, let rho_K^2 have no spherical harmonic part of degree 2, and let max rho_K <= e^{0.00295} min rho_K. Then K is a ball.

Allowed: the eigenvalues P_k(0) of the mean over great circles, Bernstein's inequality for trigonometric polynomials, Brouwer's theorem, standard facts on convex bodies. Not allowed: the paper of Alfonseca, Nazarov, Ryabogin and Yaskin as a black box (it gives Theorem F without an explicit constant).
