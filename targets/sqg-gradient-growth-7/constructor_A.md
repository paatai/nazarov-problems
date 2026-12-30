Curated by Paata Ivanisvili

# N165, target sqg-gradient-growth-7, constructor A

**STATUS: complete proof written (30 December 2026, 00:24 PT), read completely once by the constructor after writing (Sections 2-4 twice), not checked by anybody else.** Proof: `proof_A.tex` (14 pages, compiles). Log of the search, with the lines that failed: `log_A.md`.

## Claims
- **Theorem 1 (Theorem 7.1 of the file).** For every alpha < 1 there are c_alpha, M_alpha > 0 with G_T(M) >= c_alpha M^alpha and G_R(M) >= c_alpha M^alpha for M >= M_alpha. (Known before: alpha < 2/3. Upper bound: C e^{CM}.)
- **Theorem 2 (Theorem 1.1).** For eps in (0,1/100] and small kappa there is a datum on a torus, odd in x_1, |Theta_0| <= 1, |grad Theta_0| <= C log(1/kappa), whose solution with viscosity kappa has a gradient >= kappa^{-1+3 eps} at a time <= C log(1/kappa).

**Bearing on the question.** G grows at least like M^{1-o(1)}. The exponent 1 is the limit of a single compression: if the strain stays of the size of the initial gradient, the gradient grows at most by the factor CM. Still open: is G bounded by a power of M; the exponent 1 itself.

## Why 2/3 was the limit before, and what is new
Three separate effects gave a^3 << kappa (a = height of the front): (1) front fluid comes back to the saddle; (2) the viscous tail of the front (plateau error kappa a); (3) an error of relative size d made at the time s costs d^2 e^{sigma(T-s)}. Here:
1. **Flow without return** (Section 2): a steady "kink" between two opposite shear flows on a long cylinder, with a dead zone near the axes. Fluid reaches the saddle from far away on both sides, separately.
2. **Stability without a spectral gap** (Section 3): convex duality gives A(Theta) - A(Theta_*) >= J(psi) - J(psi_*) + |Theta - F(psi)|^2/2; J >= 0 by a non-local calibration with the translates of the kink; then Theta_t = -div(u(Theta - F(psi))) gives only linear growth in time.
3. **Approximate front to every order** (Section 5): the front is stopped at the width kappa^{1-eps}; then dissipation, self-velocity and background error are all small perturbations of the steady transport, and N iterations give the error kappa^K.
4. **Functional** p = max_{|e|<=d} {e Theta(x) - int_0^e B(x+s e_1) ds} (Section 6): the dissipation inequality is one line for every B; crude growth kappa^{-C} is enough because of 3.

## What an auditor should attack first
(a) Lemma 3.1 (pair inequality (3.2), weighted version, leaves above psi_infinity); (b) the derivative of A (Proposition 3.2), sign conventions; (c) Lemma 4.1, the use of (4.1); (d) Lemma 5.1 (scaled 2x2 system) and (5.6); (e) loss of derivatives and domains in Proposition 5.4; (f) Lemma 6.2, the term I_1, and that C_3 does not depend on K and C_4 not on C_1; (g) Lemma 6.3.

## Used from outside
Global smooth solutions and the maximum principle; L^2 bounds of Riesz transforms; elementary bounds of Dirichlet heat kernels; for the plane Theorem 1.3 of the project's paper `sqg-gradient-growth` (version 3). Nothing from the earlier proofs of the exponent 2/3 is used; the idea of Lemma 4.1 (levels, one-sided truncation) is that of Section 4.4 of that paper.

## Credit (from memory, to be checked by the integrator)
Hyperbolic points compress fronts: Constantin-Majda-Tabak. Energy-Casimir: Arnold. Monotone layers are minimizers: Alberti-Ambrosio-Cabre; calibrations for non-local functionals: Cabre-Erneta-Felipe-Navarro. Wave activity: Killworth-McIntyre, McIntyre-Shepherd, Dritschel. The other constructor (folder 6, part3.md) has, independently, a steady quadrant flow on R^2 with monotone derivative and the linear form of the stability; the kink here is its analogue on a cylinder.

## Numerical evidence (code_A/kink.py, kink.out)
The kink exists for D >= 12, strain 0.13 to 0.27 for D = 12 to 64; the monotonicity properties hold; J >= 0 up to the interaction with the antikink (-3.5, -0.01, -0.0003 for D2/D = 2, 4, 6).
Direct simulation near the kink (code_A/evolve.py): the background and the strain at O persist, the distance to the background grows slowly and linearly, the front is compressed at the rate of the strain. Illustration only.
