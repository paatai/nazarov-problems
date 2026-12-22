"""Local search for max D_s(R)/E RNR over all R > 0 on {-1,1}^n, n <= 6 (exact gradient in log R, |log R| <= 7, L-BFGS-B); the best points are recomputed with 60 digits."""
import numpy as np
from mpmath import mp, mpf, matrix, qr
from scipy.optimize import minimize
from signs_lib import cube
rng = np.random.default_rng(3); mp.dps = 60


def quot(phi, s, n, deg, W, grad=True):
    M = len(phi); R = np.exp(phi); D = 0.; g = np.zeros(M)
    for j in range(n):
        Q = np.linalg.qr(R[:, None] ** s * W[:, deg <= j])[0]; P = Q @ (Q.T @ R); r = R - P; D += r @ r / M; g += 2 * r * (R - s * P) / M
    NR = W @ (deg * (W.T @ R)) / M; E = R @ NR / M
    if E < 1e-9 * (R @ R) / M: return 0., np.zeros(M)  # nearly constant R: 0/0 in floating point
    return -D / E, -(g / E - D / E ** 2 * 2 * NR * R / M)


def exact(phi, s, n, deg, W):
    M = len(phi); R = [mp.exp(mpf(float(t))) for t in phi]; D = mpf(0)
    for j in range(n):
        idx = [i for i in range(M) if deg[i] <= j]; A = matrix(M, len(idx))
        for a in range(M):
            for b, i in enumerate(idx): A[a, b] = R[a] ** mpf(s) * int(W[a, i])
        Q = qr(A, mode='skinny')[0]; c = [sum(Q[a, b] * R[a] for a in range(M)) for b in range(len(idx))]
        D += (sum(t * t for t in R) - sum(t * t for t in c)) / M
    h = [sum(int(W[a, i]) * R[a] for a in range(M)) / M for i in range(M)]; return float(D / sum(int(deg[i]) * h[i] ** 2 for i in range(M)))


for s in (.1, .25, .5, .75):
    out = []
    for n in range(1, 7):
        x, deg, W = cube(n); best = (0, None)
        for t in range(24 if n < 6 else 10):
            z = rng.normal(size=2 ** n) if t % 3 == 0 else (x @ rng.normal(size=n) + (.3 * rng.normal(size=2 ** n) if t % 3 == 1 else 0)); z *= rng.uniform(.2, 2)
            if t % 3 == 2: z = np.log(1 + np.exp(np.clip(2 * z - rng.uniform(0, 3), -30, 6)))
            z = np.clip(z - z.mean(), -6.9, 6.9)
            r = minimize(quot, z, args=(s, n, deg, W), jac=True, method='L-BFGS-B', bounds=[(-7, 7)] * 2 ** n, options=dict(maxiter=400))
            if -r.fun > best[0]: best = (-r.fun, r.x)
        e = exact(best[1], s, n, deg, W) if n <= 5 else float('nan'); out.append(f'n={n}: {best[0]:.4f}' + (f' ({e:.4f})' if n <= 5 else '') + f' [range of log R {np.ptp(best[1]):.1f}]')
    print(f's={s}: largest quotient found (60 digits): ' + ', '.join(out), flush=True)
