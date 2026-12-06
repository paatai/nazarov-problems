"""Tests of Theorem 1.1(b) and Corollary 1.2 on {-1,1}^n, n = 1..5.

For random nonconstant f >= 0 of several kinds we evaluate
   e1 = (E M_p(f,|grad f|) - (E f)^p) / (E f)^p           (Thm 1.1(b): e1 <= 0)
   r  = (1/kappa_p)(E f^p - (E f)^p) / E|grad f|^p         (Cor 1.2(b): r <= 1)
and, for f > 0,
   b  = (E f^p - (E f)^p) / (p(p-1)/2 E f^{p-2}|grad f|^2)  (Cor 1.2(a): b <= 1)
   g  = (E f^p - (E f)^p) / E f^p (1 - F_k(|grad f|/f))     (Cor 1.2(a): g <= 1;
        for f > 0 this is equivalent to Thm 1.1(b))
Gradient: d_j f(x) = (f(x) - f(x with x_j flipped))/2, |grad f|^2 = sum_j (d_j f)^2.
"""
import random
import mpmath as mp
from multiprocessing import Pool
from bc_lib import Mp

DPS = 30
PS = ['1.02', '1.05', '1.1', '1.2', '1.3', '1.4', '1.5', '1.6', '1.75', '1.9', '1.98']
KINDS = ['uniform', 'lognormal', 'zeros', 'nearconst', 'boolean']
PER_KIND = 8


def grad_norms(f, n):
    out = []
    for x in range(2 ** n):
        s = mp.mpf(0)
        for j in range(n):
            d = (f[x] - f[x ^ (1 << j)]) / 2
            s += d * d
        out.append(mp.sqrt(s))
    return out


def make_f(rng, kind, n):
    V = 2 ** n
    if kind == 'uniform':
        return [mp.mpf(rng.random()) for _ in range(V)]
    if kind == 'lognormal':
        return [mp.exp(mp.mpf(rng.gauss(0, 2))) for _ in range(V)]
    if kind == 'zeros':
        f = [mp.mpf(rng.random()) for _ in range(V)]
        for x in range(V):
            if rng.random() < 0.4:
                f[x] = mp.mpf(0)
        if all(v == 0 for v in f):
            f[0] = mp.mpf(1)
        return f
    if kind == 'nearconst':
        eps = mp.mpf(10) ** rng.uniform(-3, -1)
        return [1 + eps * mp.mpf(rng.uniform(-1, 1)) for _ in range(V)]
    if kind == 'boolean':
        f = [mp.mpf(rng.randint(0, 1)) for _ in range(V)]
        if all(v == 0 for v in f):
            f[0] = mp.mpf(1)
        return f
    raise ValueError(kind)


def run_p(p):
    mp.mp.dps = DPS
    m = Mp(mp.mpf(p))
    P = m.p
    rng = random.Random(7 + int(float(p) * 100))
    stats = {}
    for n in range(1, 6):
        e1max = bmax = gmax = rmax = -mp.inf
        cnt = 0
        for kind in KINDS:
            for _ in range(PER_KIND):
                f = make_f(rng, kind, n)
                while all(v == f[0] for v in f):
                    f = make_f(rng, kind, n)
                g = grad_norms(f, n)
                V = len(f)
                Ef = sum(f) / V
                EM = sum(m.M(fx, gx) for fx, gx in zip(f, g)) / V
                e1max = max(e1max, (EM - Ef ** P) / Ef ** P)
                Efp = sum(fx ** P for fx in f) / V
                Egp = sum(gx ** P for gx in g) / V
                rmax = max(rmax, (Efp - Ef ** P) / m.kappa / Egp)
                if all(fx > 0 for fx in f):
                    mid = sum(fx ** P * (1 - m.F(gx / fx)) for fx, gx in zip(f, g)) / V
                    beck = P * (P - 1) / 2 * sum(fx ** (P - 2) * gx ** 2 for fx, gx in zip(f, g)) / V
                    bmax = max(bmax, (Efp - Ef ** P) / beck)
                    gmax = max(gmax, (Efp - Ef ** P) / mid)
                cnt += 1
        stats[n] = (cnt, e1max, bmax, gmax, rmax)
    return p, stats


if __name__ == '__main__':
    with Pool(6) as pool:
        results = pool.map(run_p, PS)
    mp.mp.dps = DPS
    print("Random nonconstant f >= 0 on {-1,1}^n; kinds: %s; %d per kind and n."
          % (', '.join(KINDS), PER_KIND))
    print("Extremes over the samples (e1_max must be < 0; 1-b_max, 1-g_max, 1-r_max must be > 0;")
    print("b and g over the samples with f > 0 only):")
    print("%6s %2s %5s %12s %12s %12s %10s" % ('p', 'n', 'count', 'e1_max', '1-b_max', '1-g_max', 'r_max'))
    worst = -mp.inf
    for p, stats in results:
        for n in range(1, 6):
            cnt, e1, b, g, r = stats[n]
            worst = max(worst, e1)
            print("%6s %2d %5d %12s %12s %12s %10s" % (p, n, cnt, mp.nstr(e1, 4), mp.nstr(1 - b, 4),
                                                    mp.nstr(1 - g, 4), mp.nstr(r, 5)))
    print("largest e1 over all %d functions: %s" % (len(results) * 5 * len(KINDS) * PER_KIND, mp.nstr(worst, 4)))
