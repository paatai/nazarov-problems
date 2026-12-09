"""Rigorous certificate: kappa_p < 1 on an interval of p, via explicit symmetric test functions on {-1,1}^n.

For a symmetric f(x) = G(k), k = #{j: x_j = -1},
    R_p(f) = sum_k w_k g2_k^{p/2} / (sum_k w_k |G_k|^p - |m|^p),  w_k = C(n,k)/2^n,  m = sum_k w_k G_k,
    g2_k = (n-k) ((G_k - G_{k+1})/2)^2 + k ((G_k - G_{k-1})/2)^2   (exact formula, see ratio.py).
Each term c * a^t is monotone in t, so for p in [a,b]:
    N(p) <= sum_k w_k max(g2_k^{a/2}, g2_k^{b/2}),
    D(p) >= sum_k w_k min(|G_k|^a, |G_k|^b) - max(|m|^a, |m|^b).
G is rational (9 decimals); w_k, g2_k, m are exact rationals; powers are enclosed with mpmath interval arithmetic.
A p-interval is certified if the upper bound of N is below the lower bound of D, giving R_p(f) < 1, i.e. kappa_p < 1."""
import json, sys
from fractions import Fraction
from math import comb
from mpmath import iv
iv.dps = 25


def load_G(F, n):
    return [Fraction(round(v * 10**9), 10**9) for v in F]


class Cert:
    def __init__(self, G):
        n = len(G) - 1
        self.n = n
        two_n = iv.mpf(2) ** n
        m = abs(sum(comb(n, k) * G[k] for k in range(n + 1)) / Fraction(2**n))
        self.m = iv.mpf(m.numerator) / iv.mpf(m.denominator) if m != 0 else None
        self.terms_N, self.terms_D = [], []
        for k in range(n + 1):
            g2 = Fraction(0)
            if k < n:
                g2 += (n - k) * (G[k] - G[k + 1]) ** 2 / 4
            if k > 0:
                g2 += k * (G[k] - G[k - 1]) ** 2 / 4
            w = iv.mpf(comb(n, k)) / two_n
            if g2 != 0:
                self.terms_N.append((w, iv.mpf(g2.numerator) / iv.mpf(g2.denominator)))
            if G[k] != 0:
                a = abs(G[k])
                self.terms_D.append((w, iv.mpf(a.numerator) / iv.mpf(a.denominator)))

    def bounds(self, a, b):
        a = iv.mpf(a); b = iv.mpf(b)
        Nup = iv.mpf(0); Dlo = iv.mpf(0)
        for w, g in self.terms_N:
            t1 = w * g ** (a / 2); t2 = w * g ** (b / 2)
            Nup += iv.mpf(max(t1.b, t2.b))
        for w, g in self.terms_D:
            t1 = w * g ** a; t2 = w * g ** b
            Dlo += iv.mpf(min(t1.a, t2.a))
        if self.m is not None:
            Dlo -= iv.mpf(max((self.m ** a).b, (self.m ** b).b))
        return Nup.b, Dlo.a          # rigorous: N(p) <= Nup, D(p) >= Dlo for all p in [a,b]


def certify_cover(certs, lo, hi, min_width=1e-4):
    """Adaptive bisection of [lo,hi]; each sub-interval must be certified by one of the test functions."""
    stack = [(Fraction(lo), Fraction(hi))]; done = []
    while stack:
        a, b = stack.pop()
        ok = None
        mid = float(a + b) / 2
        for name, pc, C in sorted(certs, key=lambda c: abs(c[1] - mid))[:3]:
            Nup, Dlo = C.bounds(iv.mpf(a.numerator) / a.denominator, iv.mpf(b.numerator) / b.denominator)
            if Nup < Dlo:
                ok = (name, float((Nup / Dlo).b)); break
        if ok:
            done.append((float(a), float(b), ok[0], ok[1]))
        elif b - a > Fraction(min_width):
            m = (a + b) / 2
            stack += [(m, b), (a, m)]
        else:
            return False, done, (float(a), float(b))
    return True, sorted(done), None


if __name__ == '__main__':
    files = sys.argv[1].split(',')
    lo, hi = float(sys.argv[2]), float(sys.argv[3])
    certs = []
    for fn in files:
        data = json.load(open(fn))
        n = len(next(iter(data.values()))['F']) - 1
        for p, d in data.items():
            certs.append((f'n={n},p={p}', float(p), Cert(load_G(d['F'], n))))
    ok, done, fail = certify_cover(certs, lo, hi)
    print('certified' if ok else f'FAILED at {fail}', f'[{lo},{hi}] with {len(done)} sub-intervals')
    for a, b, name, r in done:
        print(f'  p in [{a:.6f},{b:.6f}]: R_p <= {r:.6f} < 1 using {name}')
