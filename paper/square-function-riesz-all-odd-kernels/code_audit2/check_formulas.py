# Curated by Paata Ivanisvili
"""Numerical evidence for formulas of the paper (nothing here is used in a proof).  Needs mpmath and sympy.
(1) Proposition 2.5 against direct quadrature of (2.4) for the printed kernel of order 15 (d = 56, 30) and the kernel of order 13 (d = 30).
(2) The brackets (8.2), the divergences, (8.3) for the three vertices and the coordinates (8.4): exact, as identities of differential operators.
(3) Lemma 8.1 and the identities of Proposition 8.2: exact, in the representation by the fields themselves on a polynomial.
"""
import json
import os

import mpmath as mp
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
data = json.load(open(os.path.join(HERE, "..", "anc", "certificates.json")))["positive"]


def kernel(rec):
    return [(a, b, c, mp.mpf(x.split("/")[0]) / mp.mpf((x.split("/") + ["1"])[1]) if isinstance(x, str) else mp.mpf(x)) for a, b, c, x in rec["terms"]]


def zonal(l, d, g):
    """P_l for R^d, P_l(1) = 1"""
    p0, p1 = mp.mpf(1), g
    if l == 0:
        return p0
    for n in range(1, l):
        p0, p1 = p1, ((2 * n + d - 2) * g * p1 - n * p0) / (n + d - 2)
    return p1


def area_sphere(n):                                        # surface of the unit sphere in R^n
    return 2 * mp.pi ** (mp.mpf(n) / 2) / mp.gamma(mp.mpf(n) / 2)


def quad(terms, d, l, tau, L=14, n1=90, h=mp.mpf(1) / 16):
    """(2.4) by the trapezoidal rule in t (the integrand is smooth enough for large d) and Gauss-Legendre in the angle"""
    nodes = GL(n1)
    tot = mp.mpf(0)
    N = int(L / h)
    for i in range(N + 1):
        t = i * h
        w = h * mp.cos(tau * t) * (1 if i == 0 else 2)
        e, ch = mp.e ** t, 2 * mp.cosh(t)
        co = [(x * (e ** (a - b) + e ** (b - a)) / 2, c) for a, b, c, x in terms]
        s = mp.mpf(0)
        for th, wt in nodes:
            g = mp.cos(th)
            R = ch - 2 * g
            s += wt * mp.sin(th) ** (d - 2) * zonal(l, d, g) * sum(x * R ** c for x, c in co)
        tot += w * s
    return tot * area_sphere(d - 1) / (2 * mp.pi)


_gl = {}


def GL(n):
    if n not in _gl:
        out = []
        for i in range(n):                                  # Newton iteration for the zeros of the Legendre polynomial
            x = mp.cos(mp.pi * (i + mp.mpf(3) / 4) / (n + mp.mpf(1) / 2))
            for _ in range(12):
                p0, p1 = mp.mpf(1), x
                for k in range(1, n):
                    p0, p1 = p1, ((2 * k + 1) * x * p1 - k * p0) / (k + 1)
                dp = n * (x * p1 - p0) / (x * x - 1)
                x -= p1 / dp
            out.append((mp.pi / 2 * (x + 1), mp.pi / 2 * 2 / ((1 - x * x) * dp * dp)))
        _gl[n] = out
    return _gl[n]


def formula(terms, s, d, l, tau):
    t = mp.mpf(tau) / 2
    phi = lambda a: mp.gamma(mp.mpf(l + s) / 2 + a + 1j * t) / mp.gamma(mp.mpf(l + d - s) / 2 - a - 1j * t)
    return mp.pi ** (mp.mpf(d) / 2 - 1) / 2 * sum(x * mp.gamma(mp.mpf(d) / 2 + c) / mp.gamma(-c) * (phi(a) * mp.conj(phi(b))).real for a, b, c, x in terms if c < 0)


def part1():
    mp.mp.dps = 60
    for rec, s, dims in ((data[1], 15, (56, 30)), (data[0], 13, (30,))):
        terms = kernel(rec)
        for d in dims:
            for l, tau in ((0, 1), (1, mp.mpf(1) / 2), (3, 2), (6, 5)):
                a, b = formula(terms, s, d, l, tau), quad(terms, d, l, tau)
                print("order %d, d = %d, l = %d, tau = %s: formula %s, quadrature %s, relative difference %s"
                      % (s, d, l, mp.nstr(mp.mpf(tau), 3), mp.nstr(a, 12), mp.nstr(b, 12), mp.nstr(abs(a / b - 1), 2)), flush=True)


def part2():
    P, Q, R, s = sp.symbols("P Q R s", positive=True)
    f = lambda c: (lambda G: sp.expand(c[0] * sp.diff(G, P) + c[1] * sp.diff(G, Q) + c[2] * sp.diff(G, R)))
    Hx, Hy, Hz = f((P, -Q, P - Q)), f((P, P - R, -R)), f((Q - R, Q, -R))
    E = f((2 * P, 2 * Q, 2 * R))
    G = sum(sp.Symbol("g%d%d%d" % (i, j, k)) * P ** i * Q ** j * R ** k for i in range(4) for j in range(4) for k in range(3))
    z = lambda e: sp.expand(e) == 0
    assert z(Hx(Hy(G)) - Hy(Hx(G)) - Hy(G) + Hx(G)) and z(Hx(Hz(G)) - Hz(Hx(G)) + Hx(G) + Hz(G)) and z(Hy(Hz(G)) - Hz(Hy(G)) - Hy(G) + Hz(G))
    A = 2 * P * Q + 2 * Q * R + 2 * R * P - P ** 2 - Q ** 2 - R ** 2
    assert all(z(H(A)) for H in (Hx, Hy, Hz)) and all(z(H(E(G)) - E(H(G))) for H in (Hx, Hy, Hz))
    print("(8.2), 16 area^2 annihilated, H_v commute with E: exact")
    p, q, g = sp.symbols("p q g", positive=True)
    # (8.4): act on P^i Q^j R^k written in (rho,t,gamma)
    rho, t = sp.symbols("rho t", real=True)
    sub = {P: sp.exp(2 * rho + t), Q: sp.exp(2 * rho - t), R: sp.exp(2 * rho) * (sp.exp(t) + sp.exp(-t) - 2 * g)}
    Hy2 = lambda F: (1 - sp.exp(t) * g) * sp.diff(F, t) + sp.exp(t) * g / 2 * sp.diff(F, rho) + sp.exp(t) * (1 - g ** 2) * sp.diff(F, g)
    for mon in (P, Q, R, P * Q ** 2 * R):
        F = mon.subs(sub)
        assert sp.simplify(Hx(mon).subs(sub) - sp.diff(F, t)) == 0 and sp.simplify(E(mon).subs(sub) - sp.diff(F, rho)) == 0
        assert sp.simplify(Hy(mon).subs(sub) - Hy2(F)) == 0
    print("(8.4): exact on test functions")
    # (3): Lemma 8.1 with (u,v) = (-Hx,-Hy), (Hx,-Hz), (Hy,Hz) and a number lam
    lam = sp.Symbol("lam")
    G = P ** 2 * Q + 3 * Q ** 2 * R - 2 * P * R ** 2 + 5 * P * Q * R + 7 * R ** 3
    ops = {"x": Hx, "y": Hy, "z": Hz}
    for (su, u), (sv, v) in (((-1, "x"), (-1, "y")), ((1, "x"), (-1, "z")), ((1, "y"), (1, "z"))):
        U = lambda F: sp.expand(su * ops[u](F))
        V = lambda F: sp.expand(sv * ops[v](F))
        sq = lambda W, F: sp.expand(W(W(F)) + lam * F)
        sh = lambda W, F: sp.expand(W(W(F)) - 4 * W(F) + 4 * F + lam * F)
        assert z(sq(U, sh(V, G)) - sq(V, sh(U, G)) - (4 * lam + 1) * (U(G) - V(G)))
    print("(8.6) for the three pairs of fields: exact on a generic cubic polynomial")


if __name__ == "__main__":
    part2()
    part1()
