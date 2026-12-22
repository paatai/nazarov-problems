# Curated by Paata Ivanisvili
# Lemma 3.1 (counting lemma) and Lemma 7.1 (averaging lemma): random and adversarial tests.
import sys
import numpy as np
from lib import phi

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)


def ratio31(F, S, p):
    """sum |dF|^{p-2} / (N D^theta Q^t) with the smallest admissible Q and D = max(1,|S|/N) (Lemma: <= 8)."""
    N = len(F)
    S = [(a, b) for a, b in S if F[a] != F[b]]
    if not S:
        return 0.0
    lv = np.unique(F); mid = (lv[1:] + lv[:-1]) / 2
    a = np.array([min(F[x], F[y]) for x, y in S]); b = np.array([max(F[x], F[y]) for x, y in S])
    g = b - a
    Q = max((g[(a < s) & (s < b)] ** (p - 1)).sum() for s in mid)
    D = max(1.0, len(S) / N); t = (p - 2) / (p - 1); th = max(0.0, (3 - p) / (p - 1))
    return (g ** (p - 2)).sum() / (N * D ** th * Q ** t)


for p in (2.05, 2.5, 3.0, 4.0, 8.0):
    best = 0.0
    for _ in range(4000):
        N = int(rng.integers(2, 26))
        kind = rng.integers(5)
        if kind == 0: F = rng.random(N)
        elif kind == 1: F = np.cumsum(rng.random(N) ** rng.choice([1, 4, 12]))
        elif kind == 2: F = rng.integers(0, max(2, N // 2), N).astype(float)       # many ties
        elif kind == 3: F = np.arange(N) ** rng.choice([0.3, 1.0, 2.0, 5.0])
        else: F = 2.0 ** (-rng.integers(0, 12, N).astype(float))
        q = rng.choice([0.1, 0.4, 1.0])
        S = [(i, j) for i in range(N) for j in range(i) if rng.random() < q]
        best = max(best, ratio31(F, S, p))
    # local search from the best families: hill climbing over the edge set and F
    N = 14
    F = np.sort(rng.random(N)); S = {(i, j) for i in range(N) for j in range(i)}
    cur = ratio31(F, list(S), p)
    for _ in range(6000):
        F2, S2 = F.copy(), set(S)
        if rng.random() < 0.5:
            k = rng.integers(N); F2[k] = F2[rng.integers(N)] if rng.random() < 0.2 else F2[k] + rng.normal() * 10.0 ** rng.integers(-3, 0)
        else:
            i, j = sorted(rng.integers(0, N, 2))[::-1]
            if i != j: S2 ^= {(int(i), int(j))}
        v = ratio31(F2, list(S2), p)
        if v >= cur: F, S, cur = F2, S2, v
    print(f"Lemma 3.1  p={p}: largest quotient {max(best, cur):.3f}  (bound 8)", flush=True)

# Lemma 7.1: smallest kappa that works for one configuration = root of  sum q_i e^{k (X_i - Y + 1/4)} >= 1
for p in (1.1, 1.3, 1.6, 2.0, 2.5, 3.0, 4.0, 6.0):
    need = 0.0
    for _ in range(6000):
        d = int(rng.integers(1, 9))
        a = rng.normal(size=d) * 10.0 ** rng.integers(-2, 4, d)
        lo, hi = a.min(), a.max()                                   # shift a such that sum phi(a_i) = 0
        for _ in range(100):
            m = (lo + hi) / 2
            if phi(a - m, p).sum() > 0: lo = m
            else: hi = m
        a = a - (lo + hi) / 2
        q = (1 + np.abs(a)) ** (p - 2); q /= q.sum()
        kind = rng.integers(3)
        if kind == 0: X = rng.normal(size=d) * 10.0 ** rng.integers(-2, 3)
        elif kind == 1: X = np.where(rng.random(d) < 0.5, 10.0 ** rng.uniform(-2, 4, d), -10.0 ** rng.uniform(-2, 5, d))
        else:
            X = np.full(d, -10.0 ** rng.uniform(0, 7)); X[rng.integers(d)] = 10.0 ** rng.uniform(-2, 4)
        lo, hi = (X - a).min() - 1, (X - a).max() + 1
        for _ in range(200):
            m = (lo + hi) / 2
            if phi(a + m - X, p).sum() > 0: hi = m
            else: lo = m
        Z = X - (lo + hi) / 2 + 0.25                                 # need sum q e^{kappa Z} >= 1
        ok = lambda k: (np.log(q) + k * Z).max() > 0 or (q * np.exp(np.minimum(k * Z, 700))).sum() >= 1 - 1e-9
        if Z.max() <= 0:
            print("COUNTEREXAMPLE candidate", p, a, X); need = np.inf; break
        lo, hi = 1e-3, 1e-3
        while not ok(hi): hi *= 1.5
        if hi > lo:
            lo = hi / 1.5
            for _ in range(40):
                m = (lo + hi) / 2
                if ok(m): hi = m
                else: lo = m
        need = max(need, hi)
    print(f"Lemma 7.1  p={p}: kappa needed in 6000 random configurations: {need:.2f}", flush=True)
