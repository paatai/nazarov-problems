# Curated by Paata Ivanisvili
# Adversarial test of the pointwise bounds in the proof of Proposition 3.4:
# random configurations with deviations on widely different scales; prints the largest ratio
# F / (claimed bound without constant) for each type (T0)-(T3).
import numpy as np
from itertools import combinations

rng = np.random.default_rng(1)


def omega(t):
    t = np.maximum(t, 1e-300)
    return t * np.log(np.e + 1.0 / t)


def vol(rows):
    """volume of the parallelepiped spanned by the rows (modified Gram-Schmidt, vectorized)"""
    v = rows.copy()
    out = np.ones(v.shape[0])
    for i in range(v.shape[1]):
        nr = np.sqrt((v[:, i] ** 2).sum(1))
        out *= nr
        q = v[:, i] / np.maximum(nr, 1e-300)[:, None]
        for j in range(i + 1, v.shape[1]):
            v[:, j] -= (v[:, j] * q).sum(1)[:, None] * q
    return out


def F_of(P):
    """P: (n,d,d) rows are unit vectors. F = |det| |log r|."""
    n, d, _ = P.shape
    det = vol(P)
    logs = np.zeros(n)
    for i in range(d):
        idx = [j for j in range(d) if j != i]
        logs += np.log(np.maximum(vol(P[:, idx, :]), 1e-300))
    lr = (d - 2) * np.log(np.maximum(det, 1e-300)) - logs
    return det * np.abs(lr)


def dev(n, d, i, rmax, lo=-9.0):
    """xi in e_i^perp with independent log-uniform coordinates, |xi_k| <= rmax."""
    x = rmax * 10 ** (rng.uniform(lo, 0, (n, d))) * rng.choice([-1, 1], (n, d))
    x[:, i] = 0
    return x


def pt(xi, i):
    v = xi.copy()
    v[:, i] = 1
    return v / np.linalg.norm(v, axis=1, keepdims=True)


def mu(x):
    return np.sort(np.abs(x), axis=1)[:, -3]


def second(a):
    return np.sort(np.abs(a), axis=1)[:, -2]


def T0(n, d, r):
    xs = [dev(n, d, i, r) for i in range(d)]
    P = np.stack([pt(xs[i], i) for i in range(d)], 1)
    nr = np.stack([np.linalg.norm(x, axis=1) for x in xs], 1)
    prod = nr.sum(1) ** 2 - (nr**2).sum(1)
    m = sum(mu(P[:, i]) for i in range(d))
    return (F_of(P) / (prod + m)).max()


def T1(n, d, r):
    i, l = 0, 1
    J = list(range(2, d))
    x = dev(n, d, i, r)
    close = rng.random(n) < 0.5
    y = np.where(close[:, None], x + dev(n, d, i, r), dev(n, d, i, r))
    zs = [dev(n, d, k, r) for k in J]
    P = np.stack([pt(x, i), pt(y, i)] + [pt(z, k) for z, k in zip(zs, J)], 1)
    D = y - x
    nD = np.linalg.norm(D, axis=1)
    nx, ny = np.linalg.norm(x, axis=1), np.linalg.norm(y, axis=1)
    z = sum(np.linalg.norm(q, axis=1) for q in zs)
    prod = nx * ny + (nx + ny) * z
    b = nD * omega(second(D) / nD) + nD * omega(np.minimum(nx, ny) + z) + mu(P[:, 0]) + mu(P[:, 1]) + prod
    ok = nD > 1e-12
    return (F_of(P)[ok] / b[ok]).max()


def T2(n, d, r):
    l = d - 1
    q = 10 ** rng.uniform(-9, 0, (n, d)) * rng.choice([-1, 1], (n, d))
    q /= np.linalg.norm(q, axis=1, keepdims=True)
    # keep only q outside all caps of radius r
    aq = np.sort(np.abs(q), axis=1)
    ok = aq[:, -2] > r * aq[:, -1]
    q = q[ok]
    n = len(q)
    zs = [dev(n, d, k, r) for k in range(d - 1)]
    P = np.stack([q] + [pt(z, k) for z, k in zip(zs, range(d - 1))], 1)
    z = sum(np.linalg.norm(a, axis=1) for a in zs)
    b = omega(mu(q)) + omega(z)
    return (F_of(P) / b).max(), n


def T3(n, d, r):
    # three vertices in one cap
    xs = [dev(n, d, 0, r) for _ in range(3)]
    rest = [pt(dev(n, d, k, r), k) for k in range(1, d - 2)]
    P = np.stack([pt(x, 0) for x in xs] + rest, 1)
    nr = [np.linalg.norm(x, axis=1) for x in xs]
    b = sum(nr[a] * omega(nr[c]) for a in range(3) for c in range(3) if a != c)
    out = [(F_of(P) / b).max()]
    if d >= 4:
        xs = [dev(n, d, 0, r) for _ in range(2)] + [dev(n, d, 1, r) for _ in range(2)]
        ii = [0, 0, 1, 1]
        rest = [pt(dev(n, d, k, r), k) for k in range(2, d - 2)]
        P = np.stack([pt(x, i) for x, i in zip(xs, ii)] + rest, 1)
        nr = [np.linalg.norm(x, axis=1) for x in xs]
        b = sum(nr[a] * omega(nr[c]) + nr[c] * omega(nr[a]) for a in (0, 1) for c in (2, 3))
        out.append((F_of(P) / b).max())
    return out


if __name__ == "__main__":
    n, r = 60000, 0.1
    for d in (3, 4, 5):
        print("d", d, "T0 %.3f" % T0(n, d, r), "T1 %.3f" % T1(n, d, r), "T2 %.3f (n=%d)" % T2(n, d, r),
              "T3", ["%.3f" % v for v in T3(n, d, r)], flush=True)
