# Curated by Paata Ivanisvili
# Hostile audit of Proposition 8, evidence only: smooth bodies with maximal oscillation of the curvature, h_N = 1 + t P_k(cos theta) (k even) or a random zonal sum of degrees k..2k,
# with t as large as convexity allows (principal radii reach 0). Then S_N/sigma - 1 does not become small although h_N -> 1.  Quantity r(N) as in prop8_zonal.py.
import numpy as np, math
rng = np.random.default_rng(88)
def P0(m): return 1. if m == 0 else -P0(m - 2) * (m - 1) / m
def derivs(t, M):                                                         # P_m, P_m', P_m'' in t = cos theta
    P = np.zeros((M + 1, len(t))); D = np.zeros_like(P); P[0] = 1; P[1] = t; D[1] = 1
    for m in range(1, M): P[m + 1] = ((2 * m + 1) * t * P[m] - m * P[m - 1]) / (m + 1); D[m + 1] = D[m - 1] + (2 * m + 1) * P[m]
    m = np.arange(M + 1)[:, None]; return P, D, (2 * t * D - m * (m + 1) * P) / (1 - t * t)
for kind in ('single degree', 'random degrees k..2k'):
    print(kind)
    for k in (4, 8, 16, 32, 64, 128, 256):
        top = k if kind[0] == 's' else 2 * k; M = 6 * top; t, w = np.polynomial.legendre.leggauss(3 * M); P, D, DD = derivs(t, M); a = np.zeros(M + 1)
        a[k:top + 1:2] = 1 if kind[0] == 's' else rng.normal(size=len(a[k:top + 1:2])) / (np.arange(k, top + 1, 2) * (np.arange(k, top + 1, 2) + 1))
        s2 = 1 - t * t; f, fd, fdd = a @ P, a @ D, a @ DD; r1 = f - t * fd + s2 * fdd; r2 = f - t * fd                    # radii of curvature: h + h'' = f - t f' + (1-t^2) f'',  h + h' cot = f - t f'
        amp = .999 / max(-r1.min(), -r2.min()); S = (1 + amp * r1) * (1 + amp * r2); m = np.arange(M + 1); ev = (m % 2 == 0) & (m > 0)
        Sm = 2 * np.pi * (P * w) @ S; Hm = 2 * np.pi * (P * w) @ (1 + amp * f); lam = m * (m + 1.); C = np.array([2 * P0(int(q)) / (2 - q * (q + 1)) if q % 2 == 0 and q else 0. for q in m]); nor = (2 * m + 1) / (4 * np.pi)
        d = C * (Sm - (2 - lam) * Hm); num = math.sqrt((lam * nor * d**2)[ev].sum()); den = math.sqrt((lam * nor * Hm**2)[ev].sum())
        print('  k = %3d: eta = %.5f, S_N density between %.3f and %.3f, |grad h| = %.4f, r = %.4f' % (k, np.abs(amp * f).max(), S.min(), S.max(), den, num / den))
