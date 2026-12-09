"""Hostile check of Proposition A5 (constructor_A Sec. 5, code_A/cert_upper.py).
(a) outward rounding of mpmath.iv conversions of huge integers / rationals and of interval powers;
(b) the level-k gradient formula vs brute force on the full cube (exact rationals);
(c) independent re-implementation of the certificate (iv.dps = 40, own code) on the stored test functions,
    and a non-rigorous dense scan of R_p (mp.dps = 30) inside every certified interval;
(d) the float endpoints used on the command line (coverage of [1, 1.1122])."""
import json, itertools, random, sys
from fractions import Fraction
from math import comb
import mpmath as mp
from mpmath import iv

CODE_A = '/workspace/targets/poincare-cube-lp/code_A/'

from mpmath.libmp import to_rational


def contains(I, q):
    """does the interval I contain the rational q?  (exact: endpoints converted to rationals from the raw mpf tuples)"""
    lo_raw, hi_raw = I._mpi_
    lo = Fraction(*to_rational(lo_raw)); hi = Fraction(*to_rational(hi_raw))
    return lo <= q <= hi


def part_a():
    iv.dps = 25
    print('(a) outward rounding of iv conversions (iv.dps = 25)')
    rng = random.Random(0)
    bad = 0
    for t in range(300):
        N = rng.getrandbits(rng.choice([60, 200, 2000, 4000])) | 1
        D = rng.getrandbits(rng.choice([60, 200, 2000, 4000])) | 1
        I = iv.mpf(N); J = iv.mpf(N) / iv.mpf(D)
        if not contains(I, Fraction(N)) or not contains(J, Fraction(N, D)):
            bad += 1
    print('   random huge ints/rationals: failures of containment =', bad, '/ 300')
    # power enclosure: g^(t) with t an interval, against a 60-digit point evaluation
    mp.mp.dps = 60
    worst = 0
    for t in range(200):
        g = Fraction(rng.randint(1, 10**12), rng.randint(1, 10**12))
        e = Fraction(rng.randint(500, 560), 1000)
        Iv = (iv.mpf(g.numerator) / iv.mpf(g.denominator)) ** (iv.mpf(e.numerator) / e.denominator)
        val = (mp.mpf(g.numerator) / g.denominator) ** (mp.mpf(e.numerator) / e.denominator)
        if not (mp.mpf(Iv.a) <= val <= mp.mpf(Iv.b)):
            worst += 1
    print('   interval powers g^e: failures of containment =', worst, '/ 200')
    x = iv.mpf(3)
    print('   type of .a/.b:', type(x.a).__name__, '(point intervals, comparisons exact)')


def part_b():
    print('(b) level-k gradient formula vs brute force (exact rationals)')
    rng = random.Random(2)
    for n in (5, 8, 11):
        G = [Fraction(rng.randint(-10**6, 10**6), 10**6) for _ in range(n + 1)]
        ok = True
        for x in itertools.product([1, -1], repeat=n):
            k = x.count(-1)
            g2 = Fraction(0)
            for j in range(n):
                y = list(x); y[j] = -y[j]
                g2 += ((G[k] - G[list(y).count(-1)]) / 2) ** 2
            g2f = Fraction(0)
            if k < n: g2f += (n - k) * (G[k] - G[k + 1]) ** 2 / 4
            if k > 0: g2f += k * (G[k] - G[k - 1]) ** 2 / 4
            ok &= (g2 == g2f)
        m_brute = sum(G[x.count(-1)] for x in itertools.product([1, -1], repeat=n)) / Fraction(2**n)
        m_form = sum(comb(n, k) * G[k] for k in range(n + 1)) / Fraction(2**n)
        print(f'   n={n}: |grad f|^2 identical at all 2^n points: {ok}; mean identical: {m_brute == m_form}')


class Cert2:
    """independent re-implementation: exact rationals -> intervals at dps 40, endpoint-monotonicity in p."""
    def __init__(self, G):
        n = len(G) - 1
        self.wg, self.wa = [], []
        two_n = 2**n
        m = sum(comb(n, k) * G[k] for k in range(n + 1)) / Fraction(two_n)
        self.m = abs(m)
        for k in range(n + 1):
            g2 = Fraction(0)
            if k < n: g2 += (n - k) * (G[k] - G[k + 1]) ** 2 / 4
            if k > 0: g2 += k * (G[k] - G[k - 1]) ** 2 / 4
            w = Fraction(comb(n, k), two_n)
            if g2: self.wg.append((w, g2))
            if G[k]: self.wa.append((w, abs(G[k])))

    @staticmethod
    def I(q):
        return iv.mpf(q.numerator) / iv.mpf(q.denominator)

    def bound(self, a, b):
        A, B = self.I(a), self.I(b)
        N = iv.mpf(0); D = iv.mpf(0)
        for w, g in self.wg:
            W, Gq = self.I(w), self.I(g)
            u1, u2 = W * Gq ** (A / 2), W * Gq ** (B / 2)
            N += iv.mpf([max(u1.b, u2.b)] * 2)
        for w, x in self.wa:
            W, X = self.I(w), self.I(x)
            u1, u2 = W * X ** A, W * X ** B
            D += iv.mpf([min(u1.a, u2.a)] * 2)
        if self.m:
            M = self.I(self.m)
            D -= iv.mpf([max((M ** A).b, (M ** B).b)] * 2)
        return N, D

    def R_point(self, p):
        p = mp.mpf(p.numerator) / p.denominator
        N = sum(mp.mpf(w.numerator) / w.denominator * (mp.mpf(g.numerator) / g.denominator) ** (p / 2) for w, g in self.wg)
        D = sum(mp.mpf(w.numerator) / w.denominator * (mp.mpf(x.numerator) / x.denominator) ** p for w, x in self.wa)
        if self.m: D -= (mp.mpf(self.m.numerator) / self.m.denominator) ** p
        return N / D


def load(fn, key):
    d = json.load(open(CODE_A + fn))[key]['F']
    return [Fraction(round(v * 10**9), 10**9) for v in d]


def part_c():
    iv.dps = 40; mp.mp.dps = 30
    print('(c) independent re-certification (own code, iv.dps=40) of the six sub-intervals used by constructor A')
    jobs = [('results_crossover_n1000.json', '1.02', '1', '1.05'), ('results_crossover_n1000.json', '1.06', '1.05', '1.075'),
            ('results_crossover_n1000.json', '1.08', '1.075', '1.1'), ('testfun_asym_n4000.json', '1.104', '1.1', '1.10575'),
            ('testfun_asym_n4000.json', '1.109', '1.10575', '1.1115'), ('testfun_asym_n4000.json', '1.111', '1.1115', '1.1122')]
    for fn, key, a, b in jobs:
        keys = list(json.load(open(CODE_A + fn)).keys())
        kk = [k for k in keys if abs(float(k) - float(key)) < 1e-12][0]
        G = load(fn, kk)
        C = Cert2(G)
        a, b = Fraction(a), Fraction(b)
        N, D = C.bound(a, b)
        ok = N.b < D.a
        ratio = (N.b / D.a) if ok else None
        scan = max(C.R_point(a + (b - a) * Fraction(i, 20)) for i in range(21))
        print(f'   n={len(G)-1}, test fn p={kk}, p in [{float(a)},{float(b)}]: certified={ok}, '
              f'rigorous R_p <= {mp.nstr(mp.mpf(ratio.b), 8) if ok else "-"}, max of R_p on a 21-point scan = {mp.nstr(scan, 8)}, '
              f'R_p at ends = {mp.nstr(C.R_point(a), 8)}, {mp.nstr(C.R_point(b), 8)}')


def part_d():
    print('(d) command-line float endpoints')
    for s in ['1.0', '1.1', '1.1115', '1.1122']:
        f = Fraction(float(s)); q = Fraction(s)
        print(f'   float({s}) - {s} = {float(f - q):.3e}  ({"below" if f < q else "above or equal"})')


if __name__ == '__main__':
    part_a(); part_b(); part_d(); part_c()
