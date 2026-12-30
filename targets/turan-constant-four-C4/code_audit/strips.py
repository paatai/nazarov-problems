# Curated by Paata Ivanisvili
# Hostile audit of n129_C4, Theorem 1.3: n consecutive elements of Z u (Z+eps), complex coefficients.
# eps = a/b rational: p = polynomial in v = e^{W/b}; all zeros W = b log v, Im W mod 2 pi b.
# Hill climbing: make the smallest closed horizontal strip that contains n zeros as low as possible.
# Theorem 1.3 says: its height is > 2 pi (printed: min height/(2 pi)).
import sys, math, random
import numpy as np

def exps(n, a, b, start):
    L = []
    j = 0
    while len(L) < n + 1:
        L += [j * b, j * b + a]
        j += 1
    L = L[start:start + n]
    return [x - L[0] for x in L]

def height(c, ex, b, n):
    deg = ex[-1]
    P = np.zeros(deg + 1, dtype=complex)
    for e, z in zip(ex, c):
        P[deg - e] += z
    r = np.roots(P)
    if len(r) < n:
        return 9e9, None
    t = np.sort(np.mod(b * np.angle(r), 2 * np.pi * b))
    N = len(t)
    if N < n:
        return 9e9, None
    tt = np.concatenate([t, t + 2 * np.pi * b])
    h = min(tt[i + n - 1] - tt[i] for i in range(N))
    return h / (2 * np.pi), r

def climb(n, a, b, start, rnd, steps):
    ex = exps(n, a, b, start)
    lm = rnd.normal(size=n) * rnd.choice([0.3, 1.0, 2.0])
    ph = rnd.uniform(0, 2 * np.pi, size=n)
    f, _ = height(np.exp(lm + 1j * ph), ex, b, n)
    sig = 0.5
    fail = 0
    for _ in range(steps):
        lm2, ph2 = lm.copy(), ph.copy()
        if rnd.random() < 0.5:
            j = rnd.integers(n)
            lm2[j] += sig * rnd.normal(); ph2[j] += sig * rnd.normal()
        else:
            lm2 += sig * rnd.normal(size=n) * 0.6; ph2 += sig * rnd.normal(size=n) * 0.6
        if np.ptp(lm2) > 14:      # larger quotients of coefficients give false roots in double precision
            continue
        g, _ = height(np.exp(lm2 + 1j * ph2), ex, b, n)
        if g < f:
            lm, ph, f = lm2, ph2, g
            fail = 0
            sig = min(1.0, sig * 1.3)
        else:
            fail += 1
            if fail > 25:
                sig = max(1e-7, sig * 0.6); fail = 0
    return f, lm, ph

if __name__ == '__main__':
    seed = int(sys.argv[1]); runs = int(sys.argv[2]); steps = int(sys.argv[3]); nmin = int(sys.argv[4]); nmax = int(sys.argv[5])
    rnd = np.random.default_rng(seed)
    fr = [(1, 5), (1, 3), (2, 5), (1, 2), (3, 7), (4, 7), (3, 5), (3, 4), (6, 7), (1, 8)]
    for n in range(nmin, nmax + 1):
        res = []
        for (a, b) in fr:
            best = 9e9
            for r in range(runs):
                f, lm, ph = climb(n, a, b, int(rnd.integers(2)), rnd, steps)
                best = min(best, f)
            res.append('%d/%d: %.5f' % (a, b, best))
        print('n=%d  min height/(2 pi):  ' % n + '  '.join(res), flush=True)
