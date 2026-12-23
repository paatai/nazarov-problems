"""Section 6.3, Step 2: first variation eta(rho) of the direction arg z' = pi/2 + eps*eta along the upper separatrix when the finite points are
translated by eps (N even, infinity of weight 2).  On the axis U_rho = d/drho log S(v), U_thth = -2N r^2/(1+r^2)^2 - U_rhorho,
eta' = (U_thth eta + V_th)/U_rho, V_th = N r/(1+r^2).  With eta = -exp(L): L' = U_thth/U_rho + (V_th/|U_rho|) exp(-L).
Expected: L stays finite and converges as rho -> infinity (the direction of arrival is not vertical)."""
import numpy as np
from numpy.polynomial import polynomial as P
from scipy.integrate import solve_ivp
for N in (14, 16, 22):
    m = (N - 2) // 2; k = m // 2; wt = m % 2
    G = np.array([[1.0 / (i + j + 1 + wt) for j in range(k + 1)] for i in range(k + 1)]); c = np.linalg.solve(G, np.ones(k + 1)); T = P.polymul(c, c)
    if wt: T = P.polymul(T, [0, 1])
    I = sum(a / (i + 1) for i, a in enumerate(T)); T = T / I; T[0] += 0.4 * (P.polyval(1, T) / (2 * (m + 1)) - 1); D = np.zeros(2 * len(T)); D[1::2] = T; S = P.polyint(D)
    beta = P.polyval(1, D) / P.polyval(1, S) - 2 * N; cc = P.polyval(1, D) / (2 * P.polyval(1, S)) - N / 2
    S1, S2 = P.polyder(S), P.polyder(S, 2)
    def coef(rho):
        r2 = np.exp(2 * rho); v = (1 + r2) ** -.5; vr = -r2 / (1 + r2) ** 1.5; vrr = -2 * r2 / (1 + r2) ** 1.5 + 3 * r2 ** 2 / (1 + r2) ** 2.5
        q = P.polyval(v, S1) / P.polyval(v, S); Ur = q * vr; Urr = (P.polyval(v, S2) / P.polyval(v, S) - q * q) * vr ** 2 + q * vrr
        return (-2 * N * r2 / (1 + r2) ** 2 - Urr) / Ur, N * np.exp(rho) / (1 + r2) / (-Ur), Ur
    # start at rho0 with eta = -X_1/y, X_1(0) = xi_0: (2c-N) xi_0 = N  (shift of the saddle)
    f = lambda x, l: (lambda t: [t[0] + t[1] * np.exp(-l[0])])(coef(x))
    r = solve_ivp(f, (-8, 12), [np.log(N / (2 * cc - N)) + 8], method="LSODA", rtol=1e-8, atol=1e-8, t_eval=[6, 12]); g = np.linspace(-8, 12, 4001); Umax = coef(g)[2].max()
    print(f"N={N}: S'(1)/S(1)-2N = {beta:.3f} > 0, c-N/2 = {cc - N / 2:.3f}, sup U_rho on [-8,12] = {Umax:.2e} (<0), eta(infinity) = -exp({r.y[0, -1]:.4f}), change of the exponent for rho>6: {r.y[0, -1] - r.y[0, 0]:.1e}", flush=True)
