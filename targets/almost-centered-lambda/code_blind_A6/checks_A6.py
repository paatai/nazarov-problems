# Curated by Paata Ivanisvili
"""Numerical checks for blind_reconstruction_A6.md (evidence only; no proof uses them).

1  the walk of Section 2: hitting probabilities (Lemma 2.1), visits of B(y,s) and the
   occupation density (Lemma 2.2), for one point y and for separated sets Y
2  the root beta of z(beta) = 1 in fact 1, n = 3: beta/lambda
3  the gain ||M_lambda f||^3/||f||^3 - 1 for the radial functions |x|^(-alpha) on [1,R],
   constant for |x| < 1, log R = min(180, 12/(1-alpha)): gain/lambda stays bounded below
"""
import numpy as np
from scipy.spatial import cKDTree

rng = np.random.default_rng(6)


def ball(n):
    v = rng.normal(size=(n, 3))
    v /= np.linalg.norm(v, axis=1)[:, None]
    return v * (rng.random(n) ** (1 / 3))[:, None]


def walk(Y, s, Lam, w, N):
    """d = 1, z = 0. Returns hits (1 <= tau_y < T), visits of B(y,s), positions with j < T"""
    tree = cKDTree(Y)
    X = w + ball(N)
    alive = np.arange(N)
    hit = np.zeros((len(Y),))
    seen = [set() for _ in range(len(Y))] if len(Y) > 1 else None
    first = np.zeros(N, bool)
    visits = np.zeros(len(Y))
    hist = np.zeros(40)
    step = 0
    done = np.zeros((N, len(Y)), bool) if len(Y) * N <= 4e7 else None
    maxexit = 0.0
    while len(alive):
        x = X[alive]
        delta, idx = tree.query(x)
        near = delta <= 2 * s
        if near.any():
            a, k = alive[near], idx[near]
            new = ~done[a, k]
            if step > 0:
                np.add.at(hit, k[new], 1)
            done[a, k] = True
        inside = delta <= s
        np.add.at(visits, idx[inside], 1)
        ds = np.maximum(delta, s)
        np.add.at(hist, np.minimum((np.log2(ds / s) + 1e-12).astype(int), 39), 1)
        rho = np.where(delta > 2 * s, delta / 2, 3 * s)
        rho = np.where(inside, Lam * s, rho)
        x = x + rho[:, None] * ball(len(x))
        m = int(inside.sum())
        if m:
            x[inside] += Lam * s * ball(m)
        X[alive] = x
        r = np.linalg.norm(x, axis=1)
        out = r >= 7
        if out.any():
            maxexit = max(maxexit, r[out].max())
        alive = alive[~out]
        step += 1
    return hit / N, visits / N, hist / N, step, maxexit


def separated(m, sep):
    P = []
    for p in ball(40 * m):
        if all(np.linalg.norm(p - q) >= sep for q in P):
            P.append(p)
            if len(P) == m:
                break
    return np.array(P)


print("== 1. the walk (d = 1, |w| = 1, Lambda = 2)")
w = np.array([0.0, 0.0, -1.0])
U = 11 * ball(400000)
for name, Y, s, N in (
    ("one point at distance 2 from w", np.array([[0, 0, 0.999]]), 0.1, 200000),
    ("one point at distance 2 from w", np.array([[0, 0, 0.999]]), 0.02, 200000),
    ("one point at distance 2 from w", np.array([[0, 0, 0.999]]), 0.005, 400000),
    ("separated set", separated(30, 0.5), 0.05, 40000),
    ("separated set", separated(200, 0.25), 0.025, 40000),
    ("separated set", separated(600, 0.15), 0.015, 20000),
):
    hit, vis, hist, steps, mx = walk(Y, s, 2, w, N)
    inU = np.linalg.norm(U, axis=1) < 7
    ds = np.maximum(cKDTree(Y).query(U[inU])[0], s)
    vol = np.bincount(np.minimum((np.log2(ds / s) + 1e-12).astype(int), 39), minlength=40) / len(U) * 4 * np.pi * 11 ** 3 / 3
    if len(Y) == 1:
        e = s * 2.0 ** np.arange(41)
        vol = np.array([4 * np.pi / 3 * (e[k + 1] ** 3 - (e[k] ** 3 if k else 0)) for k in range(40)])
    good = (vol > 0) & (hist * N > 200) & (s * 2.0 ** np.arange(1, 41) <= 5)
    dens = hist[good] / vol[good] * (s * 2.0 ** np.arange(40)[good]) ** 2
    print(f"{name}: #Y = {len(Y):3d}, s = {s}: P(1<=tau<T) d/s: min {hit.min() / s:.2f}, mean {hit.mean() / s:.2f} (claim >= 0.125);"
          f" visits of B(y,s) times d/s: min {vis.min() / s:.3f} (claim >= {1 / 216:.4f}), max {vis.max() / s:.2f};"
          f" v d delta_s^2: max {dens.max():.2f}; longest walk {steps}; max |X_T| = {mx:.1f} (claim < 11)")

print("== 2. beta/lambda in fact 1 (n = 3)")
gx, gw = np.polynomial.legendre.leggauss(200)
rr = (gx + 1) / 2
rw = gw / 2 * 3 * rr ** 2
for lam in (0.1, 0.02, 0.01, 0.005, 0.001):
    b = 1 - lam / 4
    R2 = b * b + (rr[:, None] / 4) ** 2 + 2 * b * rr[:, None] / 4 * gx[None, :]
    W = rw[:, None] * gw[None, :] / 2
    z = lambda a: np.sum(W * R2 ** ((a - 1) / 2))
    lo, hi = 0.0, 0.5
    if not z(lo) > 1 > z(hi):
        print(f"lambda = {lam}: z(0) = {z(0.0):.4f}, z(1/2) = {z(0.5):.4f}: too large for fact 1 (lambda > lambda_0)")
        continue
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if z(mid) > 1 else (lo, mid)
    print(f"lambda = {lam}: beta = {lo:.6f}, beta/lambda = {lo / lam:.3f}, z(1/2) = {z(0.5):.4f}, z(0)(1-lambda/4) = {z(0.0) * b:.12f}")

print("== 3. radial functions: gain/lambda")


def moments(T, al, R):
    """integrals of f t^j over (0,T), j = 1, 2, 3; f = 1 for t < 1, t^-al for 1 < t < R"""
    T = np.minimum(T, R)
    out = []
    for j in (1, 2, 3):
        a = np.minimum(T, 1) ** (j + 1) / (j + 1)
        q = j + 1 - al
        out.append(a + np.where(T > 1, (np.maximum(T, 1) ** q - 1) / q, 0))
    return out


def average(rho, r, al, R):
    """mean of f over a ball of radius r whose centre has the norm rho"""
    lo, hi = np.abs(r - rho), r + rho
    L, H = moments(lo, al, R), moments(hi, al, R)
    core = np.where(r > rho, 4 * np.pi * L[1], 0)
    d1, d2, d3 = H[0] - L[0], H[1] - L[1], H[2] - L[2]
    ring = np.pi / rho * ((r * r - rho * rho) * d1 + 2 * rho * d2 - d3)
    return (core + ring) / (4 * np.pi * r ** 3 / 3)


def gain(lam, al, logR, n=4000):
    R = np.exp(logR)
    lx = np.linspace(-6, logR + 12, n)
    x = np.exp(lx)
    f = np.where(x < 1, 1, np.where(x < R, x ** -al, 0))
    F = f.copy()
    for q in np.concatenate([np.linspace(0.02, 3, 300), np.geomspace(3, 1e7, 200)]):
        r = q * x
        rho = np.maximum(x - lam * r, 1e-3 * x)
        F = np.maximum(F, average(rho, r, al, R))
    w_ = x ** 3 * (lx[1] - lx[0])
    return np.sum((F ** 3 - f ** 3) * w_) / np.sum(f ** 3 * w_)


for lam, es in ((0.0, (0.5, 1, 2, 4, 8, 16)), (0.05, (0.5, 1, 2, 4, 8, 12, 14, 16, 19)),
                (0.025, (0.5, 1, 2, 4, 8, 12, 16, 20, 28, 36)), (0.0125, (0.5, 1, 2, 4, 8, 10, 12, 14, 16, 24, 40))):
    unit = lam if lam else 0.025
    row = []
    for e in es:
        al = 1 - e * unit
        row.append((gain(lam, al, min(180.0, 12 / (1 - al))) / unit, e))
    assert all(np.isfinite(q[0]) for q in row)
    print(f"lambda = {lam}: gain/{'lambda' if lam else unit} for alpha = 1 - e*{unit}: "
          + "; ".join(f"e = {e}: {q:.2f}" for q, e in row) + f";  minimum {min(row)[0]:.2f} at e = {min(row)[1]}", flush=True)
