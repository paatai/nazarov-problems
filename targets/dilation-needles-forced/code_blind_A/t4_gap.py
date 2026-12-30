# Curated by Paata Ivanisvili
"""Uniform gap (the step "sufficient implies closure contains the needles").

For a needle (x0,z0) with y0 = x0+(1-delta)(z0-x0) we sample pairs (x,z) in C x K
whose segment passes through (almost) y0, also with x far away and with z beyond y0
up to the boundary of K, and compute
    gap = mes(A0 n [x,z]) - (1-delta)|x-z|,   A0 = {h <= 1-delta}.
Printed: the minimum of the gap over the pairs at distance >= eps from (x0,z0).
Expected: gap >= 0 always, positive minimum for every eps > 0, also for needles over
boundary points of D, near p in (E+), and for far away x.
"""
import numpy as np
from cases import ALL

d, N = 0.4, 60000
rng = np.random.default_rng(11)


def bisect(fun, lo, hi, it=60):
    for _ in range(it):
        mid = (lo + hi) / 2
        ok = fun(mid)
        lo, hi = np.where(ok, mid, lo), np.where(ok, hi, mid)
    return lo


for cls in ALL:
    c = cls()
    lo, hi = c.omega
    print(c.name)
    for frac in (0.5, 0.2, 0.02, 0.0):
        o0 = lo + frac * (hi - lo)
        if c.name == "E+ disc, p on boundary" and frac == 0.0:
            continue
        x0, z0, y0 = c.point(o0, 0.0), c.point(o0, 1.0), c.point(o0, 1 - d)
        # random x in C: parameter o, height <= 0
        o = lo + rng.random(N) * (hi - lo)
        near = rng.random(N) < 0.5
        o = np.where(near, np.clip(o0 + rng.normal(size=N) * 0.15 * (hi - lo), lo, hi), o)
        dep = -rng.random(N)**3
        dep = np.where(rng.random(N) < 0.3, 0.0, dep)
        if c.name[:2] in ("E0", "E-"):
            dep = np.where(rng.random(N) < 0.2, dep * 200, dep)
        else:
            dep = dep * 0.99
        x = c.point(o, dep)
        # y0 itself, or a point of K very close to it
        y = y0 + 1e-7 * rng.normal(size=(N, 2))
        keep = np.isfinite(c.height(y)) & (c.height(x) <= 1e-9)
        if keep.sum() < 100:
            y = np.broadcast_to(y0, (N, 2)); keep = c.height(x) <= 1e-9
        x, y = x[keep], y[keep]
        L = len(x)
        inK = lambda lam: np.isfinite(c.height(x + lam[:, None] * (y - x)))
        top = np.full(L, 1e4)
        lam = bisect(inK, np.ones(L), top)
        lam = np.where(rng.random(L) < 0.6, lam, 1 + rng.random(L) * (lam - 1))
        z = x + lam[:, None] * (y - x)
        length = np.hypot(*(z - x).T)
        r = bisect(lambda q: c.height(x + q[:, None] * (z - x)) <= 1 - d + 1e-12,
                   np.zeros(L), np.ones(L))
        gap = (r - (1 - d)) * length
        dist = np.maximum(np.hypot(*(x - x0).T), np.hypot(*(z - z0).T))
        row = []
        for eps in (0.02, 0.05, 0.1, 0.2, 0.4):
            m = dist >= eps
            row.append(f"{gap[m].min():.2e}" if m.any() else "  none ")
        print(f"  parameter {o0:+.3f}: pairs {L}, min gap {gap.min():+.1e};"
              f" min gap at distance >= .02,.05,.1,.2,.4: " + " ".join(row), flush=True)
