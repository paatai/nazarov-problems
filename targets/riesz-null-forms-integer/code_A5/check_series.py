# Curated by Paata Ivanisvili
"""Numerical test of Proposition 2.1 of constructor_A5.md (evidence only) for the form B0 of order 15 in form15.json, j = 1, in dimension d = 29 = 15+14.
There the multipliers of I_1 B0 are known in a second way: Theorem 8(a) of constructor_A4.md gives
      b_l[I_1 B0] = pi |Gamma((14+l)/2+i eta)/Gamma((15+l)/2+i eta)|^2 b_l[B0],     b_l[B0] by the closed formula (2.9) of constructor_A.md.
This is compared with the double series  sum_k A_{l,l+2k} mu_{l+2k}  of Proposition 2.1; the partial sums over k must increase to it.
usage: python3 check_series.py            (mpmath)
"""
import json
import os
import sys
from fractions import Fraction as Fr

from mpmath import gamma, im, conj, mp, mpc, mpf, pi

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "code_A"))
from verify_alldim import Pi  # noqa: E402

mp.dps = 40
D_ = json.load(open(os.path.join(HERE, "form15.json")))
H, K, s0 = D_["H"], D_["K"], D_["s"]
beta = {tuple(map(int, k.split(","))): Fr(v) for k, v in D_["beta"].items()}
P = [(a, b, mpf(v.numerator) / v.denominator) for (a, b), v in Pi(beta, H, K).items()]


def closed(l, tau, d):
    """(2.9) of [A]"""
    x, eta, De = mpf(l - 1) / 2, mpf(tau) / 2, mpf(d) / 2 + 1
    G = lambda u: gamma(mpc(x + u, eta)) / gamma(mpc(x + De - u, -eta))
    return 2 * pi ** (mpf(d) / 2) * tau * sum(mpf(b.numerator) / b.denominator * gamma(De - u - v) / gamma(u + v - 1) * im(conj(G(v)) * G(u)) for (u, v), b in beta.items() if u + v >= 2)


def T(x, e):
    den = mpf(1)
    for r in range(-K, H):
        den *= (x + r) ** 2 + e
    return sum(c * x ** a * e ** b for a, b, c in P) / den


def F(n, e, cache, imax=3000):
    """F_n(e) by backward use of a table of T; the tail is O(imax^{-5.5})"""
    x = mpf(n - 1) / 2
    w, tot = mpf(1), mpf(0)
    for i in range(imax):
        k = n + 2 * i
        if k not in cache:
            cache[k] = T(x + i, e)
        t = w * cache[k]
        tot += t
        if i > 60 and abs(t) < mpf(10) ** (-26) * abs(tot):
            break
        w *= (mpf(1) / 2 + i) / (i + 1)
    return tot


def series(l, tau, d, kmax=256):
    s, eta, e = s0 - 1, mpf(tau) / 2, mpf(tau) ** 2 / 4
    cache, S, out = {}, mpf(0), []
    for k in range(kmax + 1):
        n = l + 2 * k
        S += 2 * pi ** (mpf(d) / 2) / (gamma(k + 1) * gamma(l + k + mpf(d) / 2)) * pi * tau * eta / gamma(H - 1) * abs(gamma(mpc(mpf(s + n) / 2, eta))) ** 2 * F(n, e, cache)
        if k in (32, 64, 128, 256):
            out.append(S)
    return out


d = 29
for l, tau in ((0, 1), (1, 1), (2, 3), (5, 3), (3, 8)):
    ex = pi * abs(gamma(mpc(mpf(14 + l) / 2, mpf(tau) / 2)) / gamma(mpc(mpf(15 + l) / 2, mpf(tau) / 2))) ** 2 * closed(l, tau, d)
    S = series(l, tau, d)
    print("l=%d tau=%d: closed form %s ; partial sums of the series relative to it (k <= 32, 64, 128, 256): %s" % (l, tau, mp.nstr(ex, 12), [mp.nstr(v / ex, 9) for v in S]), flush=True)
