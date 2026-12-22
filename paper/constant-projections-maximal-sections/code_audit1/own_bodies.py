"""Curated by Paata Ivanisvili

Paper audit 1, Proposition 7.4 (b), (c), Lemma 7.7 and Remark 7.10, own test for invariant bodies that are NOT close to the ball (evidence only).
K is given by an invariant support function h(theta). S_K from the radii of curvature of (C3); radial function from the position xi = theta + arctan(h'/h);
P_K and A_K by Funk-Hecke multipliers P_{3j} on the coefficients in Q_j(cos 3 theta); l_m from the Taylor coefficients at s = 0 (m = 1: closed form of the integral).
"""
import numpy as np
from scipy.special import eval_gegenbauer, gamma
from scipy.interpolate import CubicSpline
from numpy.polynomial.legendre import leggauss

for m, amp in ((1, (.05, .006, .001)), (2, (.055, .005, -.001)), (4, (.05, .007, .001)), (8, (.05, .005, .001))):
    n = 3 * m + 1; N = n + 1; L = (N - 2) / 2; x, w = leggauss(600); th = np.pi / 6 * (1 + x); w = w * np.pi / 6
    H = lambda t: 1 + amp[0] * np.cos(3 * t) + amp[1] * np.cos(6 * t) + amp[2] * np.cos(9 * t); H1 = lambda t: -3 * amp[0] * np.sin(3 * t) - 6 * amp[1] * np.sin(6 * t) - 9 * amp[2] * np.sin(9 * t)
    H2 = lambda t: -9 * amp[0] * np.cos(3 * t) - 36 * amp[1] * np.cos(6 * t) - 81 * amp[2] * np.cos(9 * t)
    r0 = H2(th) + H(th); rk = [H(th) + H1(th) / np.tan(th - k * np.pi / 3) for k in (0, 1, 2)]; assert r0.min() > 0 and min(r.min() for r in rk) > 0
    dens = np.sin(3 * th) ** m; Z = np.sum(w * dens); S = r0 * (rk[0] * rk[1] * rk[2]) ** m                                     # density of S_K
    tt = np.linspace(0, np.pi / 3, 6001); xi = tt + np.arctan2(H1(tt), H(tt)); rad = np.hypot(H(tt), H1(tt)); rho = CubicSpline(xi, rad)(th)   # radial function at theta = th
    omn = 2 * np.pi ** (N / 2) / gamma(N / 2); om = 2 * np.pi ** (n / 2) / gamma(n / 2)                                          # |S^n|, |S^{n-1}|
    J = 60; Lam = np.sqrt(2) * np.cos(th - np.pi / 6); tq, wq = leggauss(400); tq = (1 + tq) / 2; wq = wq / 2
    def Q(j, s): return eval_gegenbauer(j, m / 2, s) / eval_gegenbauer(j, m / 2, 1.0)
    def coef(f, j): q = Q(j, np.cos(3 * th)); return np.sum(w * dens * f * q) / np.sum(w * dens * q * q)
    Wt = (1 - tq ** 2) ** ((N - 3) / 2); Wt = Wt / np.sum(wq * Wt)
    js = range(0, J, 2); mult = lambda k: eval_gegenbauer(k, L, 1.0)
    funk = {j: eval_gegenbauer(3 * j, L, 0.0) / mult(3 * j) for j in js}; cosn = {j: np.sum(wq * Wt * tq * eval_gegenbauer(3 * j, L, tq)) / mult(3 * j) for j in js}
    aA = {j: om / n * coef(rho ** n, j) * funk[j] for j in js}; aP = {j: .5 * omn * coef(S, j) * cosn[j] for j in js}
    def ell(a):
        tot = 0.0
        for j in js:
            c0 = eval_gegenbauer(j, m / 2, 0.0) / eval_gegenbauer(j, m / 2, 1.0); q = {0: c0}
            for i in range(0, j, 2): q[i + 2] = -(j - i) * (j + i + m) / ((i + 1) * (i + 2)) * q[i]
            if m == 1:                                                                    # int_0^1 (Q_j - Q_j(0))/s^2 ds by quadrature
                l = q[0] - np.sum(wq * (Q(j, tq) - q[0]) / tq ** 2)
            else:
                ser = [0.0] * (m + 1); b = 1.0
                for i in range(0, m // 2 + 1): ser[2 * i] = b; b *= -((m - 1) / 2 - i) / (i + 1)
                l = sum(ser[m - i] * q.get(i, 0.0) for i in range(0, m + 1, 2)) / ser[m]
            tot += a[j] * l
        return tot
    lA, lP = ell(aA), ell(aP); mP = omn * np.sum(w * dens * S) / Z / omn * om / (n) ; 
    EP, EA = aP[0], aA[0]; print(f"m={m}: rho in [{rho.min():.3f}, {rho.max():.3f}], radii in [{min(r0.min(), min(r.min() for r in rk)):.2f}, {max(r0.max(), max(r.max() for r in rk)):.2f}]:  l_m(P_K) = {lP:.10f}, l_m(A_K) = {lA:.10f}, relative difference {abs(lP / lA - 1):.1e};  E[P_K - A_K] = {EP - EA:.6f}")
    grad = CubicSpline(th, rho).derivative()(th); kn = np.pi ** (n / 2) / gamma(n / 2 + 1); print(f"      Lemma 7.7: kappa_n E[rho^n (sqrt(1+|grad|^2/rho^2)-1)] = {kn * np.sum(w * dens * rho ** n * (np.sqrt(1 + grad ** 2 / rho ** 2) - 1)) / Z:.6f}")
