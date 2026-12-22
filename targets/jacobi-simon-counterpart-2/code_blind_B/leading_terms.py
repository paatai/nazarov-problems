# Curated by Paata Ivanisvili
"""Exact leading terms of the functionals on slowly varying modulations (formal jets).

Jacobi, A = x^4.  Put (t = eps*n)
    q_n     = (-1)^n eps s(t) + eps^3 w2(t),
    p_n - 1 = (-1)^n eps r(t) - c eps^2 s(t)^2 + eps^3 w1(t),
expand the local density of  Lambda = tr(Phi(J)-Phi(J_0)) - 4 sum log p_n  in eps, average over
the parity of n, and reduce modulo total derivatives with the Euler operator (variational
derivative).  Output: orders eps^2..eps^5 vanish exactly when c = 1/8 (order eps^4 gives
2 (8c-1)^2 s^4 / 4 for general c), and order eps^6 is the coercive form printed below.

Circle, W = (1-cos)^2(1+cos), complex alpha.
    alpha_j = eps B(t) + (-1)^j eps^{3/2} G(t).
Only rational arithmetic is used.
"""
from sympy import (Rational as Q, Symbol, symbols, expand, simplify, series, log, together,
                   factorial, S, Poly, conjugate, I, re, im)
import sympy as sp

eps = Symbol("eps", positive=True)
ORD = 7          # number of jets kept


def jets(name):
    return [Symbol("%s%d" % (name, i), real=True) for i in range(ORD + 1)]


def shift(jet, h):
    """Taylor expansion of f(t + h*eps)."""
    return sum(jet[i] * (h * eps) ** i / factorial(i) for i in range(ORD + 1))


def total_derivative(expr, jetlist):
    out = 0
    for jet in jetlist:
        for i in range(ORD):
            out += sp.diff(expr, jet[i]) * jet[i + 1]
    return out


def euler(expr, jet, jetlist, maxder=6):
    """Variational derivative of the density expr with respect to the function jet[0]."""
    out = 0
    for i in range(maxder + 1):
        term = sp.diff(expr, jet[i])
        for _ in range(i):
            term = total_derivative(term, jetlist)
        out += (-1) ** i * term
    return sp.expand(out)


def trunc(expr, n):
    """Keep powers of eps up to n (polynomial input, possibly half-integer powers)."""
    expr = sp.expand(expr)
    d = sp.collect(expr, eps, evaluate=False)
    out = 0
    for key, val in d.items():
        e = sp.degree(key, eps) if key.is_polynomial(eps) else key.as_base_exp()[1]
        if key == 1:
            e = 0
        if e <= n:
            out += key * val
    return out


def pmul(a, b, n):
    return trunc(sp.expand(a * b), n)


def jacobi():
    r, s, w1, w2 = jets("r"), jets("s"), jets("u"), jets("v")
    c = Symbol("c")
    jl = [r, s, w1, w2]
    N = 6
    dens = 0
    for par in (0, 1):
        def sg(n):
            return (-1) ** ((n + par) % 2)

        cache_p, cache_q = {}, {}

        def P(n):
            if n not in cache_p:
                ss = shift(s, n)
                cache_p[n] = trunc(1 + sg(n) * eps * shift(r, n) - c * eps ** 2 * ss ** 2
                                   + eps ** 3 * shift(w1, n), N)
            return cache_p[n]

        def q(n):
            if n not in cache_q:
                cache_q[n] = trunc(sg(n) * eps * shift(s, n) + eps ** 3 * shift(w2, n), N)
            return cache_q[n]

        # local density: K-variables, exact formula of the report (identity (J))
        def ell(n):
            return trunc(P(n + 1) * P(n + 2) - 1, N)

        def kk(n):
            return trunc(P(n) ** 2 + P(n + 1) ** 2 + q(n) ** 2 - 2, N)

        def mm(n):
            return trunc(P(n + 1) * (q(n) + q(n + 1)), N)

        k0, l0, lm2 = kk(0), ell(0), ell(-2)
        m0, m1, mm1 = mm(0), mm(1), mm(-1)
        # tr(K^3/6 + K^2/2 - K) density minus free value, minus 2 log(1+l)
        L = 1 + l0
        Lm = 1 + lm2
        d = (k0 ** 3 / 6 + k0 * (m0 ** 2 + mm1 ** 2 + L ** 2 + Lm ** 2) / 2 + m0 * m1 * L
             + (k0 ** 2 + 2 * m0 ** 2 + 2 * L ** 2) / 2 - 1 - k0)
        lg = sum((-1) ** (i + 1) * l0 ** i / i for i in range(1, 7))
        d = trunc(sp.expand(d), N) - 2 * trunc(sp.expand(lg), N)
        dens += Q(1, 2) * sp.expand(d)
    dens = sp.expand(dens)
    coeffs = [sp.expand(dens.coeff(eps, i)) for i in range(N + 1)]
    print("Jacobi, A = x^4:")
    for i in range(4):
        e = [euler(coeffs[i], f, jl) for f in jl]
        print("  order eps^%d: variational derivatives vanish: %s" % (i, all(x == 0 for x in e)))
    target4 = (8 * c - 1) ** 2 * s[0] ** 4 / 2
    e = [euler(coeffs[4] - target4, f, jl) for f in jl]
    print("  order eps^4 = (8c-1)^2 s^4/2 mod total derivatives:", all(sp.expand(x) == 0 for x in e))
    c5 = sp.expand(coeffs[5].subs(c, Q(1, 8)))
    print("  order eps^5 vanishes for c = 1/8:", all(euler(c5, f, jl) == 0 for f in jl))
    c6 = sp.expand(coeffs[6].subs(c, Q(1, 8)))
    R, Sx = r, s
    z2 = 4 * R[0] ** 2 + Sx[0] ** 2
    zp2 = 4 * R[1] ** 2 + Sx[1] ** 2
    zz = (4 * R[2] ** 2 + Sx[2] ** 2)
    rezz = (4 * R[0] * R[1] + Sx[0] * Sx[1]) ** 2 - 4 * (R[0] * Sx[1] - Sx[0] * R[1]) ** 2
    nls = zz / 2 + z2 * zp2 + rezz / 4 + z2 ** 3 / 16
    target6 = (nls + (8 * w1[0] - Sx[0] * Sx[1]) ** 2 / 2
               + (4 * w2[0] + 2 * R[0] * Sx[1]) ** 2 / 2)
    e = [euler(sp.expand(c6 - target6), f, jl) for f in jl]
    print("  order eps^6 = |z''|^2/2 + |z|^2|z'|^2 + Re(zbar^2 z'^2)/4 + |z|^6/16")
    print("                + (8 w1 - s s')^2/2 + (4 w2 + 2 r s')^2/2,  z = 2r + i s:",
          all(x == 0 for x in e))
    if not all(x == 0 for x in e):
        print("   residual:", e)


def circle():
    """8*Lambda_circle density in the K-variables, complex alpha = B + (-1)^j eta,
    B = B1 + i B2 of size eps, eta = eps^{3/2}(G1 + i G2)."""
    b1, b2, g1, g2 = jets("b"), jets("d"), jets("g"), jets("h")
    jl = [b1, b2, g1, g2]
    h = Symbol("h", positive=True)   # h = eps^{1/2}
    N = 12                           # order h^12 = eps^6

    def trunc_h(expr, n=N):
        p = sp.Poly(sp.expand(expr), h)
        return sum(co * h ** mo[0] for mo, co in p.terms() if mo[0] <= n)

    def sh(jet, m):
        return sum(jet[i] * (m * h ** 2) ** i / factorial(i) for i in range(ORD + 1))

    dens = 0
    for par in (0, 1):
        def sg(j):
            return (-1) ** ((j + par) % 2)

        ca = {}

        def al(j):
            if j not in ca:
                ca[j] = (trunc_h(h ** 2 * sh(b1, j) + sg(j) * h ** 3 * sh(g1, j)),
                         trunc_h(h ** 2 * sh(b2, j) + sg(j) * h ** 3 * sh(g2, j)))
            return ca[j]

        cr = {}

        def rho(j):
            if j not in cr:
                a2 = trunc_h(al(j)[0] ** 2 + al(j)[1] ** 2)
                # sqrt(1-x) = 1 - x/2 - x^2/8 - x^3/16
                cr[j] = trunc_h(1 - a2 / 2 - a2 ** 2 / 8 - a2 ** 3 / 16)
            return cr[j]

        def k(j):
            return trunc_h(-2 * (al(j)[0] * al(j - 1)[0] + al(j)[1] * al(j - 1)[1]))

        def ell(j):
            return trunc_h(rho(j) * rho(j + 1) - 1)

        def m(j):
            return tuple(trunc_h(rho(j) * (al(j + 1)[c] - al(j - 1)[c])) for c in (0, 1))

        k0, l0, lm2 = k(0), ell(0), ell(-2)
        m0, m1, mm = m(0), m(1), m(-1)
        X = trunc_h(k0 - l0 - lm2)
        Y = trunc_h(l0 - lm2)
        Z = tuple(trunc_h(m1[c] - m0[c]) for c in (0, 1))
        cub = (-k0 ** 3 / 3 - k0 * (l0 ** 2 + lm2 ** 2) - Q(4, 3) * l0 ** 3
               - k0 * (m0[0] ** 2 + m0[1] ** 2 + mm[0] ** 2 + mm[1] ** 2)
               - 2 * (m0[0] * m1[0] + m0[1] * m1[1]) * l0)
        d = X ** 2 + Y ** 2 + Z[0] ** 2 + Z[1] ** 2 + cub
        dens += Q(1, 2) * trunc_h(d)
    dens = sp.expand(dens)
    coeffs = [sp.expand(dens.coeff(h, i)) for i in range(N + 1)]
    print("Circle, W = (1-cos)^2(1+cos), complex coefficients (orders in h = eps^{1/2}):")
    for i in range(N):
        e = [euler(coeffs[i], f, jl) for f in jl]
        if coeffs[i] != 0 or i == 11:
            print("  order h^%d: variational derivatives vanish: %s" % (i, all(x == 0 for x in e)))
    B2 = b1[0] ** 2 + b2[0] ** 2
    Bp2 = b1[1] ** 2 + b2[1] ** 2
    ReB = b1[0] * b1[1] + b2[0] * b2[1]
    ImB = b1[0] * b2[1] - b2[0] * b1[1]
    G2 = g1[0] ** 2 + g2[0] ** 2
    target = (4 * (b1[2] ** 2 + b2[2] ** 2) + 32 * B2 * Bp2 + 8 * (ReB ** 2 - ImB ** 2)
              + 8 * B2 ** 3 + 16 * (g1[1] ** 2 + g2[1] ** 2) + 16 * G2 ** 2)
    e = [euler(sp.expand(coeffs[N] - target), f, jl) for f in jl]
    print("  order h^12 = 4(|B''|^2 + 8|B|^2|B'|^2 + 2Re(Bbar^2 B'^2) + 2|B|^6)")
    print("               + 16(|G'|^2 + |G|^4)  mod total derivatives:", all(x == 0 for x in e))
    if not all(x == 0 for x in e):
        print("   residual:", e)


if __name__ == "__main__":
    jacobi()
    circle()
