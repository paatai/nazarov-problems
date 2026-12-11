"""Evidence only. Monte Carlo estimate of Out_lam(U)/|U| = P(c + (delta(c)/lam) X in Z), c uniform in U, X uniform in K.

Cases (U = open unit ball of the same norm as K, so delta(c) = 1 - ||c||_K):
  ball:  K = U = Euclidean unit ball      (R2 bound (8/lam) exp(-n lam^2/32))
  l1:    K = U = cross-polytope B_1^n     (R2 bound (8/lam)(exp(-n lam^2/512) + exp(-0.19 n)))
  cube:  K = U = [-1,1]^n                 (Remark 8.2: ratio >= (1-lam)/2 for every n)
R1 predicts ratio <= 29 (1-lam) for lam >= 1/2 in all cases.
"""
import numpy as np

rng = np.random.default_rng(2026)


def unif_ball(m, n, kind):
    r = rng.random(m) ** (1.0 / n)
    if kind == "ball":
        g = rng.standard_normal((m, n))
        th = g / np.linalg.norm(g, axis=1, keepdims=True)
    elif kind == "l1":
        e = rng.exponential(1.0, (m, n)) * rng.choice([-1.0, 1.0], (m, n))
        th = e / np.abs(e).sum(axis=1, keepdims=True)
    else:
        return rng.uniform(-1, 1, (m, n))
    return r[:, None] * th


def norm(x, kind):
    if kind == "ball":
        return np.linalg.norm(x, axis=1)
    if kind == "l1":
        return np.abs(x).sum(axis=1)
    return np.abs(x).max(axis=1)


def out_ratio(n, lam, kind, m):
    hits, done = 0, 0
    while done < m:
        b = min(4000, m - done)
        c = unif_ball(b, n, kind)
        d = 1.0 - norm(c, kind)
        x = unif_ball(b, n, kind)
        y = c + (d / lam)[:, None] * x
        hits += np.count_nonzero(norm(y, kind) >= 1.0)
        done += b
    p = hits / m
    return p, np.sqrt(p * (1 - p) / m)


def main():
    m = 40000
    print(f"{'kind':5s} {'n':>5s} {'lam':>5s} {'Out/|U|':>9s} {'+-':>7s} {'(1-lam)':>8s} {'R2 bound':>9s}")
    for kind in ["ball", "l1", "cube"]:
        for lam in [0.25, 0.5, 0.9]:
            for n in [2, 10, 50, 200, 1000]:
                p, se = out_ratio(n, lam, kind, m)
                if kind == "ball":
                    bnd = 8 / lam * np.exp(-n * lam**2 / 32)
                elif kind == "l1":
                    bnd = 8 / lam * (np.exp(-n * lam**2 / 512) + np.exp(-0.19 * n))
                else:
                    bnd = float("nan")
                print(f"{kind:5s} {n:5d} {lam:5.2f} {p:9.4f} {se:7.4f} {1 - lam:8.2f} {bnd:9.3g}")


if __name__ == "__main__":
    main()
