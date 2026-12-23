# Curated by Paata Ivanisvili
"""Independent test of Proposition 2 of constructor_A6.md (python-flint, ball arithmetic).  Reads only s, d and beta(u,v).
(a) The multipliers are computed from the Gamma-function formula (2.9) of constructor_A.md at sample points (l,tau) and compared in sign and size with the polynomial P of verify_fd.py
    (ratio = positive Gamma factor of (2.2));   (b) for l = 0,...,80 all complex roots of P(X_l,.) are isolated with rigorous error bounds: none lies in [0,infinity);
(c) the vertex sum is checked at random rational points."""
import json
import os
import random

import flint
from flint import acb, arb, fmpq, fmpq_poly, fmpz

flint.ctx.prec = 300
HERE = os.path.dirname(os.path.abspath(__file__))


def q(s):
    a, _, b = s.partition("/")
    return fmpq(fmpz(a), fmpz(b or "1"))


def P_l(beta, H, K, d, l):
    """P(X_l,.) from the products (x+j+i eta)(x+Delta-j-1-i eta), as polynomial in e; complex numbers A + i eta B with A, B polynomials in e"""
    x, De, E = fmpq(l - 1, 2), fmpq(d, 2) + 1, fmpq_poly([0, 1])
    a = lambda j: (fmpq_poly([(x + j) * (x + De - j - 1), 1]), (x + De - j - 1) - (x + j))
    tot = fmpq_poly([0])
    for (u, v), b in beta.items():
        n = u + v
        if n < 2:
            continue
        r = fmpq(1)
        for k in range(n, H):
            r *= (De - 1 - k) * (k - 1)
        for k in range(H, n):
            r /= (De - 1 - k) * (k - 1)
        p = fmpq_poly([b * r])
        for j in range(-K, v):
            A, B = a(j)
            p *= A * A + E * B * B
        re, im = fmpq_poly([1]), fmpq_poly([0])
        for j in range(v, u):
            A, B = a(j)
            re, im = re * A - E * im * B, re * B + im * A
        tot += p * im
    return tot


def closed(beta, d, l, tau):
    """(2.9) of [A] divided by 2 pi^{d/2} tau"""
    x, De, eta = arb(l - 1) / 2, arb(d) / 2 + 1, arb(tau) / 2
    G = lambda u: acb(x + u, eta).gamma() / acb(x + De - u, -eta).gamma()
    t = arb(0)
    for (u, v), b in beta.items():
        if u + v >= 2:
            t += arb(b) * (De - u - v).gamma() / arb(u + v - 1).gamma() * (G(v).conjugate() * G(u)).imag
    return t


for rec in json.load(open(os.path.join(HERE, "certificates_fd6.json"))):
    s, d, K = rec["s"], rec["d"], rec["K"]
    H = (s + 1) // 2
    beta = {tuple(map(int, k.split(","))): q(v) for k, v in rec["beta"].items()}
    for l in range(81):
        p = P_l(beta, H, K, d, l)
        assert p[0] > 0 and p[p.degree()] > 0
        assert not any(r.imag.contains(0) and not (r.real < 0) for r, _ in p.numer().complex_roots())
    worst = 0
    for l, tau in ((0, 1), (1, 3), (2, 8), (3, 20), (7, 50), (30, 100)):
        De, x, eta = arb(d) / 2 + 1, arb(l - 1) / 2, arb(tau) / 2
        fac = (De - H).gamma() / arb(H - 1).gamma() * eta * abs(acb(x - K, eta).gamma() / acb(x + De + K, -eta).gamma()) ** 2
        ratio = closed(beta, d, l, tau) / (fac * arb(P_l(beta, H, K, d, l)(fmpq(tau * tau, 4))))
        worst = max(worst, abs(float((ratio - 1).mid())))
    random.seed(s)
    L = lambda P, Q, R: sum(b * (P ** (u - H) * Q ** (v - H) - P ** (v - H) * Q ** (u - H)) * R ** (1 - u - v) for (u, v), b in beta.items())

    def VL(P, Q, R):
        t = fmpq(0)
        for (u, v), b in beta.items():
            for a, c, sg in ((u, v, 1), (v, u, -1)):
                A, B, C = a - H, c - H, 1 - u - v
                t += sg * b * P ** A * Q ** B * R ** C * ((A - B) + C * (P - Q) / R)
        return t
    for _ in range(6):
        P, Q, R = (fmpq(random.randint(1, 40), random.randint(1, 40)) for _ in range(3))
        ps = ((P + Q - R) / (P * Q) ** H + (P + R - Q) / (P * R) ** H + (Q + R - P) / (Q * R) ** H) / 2
        assert VL(P, Q, R) + VL(P, R, Q) + VL(Q, R, P) == 2 * (s - 1) * ps
    print("(%d,%d): P(X_l,.) > 0 for l <= 80 (root isolation); Gamma formula / polynomial formula - 1 = %.1e; vertex sum OK" % (s, d, worst), flush=True)
