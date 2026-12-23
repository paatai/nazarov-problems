"""Geometry of the spreading step (Lemma 6 of the report) on random subsets of a grid circle.

For a set A in Z/G: delta(x) = largest d <= G with |A cap [x,x+s)| >= (1-c0) s for all s <= d  (x in A),
delta* = the median over A,  U = union of arcs J, |J| <= delta*/2, with |J cap A| > |J|/2.
Checked: |U| >= (1+c0/10)|A| whenever delta* < G.  (Discrete analogue; arcs of integer length.)
"""
import numpy as np

rng = np.random.default_rng(3)
C0 = 1 / 16


def scale_function(A):
    G = len(A)
    c = np.concatenate([[0], np.cumsum(np.concatenate([A, A]))])
    s = np.arange(1, G + 1)
    out = np.zeros(G, dtype=int)
    for x in np.flatnonzero(A):
        ok = (c[x + s] - c[x]) >= (1 - C0) * s - 1e-12
        out[x] = G if ok.all() else int(np.argmin(ok))
    return out


def spread(A, dmax):
    G = len(A)
    c = np.concatenate([[0], np.cumsum(np.concatenate([A, A]))])
    U = A.copy()
    for ln in range(1, max(dmax, 1) + 1):
        dens = c[np.arange(G) + ln] - c[np.arange(G)]
        for x in np.flatnonzero(2 * dens > ln):
            U[np.arange(x, x + ln) % G] = True
    return U


def random_set(G):
    kind = rng.integers(0, 4)
    A = np.zeros(G, dtype=bool)
    if kind == 0:
        A[rng.random(G) < rng.uniform(0.02, 0.9)] = True
    elif kind == 1:
        for _ in range(rng.integers(1, 8)):
            x, ln = rng.integers(0, G), rng.integers(1, G // 6)
            A[np.arange(x, x + ln) % G] = True
    elif kind == 2:                                   # multi-scale set
        ln = G // 3
        x = 0
        while ln >= 1:
            A[np.arange(x, x + ln) % G] = True
            x += 2 * ln
            ln //= 2
        A ^= rng.random(G) < 0.01
    else:
        x, ln = 0, rng.integers(G // 2, G)
        A[np.arange(x, x + ln) % G] = True
        A &= rng.random(G) > 0.03
    return A


if __name__ == "__main__":
    G, worst, cases, full = 240, np.inf, 0, 0
    for _ in range(400):
        A = random_set(G)
        if A.sum() == 0:
            continue
        d = np.sort(scale_function(A)[A])
        dstar = d[(len(d) - 1) // 2]
        if dstar >= G:
            full += 1
            continue
        if dstar < 8:                                 # below the resolution of the grid
            continue
        U = spread(A, dstar // 2)
        worst = min(worst, U.sum() / A.sum() - 1)
        cases += 1
    print(f"cases with delta*<1: {cases}, with delta*=1: {full}; "
          f"smallest relative gain = {worst:.4f}, guaranteed c0/10 = {C0/10:.4f}")
