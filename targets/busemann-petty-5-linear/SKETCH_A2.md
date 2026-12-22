Curated by Paata Ivanisvili

# Sketch A2: Problem 5 in fixed dimensions n >= 6 by finitely many verified inequalities (N112)

Constructor A, Tuesday 22 December 2026, 13:40 PT. Continuation of `constructor_A.md` (which is frozen).

Position: isotropic, E rho^(n-1) = 1; p = rho^(n-1), b = Rp, h = c/b. The only parameter that matters is c >= 1, together with bounds r <= h <= R from the concavity of the marginals.

Ingredients (all for the spherical gradients of log rho and log h, y = |grad log rho|^2, z = |grad log h|^2, s = <,>):
1. s >= 1 - rho/h (Proposition 2 of constructor_A), y <= rho^2/r^2 - 1.
2. NEW: convexity of 1/rho tested with F(rho) = (t - rho)_+ : (n-1) E[(t-rho)_+/rho] >= E[y ; rho < t]. This is an equality for caps cut off from a ball.
3. The spectral side for p, W = rho^(n+2) (no degree 2 in isotropic position), two more powers of rho, and b: positive semidefinite 4x4 matrices for each even degree.
A linear combination of 1-3 is negative at every point (rho,h) although its mean must be >= 0. The multipliers are found numerically and then verified by interval arithmetic; near the ball the inequality degenerates to second order and is checked with the Hessian.
