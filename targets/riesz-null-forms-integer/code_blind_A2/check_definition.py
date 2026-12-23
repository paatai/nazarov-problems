"""Numerical evidence only (double precision).
(0) the closed form of Lemma 6 against quadrature for d = 2, 3, 4, 5 and non-integer exponents.
(1) psi-hat_l(tau) of the three certificates by direct quadrature of the DEFINITION
       int_R int_{S^{d-1}} Phi(e^t, e^-t, 2cosh t - 2 w.e) P_l(w.e) e^{-i tau t} dsigma dt
    compared with the closed form (Lemma 7) times the exact polynomial h_l(tau^2) of verify_certificates.py.
(2) the averaging of Section 4 for a non-integer dimension j: A T_s = const T_{s0}; Gaussian test of the invariance of
    the measure G_j under permutations of the vertices 0, a, b; non-negativity of the coefficients c_{l'}(l,tau).
"""
import json
import math
import os
import numpy as np
from scipy.special import eval_gegenbauer, gammaln, loggamma
import verify_certificates as V

here = os.path.dirname(os.path.abspath(__file__))


def panels(edges, n):
    x, w = np.polynomial.legendre.leggauss(n)
    a, b = np.array(edges[:-1]), np.array(edges[1:])
    X = ((a + b) / 2)[:, None] + ((b - a) / 2)[:, None] * x[None, :]
    W = ((b - a) / 2)[:, None] * w[None, :]
    return X.ravel(), W.ravel()


def legendre(l, c, d):
    if d == 2:
        return np.cos(l * np.arccos(c))
    lam = (d - 2) / 2
    return eval_gegenbauer(l, lam, c) / eval_gegenbauer(l, lam, 1.0)


def part0():
    worst = 0
    for s, d, a in ((1.3, 2, (0.3, 0.25, 0.15)), (1.5, 3, (0.6, 0.5, 0.4)), (2.2, 4, (0.8, 0.55, 0.45)), (3.0, 5, (0.7, 0.7, 0.6))):
        al, be, ga = a
        de = d - s
        th, wth = panels(np.r_[0, np.geomspace(1e-8, np.pi, 26)], 16)
        t, wt = panels(np.r_[0, np.geomspace(1e-8, 300, 34)], 16)
        area = 2 * np.pi ** ((d - 1) / 2) / math.gamma((d - 1) / 2)
        for l, tau in ((0, 0.0), (1, 0.0), (2, 1.3), (3, 2.1), (6, 0.4)):
            num = 0
            for sg in (1, -1):
                T = sg * t[:, None]
                D2 = 4 * np.sinh(T / 2) ** 2 + 4 * np.sin(th[None, :] / 2) ** 2
                num += (wt[:, None] * wth[None, :] * np.exp(-(al - be) * T - 1j * tau * T) * D2 ** (-ga)
                        * legendre(l, np.cos(th), d)[None, :] * np.sin(th)[None, :] ** (d - 2)).sum() * area
            ex = np.pi ** (d / 2) * np.exp(gammaln(d / 2 - ga) - gammaln(ga)
                 + loggamma((l + de) / 2 - be + 0.5j * tau) + loggamma((l + de) / 2 - al - 0.5j * tau)
                 - loggamma((l + s) / 2 + be - 0.5j * tau) - loggamma((l + s) / 2 + al + 0.5j * tau))
            worst = max(worst, abs(num - ex) / abs(ex))
    print(f"(0) Lemma 6, 20 cases with d = 2, 3, 4, 5: largest relative deviation {worst:.1e}")


def part1():
    pts = [(0, 0.0), (1, 0.0), (1, 0.7), (2, 0.0), (3, 2.5), (5, 12.0), (7, 20.0), (12, 6.0), (30, 0.0)]
    for c in json.load(open(os.path.join(here, "certificates.json"))):
        s, d = c["s"], c["d"]
        P = V.Pair(s, d)
        m, de = P.m, P.delta
        th, wth = panels(np.linspace(0, np.pi, 25), 24)
        t, wt = panels(np.linspace(-20, 20, 161), 12)
        C = np.cos(th)
        logR = np.log(4 * np.sinh(t[:, None] / 2) ** 2 + 4 * np.sin(th[None, :] / 2) ** 2)
        logS = (d - 2) * np.log(np.sin(th))
        F, Fabs, off = 0, 0, None
        for a1, a2, a3, w in c["terms"]:
            a = (a1, a2, a3)
            ln = math.log(P.H(a, 1, {})[0])
            for al, be, ga in {(a[i], a[j], a[k]) for i, j, k in ((0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0))}:
                e = -(al - be) * t[:, None] - ga * logR + logS[None, :] - ln
                off = e.max() if off is None else off
                F = F + w * np.exp(e - off)
                Fabs = Fabs + abs(w) * np.exp(e - off)
        area = math.log(2) + (d - 1) / 2 * math.log(math.pi) - math.lgamma((d - 1) / 2)     # |S^{d-2}|
        W = wt[:, None] * wth[None, :]
        n = {tuple(x[:3]): P.H(tuple(x[:3]), 1, {})[0] for x in c["terms"]}
        worst = 0
        line = []
        for l, tau in pts:
            G = W * legendre(l, C, d)[None, :] * np.cos(tau * t)[:, None]
            num, size = (G * F).sum(), (np.abs(G) * Fabs).sum()
            from fractions import Fraction as Fr
            tt = Fr(tau) ** 2
            h = sum(Fr(x[3], n[tuple(x[:3])]) * sum(co * tt ** k for k, co in enumerate(P.H(tuple(x[:3]), l, {})))
                    for x in c["terms"])
            lg = (d / 2 * math.log(math.pi) + gammaln(d / 2 - m) - gammaln(m) - (6 * m - 2 * de) * math.log(2)
                  + 2 * loggamma((l + de) / 2 - m + 0.5j * tau).real - 2 * loggamma((l + s) / 2 + m + 0.5j * tau).real)
            ex = float(h) * math.exp(lg - area - off)
            worst = max(worst, abs(num - ex) / size)
            line.append(f"({l},{tau:g}): {num / size:.3e}/{ex / size:.3e}")
        print(f"(1) ({s},{d}) quadrature/closed form, relative to the sum of absolute values: " + "; ".join(line))
        print(f"     largest difference {worst:.1e}")


def part2():
    d0, s0, k, j = 3, 1.6, 2, 1.5
    s, d = s0 + j, d0 + k
    r, wr = panels(np.r_[0, np.geomspace(1e-5, 1e5, 26)], 6)
    # angle between a and b: dm_j = r^{j-1} q^{j-1} |sin f|^{j-2} dr dq df (times 2 pi); f = pi v^2/(v^2+(1-v)^2)-type grading
    y, wy = panels(np.r_[0, np.geomspace(1e-9, 0.5, 13)], 6)
    f = np.pi * np.r_[y, 1 - y]
    sinf = np.sin(np.pi * np.r_[y, y])
    wf = np.pi * np.r_[wy, wy] * sinf ** (j - 2)
    rr, qq = r[:, None, None], r[None, :, None]
    WW = 2 * np.pi * 2 * (wr * r ** (j - 1))[:, None, None] * (wr * r ** (j - 1))[None, :, None] * wf[None, None, :]
    cosf = np.r_[np.cos(np.pi * y), -np.cos(np.pi * y)][None, None, :]

    def avg(B, P, Q, R):
        return (WW * B(P + rr ** 2, Q + qq ** 2, R + np.maximum(rr ** 2 + qq ** 2 - 2 * rr * qq * cosf, 0))).sum()

    T = lambda P, Q, R, s: (P + Q - R) / 2 * (P * Q) ** (-(s + 1) / 2)
    tri = [(1, 1, 1), (1, 2, 1.5), (0.5, 1.2, 2.5), (1, 0.3, 0.5)]
    print("(2) A T_s / T_{s0}:", [round(float(avg(lambda P, Q, R: T(P, Q, R, s), *x) / T(*x, s0)), 6) for x in tri])
    ab = rr ** 2 + qq ** 2 - 2 * rr * qq * cosf
    g = lambda x, y_, z: (WW * np.exp(-x * rr ** 2 - y_ * qq ** 2 - z * ab)).sum() * (x * y_ + y_ * z + z * x) ** (j / 2)
    print("    int exp(-x|a|^2-y|b|^2-z|a-b|^2) dG_j * (xy+yz+zx)^(j/2):",
          [round(float(g(*x)), 7) for x in ((1, 1, 1), (1, 2, 0.5), (2, 0.5, 1), (0.5, 1, 2), (3, 0.2, 0.4), (0.2, 0.4, 3))])
    c, wc = np.polynomial.legendre.leggauss(12)
    for l, tau in ((0, 0.0), (1, 0.0), (2, 0.0), (2, 1.5), (3, 1.0)):
        lam = (d - 2) / 2
        E = lambda P, Q, R: ((P * Q) ** (-s / 2) * np.cos(tau / 2 * np.log(P / Q))
                             * eval_gegenbauer(l, lam, np.clip((P + Q - R) / (2 * np.sqrt(P * Q)), -1, 1)) / eval_gegenbauer(l, lam, 1.0))
        q = np.array([avg(E, 1.0, 1.0, 2 - 2 * x) for x in c])
        co = [(2 * n + 1) / 2 * (wc * q * eval_gegenbauer(n, 0.5, c)).sum() for n in range(5)]
        print(f"    l={l}, tau={tau}: coefficients c_0..c_4 =", " ".join(f"{x:.5f}" for x in co))


if __name__ == "__main__":
    part0()
    part1()
    part2()
