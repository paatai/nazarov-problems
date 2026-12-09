"""Paper audit 1: independent recomputation of the U(p) column of Table 2 (own level formula, own interval code).

Data: code/results_crossover_n1000.json, testfun_asym_n2000.json, testfun_asym_n4000.json; the certified data
are the rationals round(v*10^9)/10^9 of the stored floats (as stated in Section 5.4 of the paper).
For each printed p (an exact decimal), U(p) = min over the four stored functions whose optimisation parameter is
nearest to p of the upper end of an enclosure of (E|grad f|^p / (E|f|^p - |E f|^p))^(1/p), mpmath iv at 30 digits.
Checks that the printed 5-decimal entry is >= the rigorous value and is its round-up.
Run from paper/poincare-cube-lp/code_audit1/.
"""
import json
from fractions import Fraction
from math import comb
import mpmath as mp
from mpmath import iv

iv.dps = 30
CODE = '../code/'
FILES = ['results_crossover_n1000.json', 'testfun_asym_n2000.json', 'testfun_asym_n4000.json']
TABLE = {'1.0': '0.88317', '1.02': '0.90968', '1.04': '0.93460', '1.06': '0.95743', '1.08': '0.97333',
         '1.1': '0.98877', '1.104': '0.99250', '1.107': '0.99523', '1.109': '0.99702', '1.11': '0.99790',
         '1.111': '0.99877', '1.1122': '0.99981'}


def ivq(q):
    q = Fraction(q)
    return iv.mpf(q.numerator) / iv.mpf(q.denominator)


class TestFn:
    def __init__(self, values):
        F = [Fraction(round(v * 10**9), 10**9) for v in values]
        n = len(F) - 1
        self.n = n
        self.grad, self.absf = {}, {}
        mean = Fraction(0)
        for k in range(n + 1):
            c = comb(n, k)
            G = Fraction(0)
            if k > 0:
                G += k * ((F[k] - F[k - 1]) / 2) ** 2
            if k < n:
                G += (n - k) * ((F[k] - F[k + 1]) / 2) ** 2
            if G:
                self.grad[G] = self.grad.get(G, 0) + c
            if F[k]:
                self.absf[abs(F[k])] = self.absf.get(abs(F[k]), 0) + c
            mean += c * F[k]
        self.mean = abs(mean) / 2**n
        self.two_n = iv.mpf(2) ** n
        self.grad = [(ivq(v), iv.mpf(c)) for v, c in self.grad.items()]
        self.absf = [(ivq(v), iv.mpf(c)) for v, c in self.absf.items()]

    def U(self, P):
        num = sum((c * v ** (P / 2) for v, c in self.grad), iv.mpf(0)) / self.two_n
        den = sum((c * v ** P for v, c in self.absf), iv.mpf(0)) / self.two_n
        if self.mean:
            den -= ivq(self.mean) ** P
        if den.a <= 0:
            return None
        return ((num / den) ** (1 / P)).b


fns = []
for fn in FILES:
    for popt, d in json.load(open(CODE + fn)).items():
        fns.append((float(popt), f'n={len(d["F"]) - 1},p={popt}', d['F']))
cache = {}
bad = 0
for ps, printed in TABLE.items():
    P = ivq(Fraction(ps))
    best = None
    for popt, name, F in sorted(fns, key=lambda t: abs(t[0] - float(ps)))[:4]:
        if name not in cache:
            cache[name] = TestFn(F)
        u = cache[name].U(P)
        if u is not None and (best is None or u < best[0]):
            best = (u, name)
    u, name = best
    pr = iv.mpf(printed)
    ok = pr.a >= u and (pr - iv.mpf('0.00001')).b < u
    bad += not ok
    print(f'p={ps}: rigorous U <= {mp.nstr(mp.mpf(u), 12)} ({name}); printed {printed}; printed is its round-up: {ok}')
print(f'mismatches: {bad}')
