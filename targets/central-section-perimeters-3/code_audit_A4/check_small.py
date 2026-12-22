# Curated by Paata Ivanisvili
# Audit, small checks for Part I: (a) the inequality in H2; (b) formulas (2.1) and the bound of H2 on random data; (c) (1.4) of constructor_A2.md in closed form.
import numpy as np
from mpmath import mp, mpf, sqrt, pi
mp.dps = 30; MS2 = pi ** 2 / 4 - 1; print('(a) (sqrt2-1)/2 * M_*^2 = %s < 0.56^2 = 0.3136' % mp.nstr((sqrt(2) - 1) / 2 * MS2, 8))
r = np.linspace(.56, 1.2113, 2000); R = np.linspace(1, 1.2113633, 300)[:, None]; v = np.where(R >= r, r * (np.sqrt(2 * R ** 2 - r ** 2) - r) / 2, 0); print('    max of rho0*zeta_max over the parameters: %.5f' % v.max())
rng = np.random.default_rng(0); gx, gw = np.polynomial.legendre.leggauss(80); u = (gx + 1) / 2; g = gw / 2; w1 = w2 = 9.; cnt = 0
for _ in range(400000):
    r0 = rng.uniform(.56, 1.2113); R_ = rng.uniform(max(1, r0), 1.2113); b = rng.uniform(.56, 1); w = rng.uniform(np.pi / 2, np.pi - .01); P = b * np.array([np.sin(w), np.cos(w)])
    if P[1] < -r0 - P[0]: continue
    z = rng.uniform(0, (np.sqrt(2 * R_ ** 2 - r0 ** 2) - r0) / 2); V = np.array([z, -r0 - z]); cr = P[1] * V[0] - P[0] * V[1]; den = (1 - u) * V[0] + u * P[0]
    if den.min() < 1e-4: continue
    Pp, Qp = (g * u / den).sum(), (g * u * u / den ** 2).sum(); T = cr * Pp + b * b * np.cos(w) * (b - (P @ V) / b) * Qp      # T_+ of Lemma 1.3 for V = P (moving), V_+ = V ; |V||V_+|cos(r_+-r) = P.V
    if cr < 0: cnt += 1; w1 = min(w1, T + b / np.sin(w))
    else: w2 = min(w2, T - min(0, P[1] - V[1]) / np.sin(w) ** 2)
print('(b) P x V < 0 in %d cases: min of T_+ + beta\'/sin w = %.4f (must be >= 0); P x V >= 0: min of T_+ - (2.1) = %.2e (must be >= 0)' % (cnt, w1, w2))
M = float(sqrt(MS2)); mu = .56; l = np.sqrt(M * M - mu * mu); c = np.linspace(0, 3, 300001); full = 2 * 1 + 2 * mu * np.sqrt(1 + c * c); s1 = (-c + np.sqrt(c * c + (1 + c * c) * (M * M - 1))) / (1 + c * c)
cut = np.sqrt(1 + c * c) * s1 + M * (np.arcsin(mu / M) - np.arcsin(np.minimum(s1 / M, mu / M))) + (l + 1 - mu * c) + mu * np.sqrt(1 + c * c); h = np.where(1 + mu * c <= l, full, cut); print('(c) half perimeter of Pi_c for 0<=c<=3: max %.6f at c=%.4f, largest step between grid points %.1e; pi = %.6f; c>=3: bound of the text 2.979' % (h.max(), c[h.argmax()], np.abs(np.diff(h)).max(), np.pi))
