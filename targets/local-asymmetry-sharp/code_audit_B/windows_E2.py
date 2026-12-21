# Curated by Paata Ivanisvili
# Evidence only: the counting step of E2 (section 6 of audit_hostile_B.md) as an abstract problem, and the numerical constants of
# that step.
#  (1) constants: J, J-3 >= 0.2 log_2 K, 6.5+2^(j+1) <= 3*2^j for j >= 4, 6.5+2^(J+1) < K/4.
#  (2) for random "arrow" systems on an N x N grid with weights x_Q = 1/a_Q, sum of x along every path <= H: the chain
#      windows -> averaging -> disjoint discs -> rearrangement -> Cauchy-Schwarz is executed literally, and the lower bound that it
#      yields is compared with sum a_Q (it must never exceed it).
#  (3) the best weights for a fixed forest (exact recursion M(v) = (1+sqrt(sum M(children)))^2) for hierarchical forests with
#      branching ratios b = 2,...,64: H sum a/(N^2 log^2 N) stays bounded below, and for fixed b also above.
import numpy as np
from math import log, log2, sqrt

print("(1) K, J, J-3, 0.2*log2 K")
for K in (2 ** 9, 600, 1000, 2 ** 10 + 1, 5000, 10 ** 5, 10 ** 8):
    J = 0
    while 2 ** (J + 2) + 7 <= K / 4:
        J += 1
    assert 6.5 + 2 ** (J + 1) < K / 4
    assert J - 3 >= 0.2 * log2(K)
    print("   ", K, J, J - 3, round(0.2 * log2(K), 2))
assert all(6.5 + 2 ** (j + 1) <= 3 * 2 ** j for j in range(4, 60))

rng = np.random.default_rng(5)


def random_forest(N, drift):
    """arrow of (i,j): a unit step chosen at random with a drift; cycles are excluded by a random height function."""
    h = drift[0] * np.arange(N)[:, None] + drift[1] * np.arange(N)[None, :] + rng.random((N, N)) * drift[2]
    par = -np.ones((N, N, 2), dtype=int)
    order = np.argsort(h.ravel())
    for idx in order:
        i, j = divmod(idx, N)
        nb = [(i + a, j + b) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)) if 0 <= i + a < N and 0 <= j + b < N]
        nb = [p for p in nb if h[p] > h[i, j]]
        if nb:
            par[i, j] = nb[rng.integers(len(nb))]
    return par, order[::-1]


def chain(N, par, order, x):
    """ell = - (sum of x along the path to the end); returns (sum a, H, lower bound of the chain with explicit constants)."""
    rest = np.zeros((N, N))
    nxt = {}
    for idx in order:
        i, j = divmod(idx, N)
        p = par[i, j]
        rest[i, j] = x[i, j] + (rest[p[0], p[1]] if p[0] >= 0 else 0.0)
    H = rest.max()
    a = 1 / x
    R = N / 2 - 1
    c = (N - 1) / 2
    starts = [(i, j) for i in range(N) for j in range(N) if max(abs(i - c), abs(j - c)) <= R / 2]
    Jmax = int(log2(R / 2)) - 1
    paths = {}
    for s in starts:
        P = [s]
        while len(P) <= 2 ** (Jmax + 1):
            p = par[P[-1]]
            if p[0] < 0:
                break
            P.append((int(p[0]), int(p[1])))
        paths[s] = P
    good = [s for s in starts if len(paths[s]) > 2 ** (Jmax + 1)]
    if len(good) < len(starts) / 2 or Jmax < 1:
        return None
    D = {j: np.array([rest[paths[s][2 ** j]] - rest[paths[s][2 ** (j + 1)]] for s in good]) for j in range(0, Jmax + 1)}
    aa = np.sort(a.ravel())[::-1]
    bound = 0.0
    js = list(range(0, Jmax + 1))
    nj = {}
    tau = {}
    for j in js:
        Dm = D[j].mean()
        ok = [s for s, d in zip(good, D[j]) if d <= 2 * Dm]
        sep = 2 * 2 ** (j + 1) + 1
        Z = []
        for s in ok:
            if all(abs(s[0] - t[0]) + abs(s[1] - t[1]) >= sep for t in Z):
                Z.append(s)
        tau[j] = 2 ** j / (4 * Dm)
        cells = set()
        for s in Z:
            w = [q for q in paths[s][2 ** j:2 ** (j + 1)] if a[q] >= tau[j]]
            assert len(w) >= 2 ** j / 2 - 1e-9, "Markov step fails"
            assert not (cells & set(w)), "cells of different discs coincide"
            cells |= set(w)
        nj[j] = len(cells)
        assert aa[nj[j] - 1] >= tau[j] * (1 - 1e-12)
    # layer cake with the envelope of the rectangles (0,n_j] x [0,tau_j]
    lev = sorted(js, key=lambda j: -tau[j])
    m = 0
    for j in lev:
        if nj[j] > m:
            bound += (nj[j] - m) * tau[j]
            m = nj[j]
    return a.sum(), H, bound


print("(2) literal run of the chain on random arrow systems: N, H*sum a/N^2, H*bound/N^2")
for N in (24, 48, 96):
    for trial in range(4):
        drift = [(1, 0.3, 1.5), (0.2, 1, 0.5), (1, 1, 3), (1, 0, 0.2)][trial]
        par, order = random_forest(N, drift)
        x = np.exp(rng.normal(size=(N, N)) * [0.1, 1, 2, 0.5][trial])
        r = chain(N, par, order, x)
        if r is None:
            print("   ", N, trial, "paths too short")
            continue
        S, H, B = r
        assert B <= S * (1 + 1e-9)
        print("    %4d %d %10.2f %10.2f" % (N, trial, H * S / N ** 2, H * B / N ** 2))

print("(3) hierarchical forests, branching ratio b: M/(N^2 log^2 N)")


def trunk_cost(b, m):
    """A square of side s = b^k has a main trunk of s cells; at b equally spaced cells of it two perpendicular branches of s/2 cells enter,
    and each branch receives b/2 adjacent squares of side s/b.  All arrows are unit steps, so the geometry is admissible."""
    M = 1.0
    N = 1
    for _ in range(m):
        s = N * b
        br = 0.0
        half = max(1, s // 2)
        for t in range(half):
            if t % N == 0:
                br += M
            br = (1 + sqrt(br)) ** 2
        acc = 0.0
        for t in range(s):
            if t % N == 0:
                acc += 2 * br
            acc = (1 + sqrt(acc)) ** 2
        M = acc
        N = s
    return N, M


for b, ms in ((2, (3, 6, 9, 12, 15)), (4, (2, 4, 6, 8)), (8, (2, 3, 4, 5, 6)), (16, (1, 2, 3, 4)), (64, (1, 2, 3))):
    print("    b=%d:" % b, "  ".join("N=%d: %.3f" % (N, M / (N * N * log(N) ** 2)) for N, M in (trunk_cost(b, m) for m in ms)))
