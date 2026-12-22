"""Curated by Paata Ivanisvili
Audit of N223, part 3, Theorem E of the report, n = 2: W = snowflake polygon (3 generations, 192 edges), affinely distorted by a generic T.
I(N) = integral of |hat 1_W| over [-N,N]^2 (exact transform of the polygon, midpoint rule, symmetric half plane); m(lam) = mean of || Z^2 cap (lam W+z) || over 24 random z (FFT)."""
import numpy as np
rng = np.random.default_rng(3)


def koch(g):
    P = np.array([[.5, .866], [1, 0], [0, 0.]]) - np.array([.5, .29])
    for _ in range(g):
        B = np.roll(P, -1, 0); d = (B - P) / 3; u = P + d; w = P + 2 * d; t = (u + w) / 2 + .8660254037844386 * np.stack([-d[:, 1], d[:, 0]], 1)
        P = np.stack([P, u, t, w], 1).reshape(-1, 2)
    return P


def inside(P, X):
    c = np.zeros(len(X), bool); Q = np.roll(P, -1, 0)
    for (x1, y1), (x2, y2) in zip(P, Q):
        s = (y1 > X[:, 1]) != (y2 > X[:, 1])
        if s.any(): c ^= s & (x1 + (X[:, 1] - y1) * (x2 - x1) / (y2 - y1 + (y1 == y2)) > X[:, 0])
    return c


W = koch(3) @ np.array([[1.307, .423], [-.611, .941]]); Q = np.roll(W, -1, 0); e = Q - W; mid = (W + Q) / 2; area = abs(np.sum(W[:, 0] * Q[:, 1] - W[:, 1] * Q[:, 0])) / 2


def hat(X):                                                               # divergence theorem: hat 1_W = (i/(2 pi |xi|^2)) sum_edges (xi x e) sinc(xi.e) e(-xi.mid), up to a sign
    r = (X ** 2).sum(1); s = np.zeros(len(X), complex)
    for k in range(len(W)): s += (X[:, 0] * e[k, 1] - X[:, 1] * e[k, 0]) * np.sinc(X @ e[k]) * np.exp(-2j * np.pi * (X @ mid[k]))
    return s / (2 * np.pi * r)


h = 1 / 3; Nm = 192; g = np.arange(-Nm, Nm, h) + h / 2; Ns = [2, 4, 8, 16, 32, 64, 128, 192]; I = np.zeros(len(Ns)); up = g[g > 0]
print('check at a small frequency: |hat(0.001,0.002)| =', abs(hat(np.array([[.001, .002]])))[0], ' area', area)
for y in np.array_split(up, 96):
    X = np.stack(np.meshgrid(g, y), -1).reshape(-1, 2).astype(float); v = np.abs(hat(X)); a = np.abs(X).max(1)
    for i, N in enumerate(Ns): I[i] += 2 * h * h * v[a < N].sum()
print('N    :', *Ns); print('I(N) :', *np.round(I, 3), flush=True)
for lam in (4, 8, 16, 32, 64):
    r = int(1.7 * lam) + 2; k = np.arange(-r, r + 1); K = np.stack(np.meshgrid(k, k, indexing='ij'), -1).reshape(-1, 2); M = 8 * (2 * r + 1); v = []
    for _ in range(24):
        z = rng.random(2); a = inside(W, (K - z) / lam).reshape(2 * r + 1, -1).astype(np.float32); v.append(np.abs(np.fft.fft2(a, (M, M))).mean())
    j = [i for i, N in enumerate(Ns) if N == lam // 2][0]; print(f'lam = {lam}: I(lam/2) = {I[j]:.3f} <= m(lam) = {np.mean(v):.3f}  (min {min(v):.3f}, max {max(v):.3f})', flush=True)
