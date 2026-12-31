# Curated by Paata Ivanisvili
# Independent search for the question in Section 6(c), and tests of the claims about n = 2 and about progressions.
# For frequencies Lambda (n integers) and A = complement of m arcs:  best constant = 1/lambda_min(Gram matrix on A).
import numpy as np
from itertools import combinations
from scipy.optimize import minimize

rng = np.random.default_rng(3)


def gramB(freq, x):
    """Gram matrix of the complement B; x = (left end points l_i, lengths d_i), arcs taken mod 1, period 1"""
    m = len(x) // 2
    f = np.asarray(freq)[:, None] - np.asarray(freq)[None, :]
    G = np.zeros(f.shape, complex)
    for l, d in zip(x[:m], x[m:]):
        G += d * np.sinc(f * d) * np.exp(2j * np.pi * f * (l + d / 2))
    return G


def overlap(x):
    m = len(x) // 2
    iv = sorted((l % 1.0, d) for l, d in zip(x[:m], x[m:]))
    o = 0.0
    for i in range(m):
        l, d = iv[i]
        nl = iv[(i + 1) % m][0] + (1 if i == m - 1 else 0)
        o += max(0.0, l + d - nl)
    return o


def lam_max(freq, x):
    return np.linalg.eigvalsh(gramB(freq, x))[-1]


def best(freq, delta, m, starts):
    """largest value of int_B |p|^2 / int |p|^2 over B = union of at most m arcs, |B| = delta"""
    top, arg = -1, None
    for _ in range(starts):
        z0 = np.concatenate([rng.uniform(0, 1, m), rng.normal(0, 1, m)])

        def unpack(z):
            w = np.exp(z[m:] - z[m:].max())
            return np.concatenate([z[:m], delta * w / w.sum()])

        def f(z):
            x = unpack(z)
            return -lam_max(freq, x) + 20 * overlap(x)
        r = minimize(f, z0, method="Nelder-Mead", options={"maxiter": 1500, "xatol": 1e-7, "fatol": 1e-13})
        x = unpack(r.x)
        if overlap(x) < 1e-9 and -r.fun > top:
            top, arg = -r.fun, x
    return top, arg


print("1. n = 2: |int_A w^k| <= sin(pi gamma)/pi, 20000 random sets A with at most 4 arcs, k <= 9")
w = 0
for _ in range(20000):
    m = int(rng.integers(1, 5))
    e = np.sort(rng.uniform(0, 1, 2 * m))
    k = int(rng.integers(1, 10))
    if m == 1 and k > 1 and rng.random() < .5:
        pass
    g = sum(e[1::2] - e[::2])
    c = abs(sum((np.exp(2j * np.pi * k * b) - np.exp(2j * np.pi * k * a)) / (2j * np.pi * k) for a, b in zip(e[::2], e[1::2])))
    w = max(w, c / (np.sin(np.pi * g) / np.pi))
print("   max of the quotient: %.6f" % w)

print("2. the same constant for Lambda = {0,k,...,(n-1)k} and the preimage of an arc under w -> w^k (so consecutive integers and an arc are not the only maximizers)")
for n, k in [(2, 3), (3, 2), (4, 3)]:
    d = 0.35
    a = lam_max(list(range(n)), np.array([0.1, d]))
    x = np.concatenate([(0.1 + np.arange(k)) / k, np.full(k, d / k)])
    b = lam_max([k * j for j in range(n)], x)
    print("   n=%d k=%d: %.12f %.12f" % (n, k, a, b))

print("3. search: sup of int_B|p|^2/int|p|^2 for |B|=delta, compared with one arc and consecutive integers (value v1), and with the bound of the question")
print("   n delta  v1(arc, consecutive)  largest value found, its Lambda (consecutive and progressions left out) | 1/(1-v) / bound of the question")
for n, span in [(3, 7), (4, 7), (5, 7)]:
    for delta in (0.15, 0.4, 0.7):
        v1 = lam_max(list(range(n)), np.array([0.0, delta]))
        res = []
        for c in combinations(range(1, span + 1), n - 1):
            L = (0,) + c
            dif = set(np.diff(L))
            if len(dif) == 1:
                continue
            for m in (1, 2, 3, 4):
                t, x = best(L, delta, m, 3)
                res.append((t, L, m))
        res.sort(key=lambda r: -r[0])
        t, L, m = res[0]
        bound = 0.5 * (1 + (1 / np.tan(np.pi * (1 - delta) / 4)) ** (2 * n))
        print("   %d %.2f  %.10f  %.10f %s arcs=%d | %.5f (consecutive: %.5f), number of sets Lambda: %d" % (
            n, delta, v1, t, L, m, 1 / (1 - t) / bound, 1 / (1 - v1) / bound, len(set(r[1] for r in res))), flush=True)
