"""Sanity checks for Proposition D12(b) and the arc count in Theorem D13.

(1) D12(b): Omega is modelled by M equally likely atoms; each omega-section is a
    union of at most s random arcs.  With K = ceil(4s/nu) and I_j = [j/K,(j+1)/K),
    check max_j P(X_j) >= nu/2, where X_j = {omega : I_j subset E_omega}.
(2) D13: for random band-limited f(omega,.) with spectrum in a window of N
    integers, count the arcs of {theta : |f(omega,theta)| < t} on a fine grid and
    check the count is <= 2N.
"""
import math
import numpy as np

rng = np.random.default_rng(20261209)


def arcs_union_contains(arcs, a, b):
    """Is [a,b) (inside [0,1)) covered by the union of arcs (start, length) on R/Z?"""
    pieces = []
    for st, ln in arcs:
        if ln >= 1.0:
            return True
        st %= 1.0
        en = st + ln
        if en <= 1.0:
            pieces.append((st, en))
        else:
            pieces.append((st, 1.0))
            pieces.append((0.0, en - 1.0))
    pieces.sort()
    cur = a
    for st, en in pieces:
        if st > cur + 1e-15:
            if st >= b:
                break
            if en <= cur:
                continue
            return False
        cur = max(cur, en)
        if cur >= b - 1e-15:
            return True
    return cur >= b - 1e-15


def union_length(arcs):
    grid = np.zeros(200000, dtype=bool)
    for st, ln in arcs:
        if ln >= 1.0:
            return 1.0
        i0 = int(round((st % 1.0) * grid.size))
        n = int(round(ln * grid.size))
        idx = (np.arange(i0, i0 + n)) % grid.size
        grid[idx] = True
    return grid.mean()


def check_D12(trials=300, M=40):
    worst = math.inf
    lines = []
    for t in range(trials):
        s = int(rng.integers(1, 9))
        style = t % 3
        sections = []
        for _ in range(M):
            k = int(rng.integers(0, s + 1))
            if style == 0:
                lens = rng.uniform(0, 0.05, size=k)
            elif style == 1:
                lens = rng.exponential(0.01, size=k)
            else:
                lens = rng.uniform(0, 0.3, size=k) * (rng.uniform() < 0.3)
            sts = rng.uniform(0, 1, size=k)
            sections.append(list(zip(sts, lens)))
        meas = np.array([union_length(a) if a else 0.0 for a in sections])
        nu = meas.mean()
        if nu <= 0:
            continue
        K = math.ceil(4 * s / nu)
        if K > 4000:
            continue
        best = 0.0
        for j in range(K):
            a, b = j / K, (j + 1) / K
            pj = np.mean([arcs_union_contains(sec, a, b) for sec in sections])
            best = max(best, pj)
        ratio = best / (nu / 2)
        worst = min(worst, ratio)
        if t < 12:
            lines.append(f"trial {t:3d} s={s} nu={nu:.4f} K={K:5d} max_j P(X_j)={best:.4f} "
                         f"nu/2={nu/2:.4f} ratio={ratio:.3f}")
    return worst, lines


def count_arcs(mask):
    """Number of maximal runs of True on a cyclic grid."""
    if mask.all():
        return 1
    if not mask.any():
        return 0
    starts = mask & ~np.roll(mask, 1)
    return int(starts.sum())


def check_D13(trials=400, G=1 << 14):
    """N = 1 is the tie case Z of the proof (|f| constant in theta), so N >= 2;
    the threshold is lowered by a relative 1e-9 to suppress rounding flicker."""
    worst_excess = -math.inf
    th = np.arange(G) / G
    for t in range(trials):
        N = int(rng.integers(2, 13))
        k0 = int(rng.integers(-20, 20))
        a = rng.normal(size=N) + 1j * rng.normal(size=N)
        xi = rng.choice([-1.0, 1.0], size=N)
        ks = k0 + np.arange(N)
        f = (a * xi) @ np.exp(2j * np.pi * np.outer(ks, th))
        absf = np.abs(f)
        for q in (0.01, 0.05, 0.2, 0.5, 0.9):
            tt = np.quantile(absf, q)
            n_arcs = count_arcs(absf < tt * (1 - 1e-9))
            worst_excess = max(worst_excess, n_arcs - 2 * N)
    return worst_excess


if __name__ == "__main__":
    import sys
    if "--d13-only" in sys.argv:
        ex = check_D13()
        print("(2) Theorem D13: max over trials of (#arcs of {|f|<t}) - 2N, should be <= 0")
        print(f"    worst excess: {ex}")
        sys.exit(0)
    worst, lines = check_D12()
    print("(1) Proposition D12(b): max_j P(X_j) / (nu/2), should be >= 1")
    for ln in lines:
        print("   ", ln)
    print(f"    worst ratio over all trials: {worst:.3f}")
    ex = check_D13()
    print("(2) Theorem D13: max over trials of (#arcs of {|f|<t}) - 2N, should be <= 0")
    print(f"    worst excess: {ex}")
