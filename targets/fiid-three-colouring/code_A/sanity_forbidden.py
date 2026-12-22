# Curated by Paata Ivanisvili
# Floating-point sanity test (not part of the proof): random activation strategies for the linear systems (8.1).
# Where Theorem 2 excludes a colouring, i.e. for (6,3), (7,3), (10,4), no strategy may reach B < 0 while h > 0.
import random
import numpy as np
from scipy.linalg import expm

def system(d, k):
    T = [(a, c) for a in range(d, -1, -1) for c in range(k, 1, -1)]; ix = {t: i for i, t in enumerate(T)}; n = len(T)
    E = np.zeros((n, n))
    for (a, c), i in ix.items():
        E[i, i] -= a
        if (a + 1, c + 1) in ix: E[i, ix[(a + 1, c + 1)]] += (c + 1) * (a + 1) / k
        if (a + 1, c) in ix: E[i, ix[(a + 1, c)]] += (k - c) * (a + 1) / k
    S = np.array([a for a, c in T], float); h = S - np.array([2 * a * (a - 1) / k if c == 2 else 0 for a, c in T])
    return T, ix, E, S, h, np.array([a * (a - 2) for a, c in T], float)

def test(d, k, trials, seed=1):
    random.seed(seed); T, ix, E, S, h, B = system(d, k); n = len(T); P = {}; ok = 0; best = 99.0
    for t in T:
        if t[0] > 0:
            e = np.zeros(n); e[ix[t]] = 1; P[t] = expm((E - np.outer(e, h) / t[0]) * 0.01)
    for _ in range(trials):
        z = np.zeros(n); z[ix[(d, k)]] = 1; order = [t for t in T if t[0] > 0]; random.shuffle(order); prio = random.random() < 0.5
        for _ in range(400):
            av = [t for t in order if z[ix[t]] > 0.004] or [(d, k)]
            z = P[av[0] if prio else random.choice(av)] @ z
            if h @ z <= 0: break
            best = min(best, B @ z / (S @ z))
            if B @ z < 0: ok += 1; break
    print(f"(d,k) = ({d},{k}): {ok} of {trials} strategies reach B < 0 with h > 0; smallest B/S = {best:.3f}")

for d, k in [(6, 3), (7, 3), (10, 4), (5, 3), (4, 3), (5, 4), (6, 4)]: test(d, k, 400)
