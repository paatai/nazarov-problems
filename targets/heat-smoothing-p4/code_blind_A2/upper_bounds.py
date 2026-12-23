# Curated by Paata Ivanisvili
"""Exact ratios E g^3 L g / E g^4 (rational arithmetic, own code): the polynomials of Proposition 2, and radial and other examples in R^2, R^3."""
from fractions import Fraction as Fr
from math import comb, factorial
def gm(n):
    r = 1
    for k in range(1, n, 2): r *= k
    return 0 if n % 2 else r
def mul(a, b):
    c = {}
    for e, u in a.items():
        for g, v in b.items():
            k = tuple(x + y for x, y in zip(e, g)); c[k] = c.get(k, 0) + u * v
    return c
def E(a):
    s = Fr(0)
    for e, v in a.items():
        t = Fr(v)
        for x in e: t *= gm(x)
        s += t
    return s
def He(n):
    a, b = {0: Fr(1)}, {1: Fr(1)}
    if n == 0: return a
    for k in range(1, n):
        c = {e + 1: v for e, v in b.items()}
        for e, v in a.items(): c[e] = c.get(e, 0) - k * v
        a, b = b, c
    return b
def H(al):                                        # product Hermite polynomial as dict of exponents
    r = {(): Fr(1)}
    for n in al: r = {e + (x,): v * w for e, v in r.items() for x, w in He(n).items()}
    return r
def ratio(co):                                    # co: {multi-index: coefficient} in the He basis
    f, Lf = {}, {}
    for al, c in co.items():
        for e, v in H(al).items(): f[e] = f.get(e, 0) + Fr(c) * v; Lf[e] = Lf.get(e, 0) + Fr(c) * sum(al) * v
    f2 = mul(f, f); f3 = mul(f2, f); return E(mul(f3, Lf)) / E(mul(f3, f))
def radial(m, co):                                # co: {n: coefficient of the monic Laguerre polynomial P_n(|x|^2/2), alpha = m/2-1}
    from fractions import Fraction
    al = Fr(m, 2) - 1
    def P(n):
        a, b = [Fr(1)], [-(al + 1), Fr(1)]
        if n == 0: return a
        for k in range(1, n):
            c = [Fr(0)] + b
            for i, x in enumerate(b): c[i] -= (2 * k + al + 1) * x
            for i, x in enumerate(a): c[i] -= k * (k + al) * x
            a, b = b, c
        return b
    def M(k):
        r = Fr(1)
        for i in range(k): r *= al + 1 + i
        return r
    pm = lambda a, b: [sum(a[i] * b[n - i] for i in range(max(0, n - len(b) + 1), min(n, len(a) - 1) + 1)) for n in range(len(a) + len(b) - 1)]
    N = max(co) + 1; f = [Fr(0)] * N; Lf = [Fr(0)] * N
    for n, c in co.items():
        for i, x in enumerate(P(n)): f[i] += Fr(c) * x; Lf[i] += Fr(c) * 2 * n * x
    f3 = pm(f, pm(f, f)); ev = lambda a: sum(x * M(i) for i, x in enumerate(a)); return ev(pm(f3, Lf)) / ev(pm(f3, f))
if __name__ == '__main__':
    lam = {(1, 3): Fr(23, 25), (1, 5): Fr(89, 100), (2, 4): Fr(44, 25), (2, 6): Fr(42, 25), (3, 5): Fr(257, 100), (3, 7): Fr(243, 100), (4, 6): Fr(84, 25), (5, 7): Fr(41, 10)}
    P2 = {(1, 3): {1: 1, 3: Fr(-41, 1000)}, (1, 5): {1: 1, 3: Fr(-49, 1000), 5: Fr(29, 10000)}, (2, 4): {2: 1, 4: Fr(-6, 125)}, (2, 6): {2: 1, 4: Fr(-611, 10000), 6: Fr(3, 1250)},
          (3, 5): {3: 1, 5: Fr(-29, 625)}, (3, 7): {3: 1, 5: Fr(-79, 1250), 7: Fr(19, 10000)}, (4, 6): {4: 1, 6: Fr(-21, 500)}, (5, 7): {5: 1, 7: Fr(-47, 1250)}}
    print('Proposition 2')
    for w, g in P2.items():
        r = ratio({(n,): c for n, c in g.items()}); s = str(r)
        print('  ', w, 'r =', s if len(s) < 60 else '(%d digits / %d digits)' % (len(str(r.numerator)), len(str(r.denominator))), '= %.8f' % float(r), '  lambda/r = %.5f' % float(lam[w] / r), '  lambda <= r:', lam[w] <= r)
