# Curated by Paata Ivanisvili
"""Test of Corollary 2.6 (evidence only): b_l(tau) from the definition (2.3) by quadrature in (t, gamma), against the closed formula.
Kernels: the printed one for (s,d) = (15,56) and the one of order 13 in d = 21, from anc/certificates.json."""
import json
import os
from fractions import Fraction as Fr
from math import factorial
import mpmath as mp
mp.mp.dps = 120                                              # for s = 13 the single terms are up to e^(5|t|), their sum is O(e^(-|t|))
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, "..", "anc", "certificates.json")))


def gauss(n):                                                  # nodes and weights on [-1,1]
    x, w = [], []
    for k in range(1, n // 2 + 1):
        z = mp.cos(mp.pi * (k - mp.mpf(1) / 4) / (n + mp.mpf(1) / 2))
        for _ in range(8):
            p0, p1 = mp.mpf(1), z
            for j in range(2, n + 1):
                p0, p1 = p1, ((2 * j - 1) * z * p1 - (j - 1) * p0) / j
            dp = n * (z * p1 - p0) / (z * z - 1)
            z -= p1 / dp
        x += [z, -z]
        w += [2 / ((1 - z * z) * dp * dp)] * 2
    return x, w


GX, GW = gauss(40)


def zonal(l, d, g):                                            # P_l with P_l(1) = 1
    a, b = mp.mpf(1), g
    if l == 0:
        return a
    for n in range(1, l):
        a, b = b, ((2 * n + d - 2) * g * b - n * a) / (n + d - 2)
    return b


def direct(terms, d, lts):
    terms = [(a, b, c, mp.mpf(Fr(x).numerator) / Fr(x).denominator) for a, b, c, x in terms]
    om = 2 * mp.pi ** (mp.mpf(d - 1) / 2) / mp.gamma(mp.mpf(d - 1) / 2)       # area of S^(d-2)
    res = [mp.mpf(0)] * len(lts)
    cells = [0, .125, .25, .5, 1, 1.5, 2, 3, 4, 6, 8, 12, 16, 24, 32]
    thc = [0, .125, .25, .5, 1, 1.5, 2.25, mp.pi]
    for t0, t1 in zip(cells, cells[1:]):
        for x, w in zip(GX, GW):
            t = (t0 + t1) / 2 + mp.mpf(t1 - t0) / 2 * x
            wt = w * mp.mpf(t1 - t0) / 2
            et = {k: mp.exp(k * t) for k in {a - b for a, b, c, z in terms} | {b - a for a, b, c, z in terms}}
            ang = [mp.mpf(0)] * len(lts)
            for h0, h1 in zip(thc, thc[1:]):
                for y, v in zip(GX, GW):
                    th = (h0 + h1) / mp.mpf(2) + (h1 - h0) / mp.mpf(2) * y
                    g = mp.cos(th)
                    R = 4 * mp.sinh(t / 2) ** 2 + 4 * mp.sin(th / 2) ** 2      # 2 cosh t - 2 gamma
                    pw = {c: R ** c for c in {z[2] for z in terms}}
                    k = sum(z * (et[a - b] + et[b - a]) / 2 * pw[c] for a, b, c, z in terms)
                    k *= v * (h1 - h0) / 2 * mp.sin(th) ** (d - 2)
                    for i, (l, tau) in enumerate(lts):
                        ang[i] += k * zonal(l, d, g)
            for i, (l, tau) in enumerate(lts):
                res[i] += 2 * wt * mp.cos(tau * t) * ang[i]                    # even in t
    return [om * r / (2 * mp.pi) for r in res]


def closed(terms, s, d, l, tau):
    K = -min(min(t[:3]) for t in terms)
    t = mp.mpf(tau) / 2
    tot = mp.mpf(0)
    phi = {-K: mp.mpc(1)}
    for j in range(-K, max(max(a, b) for a, b, c, x in terms)):
        phi[j + 1] = phi[j] * (mp.mpf(l + s) / 2 + j + 1j * t) * (mp.mpf(l + d - s) / 2 - j - 1 - 1j * t)
    for a, b, c, x in terms:
        if c < 0:
            w = mp.mpf(Fr(x).numerator) / Fr(x).denominator / factorial(-c - 1)
            for n in range(K + c):
                w *= mp.mpf(d) / 2 - K + n
            tot += w * mp.re(phi[a] * mp.conj(phi[b]))
    f = mp.gamma(mp.mpf(l + s) / 2 - K + 1j * t) / mp.gamma(mp.mpf(l + d - s) / 2 + K - 1j * t)
    return mp.pi ** (mp.mpf(d) / 2 - 1) / 2 * mp.gamma(mp.mpf(d) / 2 - K) * abs(f) ** 2 * tot


for s, d in ((15, 56), (13, 21)):
    r = [r for r in D["positive"] if r["s"] == s][0]
    lts = [(0, 1), (1, .7), (2, 3), (5, 2)]
    for (l, tau), v in zip(lts, direct(r["terms"], d, lts)):
        w = closed(r["terms"], s, d, l, tau)
        print("s=%d d=%d l=%d tau=%s: quadrature %s  formula %s  relative difference %s" % (s, d, l, tau, mp.nstr(v, 12), mp.nstr(w, 12), mp.nstr(v / w - 1, 2)), flush=True)
