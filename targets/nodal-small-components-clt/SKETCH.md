Curated by Paata Ivanisvili

# Sketch: the number of small nodal components (N088, local part)

Started Tuesday 22 December 2026, 00:35 PT. Main problem: N088 (local version, suggested by the coordinator at 00:20 PT); the original list (N087, N225, N089, N094) was only read. Related target of another group, read before starting: `targets/nodal-variance-lower/constructor_A.md`, `constructor_A3.md` (not the blind_* and audit_* files). Their Theorem C: c n^2 <= Var N_rho <= C n^2 (log n)^5. The aim here is the exact asymptotics and the limit law.

## Kill test (done, 00:48 PT)
Is the coefficient of the fourth chaos zero? Monte Carlo, n = 20, 4000 samples (`code_A/small_components_mc.py`, output `code_A/mc_n20.txt`): regression coefficient b_rho of N_rho on h_n = int H_4(f_n) is negative for every rho tried: -0.000029 +- 0.000008 (rho = 5.2), -0.00026 +- 0.00004 (5.5), -0.0008 +- 0.0001 (6), -0.0012 +- 0.0001 (7 to 24), -0.0010 +- 0.0001 (all components). So the logarithm should be there.

## Ideas
1. (survives, main route) N_rho = int psi_x dx with a bounded local functional psi_x. Expand f at x in the modes a_k(x) (Fourier-Bessel type), and write psi_x as a telescoping sum over conditional expectations given the modes |k| <= 2^j. The part with modes <= K has correlations at most (K D^{-1/2})^q in the chaos of order q at distance D. The dependence of psi_x on high modes is exponentially small, so the sum over j converges *without any logarithm*. This gives: chaoses of order >= 6 contribute O(n^2), the fourth chaos is b_rho int H_4(f_n) + O(n).
2. (survives) The matrix of correlations of the modes at two points satisfies a three-term recurrence in each index. So it is determined by P_n and P_n' up to a relative error O(K^2/D). This replaces uniform asymptotics of Jacobi polynomials.
3. (survives) Central limit theorem: contractions of order 1 and 3 are computed by Schur's lemma, the contraction of order 2 is bounded by an operator norm.
4. (opposite direction) Can b_rho vanish? If b_rho = 0, the fourth chaos is a sum of squares of finitely many effective Gaussian variables plus small terms, and the limit should NOT be Gaussian. So "variance exactly of order n^2" and "Gaussian fluctuations" exclude each other for local counts, unless a second response function H_rho vanishes identically. Not needed for the main theorem; recorded as a remark.
5. (route for the sign near rho = 2j) For rho slightly above 2j the component is nearly a circle: all modes up to K = K(rho) must be tiny compared with a_0. Formal computation: b_rho is negative, about -(density) K^2/16 up to a constant factor. Difficulty: the O(1) many modes at the threshold.

## What the method gives beyond the task
The same telescoping, summed over dyadic sizes L <= sqrt(n) of the components, bounds the variance of the number of ALL nodal components by C n^3, and gives exact asymptotics at levels different from 0. To be written in separate targets.
