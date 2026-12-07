"""Numerical evidence for the single-gap lemmas (S1), (S2) and for the obstruction (H_T).

All sets are relaxed to densities g in [0,1] on a grid (the sup over sets equals the LP value in the limit of fine mixing).
Measures: kappa-concave densities on a finite interval K=(0,L), discretized into N cells.

  S1-true : J=(0,x0), constraints |B∩(y,x0)| <= delta (x0-y) for grid points y in J.
  S2-true : J=(a,b) interior, prefix constraints from a and suffix constraints from b.
  S1-HT / S2-HT : only the constraints along the Bourgain-Bobkov transport segments [x,T(x)], x in C,
            T the monotone map pushing mu_C = mu(.|C) to mu.
Target in all cases: mu(B∩J) <= chi(mu(J)), chi(u) = 1 - phi(1-u), phi(u) = (delta u^k + 1 - delta)^(1/k).
"""
import numpy as np
from scipy.optimize import linprog


def phi(u, k, d):
    u = np.asarray(u, dtype=float)
    if abs(k) < 1e-12:
        return u ** d
    return (d * u ** k + 1 - d) ** (1.0 / k)


def chi(u, k, d):
    return 1 - phi(1 - u, k, d)


def density_from_profile(h, k):
    """h: positive profile; concave for k>0 (p = h^{(1-k)/k}), any for k=0 (p = exp(h)), convex for k<0."""
    if abs(k) < 1e-12:
        return np.exp(h - h.max())
    return h ** ((1 - k) / k)


def random_profile(xc, k, rng, L):
    """Random piecewise-linear profile of the right convexity type, evaluated at cell centers xc."""
    m = rng.integers(2, 6)
    if k > 1e-12:
        # concave positive: min of affine functions, all positive on [0,L]
        vals = np.full_like(xc, np.inf)
        for _ in range(m):
            x1 = rng.uniform(-0.5 * L, 1.5 * L)
            slope = rng.normal() * 3 / L
            c = rng.uniform(0.05, 1.0)
            vals = np.minimum(vals, c + slope * (xc - x1) + abs(slope) * 2 * L)
        vals = vals - vals.min() + rng.uniform(1e-3, 0.3) * (vals.max() - vals.min() + 1e-9)
        return vals
    if abs(k) < 1e-12:
        vals = np.full_like(xc, np.inf)
        for _ in range(m):
            x1 = rng.uniform(-0.5 * L, 1.5 * L)
            slope = rng.normal() * 6 / L
            vals = np.minimum(vals, slope * (xc - x1))
        return vals
    # k<0: convex positive profile = max of affine functions, shifted positive
    vals = np.full_like(xc, -np.inf)
    for _ in range(m):
        x1 = rng.uniform(-0.5 * L, 1.5 * L)
        slope = rng.normal() * 3 / L
        vals = np.maximum(vals, slope * (xc - x1))
    vals = vals - vals.min() + rng.uniform(0.02, 1.0) * (vals.max() - vals.min() + 1e-9)
    return vals


def model_density(xc, k):
    if abs(k) < 1e-12:
        return np.exp(-xc)
    return np.clip(1 - k * xc, 1e-300, None) ** (1.0 / k - 1)


def solve_lp(weights, A_ub, b_ub):
    n = len(weights)
    res = linprog(-weights, A_ub=A_ub, b_ub=b_ub, bounds=[(0, 1)] * n, method="highs")
    if res.status != 0:
        raise RuntimeError(res.message)
    return -res.fun, res.x


class Config:
    def __init__(self, p, L):
        self.N = len(p)
        self.L = L
        self.h = L / self.N
        self.edges = np.linspace(0, L, self.N + 1)
        self.xc = 0.5 * (self.edges[1:] + self.edges[:-1])
        w = p * self.h
        self.w = w / w.sum()  # cell masses
        self.F = np.concatenate([[0], np.cumsum(self.w)])  # cdf at edges

    def cdf(self, x):
        return np.interp(x, self.edges, self.F)

    def icdf(self, q):
        return np.interp(q, self.F, self.edges)


def suffix_matrix(nJ):
    """row j: sum_{i>=j} g_i  (cells j..nJ-1), i.e. |B ∩ (edge_j, x0)| / h"""
    return np.triu(np.ones((nJ, nJ)))


def prefix_matrix(nJ):
    """row j: sum_{i<=j} g_i"""
    return np.tril(np.ones((nJ, nJ)))


def s1_true(cfg, i0, k, d):
    """J = cells [0,i0) = (0,x0)."""
    h = cfg.h
    x0 = cfg.edges[i0]
    A = suffix_matrix(i0) * h
    y = cfg.edges[:i0]
    b = d * (x0 - y)
    val, g = solve_lp(cfg.w[:i0], A, b)
    s = 1 - cfg.F[i0]
    return val, chi(1 - s, k, d), g


def s1_HT(cfg, i0, k, d, nx=400):
    """Only the constraints along transport segments [T(x), x], x in C=[x0,L)."""
    h = cfg.h
    x0 = cfg.edges[i0]
    s = 1 - cfg.F[i0]
    xs = np.linspace(x0, cfg.L, nx, endpoint=False)
    # T: mu_C -> mu, monotone: F(T(x)) = (F(x) - F(x0)) / s
    T = cfg.icdf((cfg.cdf(xs) - cfg.F[i0]) / s)
    rows, rhs = [], []
    for x, t in zip(xs, T):
        if t >= x0:
            continue
        # cells fully/partially in (t, x0): use overlap fraction
        lo = cfg.edges[:i0]
        hi = cfg.edges[1:i0 + 1]
        ov = np.clip(np.minimum(hi, x0) - np.maximum(lo, t), 0, None)
        rows.append(ov)
        rhs.append(d * (x - t))
    val, g = solve_lp(cfg.w[:i0], np.array(rows), np.array(rhs))
    return val, chi(1 - s, k, d), g


def s2_true(cfg, ia, ib, k, d):
    h = cfg.h
    nJ = ib - ia
    a, b = cfg.edges[ia], cfg.edges[ib]
    Ap = prefix_matrix(nJ) * h
    bp = d * (cfg.edges[ia + 1:ib + 1] - a)
    As = suffix_matrix(nJ) * h
    bs = d * (b - cfg.edges[ia:ib])
    val, g = solve_lp(cfg.w[ia:ib], np.vstack([Ap, As]), np.concatenate([bp, bs]))
    muJ = cfg.F[ib] - cfg.F[ia]
    return val, chi(muJ, k, d), g


def s2_HT(cfg, ia, ib, k, d, nx=400):
    a, b = cfg.edges[ia], cfg.edges[ib]
    u = cfg.F[ia]
    v = 1 - cfg.F[ib]
    s = u + v
    lo = cfg.edges[ia:ib]
    hi = cfg.edges[ia + 1:ib + 1]
    rows, rhs = [], []
    xl = np.linspace(0, a, nx, endpoint=False)[1:]
    Tl = cfg.icdf(cfg.cdf(xl) / s)
    for x, t in zip(xl, Tl):
        if t <= a:
            continue
        ov = np.clip(np.minimum(hi, t) - np.maximum(lo, a), 0, None)
        rows.append(ov)
        rhs.append(d * (t - x))
    xr = np.linspace(b, cfg.L, nx, endpoint=False)
    Tr = cfg.icdf((u + cfg.cdf(xr) - cfg.F[ib]) / s)
    for x, t in zip(xr, Tr):
        if t >= b:
            continue
        ov = np.clip(np.minimum(hi, b) - np.maximum(lo, t), 0, None)
        rows.append(ov)
        rhs.append(d * (x - t))
    val, g = solve_lp(cfg.w[ia:ib], np.array(rows), np.array(rhs))
    return val, chi(1 - s, k, d), g


if __name__ == "__main__":
    rng = np.random.default_rng(1)
    N, L = 600, 1.0
    out = []
    worst = {"s1": -1, "s2": -1, "s1HT": -9, "s2HT": -9}
    arg = {}
    for trial in range(240):
        k = rng.choice([-2.0, -1.0, -0.5, 0.0, 0.3, 0.6, 0.9])
        d = rng.choice([0.2, 0.4, 0.6, 0.8])
        cfgx = np.linspace(L / (2 * N), L - L / (2 * N), N)
        p = density_from_profile(random_profile(cfgx, k, rng, L), k)
        cfg = Config(p, L)
        i0 = int(rng.integers(N // 10, 9 * N // 10))
        v1, t1, _ = s1_true(cfg, i0, k, d)
        r = v1 / t1
        if r > worst["s1"]:
            worst["s1"], arg["s1"] = r, (k, d, trial)
        v1h, _, _ = s1_HT(cfg, i0, k, d, nx=300)
        rh = v1h / t1
        if rh > worst["s1HT"]:
            worst["s1HT"], arg["s1HT"] = rh, (k, d, trial)
        ia = int(rng.integers(N // 10, N // 2))
        ib = int(rng.integers(ia + N // 20, 9 * N // 10))
        v2, t2, _ = s2_true(cfg, ia, ib, k, d)
        r2 = v2 / t2
        if r2 > worst["s2"]:
            worst["s2"], arg["s2"] = r2, (k, d, trial)
        v2h, _, _ = s2_HT(cfg, ia, ib, k, d, nx=300)
        r2h = v2h / t2
        if r2h > worst["s2HT"]:
            worst["s2HT"], arg["s2HT"] = r2h, (k, d, trial)
    print("max ratio LP/chi:", worst)
    print("argmax:", arg)
    # model checks (equality expected for S1-true)
    for k in [-1.0, 0.0, 0.5]:
        for d in [0.3, 0.7]:
            Lm = 6.0 if k <= 0 else 1.0 / k
            cfgx = np.linspace(Lm / (2 * N), Lm - Lm / (2 * N), N)
            cfg = Config(model_density(cfgx, k), Lm)
            i0 = N // 3
            v1, t1, _ = s1_true(cfg, i0, k, d)
            # truncated model on (0,Lm) is kappa-concave; compare with the exact bound for it
            print(f"model k={k} d={d}: S1 LP={v1:.6f} chi={t1:.6f} ratio={v1/t1:.5f}")
