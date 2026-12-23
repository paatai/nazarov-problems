# Curated by Paata Ivanisvili
"""Brute-force check of Lemma 10: Gamma = Z x Delta (Delta finite abelian of even order q), S without elements of
even order, Cay(Gamma,S) not bipartite.  For all half-spaces H that differ from {h >= w} only inside a window of
w slices we compute min |dH| over H of odd type, i.e. with an odd number of elements in the window, and compare
with d+1.  Controls: bipartite S, and S with an involution (both excluded in the lemma)."""
import itertools

import numpy as np


def run(mods, gens, w):
    D = list(itertools.product(*[range(m) for m in mods]))
    q = len(D)
    S = set()
    for h, x in gens:
        S.add((h, tuple(a % m for a, m in zip(x, mods))))
        S.add((-h, tuple(-a % m for a, m in zip(x, mods))))
    d = len(S)
    idx = {(n, x): n * q + i for n in range(w) for i, x in enumerate(D)}
    N = w * q
    masks = np.arange(1 << N, dtype=np.uint32)

    def val(n, x):
        if n < 0:
            return np.zeros(len(masks), dtype=np.uint8)
        if n >= w:
            return np.ones(len(masks), dtype=np.uint8)
        return ((masks >> idx[(n, x)]) & 1).astype(np.uint8)

    cut = np.zeros(len(masks), dtype=np.int32)
    k0 = max(abs(h) for h, _ in S)
    for n in range(-k0, w + k0):
        for x in D:
            for h, y in S:
                z = tuple((a + b) % m for a, b, m in zip(x, y, mods))
                if (n, x) < (n + h, z):
                    cut += val(n, x) != val(n + h, z)
    par = np.zeros(len(masks), dtype=np.uint8)
    for i in range(N):
        par ^= ((masks >> i) & 1).astype(np.uint8)
    # bipartite iff some homomorphism to Z/2 maps all of S to 1
    bip = any(all((e0 * h + sum(e * a for e, a in zip(es, y))) % 2 == 1 for h, y in S)
              for e0 in (0, 1) for es in itertools.product(*[(0, 1) if m % 2 == 0 else (0,) for m in mods]))
    inv = any(h == 0 and np.lcm.reduce([m // np.gcd(a, m) for a, m in zip(y, mods)]) % 2 == 0 for h, y in S)
    odd = int(cut[par == 1].min())
    print(f"Delta=Z/{'xZ/'.join(map(str, mods))}, S=+-{gens}: q={q}, d={d}, min odd type={odd}, min even type="
          f"{int(cut[par == 0].min())}, {'bipartite' if bip else 'non-bipartite'}{', even order generator' if inv else ''}"
          f" -> {'control' if bip or inv else ('OK' if odd >= d + 1 else 'VIOLATION')}")


if __name__ == "__main__":
    run((2,), [(1, (0,)), (1, (1,))], 6)                      # bipartite control
    run((2,), [(1, (0,)), (1, (1,)), (0, (1,))], 6)           # involution control
    run((2,), [(1, (0,)), (1, (1,)), (2, (0,))], 7)
    run((2,), [(1, (0,)), (2, (0,)), (1, (1,)), (2, (1,))], 7)
    run((2,), [(1, (0,)), (2, (1,)), (2, (0,))], 7)
    run((4,), [(1, (0,)), (1, (1,)), (2, (0,))], 4)
    run((4,), [(1, (1,)), (2, (1,)), (1, (0,))], 4)
    run((6,), [(1, (0,)), (1, (1,)), (0, (2,))], 3)
    run((6,), [(1, (1,)), (0, (2,))], 3)
    run((6,), [(1, (3,)), (1, (0,)), (0, (2,))], 3)
    run((2, 2), [(1, (0, 0)), (1, (1, 0)), (1, (0, 1)), (2, (0, 0))], 4)
