#!/usr/bin/env python3
"""Test of Lemma L (same-angle comparison):  0 <= h(g) - rho(g) <= Lam * |h'(g)| / h(g)
for planar convex bodies with 0 in the interior (Lam = Lipschitz constant of rho in the angle).

(1) Random rational polygons: at rational directions u(m), h = max<v,u>, h' = <v_act, u^perp>, rho = min c_e/<n_e,u> are
    exact rationals; Lam = max over (vertex v, adjacent edge at distance c) of |v| sqrt(|v|^2 - c^2) / c (the maximum of
    |d rho/d theta| = c sin/cos^2 over an edge is attained at its end points).  The two inequalities are checked with
    50-digit arithmetic (only Lam is irrational).
(2) Random smooth bodies h = 1 + sum_{j=2}^{J} (a_j cos j g + b_j sin j g) with h + h'' > 0; rho by inverting the polar
    angle sigma(g) = g + atan(h'/h) of the support point; Lam = max rho |h'|/h.
Usage: nice -n 10 python3 test_lemma_L.py
"""
import random
from fractions import Fraction as Fr
import numpy as np
import mpmath as mp
from scipy.optimize import brentq

import test_r1_polygons as T

mp.mp.dps = 50


def M(q):
    q = Fr(q)
    return mp.mpf(q.numerator) / q.denominator


def polygon_test(rng, npoly=1500, ndir=60):
    worst_ratio = 0.0
    viol_low = viol_up = 0
    nchk = 0
    for it in range(npoly):
        kind = ["near", "degenerate", "eccentric", "sym"][it % 4]
        P = None
        while P is None:
            P = T.random_polygon(rng, kind)
        V, E = P
        Lam = mp.mpf(0)
        for i, v in enumerate(V):
            for (n, c) in (E[i - 1], E[i]):
                nn = mp.sqrt(M(n[0] ** 2 + n[1] ** 2))
                cc = M(c) / nn
                vv = mp.sqrt(M(v[0] ** 2 + v[1] ** 2))
                Lam = max(Lam, vv * mp.sqrt(max(vv ** 2 - cc ** 2, 0)) / cc)
        for _ in range(ndir):
            m = Fr(rng.randint(-5000, 5000), rng.randint(1, 997))
            u = T.u_of(m)
            vals = [v[0] * u[0] + v[1] * u[1] for v in V]
            hmax = max(vals)
            if vals.count(hmax) > 1:
                continue                      # u is an edge normal: h not differentiable
            vact = V[vals.index(hmax)]
            hp = -vact[0] * u[1] + vact[1] * u[0]
            r = T.rho_val(E, u)
            nchk += 1
            if hmax - r < 0:
                viol_low += 1
            lhs = M(hmax - r)
            rhs = Lam * abs(M(hp)) / M(hmax)
            if lhs > rhs * (1 + mp.mpf(10) ** -40):
                viol_up += 1
            if rhs > 0:
                worst_ratio = max(worst_ratio, float(lhs / rhs))
    return nchk, viol_low, viol_up, worst_ratio


def smooth_test(rng, nbody=300, ngrid=20000):
    gg = np.linspace(0, 2 * np.pi, ngrid, endpoint=False)
    viol_low = viol_up = 0
    worst = 0.0
    n = 0
    for _ in range(nbody):
        J = rng.randint(2, 9)
        amp = rng.choice([0.02, 0.08, 0.2])
        a = [rng.gauss(0, 1) * amp / max(j, 1) ** 1.5 for j in range(J + 1)]
        b = [rng.gauss(0, 1) * amp / max(j, 1) ** 1.5 for j in range(J + 1)]

        def H(g, d=0):
            s = 1.0 if d == 0 else 0.0
            for j in range(2, J + 1):
                if d == 0:
                    s += a[j] * np.cos(j * g) + b[j] * np.sin(j * g)
                elif d == 1:
                    s += j * (-a[j] * np.sin(j * g) + b[j] * np.cos(j * g))
                else:
                    s += -j * j * (a[j] * np.cos(j * g) + b[j] * np.sin(j * g))
            return s
        if np.min(H(gg) + H(gg, 2)) <= 0.05:
            continue
        hh, hp = H(gg), H(gg, 1)
        rad = np.sqrt(hh ** 2 + hp ** 2)
        Lam = np.max(rad * np.abs(hp) / hh)

        def sigma(g):
            return g + np.arctan(H(g, 1) / H(g))

        def rho(psi):
            g = brentq(lambda x: sigma(x) - psi, psi - 1.6, psi + 1.6, xtol=1e-15)
            return np.sqrt(H(g) ** 2 + H(g, 1) ** 2)
        for _ in range(40):
            psi = rng.uniform(0, 2 * np.pi)
            r = rho(psi)
            d = H(psi) - r
            bound = Lam * abs(H(psi, 1)) / H(psi)
            n += 1
            if d < -1e-13:
                viol_low += 1
            if d > bound + 1e-12:
                viol_up += 1
            if bound > 1e-9:
                worst = max(worst, d / bound)
    return n, viol_low, viol_up, worst


def main():
    rng = random.Random(5)
    n, vl, vu, w = polygon_test(rng)
    print("polygons: checks %d, violations h-rho<0: %d, violations h-rho > Lam|h'|/h: %d, max ratio %.4f" % (n, vl, vu, w))
    n, vl, vu, w = smooth_test(rng)
    print("smooth:   checks %d, violations h-rho<0: %d, violations h-rho > Lam|h'|/h: %d, max ratio %.4f" % (n, vl, vu, w))


if __name__ == "__main__":
    main()
