# Curated by Paata Ivanisvili
# Sanity checks (evidence only, never used as proof) for blind_reconstruction_A.md.
import math
import random

import mpmath as mp
import numpy as np

rng = np.random.default_rng(1)
random.seed(1)


def check_covariance():
    """Lemma 1: log(cos d + 2 s sin d + s^2) - 4 s^2 <= -2 d^2/(3 pi^2)."""
    d = np.linspace(0, math.pi / 2, 2001)[:, None]
    s = np.concatenate([np.linspace(0, 2, 2001), np.linspace(2, 50, 500)])[None, :]
    lhs = np.log(np.cos(d) + 2 * s * np.sin(d) + s**2) - 4 * s**2
    print("(1) covariance inequality, max of lhs - rhs:", float((lhs + 2 * d**2 / (3 * math.pi**2)).max()))


def check_top4():
    """Lemma 4: b1+..+b4 >= (sum b_i^{m/2})^{2/m} for decreasing b in R^{2^m}."""
    for m in range(2, 7):
        worst = math.inf
        for _ in range(20000):
            b = np.sort(rng.random(2**m) ** rng.integers(1, 12))[::-1]
            if rng.random() < 0.3:
                b[4:] = b[3]
            worst = min(worst, b[:4].sum() / (b ** (m / 2)).sum() ** (2 / m))
        print(f"(2) m={m}: min ratio top4/norm = {worst:.6f}")


def best_subtree(cells, level, m):
    """Largest number of points of `cells` on leaves of a 4-ary subtree."""
    if not cells:
        return 0
    if level == 0:
        return 1
    half = 1 << (level - 1)
    kids = {}
    for c in cells:
        key = tuple(int(x >= half) for x in c)
        kids.setdefault(key, []).append(tuple(x - half if x >= half else x for x in c))
    vals = sorted((best_subtree(v, level - 1, m) for v in kids.values()), reverse=True)
    return sum(vals[:4])


def check_subtree():
    """Lemma 4 for sets of leaves: best 4-ary subtree catches >= |S|^{2/m} leaves."""
    for m, level in [(3, 4), (4, 3)]:
        worst = math.inf
        side = 1 << level
        for _ in range(60):
            p = 10 ** rng.uniform(-2.5, 0)
            grid = np.argwhere(rng.random((side,) * m) < p)
            if rng.random() < 0.5 and len(grid):
                grid = grid[(grid < side // 2).all(axis=1)]
            cells = [tuple(int(v) for v in g) for g in grid]
            if cells:
                worst = min(worst, best_subtree(cells, level, m) / len(cells) ** (2 / m))
        print(f"(2') m={m}: min of (subtree leaves)/|S|^(2/m) = {worst:.4f}")


def cov_matrix(points, n):
    """Exact covariance of (F, dF/du1, dF/du2) at chart points, m=2, F = rho * P."""
    mp.mp.dps = 120
    size = 3 * len(points)
    mat = mp.matrix(size, size)

    def k(u, v):
        return (1 + (u[0] * v[0] + u[1] * v[1]) / n) ** n

    for i, u in enumerate(points):
        for j, v in enumerate(points):
            a = 1 + (u[0] * v[0] + u[1] * v[1]) / n
            base = a ** (n - 2)
            mat[3 * i, 3 * j] = base * a * a
            for p in range(2):
                mat[3 * i, 3 * j + 1 + p] = base * a * u[p]
                mat[3 * i + 1 + p, 3 * j] = base * a * v[p]
                for q in range(2):
                    mat[3 * i + 1 + p, 3 * j + 1 + q] = base * (a * (p == q) + (1 - mp.mpf(1) / n) * v[p] * u[q])
    return mat


def check_density():
    """Lemma 2, one cluster, m=k=2: -1/2 log det <= C r^4 + 6 sum log(4r/|xi-xj|)."""
    n = 40000
    for r, cnt in [(1, 1), (2, 4), (3, 9)]:
        worst = -math.inf
        for trial in range(25):
            scale = 10.0 ** (-rng.integers(0, 13)) if trial % 2 else 1.0
            pts = []
            centre = rng.uniform(-r, r, 2)
            for i in range(cnt):
                if trial % 2 and i % 2:
                    base = np.array([float(pts[-1][0]), float(pts[-1][1])])
                    step = rng.normal(size=2) * scale
                    pts.append((mp.mpf(base[0]) + mp.mpf(step[0]), mp.mpf(base[1]) + mp.mpf(step[1])))
                elif trial % 4 == 2:
                    x = centre + np.array([0.0, 1.0]) * rng.uniform(-0.6, 0.6)
                    pts.append((mp.mpf(x[0]), mp.mpf(x[1])))
                else:
                    x = rng.uniform(-r, r, 2)
                    pts.append((mp.mpf(x[0]), mp.mpf(x[1])))
            logdet = mp.log(mp.det(cov_matrix(pts, n)))
            pair = sum(
                mp.log(4 * r / mp.sqrt((pts[i][0] - pts[j][0]) ** 2 + (pts[i][1] - pts[j][1]) ** 2))
                for i in range(cnt)
                for j in range(i)
            )
            worst = max(worst, float((-logdet / 2 - 6 * pair) / r**4))
        print(f"(3) r={r}, N={cnt}: max of (-1/2 log det - 6*sum log)/r^4 = {worst:.3f} (bounded => Lemma 2 consistent)")


def check_norm():
    """Lemma 2(e): ||G|| <= C A_g for the explicit test functions (m=2)."""
    n = 40000
    worst = -math.inf
    for _ in range(12):
        r = 2
        x = rng.uniform(-1.5 * r, 1.5 * r, (4, 2))
        e = np.array([math.cos(1.0), math.sin(1.0)])
        poly = {(0, 0): 1.0}

        def mul(p, q):
            out = {}
            for (a, b), c in p.items():
                for (a2, b2), c2 in q.items():
                    out[(a + a2, b + b2)] = out.get((a + a2, b + b2), 0.0) + c * c2
            return out

        logA = 3 * r * r
        for j in range(3):
            lin = {(1, 0): e[0], (0, 1): e[1], (0, 0): -float(e @ x[j])}
            poly = mul(mul(poly, lin), lin)
        logA += (2 * 4 - 1) * math.log(3 * r)
        for _y in range(5):
            D = rng.uniform(12 * r, 60 * r)
            th = rng.uniform(0, 2 * math.pi)
            u = np.array([math.cos(th), math.sin(th)]) / D
            lin = {(1, 0): u[0], (0, 1): u[1]}
            q4 = mul(mul(lin, lin), mul(lin, lin))
            q = {k_: -v for k_, v in q4.items()}
            q[(0, 0)] = q.get((0, 0), 0.0) + 1.0
            poly = mul(mul(poly, q), q)
        total = 0.0
        for (a, b), c in poly.items():
            d = a + b
            lw = math.lgamma(a + 1) + math.lgamma(b + 1) - sum(math.log1p(-i / n) for i in range(d))
            total += c * c * math.exp(lw)
        worst = max(worst, 0.5 * math.log(total) - logA)
    print(f"(4) max of log||G|| - log A_g (without the common denominators) = {worst:.3f}")


if __name__ == "__main__":
    check_covariance()
    check_top4()
    check_subtree()
    check_density()
    check_norm()
