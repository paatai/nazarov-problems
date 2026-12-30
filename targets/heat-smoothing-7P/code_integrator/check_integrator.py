# Curated by Paata Ivanisvili
# N213, text P: independent checks of the integrator (not part of any proof).
# (1) counterexample: f = x_1...x_m on {-1,1}^m, u = indicator of the two constant points, v = 1 and the best v; all 2^m vertices, exact heat kernel.
#     Prints  E f (P_s u)^a / (rho^m |u|_2^a)  and  |P_s(f (P_s u)^a)|_2 / (rho^m |u|_2^a)  for small rho, and the limits c_m, L_m from the Taylor coefficients of (cosh t)^a.
# (2) Theorem 1 in dimension one: R = random combination of Hermite functions; free Schroedinger flow computed with the FFT on a large grid.
import numpy as np, itertools
from fractions import Fraction
from math import factorial, comb
from mpmath import mp, mpf, taylor, cosh
mp.dps = 40
def coeffs(alpha, m): c = taylor(lambda t: cosh(t) ** alpha, 0, m); return [c[j] * factorial(j) for j in range(m + 1)]
def limits(alpha, m):
    k = coeffs(mpf(alpha), m); w = mpf(2) ** (-mpf(alpha) * (m - 1) / 2)
    return float(abs(k[m]) * w), float(w * mp.sqrt(sum(comb(m, j) * k[j] ** 2 for j in range(m + 1))))
def wht(a):
    a = a.copy(); h = 1
    while h < len(a):
        a = a.reshape(-1, 2 * h); x, y = a[:, :h].copy(), a[:, h:].copy(); a[:, :h], a[:, h:] = x + y, x - y; a = a.reshape(-1); h *= 2
    return a
for p, m in [(4, 8), (4, 6), (3, 6), (2.5, 6), (6, 8), (10, 8), (20, 10)]:
    al = 1 - 2 / p; N = 2 ** m; deg = np.array([bin(i).count("1") for i in range(N)]); f = (-1.0) ** deg; u = np.zeros(N); u[0] = u[-1] = 1
    P = lambda g, r: wht(wht(g) / N * r ** deg); out = []
    for r in [.3, .1, .03, .01][: 4 if m <= 8 else 3]:
        g = f * np.maximum(P(u, r), 0) ** al; nu = np.sqrt((u ** 2).mean()) ** al
        out.append((r, abs(g.mean()) / (r ** m * nu), np.sqrt((P(g, r) ** 2).mean()) / (r ** m * nu)))
    print(f"p={p} m={m}: c_m, L_m = {limits(al, m)[0]:.4f}, {limits(al, m)[1]:.4f};  (rho, v=1, best v):", "  ".join(f"({a}: {b:.3f}, {c:.3f})" for a, b, c in out))
rng = np.random.default_rng(5); L, n = 400.0, 2 ** 17; x = (np.arange(n) - n / 2) * (L / n); xi = 2 * np.pi * np.fft.fftfreq(n, L / n); dx = L / n
def S(w): d = np.abs(w) ** 2; return -(d * np.log(d + 1e-300)).sum() * dx
worst = 9
for case in range(6):
    H = [np.exp(-x ** 2 / 2), 2 * x * np.exp(-x ** 2 / 2)]
    for k in range(1, 6): H.append(2 * x * H[k] - 2 * k * H[k - 1])
    c = rng.normal(size=7) + 1j * rng.normal(size=7) if case else np.eye(7)[0]; R = sum(c[k] * H[k] / np.sqrt(2.0 ** k * factorial(k)) for k in range(7)); R = R / np.sqrt((np.abs(R) ** 2).sum() * dx)
    F = np.fft.fft(R); K = ((np.abs(np.fft.ifft(1j * xi * F)) ** 2).sum() * dx); S0 = S(R)
    for sg in [.05, .2, .5]:   # tau = sg tan(phi); the tail |phi| > phi0 is bounded from below by S_tau >= S at phi0 (only used for a lower bound of the gap: we add the exact asymptotics)
        ph, w = np.polynomial.legendre.leggauss(60); ph = ph * 1.47; w = w * 1.47 / np.pi; val = sum(wi * S(np.fft.ifft(F * np.exp(-1j * sg * np.tan(q) * xi ** 2))) for q, wi in zip(ph, w))
        Sinf = -(lambda d: (d * np.log(d + 1e-300)).sum() * (2 * np.pi / L))(np.abs(F * dx / np.sqrt(2 * np.pi)) ** 2); t0 = np.pi / 2 - 1.47
        val += 2 / np.pi * ((Sinf + np.log(2 * sg)) * t0 - (t0 * np.log(t0) - t0))   # S_tau = Sinf + log(2|tau|) + o(1), tan(pi/2 - s) ~ 1/s
        gap = S0 + np.log(1 + 4 * sg * K) - val; worst = min(worst, gap if case else 9); print(f"case {case} sigma {sg}: right side minus left side = {gap:.5f}")
print("smallest gap for the non-Gaussian cases:", round(worst, 5))
