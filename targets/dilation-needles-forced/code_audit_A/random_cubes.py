# Curated by Paata Ivanisvili
"""Lemma 4: the random set of shrunken cubes, n = 2 (sanity check, not a proof).

K = unit disc, C = {|w| <= s}, delta = 0.4.  beta(w) = min(1, L*(|w|-a)^+) with a > s and L chosen such that the
average of beta over every segment [x,z], x in C, z in K, is <= delta (the worst segment is radial).
Cubes of side h, p_Q = (1-eps/2)*min beta on Q n K, Q' = Q shrunken by h^2, B = union of the chosen Q'.
We report mu(B) - int beta dmu and the largest density of B found on many segments from C
(random ones, near-radial ones and axis-parallel ones, and a local search from the worst ones).
"""
import numpy as np

rng = np.random.default_rng(11)
s, delta, eps = 0.5, 0.4, 0.5
a = 0.62
L = 1.0
# radial average from radius s to 1 as a function of L; bisection for average = delta
t = np.linspace(s, 1, 20001)
f = lambda L: np.minimum(1, L * np.maximum(t - a, 0)).mean()
lo, hi = 0.0, 200.0
for _ in range(100):
    m = 0.5 * (lo + hi)
    lo, hi = (m, hi) if f(m) <= delta else (lo, m)
L = lo
beta = lambda r: np.minimum(1, L * np.maximum(r - a, 0))
rr = np.linspace(0, 1, 200001)
Ib = (beta(rr) * 2 * rr).mean()
print(f"beta: a={a}, slope L={L:.4f}, int beta dmu = {Ib:.5f}, eps={eps}")


def density(B, h, x, z, N):
    """fraction of [x,z] in B (N sample points per segment)"""
    out = np.empty(len(x))
    tt = (np.arange(N) + 0.5) / N
    for i in range(0, len(x), 256):
        w = x[i:i + 256, None] + tt[None, :] * (z - x)[i:i + 256, None]
        X, Y = (w.real + 1) / h, (w.imag + 1) / h
        ix, iy = X.astype(int), Y.astype(int)
        fx, fy = X - ix, Y - iy
        inn = (fx > h) & (fx < 1 - h) & (fy > h) & (fy < 1 - h)       # shrunken by h^2 = h * (relative h)
        n = B.shape[0]
        out[i:i + 256] = (B[np.minimum(ix, n - 1), np.minimum(iy, n - 1)] & inn).mean(1)
    return out


for M in (100, 400, 1600, 6400):
    h = 2.0 / M
    g = np.arange(M) * h - 1
    # min of beta over the cube (inside K): beta increases with r, so take the nearest point to 0
    gx = np.where(g >= 0, g, np.where(g + h <= 0, g + h, 0.0))
    r2min = gx[:, None] ** 2 + gx[None, :] ** 2
    p = np.where(r2min < 1, (1 - eps / 2) * beta(np.sqrt(r2min)), 0.0)
    B = rng.random((M, M)) < p
    ctr = g + h / 2
    inK = (ctr[:, None] ** 2 + ctr[None, :] ** 2) < 1
    muB = (B & inK).sum() * (h * (1 - 2 * h)) ** 2 / np.pi
    n = 3000
    th = 2 * np.pi * rng.random(n)
    x = s * np.exp(1j * th)
    x[: n // 4] *= rng.random(n // 4)
    z = np.exp(1j * (th + rng.normal(size=n) * 0.3 * rng.integers(0, 2, n)))
    x[-300:], z[-300:] = s * np.exp(1j * np.pi / 2 * rng.integers(0, 4, 300)), 0
    z[-300:] = x[-300:] / s
    x[-300:] += 1j * x[-300:] * 0.2 * (rng.random(300) - 0.5); x[-300:] *= s / np.abs(x[-300:])
    N = int(min(8 * M, 12000))
    d = density(B, h, x, z, N)
    top = np.argsort(d)[-20:]
    best = d.max()
    X, Z = x[top], z[top]
    for it in range(4):
        q = 12
        XX = np.repeat(X, q) * np.exp(1j * rng.normal(size=len(X) * q) * 0.02 / (it + 1))
        ZZ = np.repeat(Z, q) * np.exp(1j * rng.normal(size=len(X) * q) * 0.02 / (it + 1))
        dd = density(B, h, XX, ZZ, N)
        j = np.argsort(dd)[-20:]
        X, Z = XX[j], ZZ[j]
        best = max(best, dd.max())
    print(f"h={h:.5f}: mu(B) = {muB:.5f} (int beta - eps = {Ib-eps:.5f}); largest density of B on a segment from C = "
          f"{best:.4f} (delta = {delta}); (1-eps/2)*delta = {(1-eps/2)*delta:.3f}")
