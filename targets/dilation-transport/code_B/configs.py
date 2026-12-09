"""reproducible random configurations (same sequence as t2_random.py)."""
import numpy as np
from common import Measure, kconcave_density

def rand_density(rng, kappa, xs):
    m = rng.integers(1, 4)
    if kappa >= 0:
        hs = []
        for _ in range(m):
            sl = rng.normal() * 4; c = rng.uniform(0.5, 2); x0 = rng.uniform(0, 1)
            hs.append((c, sl, x0))
        h = np.min([c + sl * (xs - x0) for (c, sl, x0) in hs], axis=0)
        if kappa == 0:
            f = rng.uniform(1, 6)
            return kconcave_density(0, xs, h * f), (hs, f)
        o = rng.uniform(0.01, 0.5)
        h = h - h.min() + o
        return kconcave_density(kappa, xs, h), (hs, o)
    else:
        hs = []
        for _ in range(m):
            sl = rng.normal() * 4; c = rng.uniform(0.2, 1); x0 = rng.uniform(0, 1)
            hs.append((c, sl, x0))
        h = np.max([c + sl * (xs - x0) for (c, sl, x0) in hs], axis=0)
        o = rng.uniform(0.02, 0.5)
        h = h - h.min() + o
        return kconcave_density(kappa, xs, h), (hs, o)

def config(seed, trial, ngrid=100001):
    rng = np.random.default_rng(seed)
    xs0 = np.linspace(0, 1, 100001)
    for t in range(trial + 1):
        kappa = rng.choice([-1.0, -0.5, 0.0, 0.3, 0.6, 0.9])
        st = rng.bit_generator.state
        dens, info = rand_density(rng, kappa, xs0)
        if t == trial:
            rng.bit_generator.state = st
            xs = np.linspace(0, 1, ngrid)
            dens, info = rand_density(rng, kappa, xs)
            mu = Measure(xs, dens)
        m = rng.integers(1, 6)
        pts = np.sort(rng.uniform(0, 1, 2 * m)); lens = rng.uniform(0.005, 0.08, m)
        B = sorted([(pts[2*i], min(pts[2*i] + lens[i], 1.0)) for i in range(m)])
        Bm = []
        for l, r in B:
            if Bm and l <= Bm[-1][1] + 1e-9: Bm[-1] = (Bm[-1][0], max(Bm[-1][1], r))
            else: Bm.append((l, r))
        delta = rng.uniform(0.15, 0.9)
    return mu, Bm, float(delta), float(kappa), info
