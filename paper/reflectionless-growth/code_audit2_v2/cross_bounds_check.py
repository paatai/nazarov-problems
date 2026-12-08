"""Audit 2 (version 2): direct numerical test of the Cross-term bounds of Proposition 10.7(ii) and
Proposition 12.1(ii) (evidence only).  These bounds do not use the reflectionless property; the proofs use only
(10.3), (10.6), the support/mass bounds and, in 12.1, the slow profile (12.3).  We use atomic measures in R^3
(not nice, so Upsilon is replaced by the true sup over G of the cut energy, as in the paper's own test), choose
G as the half of the window with the smallest cut energy, compute Cross(psi_G) exactly as a double sum, and
compare it with the printed right-hand side.  Also checks the pointwise bound (10.3) on random pairs.
"""
import numpy as np

rng = np.random.default_rng(20261208)


def cut_energy_steps(X, w, p, s):
    r = np.linalg.norm(X - p, axis=1)
    o = np.argsort(r)
    r, X, w = r[o], X[o], w[o]
    D = np.linalg.norm(X[:, None] - X[None, :], axis=2)
    with np.errstate(divide="ignore"):
        P = np.where(r[None, :] > r[:, None], w[:, None] * w[None, :] * D ** (-s), 0.0)
    S = P.cumsum(0).cumsum(1)
    n = len(r)
    k = np.arange(n - 1)
    return r, S[k, n - 1] - S[k, k]  # value on [r_k, r_{k+1})


def choose_G(X, w, p, s, lo, hi):
    """G = sublevel set of Y_nu on [lo,hi] of measure >= (hi-lo)/2; returns intervals and sup_G Y."""
    if len(w) < 2:
        return [(lo, hi)], 0.0
    r, Y = cut_energy_steps(X, w, p, s)
    knots = np.unique(np.concatenate([[lo, hi], r[(r > lo) & (r < hi)]]))
    pieces = []
    for a, b in zip(knots[:-1], knots[1:]):
        k = np.searchsorted(r, a, side="right") - 1
        y = Y[k] if 0 <= k < len(Y) else 0.0
        pieces.append((y, a, b))
    pieces.sort()
    G, tot, sup = [], 0.0, 0.0
    for y, a, b in pieces:
        G.append((a, b))
        tot += b - a
        sup = y
        if tot >= (hi - lo) / 2:
            break
    return G, sup


def psi_G(rr, G):
    Gm = sum(b - a for a, b in G)
    out = np.zeros_like(rr)
    for a, b in G:
        out += np.clip(b - np.maximum(rr, a), 0, None)
    return out / Gm


def cross(X, w, p, psi_fun):
    r = np.linalg.norm(X - p, axis=1)
    ps = psi_fun(r)
    m = (X * (w * ps)[:, None]).sum(0) / (w * ps).sum()
    a2 = ((X - m) ** 2).sum(1)
    D = np.linalg.norm(X[:, None] - X[None, :], axis=2)
    np.fill_diagonal(D, 1.0)
    C = 0.25 * (a2[:, None] - a2[None, :]) * (ps[:, None] - ps[None, :]) / D ** (s_glob + 1)
    np.fill_diagonal(C, 0.0)
    return float((w[:, None] * w[None, :] * C).sum()), m


def random_direction(n):
    v = rng.normal(size=(n, 3))
    return v / np.linalg.norm(v, axis=1)[:, None]


def sample_annulus(n, rlo, rhi, kind):
    if kind == "blob":
        c = random_direction(1)[0] * rng.uniform(rlo, rhi)
        return c + rng.uniform(1e-3, 0.05) * rlo * rng.normal(size=(n, 3))
    if kind == "filament":
        e = random_direction(1)[0]
        return np.outer(rng.uniform(rlo, rhi, n), e) + 1e-3 * rlo * rng.normal(size=(n, 3))
    if kind == "chain":
        e = random_direction(1)[0]
        cen = np.linspace(rlo, rhi, 12)
        return np.outer(rng.choice(cen, n), e) + 1e-3 * rlo * rng.normal(size=(n, 3))
    if kind == "shell":
        return random_direction(n) * rng.uniform(rlo, rlo * 1.001, (n, 1))
    return random_direction(n) * rng.uniform(rlo, rhi, (n, 1))


def test_prop_10_7(s, trials=60):
    worst = 0.0
    for _ in range(trials):
        rho, lam = 1.0, rng.choice([16.0, 24.0, 40.0])
        p = np.zeros(3)
        n_in = int(rng.integers(20, 120))
        Xin = random_direction(n_in) * rho * rng.uniform(0, 1, (n_in, 1)) ** rng.uniform(0.3, 3)
        win = rng.exponential(size=n_in)
        M = win.sum()
        eta = rng.uniform(1e-3, 1 / 16)
        kind = rng.choice(["blob", "filament", "chain", "shell", "uniform"])
        n_a = int(rng.integers(10, 150))
        Xa = sample_annulus(n_a, rho * 1.0001, lam * rho / 2, kind)
        ra = np.linalg.norm(Xa, axis=1)
        keep = (ra > rho) & (ra <= lam * rho / 2)
        Xa = Xa[keep]
        if len(Xa) < 2:
            continue
        wa = rng.exponential(size=len(Xa))
        wa *= eta * M / wa.sum()
        G, Ystar = choose_G(Xa, wa, p, s, 2 * rho, 4 * rho)
        X = np.vstack([Xin, Xa]); w = np.concatenate([win, wa])
        Cr, m = cross(X, w, p, lambda rr: psi_G(rr, G))
        b1 = rho ** (1 - s) * M ** 2 * (3.5 * eta + 0.25 * eta ** 2) + 6 * rho * Ystar if s <= 2 else np.inf
        b2 = rho ** (1 - s) * M ** 2 * (3.5 * eta + 2 ** (-1 - s) * eta ** 2) + 7 * rho * Ystar
        worst = max(worst, abs(Cr) / min(b1, b2))
    return worst


def test_prop_12_1(s, a, tau, trials=60):
    worst = 0.0
    for _ in range(trials):
        rho = 1.0
        T = tau * rho
        lam = 8 * tau * rng.uniform(1, 2)
        p = np.zeros(3)
        n_in = int(rng.integers(20, 100))
        Xin = random_direction(n_in) * rho * rng.uniform(0, 1, (n_in, 1))
        win = rng.exponential(size=n_in)
        M = win.sum()
        # annulus with slow profile h(r) <= (r/rho)^a M: place mass in shells of radii r_j with cumulative mass control
        kind = rng.choice(["blob", "filament", "chain", "uniform"])
        pts, wts = [], []
        radii = np.geomspace(1.05 * rho, lam * rho / 2, int(rng.integers(4, 12)))
        prev = 0.0
        for rj in radii:
            cap = 0.999 * ((rj / rho) ** a * M - M if rj >= 2 * rho else (2 ** a - 1) * M)
            if cap <= prev:
                continue
            add = rng.uniform(0.3, 1.0) * (cap - prev)
            k = int(rng.integers(3, 25))
            P = sample_annulus(k, rj * 0.98, rj, kind)
            rr = np.linalg.norm(P, axis=1)
            P = P[(rr > rho) & (rr <= rj)]
            if len(P) == 0:
                continue
            ww = rng.exponential(size=len(P)); ww *= add / ww.sum()
            pts.append(P); wts.append(ww); prev += add
        if not pts:
            continue
        Xa = np.vstack(pts); wa = np.concatenate(wts)
        ra = np.linalg.norm(Xa, axis=1)
        # verify (12.3)
        o = np.argsort(ra)
        h = np.cumsum(wa[o])
        assert np.all(h <= np.maximum((ra[o] / rho) ** a * M, 0) + 1e-9)
        near = ra <= 3 * T
        G, Ystar = choose_G(Xa[near], wa[near], p, s, T, 2 * T) if near.sum() >= 2 else ([(T, 2 * T)], 0.0)
        X = np.vstack([Xin, Xa]); w = np.concatenate([win, wa])
        Cr, m = cross(X, w, p, lambda rr: psi_G(rr, G))
        bound = 4.5 * T * Ystar + (13 * 2 ** (s - 1) + 26) * tau ** (2 * a) * T ** (1 - s) * M ** 2
        worst = max(worst, abs(Cr) / bound)
    return worst


def check_10_3(s, n=200000):
    x = rng.normal(size=(n, 3)) * rng.uniform(0.01, 5, (n, 1)); y = rng.normal(size=(n, 3)) * rng.uniform(0.01, 5, (n, 1))
    m = rng.normal(size=(n, 3))
    dpsi = rng.uniform(-1, 1, n)
    d = np.linalg.norm(x - y, axis=1)
    c = 0.25 * (((x - m) ** 2).sum(1) - ((y - m) ** 2).sum(1)) * dpsi / d ** (s + 1)
    mn = np.minimum(np.linalg.norm(x - m, axis=1), np.linalg.norm(y - m, axis=1))
    bnd = (d ** (1 - s) / 4 + mn / (2 * d ** s)) * np.abs(dpsi)
    return float(np.max(np.abs(c) / bnd))


if __name__ == "__main__":
    for s in [1.2, 1.5, 1.8, 2.0, 2.5, 3.0]:
        print(f"(10.3) pointwise, s={s}: max |c|/bound = {check_10_3(s):.6f} (must be <= 1)")
    for s in [1.2, 1.5, 1.8, 2.0, 2.5]:
        s_glob = s
        print(f"Prop 10.7(ii), s={s}: max |Cross|/bound = {test_prop_10_7(s):.4f} (must be <= 1)")
    for s, a in [(1.5, 0.2), (1.8, 0.35), (2.0, 0.45), (2.5, 0.3), (3.0, 0.25)]:
        for tau in [2.0, 6.0]:
            s_glob = s
            print(f"Prop 12.1(ii), s={s}, a={a}, tau={tau}: max |Cross|/bound = {test_prop_12_1(s, a, tau):.4f} (must be <= 1)")
