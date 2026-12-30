# Curated by Paata Ivanisvili
# Exact check of Claim 3(c) (d = 3) for zonal harmonics: f = 1 + t P_l(x), all bodies are of revolution.
# Everything is normalized by the values at f = 1 (this does not change R).
import sympy as sp

x, t = sp.symbols('x t', real=True)
ORD = 3


def trunc(e):
    e = sp.expand(e)
    return sum(e.coeff(t, k) * t**k for k in range(ORD))


def mean(p):
    return sp.integrate(sp.expand(p), (x, -1, 1)) / 2


def leg(p, n):
    P = sp.legendre(n, x)
    return sp.expand(sp.Rational(2 * n + 1, 1) * mean(p * P))


def r(l):
    return sp.legendre(l, 0)


def kap(l):
    return sp.Integer(1) if l == 0 else -2 * r(l) / ((l - 1) * (l + 2))


def costrans(p):            # normalized cosine transform of an even polynomial in x
    p = sp.expand(p)
    deg = sp.degree(p.subs(t, 1), x) if p.has(x) else 0
    deg = max(deg, max((sp.degree(p.coeff(t, k), x) if p.coeff(t, k).has(x) else 0) for k in range(ORD)))
    return trunc(sum(kap(n) * leg(p, n) * sp.legendre(n, x) for n in range(0, deg + 1, 2)))


def curv(h):                # normalized product of the principal radii of the body with support function h
    h1, h2 = sp.diff(h, x), sp.diff(h, x, 2)
    return trunc((h + (1 - x**2) * h2 - x * h1) * (h - x * h1))


def log2(p):                # log(1+t p1+t^2 p2) up to t^2
    p1, p2 = p.coeff(t, 1), p.coeff(t, 2)
    return sp.expand(t * p1 + t**2 * (p2 - p1**2 / 2))


for l in (2, 4, 6):
    P = sp.expand(sp.legendre(l, x))
    f = 1 + t * P
    k = costrans(f)
    g = curv(k)
    hh = costrans(g)
    fP = curv(hh)
    m = trunc(f * hh)
    mp = trunc(g * k)
    N1, N1b, N2 = trunc(mean(m)), trunc(mean(mp)), trunc(mean(trunc(hh * fP)))
    assert sp.simplify(N1 - N1b) == 0
    inv = trunc(1 - (N1 - 1) + (N1 - 1) ** 2)
    a = trunc(mean(trunc((log2(f) + 4 * log2(hh)) * m)) * inv)
    b = trunc(mean(trunc((log2(g) + 4 * log2(k)) * mp)) * inv)
    c = trunc(log2(sp.expand(N2 + 0 * t)) - log2(sp.expand(N1 + 0 * t)))
    R = sp.expand(a - b - c)
    rl, kl = r(l), kap(l)
    claim = (1 - 4 * rl**2) * (1 + 6 * rl * kl - 4 * kl**2) / 2 * mean(P**2)
    print(l, "R coefficients:", [sp.nsimplify(R.coeff(t, j)) for j in range(3)], "claim t^2:", sp.nsimplify(claim),
          "difference", sp.simplify(R.coeff(t, 2) - claim))
