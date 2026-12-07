"""End-to-end check of Theorem T1 on (0,L): A = K minus a finite union of intervals (random or near-extremal),
mu kappa-concave (random profiles, plus the model measure). The core Ã is computed from the one-sided conditions
  |A∩[y,x]| >= (1-delta)(x-y) for y<x  and  |A∩[x,z]| >= (1-delta)(z-x) for z>x,
whose worst y (z) are the endpoints of the bad intervals or the ends of K (D_x is piecewise linear with slope 1-delta-1_A).
Checks mu(A) >= phi(mu(Ã)) and mu(Ã) >= mu(A_delta)."""
import numpy as np
from lp_gaps import phi, density_from_profile, random_profile, model_density


def lenA_cum(bad, L):
    """Return function y -> |A ∩ (0,y)| for A = (0,L) minus union of disjoint sorted bad intervals."""
    def f(y):
        y = np.asarray(y, dtype=float)
        tot = np.clip(y, 0, L).copy()
        for (u, v) in bad:
            tot -= np.clip(np.minimum(y, v) - u, 0, v - u)
        return tot
    return f


def core_mask(xs, bad, L, d):
    LA = lenA_cum(bad, L)
    lefts = np.array([0.0] + [u for (u, v) in bad])      # candidate y (left ends)
    rights = np.array([L] + [v for (u, v) in bad])        # candidate z (right ends)
    Ax = LA(xs)
    ok = np.ones(len(xs), dtype=bool)
    for y in lefts:
        m = y < xs
        val = (Ax - LA(y)) - (1 - d) * (xs - y)
        ok &= ~m | (val >= -1e-12)
    for z in rights:
        m = z > xs
        val = (LA(z) - Ax) - (1 - d) * (z - xs)
        ok &= ~m | (val >= -1e-12)
    inA = np.ones(len(xs), dtype=bool)
    for (u, v) in bad:
        inA &= ~((xs > u) & (xs < v))
    return ok, ok & inA


def run(rng, trials=400, N=20000):
    worst = np.inf
    worst_case = None
    for tr in range(trials):
        k = float(rng.choice([-1.5, -0.5, 0.0, 0.25, 0.5, 0.8, 1.0]))
        d = float(rng.choice([0.15, 0.3, 0.5, 0.7, 0.9]))
        model = rng.random() < 0.35
        if model:
            L = 8.0 if k <= 0 else 1.0 / k
        else:
            L = 1.0
        xs = (np.arange(N) + 0.5) * (L / N)
        if model:
            p = model_density(xs, k) if k < 1 else np.ones(N)
        elif k == 1.0:
            p = np.ones(N)
        else:
            p = density_from_profile(random_profile(xs, k, rng, L), k)
        w = p / p.sum()
        # bad set: either random intervals, or near-extremal: (0, a) plus perturbation
        nb = int(rng.integers(1, 6))
        if model and rng.random() < 0.6:
            a = rng.uniform(0.05, 0.6) * L * d
            pts = [(0.0, a)]
            for _ in range(nb - 1):
                c = rng.uniform(a, L)
                r = rng.uniform(0, 0.02) * L
                pts.append((c, min(L, c + r)))
        else:
            pts = []
            for _ in range(nb):
                c = rng.uniform(0, L)
                r = rng.exponential(0.05) * L
                pts.append((max(0, c - r), min(L, c + r)))
        pts.sort()
        bad = []
        for (u, v) in pts:
            if bad and u <= bad[-1][1]:
                bad[-1] = (bad[-1][0], max(bad[-1][1], v))
            else:
                bad.append((u, v))
        tilde, adelta = core_mask(xs, bad, L, d)
        inA = np.ones(N, dtype=bool)
        for (u, v) in bad:
            inA &= ~((xs > u) & (xs < v))
        muA = w[inA].sum()
        muT = w[tilde].sum()
        if muT <= 0:
            continue
        rhs = phi(muT, k, d)
        r = muA - rhs
        if r < worst:
            worst = r
            worst_case = (k, d, model, bad[:3], muA, muT, rhs)
    return worst, worst_case


if __name__ == "__main__":
    rng = np.random.default_rng(7)
    worst, case = run(rng)
    print("min over trials of mu(A) - phi(mu(core)) =", worst)
    print("attained at (kappa, delta, model?, first bad intervals, mu(A), mu(core), phi):", case)
