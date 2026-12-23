# Curated by Paata Ivanisvili
"""Second, independent program for Proposition 5.1 (i), (ii) of constructor_A5.md: reads only beta(u,v) from form15.json; own formulas; other algorithm
(isolation of all complex roots with rigorous error bounds, python-flint) instead of Sturm sequences.  It also checks the vertex sum at random rational points.
usage: python3 crosscheck.py            (python-flint)
"""
import json
import os
import random

from flint import fmpq, fmpq_poly, fmpz

HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, "form15.json")))
H, K = 8, 3


def q(s):
    a, _, b = s.partition("/")
    return fmpq(fmpz(a), fmpz(b or "1"))


beta = {tuple(map(int, k.split(","))): q(v) for k, v in d["beta"].items()}
E = fmpq_poly([0, 1])
fact = [fmpq(1)]
for i in range(1, 40):
    fact.append(fact[-1] * i)


def Pi_x(x):
    """Pi(x,.) as a polynomial in e, from (2.7): sum beta Gamma(H-1)/Gamma(u+v-1) prod_{-K<=j<v}((x+j)^2+e) Im prod_{v<=j<u}(x+j+i eta)/eta"""
    tot = fmpq_poly([0])
    for (u, v), b in beta.items():
        if u + v < 2:
            continue
        p = fmpq_poly([b * fact[H - 2] / fact[u + v - 2]])
        for j in range(-K, v):
            p *= fmpq_poly([(x + j) ** 2, 1])
        # elementary symmetric functions: Im prod (a_j+i eta)/eta = e_{m-1} - e e_{m-3} + e^2 e_{m-5} - ...
        a = [x + j for j in range(v, u)]
        es = [fmpq(1)] + [fmpq(0)] * len(a)
        for t in a:
            for r in range(len(a), 0, -1):
                es[r] += t * es[r - 1]
        m, im, s = len(a), fmpq_poly([0]), 1
        for r in range(1, m + 1, 2):
            im += s * es[m - r] * E ** ((r - 1) // 2)
            s = -s
        tot += p * im
    return tot


def positive(p):
    """p > 0 on [0,infinity): positive at 0, positive leading coefficient, no root in [0,infinity)"""
    if not (p[0] > 0 and p[p.degree()] > 0):
        return False
    for r, _ in p.numer().complex_roots():
        if r.imag.contains(0) and not (r.real < 0):
            return False
    return True


w = [fmpq(1)]
for i in range(40):
    w.append(w[-1] * fmpq(2 * i + 1, 2 * i + 2))
for n in range(13):
    x = fmpq(n - 1, 2)
    num, den = fmpq_poly([0]), fmpq_poly([1])
    i = 0
    while x + i <= 12:
        D = fmpq_poly([1])
        for r in range(-K, H):
            D *= fmpq_poly([(x + i + r) ** 2, 1])
        num, den = num * D + w[i] * Pi_x(x + i) * den, den * D
        i += 1
    g = num.gcd(den)                                   # reduced fraction; the denominator is a product of factors a^2+e
    num, den = num // g, den // g
    c = den[den.degree()]
    num, den = num / c, den / c
    assert positive(num) and all(den[j] >= 0 for j in range(den.degree() + 1))
print("P_n(e) > 0 for e > 0, n = 0,...,12: OK")
assert all(positive(Pi_x(fmpq(n - 1, 2))) for n in range(13, 322))
print("Pi(x_n,e) > 0 for e >= 0, n = 13,...,321: OK")


def L(P, Q, R):
    return sum(b * (P ** (u - H) * Q ** (v - H) - P ** (v - H) * Q ** (u - H)) * R ** (1 - u - v) for (u, v), b in beta.items())


def VL(P, Q, R):
    t = fmpq(0)
    for (u, v), b in beta.items():
        for a, c, sg in ((u, v, 1), (v, u, -1)):
            A, B, C = a - H, c - H, 1 - u - v
            t += sg * b * P ** A * Q ** B * R ** C * ((A - B) + C * (P - Q) / R)
    return t


random.seed(1)
for _ in range(20):
    P, Q, R = (fmpq(random.randint(1, 60), random.randint(1, 60)) for _ in range(3))
    p15 = ((P + Q - R) / (P * Q) ** H + (P + R - Q) / (P * R) ** H + (Q + R - P) / (Q * R) ** H) / 2
    assert VL(P, Q, R) + VL(P, R, Q) + VL(Q, R, P) == 28 * p15
print("vertex sum = 28 p_15 at 20 random rational points: OK")
