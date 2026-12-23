"""Curated by Paata Ivanisvili
Audit of N186: the whole sufficiency construction (Lemma 7.3, Proposition 3.3, Theorem 6.1) in the Gaussian model of the interior,
X_n ~ N(x, 1/n) instead of the mean of n tosses, for a sum of bumps f = sum_k w_k^(2 alpha) psi((x-x_k)/w_k), x_k = 2^-r_k, w_k = x_k/K (Corollary F).
All laws are exact up to the grid: the undecided part given X_{2n} is the undecided part given X_n convolved with N(0, 1/(2n)).
Steps: local errors b_m(f;y) -> funnels with the natural ranking -> rule T^ -> M_n = (P(G T^ > n) + n^-gamma)/2 -> height times T_u -> stages g_i.
Printed: the largest b_n/M_n; sup |g_i|/A_i, A_i = A B^-i (the proof needs <= 1); sup_x sum n^alpha M_n(x) and sup_x sum n^alpha P_x(T_u-mixture > n)."""
import numpy as np, sys
from scipy.ndimage import maximum_filter1d
alpha, bumps, K0 = float(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]); B, kappa, lam, K, nu = float(sys.argv[4]), float(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7]), int(sys.argv[8])
q = 3; assert q + 1 > 2 * alpha; gamma = alpha + 1; J = 24; Ng = 2 ** 17; X = -2 + 4 * np.arange(Ng) / Ng; dx = 4 / Ng; om = 2 * np.pi * np.fft.rfftfreq(Ng, dx)
heat = lambda g, n: np.fft.irfft(np.fft.rfft(g) * np.exp(-om ** 2 / (2 * n)), Ng)
psi = lambda t: np.where(abs(t) < 1, np.exp(1 - 1 / np.maximum(1 - np.minimum(t * t, 1), 1e-12)), 0)
xk = 2.0 ** -(np.arange(bumps) + 2); wk = xk / K0; f = sum(w ** (2 * alpha) * psi((X - a) / w) for a, w in zip(xk, wk)); A = f.max()
nodes = np.cos((2 * np.arange(q + 1) + 1) * np.pi / (2 * q + 2)); fine = np.linspace(-1, 1, 33); T = np.vander(fine, q + 1) @ np.linalg.inv(np.vander(nodes, q + 1))


def b(m):                                                                  # local approximation errors of degree q on [y - m^-1/2, y + m^-1/2], on the grid
    r = m ** -.5; step = max(1, int(r / 6 / dx)); y = X[::step]; F = lambda z: sum(w ** (2 * alpha) * psi((z - a) / w) for a, w in zip(xk, wk))
    e = abs(F(y[:, None] + r * fine) - F(y[:, None] + r * nodes) @ T.T).max(1); return np.maximum(np.interp(X, y, e), 0)


bm = [b(2.0 ** j) for j in range(J)]; lp = 8
W = []
for j in range(J):
    s = np.zeros(Ng)
    for i in range(j, J):
        if bm[i].max() > 1e-12: h = .5 * np.sqrt(2 * np.log(5 + i - j)) * 2 ** (-j / 2); s = np.maximum(s, maximum_filter1d(bm[i], 2 * int(h / dx) + 1, mode='wrap'))
    W.append(np.minimum(s / A, 1.0))                                       # heights relative to A
levels = 2.0 ** (-np.arange(0, 45) / 1.5); R = np.zeros((J, Ng))
for l, th in enumerate(levels):
    und = np.ones(Ng); wgt = th - (levels[l + 1] if l + 1 < len(levels) else 0)
    for j in range(J):
        if j: und = heat(und, lp * 2.0 ** j)
        und = np.where(W[j] >= th, und, 0); R[j] += wgt * heat(und, lp * 2.0 ** j)
        if und.max() < 1e-14: break
R = np.maximum(R, 0); g = 2.0 ** (-gamma * np.arange(J)); n = 2.0 ** np.arange(J)
M = np.array([.5 * ((1 - 2 ** -gamma) * sum(g[i] * R[j - i] for i in range(j + 1)) + 2 ** (-gamma * (j + 1)) + n[j] ** -gamma) for j in range(J)])
print(f'alpha={alpha} bumps={bumps} K_k={K0} B={B} kappa={kappa} lambda={lam} K={K} nu={nu}:  max b_n/(A M_n) = {max((bm[j] / A / M[j]).max() for j in range(J)):.2f}   sup_x sum n^a M_n = {(n[:, None] ** alpha * M).sum(0).max():.2f}')
gi = f / A; cost = np.zeros((J, Ng)); i = 0
while True:
    print(f'   stage {i}: sup|g_i|/A_i = {abs(gi).max() * B ** i:.4f}   at x = {X[abs(gi).argmax()]:.5f}', flush=True)
    u = kappa * B ** -i
    if i == 5 or u < 4 * M[-1].max(): break
    und = np.ones(Ng); new = np.zeros(Ng)
    for j in range(J):
        N = lam * 2.0 ** j
        if j: und = heat(und, N)
        go = M[j] >= u; p = heat(np.where(go, 0, und), N); und = np.where(go, und, 0); cost[j] += (1 - 1 / B) * B ** -i * np.maximum(heat(und, N), 0)
        if p.max() > 1e-15:
            r = gi
            for _ in range(nu): r = r - heat(r, K * N)
            new += p * r
        if und.max() < 1e-15: break
    gi = new; i += 1
print(f'   sup_x sum n^a P(mixture > n) = {(n[:, None] ** alpha * cost).sum(0).max():.2f} (first {i} stages)')
