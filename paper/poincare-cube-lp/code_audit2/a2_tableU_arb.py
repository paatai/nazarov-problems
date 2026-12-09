"""Paper audit 2: independent recomputation of Table 2 (tab:U) of main.tex.

U(p): arb ball arithmetic (python-flint, 200 bits) instead of mpmath.iv; p entered as the exact decimal
(a ball containing it); same data (stored G rounded to 9 decimals) and the same selection rule as
cert_table_exact.py (the four stored functions whose optimisation parameter is nearest to p; smallest U).
Then U is rounded UP to 5 decimals and compared with the table.
Lower-bound columns: s_{p'} (mpmath, 50 digits; bracketed sign change) and 2^{-1/p} 2/pi, rounded DOWN to
5 decimals, compared with the table; p = 1 is treated separately (2/pi and 1/pi).
"""
import json
from fractions import Fraction
from math import comb, floor, ceil

import flint
from flint import arb, fmpq, fmpz
import mpmath as mp

flint.ctx.prec = 200
mp.mp.dps = 50

CODE = '../code/'
FILES = ['results_crossover_n1000.json', 'testfun_asym_n2000.json', 'testfun_asym_n4000.json']

TABLE = {  # p: (U, test function, s_p', 2^{-1/p}2/pi, lower bound) as printed in main.tex
    '1': ('0.88317', 'n=1000,p=1.02', None, '0.63661', '0.63661'),
    '1.02': ('0.90968', 'n=1000,p=1.02', '0.21888', '0.32266', '0.32266'),
    '1.04': ('0.93460', 'n=1000,p=1.04', '0.30515', '0.32690', '0.32690'),
    '1.06': ('0.95743', 'n=1000,p=1.06', '0.36858', '0.33104', '0.36858'),
    '1.08': ('0.97333', 'n=2000,p=1.1', '0.41989', '0.33508', '0.41989'),
    '1.1': ('0.98877', 'n=4000,p=1.1', '0.46334', '0.33901', '0.46334'),
    '1.104': ('0.99250', 'n=4000,p=1.104', '0.47130', '0.33978', '0.47130'),
    '1.107': ('0.99523', 'n=4000,p=1.107', '0.47713', '0.34036', '0.47713'),
    '1.109': ('0.99702', 'n=4000,p=1.109', '0.48095', '0.34075', '0.48095'),
    '1.11': ('0.99790', 'n=4000,p=1.111', '0.48284', '0.34094', '0.48284'),
    '1.111': ('0.99877', 'n=4000,p=1.111', '0.48472', '0.34113', '0.48472'),
    '1.1122': ('0.99981', 'n=4000,p=1.113', '0.48696', '0.34136', '0.48696'),
}


def A(q):
    q = Fraction(q)
    return arb(fmpq(q.numerator, q.denominator))


class Fun:
    def __init__(self, vals):
        G = [Fraction(round(v * 10 ** 9), 10 ** 9) for v in vals]
        n = len(G) - 1
        self.n = n
        mean = sum(comb(n, k) * G[k] for k in range(n + 1)) / Fraction(2 ** n)
        self.mean = abs(mean)
        inv = arb(1) / arb(fmpz(2) ** n)
        self.tN, self.tD = [], []
        for k in range(n + 1):
            g2 = Fraction(0)
            if k < n:
                g2 += (n - k) * (G[k] - G[k + 1]) ** 2 / 4
            if k > 0:
                g2 += k * (G[k] - G[k - 1]) ** 2 / 4
            w = arb(fmpz(comb(n, k))) * inv
            if g2:
                self.tN.append((w, A(g2).log()))
            if G[k]:
                self.tD.append((w, A(abs(G[k])).log()))

    def U(self, p):
        P = A(p)
        N = sum((w * (P / 2 * lg).exp() for w, lg in self.tN), arb(0))
        D = sum((w * (P * lh).exp() for w, lh in self.tD), arb(0))
        if self.mean:
            D -= (P * A(self.mean).log()).exp()
        if not D > 0:
            return None
        return (N / D) ** (arb(1) / P)


def s_alpha(alpha):
    f = lambda x: mp.hyp1f1(-alpha / 2, mp.mpf(1) / 2, x ** 2 / 2)
    x, h = mp.mpf(0), mp.mpf('0.0005')
    while f(x + h) > 0:
        x += h
    r = mp.findroot(f, (x, x + h), solver='anderson')
    assert f(r - mp.mpf('1e-30')) > 0 > f(r + mp.mpf('1e-30'))
    return r


def down5(x):
    return floor(x * 10 ** 5) / 10 ** 5


def up5(x):
    return ceil(x * 10 ** 5) / 10 ** 5


if __name__ == '__main__':
    funs = []
    for fn in FILES:
        for key, d in json.load(open(CODE + fn)).items():
            funs.append((f"n={len(d['F']) - 1},p={key}", float(key), Fun(d['F'])))
    bad = []
    print('p | U arb upper (12 dig) | rounded up | table | fn | table fn || s_pprime | down5 | table || '
          '2^{-1/p}2/pi | down5 | table || max lower | table')
    for ps, (tU, tfn, ts, tb, tl) in TABLE.items():
        best = None
        for name, pc, F in sorted(funs, key=lambda c: abs(c[1] - float(ps)))[:4]:
            u = F.U(Fraction(ps))
            if u is not None:
                ub = u.upper()
                if best is None or ub < best[0]:
                    best = (ub, name)
        Uup = mp.mpf(best[0].str(30, radius=False))
        K = ceil(float(Uup) * 10 ** 5)
        assert arb(fmpq(K, 10 ** 5)) >= best[0] and arb(fmpq(K - 1, 10 ** 5)) < best[0]
        Uround = K / 10 ** 5
        okU = (f'{Uround:.5f}' == tU) and best[1] == tfn
        p = mp.mpf(Fraction(ps).numerator) / Fraction(ps).denominator
        if p > 1:
            sp = s_alpha(p / (p - 1))
            sd = down5(float(sp))
        else:
            sp, sd = None, None
        bel = 2 ** (-1 / p) * 2 / mp.pi
        bd = down5(float(bel))
        if p > 1:
            lower = max(sp, bel)
        else:
            lower = 2 / mp.pi
        ld = down5(float(lower))
        oks = (ts is None) or f'{sd:.5f}' == ts
        okb = f'{bd:.5f}' == tb
        okl = f'{ld:.5f}' == tl
        if not (okU and oks and okb and okl):
            bad.append((ps, okU, oks, okb, okl))
        print(f'{ps} | {mp.nstr(Uup, 12)} | {Uround:.5f} | {tU} | {best[1]} | {tfn} || '
              f'{mp.nstr(sp, 10) if sp else "--"} | {sd if sd is None else f"{sd:.5f}"} | {ts} || '
              f'{mp.nstr(bel, 10)} | {bd:.5f} | {tb} || {mp.nstr(lower, 10)} -> {ld:.5f} | {tl}')
    print()
    print('2/pi =', mp.nstr(2 / mp.pi, 15), ' rounded down to 5 decimals:', down5(float(2 / mp.pi)))
    print('2^{-1/1} * 2/pi = 1/pi =', mp.nstr(1 / mp.pi, 15), ' rounded down:', down5(float(1 / mp.pi)))
    print('sqrt(2/pi) =', mp.nstr(mp.sqrt(2 / mp.pi), 15))
    print('mismatches (p, U ok, s ok, 2^{-1/p}2/pi ok, lower ok):', bad)
