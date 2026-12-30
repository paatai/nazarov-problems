# Curated by Paata Ivanisvili
"""Lemma 5 and Lemma 6 in dimensions 2 and 3, by random sampling.

For each family: (i) (1) for A_0 on random pairs (x,z) in C x K, with the smallest density found and the
distance of the near-equality pairs from the set N of extremal needles; (ii) convexity of r on random
triples; (iii) mu(C), mu(A_0) by Monte Carlo against s^{1/kappa}, phi(mu(C)).  Formula (8) is tested in formula8_check.py.
"""
import numpy as np

rng = np.random.default_rng(3)


def ball(n, N):
    x = rng.normal(size=(N, n)); x /= np.linalg.norm(x, axis=1)[:, None]
    return x * rng.random(N)[:, None] ** (1 / n)


def fam(name, n):
    if name == "E+c":      # unit ball, p centre, kappa=1/n
        s, kap = 0.5, 1 / n
        r = lambda w: np.linalg.norm(w, axis=1)
        needle = lambda x, z: (s * z / np.linalg.norm(z, axis=1)[:, None], z / np.linalg.norm(z, axis=1)[:, None])
        smp = lambda N: ball(n, N)
        dens = lambda w: np.ones(len(w))
        return r, s, 1.0, kap, needle, smp, dens, s ** (1 / kap)
    if name == "E+b":      # unit ball, p=(-1,0..), kappa=1/(n+1), density w1+1
        s, kap = 0.5, 1 / (n + 1)
        p = np.zeros(n); p[0] = -1

        def r(w):
            u = w - p
            with np.errstate(divide="ignore", invalid="ignore"):
                v = (u * u).sum(1) / (2 * u[:, 0])
            # outside the half space u_1 > 0 (which contains K without p) the gauge is infinite
            return np.where((u * u).sum(1) == 0, 0.0, np.where(u[:, 0] > 0, v, 1e9))
        needle = lambda x, z: (p + s * (z / np.linalg.norm(z, axis=1)[:, None] - p), z / np.linalg.norm(z, axis=1)[:, None])
        return r, s, 1.0, kap, needle, (lambda N: ball(n, N)), (lambda w: w[:, 0] + 1), s ** (1 / kap)
    if name == "E0":       # psi=|w'|^2 on the unit ball, a=1
        a = 1.0
        r = lambda w: w[:, -1] + (w[:, :-1] ** 2).sum(1)

        def needle(x, z):
            h = -(z[:, :-1] ** 2).sum(1)
            return np.c_[z[:, :-1], h - a], np.c_[z[:, :-1], h]

        def smp(N):
            w = ball(n - 1, N) if n > 2 else 2 * rng.random((N, 1)) - 1
            return np.c_[w, -(w ** 2).sum(1) - rng.exponential(1.0, N)]
        # sampled with density proportional to e^{r}; weight e^t/e^r = e^{-psi}
        return r, -a, 0.0, 0.0, needle, smp, (lambda w: np.exp(-(w[:, :-1] ** 2).sum(1))), np.exp(-a)
    if name == "E-":       # alpha=2-|v|^2, kappa=-1, S=2
        S, kap = 2.0, -1.0
        al = lambda v: 2 - (v ** 2).sum(1)
        r = lambda w: -w[:, -1] * al(w[:, :-1] / w[:, -1:])

        def needle(x, z):
            v = z[:, :-1] / z[:, -1:]
            o = np.c_[v, np.ones(len(v))]
            return (S / al(v))[:, None] * o, (1 / al(v))[:, None] * o

        def smp(N):
            v = ball(n - 1, N) if n > 2 else 2 * rng.random((N, 1)) - 1
            rho = 1 / rng.random(N)             # density rho^{-2} on [1,inf)
            return (rho / al(v))[:, None] * np.c_[v, np.ones(N)]
        return r, -S, -1.0, kap, needle, smp, (lambda w: al(w[:, :-1] / w[:, -1:]) ** (1.0)), S ** (1 / kap)


for n in (2, 3):
    for name in ("E+c", "E+b", "E0", "E-"):
        r, r0, r1, kap, needle, smp, dens, u = fam(name, n)
        N = 400000
        w = smp(4 * N)
        wt = dens(w); wt = wt / wt.sum()
        delta = 0.4
        rd = delta * r0 + (1 - delta) * r1
        phi = u ** delta if kap == 0 else (delta * u ** kap + 1 - delta) ** (1 / kap)
        rw = r(w)
        mC, mA = wt[rw <= r0].sum(), wt[rw <= rd].sum()
        # pairs: random ones and pairs close to the extremal needles
        x, z = w[rw <= r0][:N], w[rng.permutation(len(w))][:N]
        k = min(len(x), len(z)); x, z = x[:k], z[:k]
        x0, z0 = needle(x, z)
        q = k // 2
        h = 10.0 ** rng.uniform(-3, -0.3, q)[:, None]
        z[:q] = z0[:q] - h * rng.random((q, 1)) * (z0[:q] - x0[:q]) + 0.2 * h * rng.normal(size=(q, n)) * rng.integers(0, 2, (q, 1))
        x[:q] = x0[:q] + h * rng.normal(size=(q, n)) * rng.integers(0, 2, (q, 1)) - 0.3 * h * rng.random((q, 1)) * (z0[:q] - x0[:q])
        with np.errstate(divide="ignore", invalid="ignore"):
            dom = (r(x) <= r0 + 1e-14) & (r(z) <= r1 + 1e-14)
        if name in ("E0",):
            dom &= (np.linalg.norm(x[:, :-1], axis=1) <= 1) & (np.linalg.norm(z[:, :-1], axis=1) <= 1)
        if name == "E-":
            dom &= (np.linalg.norm(x[:, :-1], axis=1) <= x[:, -1]) & (np.linalg.norm(z[:, :-1], axis=1) <= z[:, -1])
        x, z = x[dom], z[dom]
        lo, hi = np.zeros(len(x)), np.ones(len(x))
        inside = r(z) <= rd
        for _ in range(50):
            m = 0.5 * (lo + hi)
            ok = r(x + m[:, None] * (z - x)) <= rd
            lo, hi = np.where(ok, m, lo), np.where(ok, hi, m)
        lamb = np.where(inside, 1.0, lo)
        x0, z0 = needle(x, z)
        dist = np.linalg.norm(np.c_[x - x0, z - z0], axis=1)
        near = lamb < 1 - delta + 1e-4
        # convexity of r
        i, j, t = rng.integers(0, len(w), N), rng.integers(0, len(w), N), rng.random(N)
        cv = (r((1 - t)[:, None] * w[i] + t[:, None] * w[j]) - (1 - t) * rw[i] - t * rw[j]).max()
        print(f"n={n} {name}: min density-(1-delta) = {lamb.min()-(1-delta):+.1e} on {len(x)} pairs; near equality "
              f"(<1e-4) max distance to a needle = {dist[near].max() if near.any() else 0:.3f}; convexity defect {cv:+.1e}; "
              f"mu(C)={mC:.4f} (u={u:.4f}), mu(A0)={mA:.4f} (phi={phi:.4f})")
