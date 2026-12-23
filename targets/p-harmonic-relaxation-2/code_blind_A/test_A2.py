# Curated by Paata Ivanisvili
"""Lower bounds for every order of updates (addition A2).

G1: clique (m = ceil(n/2)) + path to the single boundary vertex, f0 = 1 on I, 0 on B.
    prints tau(eps) / (n^(2p/(p-1)) log(1/eps))
G2: path b0 - ... - x - ... - b1 (length 2l, l = floor(n/4)) with a clique at x,
    f0 = h + 1/4 on the clique, h + omega/4 on the path.
    prints tau(eps) / (n^(2p/(p-1)) eps^(-(2-p)/(p-1)))
Orders: random, cyclic (two directions), 'smart' = repeatedly: path vertices from the
boundary to x a few times, x, then the clique vertex with the largest value.
The claim is that all ratios stay bounded below by a constant c_p > 0.
"""
import sys
import numpy as np
from prelax import Graph, lollipop


def G2(n):
    l = n // 4
    m = n - 2 * l + 2
    # 0 = x, 1..m-1 = K', then left path y_{l-1}..y_1, right path y_{l+1}..y_{2l-1}
    E = [(i, j) for i in range(m) for j in range(i + 1, m)]
    left = list(range(m, m + l - 1))
    right = list(range(m + l - 1, m + 2 * l - 2))
    b0, b1 = n, n + 1
    prev = 0
    for v in left:
        E.append((prev, v))
        prev = v
    E.append((prev, b0))
    prev = 0
    for v in right:
        E.append((prev, v))
        prev = v
    E.append((prev, b1))
    G = Graph(n, n + 2, E)
    h = np.zeros(n + 2)
    f = np.zeros(n + 2)
    h[:m] = 0.5
    f[:m] = 0.75
    for i, v in enumerate(left):
        j = l - 1 - i
        h[v] = j / (2 * l)
        f[v] = h[v] + 0.25 * j / l
    for i, v in enumerate(right):
        j = l + 1 + i
        h[v] = j / (2 * l)
        f[v] = h[v] + 0.25 * (2 * l - j) / l
    h[b1] = f[b1] = 1.0
    return G, m, h, f, left[::-1] + right[::-1]


def upd(v, p):
    """p-mean of the array v"""
    if v.size == 2:
        return 0.5 * (v[0] + v[1])
    lo, hi = v.min(), v.max()
    for _ in range(45):
        mid = 0.5 * (lo + hi)
        x = mid - v
        if (np.sign(x) * np.abs(x) ** (p - 1)).sum() > 0:
            hi = mid
        else:
            lo = mid
    return 0.5 * (lo + hi)


def run(G, m, h, f0, pathv, p, epss, order, rng, tmax):
    f = f0.copy()
    n = G.n
    nb = [np.array(x) for x in G.nb]
    t = 0
    out = []
    epss = sorted(epss, reverse=True)
    i = 0

    def step(u):
        f[u] = upd(f[nb[u]], p)

    while i < len(epss) and t < tmax:
        if order == "random":
            seq = rng.integers(0, n, n)
        elif order == "cyclic":
            seq = pathv + [0] + list(range(1, m))
        elif order == "cyclic-reversed":
            seq = list(range(m - 1, 0, -1)) + [0] + pathv[::-1]
        else:
            seq = None
        if seq is not None:
            for u in seq:
                step(u)
            t += n
        else:
            for u in pathv + [0]:
                step(u)
                t += 1
            for _ in range(m):
                u = 1 + int(np.argmax(np.abs(f[1:m] - h[1:m])))
                step(u)
                t += 1
        while i < len(epss) and np.abs(f - h).max() <= epss[i]:
            out.append((epss[i], t))
            i += 1
    return out


def main():
    rng = np.random.default_rng(1)
    big = len(sys.argv) > 1
    orders = ("random", "cyclic", "cyclic-reversed", "smart")
    print("G1 (|B| = 1): tau / (n^(2p/(p-1)) log(1/eps)),  eps = 1/2, 1/16")
    for p in (1.7, 2.0, 2.5, 3.0):
        for order in orders:
            row = []
            for n in (12, 16, 24) if (p >= 2 or big) else (12, 16):
                m = (n + 1) // 2
                G = lollipop(n, m)
                f = np.ones(n + 1)
                f[n] = 0
                r = run(G, m, np.zeros(n + 1), f, list(range(n - 1, m - 1, -1)), p, [0.5, 0.0625], order, rng, 4 * 10 ** 6)
                row.append("n=%d: " % n + " ".join("%.4f" % (t / (n ** (2 * p / (p - 1)) * np.log(1 / e))) for e, t in r))
            print("  p=%.1f %-16s" % (p, order), "   ".join(row), flush=True)
    print("G2 (|B| = 2): tau / (n^(2p/(p-1)) eps^(-(2-p)/(p-1))),  eps = 1/8, 1/32, 1/128")
    for p in (1.7, 1.85):
        for order in orders:
            row = []
            for n in (12, 16, 20) if big else (12, 16):
                G, m, h, f, pv = G2(n)
                r = run(G, m, h, f, pv, p, [1 / 8, 1 / 32, 1 / 128], order, rng, 4 * 10 ** 6)
                row.append("n=%d: " % n + " ".join("%.4f" % (t / (n ** (2 * p / (p - 1)) * e ** (-(2 - p) / (p - 1)))) for e, t in r))
            print("  p=%.2f %-16s" % (p, order), "   ".join(row), flush=True)


if __name__ == "__main__":
    main()
