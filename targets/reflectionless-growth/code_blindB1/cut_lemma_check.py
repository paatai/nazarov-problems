"""Evidence for J1 (cut lemma). For finite atomic measures nu in R^3 (atoms allowed in J1),
Y_nu(t) = sum_{r_i <= t < r_j} w_i w_j |x_i - x_j|^{-s} is a step function of t that changes only at the
atom radii, so the measure of {t in I : Y > A m^2 L^{-s}} is computed exactly. We report

    A_emp := min{A : |{t in I : Y_nu(t) > A m^2 L^{-s}}| <= L/2}

and compare it with the proven constant A_s = 4 C_s^2. Evidence only.
"""
import numpy as np

rng = np.random.default_rng(12345)


def A_proven(s):
    Cs = 2 ** ((s + 1) / 2) * (1 - 2 ** (-(2 - s) / 2)) ** -0.5 * (1 - 2 ** (-(2 - s) / 4)) ** -1
    return 4 * Cs ** 2


def Y_steps(X, w, s, p):
    """Return sorted radii and Y_k (k=1..N-1): value of Y on [r_(k-1), r_(k))."""
    r = np.linalg.norm(X - p, axis=1)
    order = np.argsort(r, kind="stable")
    X, w, r = X[order], w[order], r[order]
    diff = X[:, None, :] - X[None, :, :]
    dist = np.sqrt((diff ** 2).sum(-1))
    np.fill_diagonal(dist, np.inf)
    W = np.outer(w, w) * dist ** (-s)
    a = np.tril(W, -1).sum(axis=1)  # a_k = sum_{i<k} W_ki
    b = np.triu(W, 1).sum(axis=1)   # b_k = sum_{j>k} W_kj
    Y = np.concatenate([[0.0], np.cumsum(b - a)])  # Y[k] = sum_{i<k<=j} W_ij
    return r, Y


def A_emp(X, w, s, p, T1, T2):
    r, Y = Y_steps(X, w, s, p)
    m = w.sum()
    L = T2 - T1
    N = len(r)
    vals, lens = [], []
    # Y = 0 for t < r_0 and t >= r_{N-1}
    lens.append(max(0.0, min(T2, r[0]) - T1)); vals.append(0.0)
    lens.append(max(0.0, T2 - max(T1, r[-1]))); vals.append(0.0)
    lo = np.maximum(r[:-1], T1)
    hi = np.minimum(r[1:], T2)
    ln = np.clip(hi - lo, 0, None)
    vals = np.concatenate([vals, Y[1:N]])
    lens = np.concatenate([lens, ln])
    idx = np.argsort(-vals)
    c = np.cumsum(lens[idx])
    k = np.searchsorted(c, L / 2 - 1e-15)
    k = min(k, len(c) - 1)
    ystar = vals[idx][k]
    return ystar / (m ** 2 * L ** (-s))


def ball(N):
    Z = rng.normal(size=(N, 3)); Z /= np.linalg.norm(Z, axis=1)[:, None]
    return Z * rng.random(N)[:, None] ** (1 / 3), np.ones(N) / N, (0.0, 1.0)


def ray(N):
    u = (np.arange(N) + 0.5) / N
    e = np.array([1.0, 0, 0])
    X = u[:, None] * e[None, :] + 1e-9 * rng.normal(size=(N, 3))
    return X, np.ones(N) / N, (0.0, 1.0)


def radial_cantor(depth, dim):
    """Cantor set of Hausdorff dimension dim on [0,1] (2 pieces of ratio 2^{-1/dim}), placed on a ray."""
    ratio = 2 ** (-1 / dim)
    pts = np.array([0.0]); length = 1.0
    for _ in range(depth):
        length_new = length * ratio
        pts = np.concatenate([pts, pts + (length - length_new)])
        length = length_new
    pts = pts + length / 2
    e = np.array([1.0, 0, 0])
    X = pts[:, None] * e[None, :] + 1e-12 * rng.normal(size=(len(pts), 3))
    return X, np.ones(len(pts)) / len(pts), (0.0, 1.0)


def clusters(nc, per, eps):
    """Inner ball (mass 1/2) + nc tiny dense clusters of radius eps at random radii in [1,2]."""
    Xin, win, _ = ball(400)
    cs = []
    for _ in range(nc):
        d = rng.normal(size=3); d /= np.linalg.norm(d)
        c = d * rng.uniform(1, 2)
        Z = rng.normal(size=(per, 3)); Z /= np.linalg.norm(Z, axis=1)[:, None]
        cs.append(c + eps * Z * rng.random(per)[:, None] ** (1 / 3))
    Xc = np.concatenate(cs)
    w = np.concatenate([win * 0.5, np.ones(len(Xc)) * 0.5 / len(Xc)])
    return np.concatenate([Xin, Xc]), w, (1.0, 2.0)


def close_spheres(N, delta):
    """Two concentric spheres of radii 1 and 1+delta, uniform points; worst cut t in [1,1+delta)."""
    Z = rng.normal(size=(N, 3)); Z /= np.linalg.norm(Z, axis=1)[:, None]
    rad = np.where(np.arange(N) % 2 == 0, 1.0, 1.0 + delta)
    return Z * rad[:, None], np.ones(N) / N, (1.0 - 0.5 * delta, 1.0 + 1.5 * delta)


if __name__ == "__main__":
    p = np.zeros(3)
    print("A_proven:", {s: f"{A_proven(s):.3g}" for s in [0.5, 1.2, 1.5, 1.8, 1.95]})
    tests = [
        ("ball N=2000", lambda: ball(2000)),
        ("ray N=1000", lambda: ray(1000)),
        ("ray N=3000", lambda: ray(3000)),
        ("clusters 20x60 eps=1e-3", lambda: clusters(20, 60, 1e-3)),
        ("clusters 200x8 eps=1e-4", lambda: clusters(200, 8, 1e-4)),
        ("close spheres N=2000 delta=1e-2", lambda: close_spheres(2000, 1e-2)),
    ]
    for s in [0.5, 1.2, 1.5, 1.8, 1.95]:
        out = []
        for name, gen in tests:
            X, w, (T1, T2) = gen()
            out.append(f"{name}: {A_emp(X, w, s, p, T1, T2):.3g}")
        for depth in [9, 11]:
            X, w, (T1, T2) = radial_cantor(depth, s / 2 if s < 2 else 0.99)
            out.append(f"cantor dim s/2 depth={depth}: {A_emp(X, w, s, p, T1, T2):.3g}")
        print(f"s={s}: A_emp -> " + " | ".join(out))
    # failure for s >= 2: discretized radial segment, A_emp grows with N
    for s in [2.0, 2.2]:
        vals = []
        for N in [250, 500, 1000, 2000, 4000]:
            X, w, (T1, T2) = ray(N)
            vals.append(f"N={N}: {A_emp(X, w, s, p, T1, T2):.3g}")
        print(f"s={s} (J1 must fail): ray " + " | ".join(vals))
