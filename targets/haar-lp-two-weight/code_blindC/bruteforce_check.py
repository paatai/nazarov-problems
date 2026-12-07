"""Naive re-implementation (explicit loops over J, I, x) to cross-check constants.py on small trees."""
import numpy as np
from constants import all_constants

rng = np.random.default_rng(7)


def brute(v, w, p):
    N = int(np.log2(len(v)))
    n = len(v)
    pp, r = p / (p - 1), p / (p - 2)
    ints = [(d, j) for d in range(N + 1) for j in range(2 ** d)]

    def cells(d, j):
        L = n >> d
        return range(j * L, (j + 1) * L)

    def avg(f, d, j):
        return np.mean([f[i] for i in cells(d, j)])

    def info(d, j):
        Vl, Vr = avg(v, d + 1, 2 * j), avg(v, d + 1, 2 * j + 1)
        Wl, Wr = avg(w, d + 1, 2 * j), avg(w, d + 1, 2 * j + 1)
        V, W = avg(v, d, j), avg(w, d, j)
        return V, W, Vl - Vr, Wl - Wr

    C1 = max(avg(v, d, j) * avg(w, d, j) ** (p - 1) for d, j in ints)
    CLT = C3 = C5 = 0.0
    for (dJ, jJ) in ints:
        if dJ == N:
            continue
        vJ = sum(v[i] for i in cells(dJ, jJ)) / n
        XL = X3 = X5 = 0.0
        for x in cells(dJ, jJ):
            sL = s3 = s5 = 0.0
            for d in range(dJ, N):
                j = x >> (N - d)
                V, W, dv, dw = info(d, j)
                sL += 0.25 * dw ** 2 * V / W
                s3 += dv ** 2
                s5 += abs((dv / V) * (dw / W)) * V
            XL += sL ** r * w[x] / n
            X3 += s3 ** (pp / 2) * w[x] / n
            X5 += s5 ** pp * w[x] / n
        CLT, C3, C5 = max(CLT, XL / vJ), max(C3, X3 / vJ), max(C5, X5 / vJ)
    return dict(C1=C1, CLT=CLT, C3=C3, C5=C5)


worst = 0.0
for t in range(40):
    N = int(rng.integers(2, 5))
    p = float(rng.choice([2.3, 3.0, 5.0]))
    v = np.exp(rng.normal(0, 1.5, 2 ** N))
    w = np.exp(rng.normal(0, 1.5, 2 ** N))
    a, b = all_constants(v, w, p), brute(v, w, p)
    for k in b:
        worst = max(worst, abs(a[k] - b[k]) / max(abs(b[k]), 1e-300))
print("max relative discrepancy constants.py vs brute force:", worst)
