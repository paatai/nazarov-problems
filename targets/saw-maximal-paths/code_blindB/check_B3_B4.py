"""B3: enumerate comb walks kappa(a) and check SAW property, closed turns, and the count F_n.
B4: population-dynamics evidence for the number of maximal paths on the (2d-1)-ary tree (evidence only).
"""
import numpy as np
from saw_tools import free_turns, is_turn, ystar, is_saw_from_origin


def comb(a):
    w = [(0, 0)]
    x, h = 0, 0
    for i, ai in enumerate(a):
        s = 1 if i % 2 == 0 else -1
        for _ in range(ai):
            h += s
            w.append((x, h))
        if i < len(a) - 1:
            x += 1
            w.append((x, h))
    return tuple(w)


def compositions(total, parts):
    if parts == 1:
        if total >= 1:
            yield (total,)
        return
    for first in range(1, total - parts + 2):
        for rest in compositions(total - first, parts - 1):
            yield (first,) + rest


def fib(n):
    a, b = 1, 1
    for _ in range(n - 1):
        a, b = b, a + b
    return a


def check_B3(nmax=22):
    phi = (1 + 5 ** 0.5) / 2
    for n in range(1, nmax + 1):
        walks = set()
        for m in range(1, n + 2):
            tot = n - m + 1
            if tot < m:
                continue
            for a in compositions(tot, m):
                w = comb(a)
                assert len(w) == n + 1
                assert is_saw_from_origin(w, 2)
                ws = set(w)
                for k in range(1, n):
                    if is_turn(w, k):
                        assert ystar(w, k) in ws
                assert free_turns(w) == []
                walks.add(w)
        assert len(walks) == fib(n), (n, len(walks), fib(n))
        assert fib(n) >= phi ** (n - 2) - 1e-9
    print(f"B3: for n = 1..{nmax}: combs are SAWs, all turns closed, count = F_n, F_n >= phi^(n-2): OK")


def tree_pop_dynamics(b, root_deg, q, n, pool=200000, seed=0):
    """Approximate law of (M_n, N_n) on the tree with {0,1} weights, P(1) = q, via population dynamics."""
    rng = np.random.default_rng(seed)
    M = (rng.random(pool) < q).astype(np.int64)
    Nc = np.ones(pool, dtype=np.float64)
    out = {}
    for h in range(1, n + 1):
        deg = root_deg if h == n else b
        idx = rng.integers(0, pool, size=(pool, deg))
        Mc = M[idx]
        mx = Mc.max(axis=1)
        cnt = (Nc[idx] * (Mc == mx[:, None])).sum(axis=1)
        M = mx + (rng.random(pool) < q)
        Nc = cnt
    return M, Nc


def check_B4():
    b, root = 3, 4
    for q in (0.2, 0.3, 0.5):
        line = []
        for n in (10, 20, 40, 80):
            M, Nn = tree_pop_dynamics(b, root, q, n, pool=100000, seed=n)
            l2 = np.log2(Nn) / n
            line.append(f"n={n}: median log2(N)/n={np.median(l2):.3f}, 99%={np.quantile(l2, 0.99):.3f}, P(N>2^(0.1n))={np.mean(Nn > 2 ** (0.1 * n)):.3f}")
        print(f"B4 evidence, b={b}, q={q}, bq={b*q:.2f}:")
        for s in line:
            print("   ", s)


if __name__ == "__main__":
    check_B3()
    check_B4()
