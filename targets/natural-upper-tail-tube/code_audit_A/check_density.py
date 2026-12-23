"""Curated by Paata Ivanisvili.
Independent numerical test (evidence only) of Lemma 3.1 of constructor_A.md, written from the statement only.

Field on R^m (m = 1, 2, 3) with hat q(xi) = exp(-|xi|):  K(x) = 2 c_m (4+|x|^2)^(-(m+1)/2), c_m = Gamma((m+1)/2) pi^(-(m+1)/2).
Claim tested, for random index sets I_j and for EVERY b > 2 (then I_b < infinity):
    log(density sup) = -1/2 log det(2 pi Cov)  <=  n log C_D(b) + 2(m+1) sum_{i<j} L_b(x_i,x_j),   L_b = -log tanh(pi|x-y|/(2b)),
    C_D = C_g^(m+1),  C_g = max(1,(2 pi)^(-m/2) I_b^(1/2) C_W),  C_W = e^{b^2/4} int (1+|x|+b) e^{-|x|^2} dx.
We print the smallest slack over a grid of b.  Second test: the exponent of eps in det Cov for n collinear points at scale eps is
(m+3) n(n-1) (exact scaling), to be compared with 2(m+1) n(n-1) from the lemma (equality only for m = 1).
"""
import itertools
import math
import random

import mpmath as mp

mp.mp.dps = 200
random.seed(7)


def cov(pts, sets, m):
    """covariance of (F(x_j), d_i F(x_j), i in I_j), from K(x)=k(s), s=4+|x|^2, k(s)=C s^(-p)"""
    p = mp.mpf(m + 1) / 2
    c = 2 * mp.gamma(p) / mp.pi**p
    idx = [(j, l) for j in range(len(pts)) for l in [None] + list(sets[j])]
    M = mp.matrix(len(idx), len(idx))
    for a, (i, l) in enumerate(idx):
        for b, (j, k) in enumerate(idx):
            if b < a:
                continue
            d = [pts[i][t] - pts[j][t] for t in range(m)]
            s = 4 + sum(t * t for t in d)
            k0 = c * s ** (-p)
            k1 = -p * c * s ** (-p - 1)        # k'(s)
            k2 = p * (p + 1) * c * s ** (-p - 2)  # k''(s)
            if l is None and k is None:
                v = k0
            elif k is None:                     # E d_l F(x_i) F(x_j) = d_l K(d)
                v = 2 * d[l] * k1
            elif l is None:                     # E F(x_i) d_k F(x_j) = -d_k K(d)
                v = -2 * d[k] * k1
            else:                               # -d_l d_k K(d)
                v = -(4 * d[l] * d[k] * k2 + (2 * k1 if l == k else 0))
            M[a, b] = v
            M[b, a] = v
    return M


def logdet(M):
    L = mp.cholesky(M)
    return 2 * sum(mp.log(L[i, i]) for i in range(M.rows))


def log_cd(m, b):
    sph = 2 * math.pi ** (m / 2) / math.gamma(m / 2)
    ib = sph * math.gamma(m) / (b - 2) ** m
    i0 = math.pi ** (m / 2)
    i1 = sph * math.gamma((m + 1) / 2) / 2
    cw = math.exp(b * b / 4) * ((1 + b) * i0 + i1)
    return (m + 1) * max(0.0, math.log((2 * math.pi) ** (-m / 2) * math.sqrt(ib) * cw))


def slack(pts, sets, m):
    n = len(pts)
    M = cov(pts, sets, m)
    logdens = float(-logdet(M) / 2 - M.rows * mp.log(2 * mp.pi) / 2)
    r = [float(mp.sqrt(sum((x - y) ** 2 for x, y in zip(p, q)))) for p, q in itertools.combinations(pts, 2)]
    best = None
    for b in [2.1 + 0.1 * t for t in range(40)]:
        S = sum(-math.log(math.tanh(math.pi * t / (2 * b))) for t in r)
        val = n * log_cd(m, b) + 2 * (m + 1) * S - logdens
        if best is None or val < best[0]:
            best = (val, b)
    return logdens / n, best[0] / n, best[1]


def main():
    print("PART 1: min over b of slack/n = (log bound - log sup density)/n; must be >= 0")
    print("%2s %-36s %3s %12s %12s %6s" % ("m", "configuration", "n", "logdens/n", "slack/n", "b"))
    worst = 1e9
    for m in (1, 2, 3):
        full = tuple(range(m))
        conf = []
        for eps in (3.0, 0.3, 1e-2, 1e-5):
            for n in (2, 5):
                conf.append(("random, scale %g" % eps, [[mp.mpf(eps * random.random()) for _ in range(m)] for _ in range(n)]))
        for eps in (1.0, 1e-3):
            conf.append(("collinear equispaced, step %g" % eps, [[mp.mpf(eps * i)] + [mp.mpf(0)] * (m - 1) for i in range(7)]))
        conf.append(("geometric 4^-i", [[mp.mpf(4) ** -i] + [mp.mpf(0)] * (m - 1) for i in range(7)]))
        conf.append(("three clusters 1e-3 at distance 5", [[mp.mpf(5 * (i % 3) + 1e-3 * random.random()) for _ in range(m)] for i in range(6)]))
        for name, pts in conf:
            for tag, sets in (("full grad", [full] * len(pts)), ("random I_j", [tuple(i for i in full if random.random() < 0.5) for _ in pts])):
                a, s, b = slack(pts, sets, m)
                worst = min(worst, s)
                print("%2d %-36s %3d %12.3f %12.3f %6.1f" % (m, name + ", " + tag, len(pts), a, s, b))
    print("smallest slack/n: %.3f" % worst)

    print("\nPART 2: exponent of eps in det Cov for n collinear points at scale eps (values and full gradients)")
    print("%2s %3s %12s %14s %16s" % ("m", "n", "measured", "(m+3)n(n-1)", "2(m+1)n(n-1)"))
    for m in (1, 2, 3):
        for n in (2, 3, 4):
            v = []
            for e in (mp.mpf(10) ** -5, mp.mpf(10) ** -6):
                pts = [[e * (i + mp.mpf(i * i) / 10)] + [mp.mpf(0)] * (m - 1) for i in range(n)]
                v.append(logdet(cov(pts, [tuple(range(m))] * n, m)))
            slope = float((v[0] - v[1]) / mp.log(10))
            print("%2d %3d %12.4f %14d %16d" % (m, n, slope, (m + 3) * n * (n - 1), 2 * (m + 1) * n * (n - 1)))


if __name__ == "__main__":
    main()
