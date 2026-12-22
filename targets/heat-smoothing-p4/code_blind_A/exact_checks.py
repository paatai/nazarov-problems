# Curated by Paata Ivanisvili
"""Exact checks (rational arithmetic) of Propositions 3 and 4, and random tests of the inequalities of Section 2 of the report.
Evidence only; the proofs are in blind_reconstruction_A.md."""
from fractions import Fraction as Fr
import itertools, random, math
import numpy as np
random.seed(5)

def gm(n):                                   # E X^n
    if n % 2: return 0
    r = 1
    for k in range(1, n, 2): r *= k
    return r
def mul(a, b):
    c = {}
    for e, u in a.items():
        for f, v in b.items():
            g = tuple(x + y for x, y in zip(e, f)); c[g] = c.get(g, 0) + u * v
    return c
def E(a):
    s = Fr(0)
    for e, v in a.items():
        t = Fr(v)
        for x in e: t *= gm(x)
        s += t
    return s
def diff(a, i):
    c = {}
    for e, v in a.items():
        if e[i]:
            f = list(e); f[i] -= 1; c[tuple(f)] = c.get(tuple(f), 0) + v * e[i]
    return c
def add(*L):
    c = {}
    for a in L:
        for e, v in a.items(): c[e] = c.get(e, 0) + v
    return c
def scale(a, s): return {e: s * v for e, v in a.items()}
def OU(a):                                   # L = -Laplacian + x.grad
    m = len(next(iter(a))); c = {}
    for e, v in a.items(): c[e] = c.get(e, 0) + sum(e) * v
    for i in range(m): c = add(c, scale(diff(diff(a, i), i), -1))
    return c
def power(a, n):
    r = {tuple([0] * len(next(iter(a)))): Fr(1)}
    for _ in range(n): r = mul(r, a)
    return r

print('Proposition 3')
f = {(0, 1): 6, (2, 1): -1, (0, 3): -1}
print('  E f^3 Lf / E f^4 =', E(mul(power(f, 3), OU(f))) / E(power(f, 4)))
g = {(1,): 5, (3,): -1}
print('  E g^3 Lg / E g^4 =', E(mul(power(g, 3), OU(g))) / E(power(g, 4)))
print('  mean of f:', E(f))

print('Proposition 4(a): random integer functions on the cube, n = 1..5')
ok = True
for n in range(1, 6):
    pts = list(itertools.product((-1, 1), repeat=n))
    for _ in range(40):
        F = {x: Fr(random.randint(-6, 6)) for x in pts}
        fl = lambda x, i: x[:i] + (-x[i],) + x[i + 1:]
        D = lambda G, i: {x: (G[x] - G[fl(x, i)]) / 2 for x in pts}
        N = lambda G: {x: sum((G[x] - G[fl(x, i)]) / 2 for i in range(n)) for x in pts}
        M = lambda G: sum(G.values()) / len(pts)
        NF = N(F); F2 = {x: F[x] ** 2 for x in pts}; NF2 = N(F2); DF = [D(F, i) for i in range(n)]
        lhs = M({x: F[x] ** 3 * NF[x] for x in pts})
        rhs = Fr(3, 4) * M({x: F2[x] * NF2[x] for x in pts}) + sum(M({x: d[x] ** 4 for x in pts}) for d in DF)
        gam = M({x: F2[x] * sum(d[x] ** 2 for d in DF) for x in pts})
        ok &= (lhs == rhs) and gam <= lhs <= 3 * gam
print('  identity and both inequalities:', ok)

print('Proposition 4(b): p = 4, 6 exactly, random polynomials in 1, 2, 3 variables')
ok = True
for m in (1, 2, 3):
    for _ in range(6):
        a = {tuple(random.randint(0, 2) for _ in range(m)): Fr(random.randint(-4, 4)) for _ in range(5)}
        a = {e: v for e, v in a.items() if v} or {tuple([1] * m): Fr(1)}
        for p in (4, 6):                     # M_{p/2}(f) = |f|^{p/2} sgn f, |grad|^2 = (p/2)^2 f^{p-2} |grad f|^2
            q = p // 2
            lhs = E(mul(power(a, p - 1), OU(a)))
            gr = sum(E(mul(power(a, p - 2), power(diff(a, i), 2))) for i in range(m) if diff(a, i))
            ok &= lhs == Fr(4 * (p - 1), p * p) * q * q * gr
print('  identity:', ok)

print('Lemma 1 and Lemma 2, 10^6 random pairs, worst quotients')
rng = np.random.default_rng(3)
Mb = lambda s, b: np.sign(s) * np.abs(s) ** b
s = rng.standard_cauchy(10 ** 6); t = np.where(rng.random(10 ** 6) < .5, rng.standard_cauchy(10 ** 6), s * (1 + rng.normal(size=10 ** 6) * .3))
for p in (1.3, 2.0, 2.5, 3.0, 4.0, 7.0):
    A = (Mb(s, p - 1) - Mb(t, p - 1)) * (s - t); B = (Mb(s, p / 2) - Mb(t, p / 2)) ** 2; k = B > 1e-12
    r = A[k] / B[k]
    print(f'  p={p}: {4*(p-1)/p**2:.4f} <= {r.min():.4f},  {r.max():.4f} <= 2', end='')
    if p > 2:
        b = 2 / p; d = np.abs(s - t); print(f';  Lemma 2: {(np.abs(Mb(s,b)-Mb(t,b))[d>1e-9]/d[d>1e-9]**b).max():.4f} <= {2**(1-b):.4f}')
    else: print()
