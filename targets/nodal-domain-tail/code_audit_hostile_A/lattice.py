# Proposition C from first principles.
# (1) exact law of n(C) from the 6x6 chain;  (2) brute-force clusters (graph search in an L x L box, no exploration rule) for small k;
# (3) large-scale simulation of the interval exploration, local slopes of P(n(C)>=k).
import numpy as np
from collections import deque

rng = np.random.default_rng(3)
A = np.array([[-1, 1, 0, 0, 0, 0], [0, -2, 2, 0, 0, 0], [1, 1, -3, 0, 0, 1], [1, 0, 0, -2, 1, 0], [0, 1, 0, 0, -3, 2], [0, 0, 0, 1, 1, -4]], float)


def exact(kmax):
    """P(alive after k values | origin open), k=2..kmax"""
    v = np.zeros(6); v[0] = 1
    out = {2: 1.0}
    for k in range(2, kmax):
        v = v + v @ A / (k + 1)
        out[k + 1] = v.sum()
    return out


ex = exact(200000)
# (2) brute force
L, ns = 14, 60000
cnt = np.zeros(4 * L + 10)
for _ in range(ns):
    a, g = rng.random(2 * L + 1), rng.random(2 * L + 1)
    if a[L] <= g[L]:
        cnt[0] += 1
        continue
    seen = {(L, L)}; dq = deque(seen); cut = False
    while dq:
        i, j = dq.popleft()
        for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            p, q = i + di, j + dj
            if not (0 <= p <= 2 * L and 0 <= q <= 2 * L):
                cut = True
                continue
            if (p, q) not in seen and a[p] > g[q]:
                seen.add((p, q)); dq.append((p, q))
    n = len({i for i, _ in seen}) + len({j for _, j in seen})
    cnt[len(cnt) - 1 if cut else n] += 1
cum = cnt[::-1].cumsum()[::-1] / ns
print("k : P(n(C)>=k) brute force (+-2se) versus (1/2)P(alive after k+3 values)")
for k in range(2, 13):
    p = cum[k]
    print("  %2d : %.4f +- %.4f   %.4f" % (k, p, 2 * np.sqrt(p * (1 - p) / ns), 0.5 * (ex[k + 3])))
# (3)
ks = [10, 100, 1000, 10000, 100000]
print("exact chain: k^eta P(alive after k) =", [round(ex[k] * k**0.157764320676, 5) for k in ks])
