"""Direct tests of the two-point inequality (1.3) for M_p (Theorem 1.1(a)).

D = 2 M(x,|y|) - M(x+a, sqrt(a^2+|y+b|^2)) - M(x-a, sqrt(a^2+|y-b|^2))  must be >= 0.
By homogeneity x = 1, |a| <= 1.

(1) random samples, N = 1, 2, 3: a uniform in (-1,1), |y| and |b| log-uniform in
    [1e-3, 1e3], random directions; plus structured samples (a = +-1, y = 0, b = 0,
    a = 0, b parallel / orthogonal to y).
(2) the null direction of A: v0 = (H_{k-1}(z), (k-1)H_{k-2}(z)), N = 1.
    There D(eps v0) = O(eps^4) and D/eps^4 must stay positive; along a generic
    direction D/eps^2 -> -<A v, v> > 0.
"""
import random
import mpmath as mp
from multiprocessing import Pool
from bc_lib import Mp, H

DPS = 40
PS = ['1.02', '1.05', '1.1', '1.2', '1.3', '1.4', '1.5', '1.6', '1.75', '1.9', '1.98']
NSAMP = 200


def norm(v):
    return mp.sqrt(sum(c * c for c in v))


def deficit(m, x, a, y, b):
    yp = [u + w for u, w in zip(y, b)]
    ym = [u - w for u, w in zip(y, b)]
    l = 2 * m.M(x, norm(y))
    r1 = m.M(x + a, mp.sqrt(a * a + norm(yp) ** 2))
    r2 = m.M(x - a, mp.sqrt(a * a + norm(ym) ** 2))
    return l - r1 - r2, abs(l) + abs(r1) + abs(r2)


def rand_vec(rng, N, logr):
    r = mp.mpf(10) ** mp.mpf(rng.uniform(*logr))
    g = [mp.mpf(rng.gauss(0, 1)) for _ in range(N)]
    n = norm(g)
    return [r * c / n for c in g]


def run_p(p):
    mp.mp.dps = DPS
    m = Mp(mp.mpf(p))
    rng = random.Random(int(float(p) * 1000))
    res = []
    for N in (1, 2, 3):
        cnt = neg = 0
        dmin = mp.inf
        rmin = mp.inf
        cases = []
        for _ in range(NSAMP):
            a = mp.mpf(rng.uniform(-1, 1))
            y = rand_vec(rng, N, (-3, 3))
            b = rand_vec(rng, N, (-3, 3))
            cases.append((a, y, b))
        # structured cases
        for _ in range(25):
            y = rand_vec(rng, N, (-3, 3))
            b = rand_vec(rng, N, (-3, 3))
            a = mp.mpf(rng.uniform(-1, 1))
            cases.append((mp.mpf(1), y, b))                     # x - a = 0
            cases.append((a, [mp.mpf(0)] * N, b))                # y = 0
            cases.append((a, y, [mp.mpf(0)] * N))                # b = 0
            cases.append((mp.mpf(0), y, b))                      # a = 0
            lam = mp.mpf(rng.uniform(-3, 3))
            cases.append((a, y, [lam * c for c in y]))           # b parallel to y
            if N >= 2:
                bo = [-y[1], y[0]] + [mp.mpf(0)] * (N - 2)
                cases.append((a, y, [mp.mpf(rng.uniform(0.01, 10)) * c for c in bo]))  # b orth. to y
        for a, y, b in cases:
            D, sc = deficit(m, mp.mpf(1), a, y, b)
            cnt += 1
            if D < 0:
                neg += 1
            dmin = min(dmin, D)
            rmin = min(rmin, D / sc)
        res.append((N, cnt, neg, dmin, rmin))
    # null direction
    null = []
    for y0 in ('0.1', '1', '10'):
        y0 = mp.mpf(y0)
        P, s = m.dual_of(1, y0)
        z = P / s
        k = m.k
        va, vb = H(k - 1, z), (k - 1) * H(k - 2, z)
        nv = mp.sqrt(va * va + vb * vb)
        va, vb = va / nv, vb / nv
        row = []
        for eps in ('1e-2', '3e-3', '1e-3'):
            eps = mp.mpf(eps)
            D, _ = deficit(m, mp.mpf(1), eps * va, [y0], [eps * vb])
            row.append(D / eps ** 4)
        # generic direction (a, b) = (1, 0)/sqrt(1): D/eps^2 vs -<A e1, e1>
        eps = mp.mpf('1e-3')
        D, _ = deficit(m, mp.mpf(1), eps, [y0], [mp.mpf(0)])
        null.append((y0, row, D / eps ** 2))
    return p, res, null


if __name__ == '__main__':
    with Pool(6) as pool:
        results = pool.map(run_p, PS)
    mp.mp.dps = DPS
    print("(1) random and structured tests of the two-point inequality, x = 1")
    print("    count = number of tests, neg = number with D < 0,")
    print("    min D, and min of D / (|2M(x,|y|)| + |M(x+a,.)| + |M(x-a,.)|)")
    print("%6s %3s %6s %4s %12s %12s" % ('p', 'N', 'count', 'neg', 'min D', 'min D/scale'))
    total = negs = 0
    for p, res, null in results:
        for N, cnt, neg, dmin, rmin in res:
            total += cnt
            negs += neg
            print("%6s %3d %6d %4d %12s %12s" % (p, N, cnt, neg, mp.nstr(dmin, 4), mp.nstr(rmin, 4)))
    print("    total tests: %d, violations: %d" % (total, negs))
    print("\n(2) null direction v0 of A at (x,y) = (1,y0), N = 1:")
    print("    D(eps v0)/eps^4 for eps = 1e-2, 3e-3, 1e-3 (must be > 0); generic direction D/eps^2 at eps=1e-3")
    for p, res, null in results:
        for y0, row, gen in null:
            print("%6s y0=%5s  %s   generic: %s" % (p, mp.nstr(y0, 3), '  '.join(mp.nstr(v, 6) for v in row),
                                                 mp.nstr(gen, 6)))
