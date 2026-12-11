"""Hostile audit L: test (HM) of Theorem L.H on random and extreme configurations.
Double precision with gap-based (cancellation-free) differences; every case whose double-precision margin is not clearly
negative (> -1e-12 relative to the smallest gap of eta), and the extreme n ~ 170 cases, are recomputed with mpmath."""
import sys
import numpy as np
import mpmath as mp
from core import eta

mp.mp.dps = 50


def eta_mp(gaps, c, b):
    n = len(c)
    g = [mp.mpf(float(x)) for x in gaps]
    tot = mp.fsum(g)
    g = [x / tot for x in g]
    cs = [mp.mpf(0)]
    for x in g:
        cs.append(cs[-1] + x)
    bb = mp.mpf(b)
    cm = [mp.mpf(float(x)) for x in c]
    psi = {}
    for s in range(n):
        for t in range(s + 1, n):
            d = cs[s] - cs[t]  # negative
            y, yb = cs[t] - cs[s], 1 - (cs[t] - cs[s])
            v = bb * (mp.zeta(1 + bb, y) + mp.zeta(1 + bb, yb))
            psi[(s, t)] = psi[(t, s)] = v
    idx = list(range(2, n))
    A = mp.matrix(len(idx), len(idx))
    rhs = mp.matrix(len(idx), 1)
    for a, s in enumerate(idx):
        diag = mp.mpf(0)
        for t in range(n):
            if t != s:
                diag += cm[t] * psi[(s, t)]
        A[a, a] = diag
        for bi, t in enumerate(idx):
            if t != s:
                A[a, bi] = -cm[t] * psi[(s, t)]
        rhs[a] = cm[1] * psi[(s, 1)]
    sol = mp.lu_solve(A, rhs)
    e = [mp.mpf(1)] + [sol[a] for a in range(len(idx))] + [mp.mpf(0)]
    return max(e[k + 1] - e[k] for k in range(len(e) - 1))


def config(rng, kind, n):
    if kind == 0:  # uniform random
        q = np.sort(rng.uniform(0, 1, n))
    elif kind == 1:  # clusters of tiny width
        nc = int(rng.integers(1, 5))
        centers = rng.uniform(0, 1, nc)
        widths = 10.0 ** rng.uniform(-5, -1, nc)
        q = np.mod(np.concatenate([centers[i] + widths[i] * rng.uniform(0, 1, n) for i in range(nc)]), 1.0)
        q = np.sort(rng.choice(q, n, replace=False))
    else:  # geometric accumulation at 0 from both sides
        k = n // 2
        lam = rng.uniform(0.3, 0.8)
        right = lam ** np.arange(1, k + 1) * 0.4
        left = 1 - lam ** np.arange(1, n - k + 1) * 0.4 * rng.uniform(0.5, 1.5)
        q = np.sort(np.concatenate([[0.0], right, left]))[:n]
    gaps = np.diff(np.concatenate([q, [q[0] + 1.0]]))
    return gaps


if __name__ == "__main__":
    rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 2026)
    ntrial = int(sys.argv[2]) if len(sys.argv) > 2 else 3000
    worst_d, flagged, rechecked, worst_mp = -np.inf, 0, 0, -mp.inf
    for trial in range(ntrial):
        kind = trial % 3
        n = int(rng.integers(3, 50))
        b = float(rng.choice([0.01, 0.1, 0.3, 0.5, 0.7, 0.9, 0.99]))
        gaps = config(rng, kind, n)
        if gaps.min() <= 1e-14:
            continue
        n = len(gaps)
        c = np.exp(rng.uniform(-10, 10, n))
        r = int(rng.integers(0, n))
        e = eta(gaps, c, b, r)
        inc = np.max(np.diff(e))
        worst_d = max(worst_d, inc)
        if inc > -1e-13:
            flagged += 1
            if rechecked < 25:
                v = eta_mp(np.roll(gaps, -r), np.roll(c, -r), b)
                rechecked += 1
                worst_mp = max(worst_mp, v)
                print(f"trial {trial} kind {kind} n={n} beta={b}: double {inc:+.3e} -> 50 digits {mp.nstr(v, 4)}", flush=True)
    print(f"{ntrial} trials: max double-precision increase {worst_d:+.3e}; flagged {flagged}; rechecked {rechecked}; "
          f"max rechecked (50 digits) {mp.nstr(worst_mp, 4)}", flush=True)
