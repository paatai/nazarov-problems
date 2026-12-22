# Curated by Paata Ivanisvili
"""Exact (symbolic, rational) verification of the algebraic identities used in
blind_reconstruction_B.md.  Everything is checked on periodic matrices of period L >= 8
with independent symbols as entries; since all expressions are sums of local terms of
range <= 4, an identity for period L = 9 with independent symbols is an identity of the
cyclic sums, i.e. of local densities modulo telescoping terms.

(J)  Jacobi case, A = x^4: Phi(x) = x^6/6 - x^4/2 - x^2, K = J^2 - 2,
     tr Phi(J) = tr(K^3/6 + K^2/2 - K - 8/3)  and the decomposition of section 2.
(C)  circle case, W = (1-cos)^2 (1+cos): K = C + C^*, decomposition of section 5,
     for complex Verblunsky coefficients.
"""
import itertools
import sys
import time

from sympy import QQ, Rational, symbols
from sympy.polys.rings import ring


def mat_mul(A, B, L, zero):
    """Multiply sparse matrices given as dict row -> dict col -> entry."""
    C = {i: {} for i in range(L)}
    for i in range(L):
        for k, a in A[i].items():
            for j, b in B[k].items():
                C[i][j] = C[i].get(j, zero) + a * b
    return C


def trace(A, L, zero):
    t = zero
    for i in range(L):
        t = t + A[i].get(i, zero)
    return t


def trace_prod(A, B, L, zero):
    t = zero
    for i in range(L):
        for k, a in A[i].items():
            b = B[k].get(i)
            if b is not None:
                t = t + a * b
    return t


def jacobi_identity(L=9):
    names = ["p%d" % i for i in range(L)] + ["q%d" % i for i in range(L)]
    R, *g = ring(names, QQ)
    p, q = g[:L], g[L:]
    zero, one = R.zero, R.one

    # J e_n = p_n e_{n-1} + q_n e_n + p_{n+1} e_{n+1}
    J = {n: {} for n in range(L)}
    for n in range(L):
        J[n][n] = q[n]
        J[n][(n + 1) % L] = p[(n + 1) % L]
        J[n][(n - 1) % L] = p[n]
    J2 = mat_mul(J, J, L, zero)
    J3 = mat_mul(J2, J, L, zero)
    tr2 = trace(J2, L, zero)
    tr4 = trace_prod(J2, J2, L, zero)
    tr6 = trace_prod(J3, J3, L, zero)
    lhs = tr6 / 6 - tr4 / 2 - tr2

    # K = J^2 - 2 and its entries
    K = {n: dict(J2[n]) for n in range(L)}
    for n in range(L):
        K[n][n] = K[n][n] - 2
    ok_entries = True
    for n in range(L):
        ok_entries &= K[n][n] == p[n] ** 2 + p[(n + 1) % L] ** 2 + q[n] ** 2 - 2
        ok_entries &= K[n][(n + 1) % L] == p[(n + 1) % L] * (q[n] + q[(n + 1) % L])
        ok_entries &= K[n][(n + 2) % L] == p[(n + 1) % L] * p[(n + 2) % L]
    print("(J) entries of K = J^2 - 2 as stated:", ok_entries)

    K2 = mat_mul(K, K, L, zero)
    rhsK = trace_prod(K2, K, L, zero) / 6 + trace(K2, L, zero) / 2 - trace(K, L, zero)
    rhsK = rhsK - one * L * QQ(8, 3)
    print("(J) tr Phi(J) = tr(K^3/6 + K^2/2 - K - 8/3):", lhs == rhsK)

    k = [K[n][n] for n in range(L)]
    l = [p[(n + 1) % L] * p[(n + 2) % L] - 1 for n in range(L)]
    m = [p[(n + 1) % L] * (q[n] + q[(n + 1) % L]) for n in range(L)]
    X = [k[n] + l[n] + l[(n - 2) % L] for n in range(L)]
    Y = [l[n] - l[(n - 2) % L] for n in range(L)]
    Z = [m[n] + m[(n + 1) % L] for n in range(L)]

    # The logarithm: -4 sum log p_n = -2 sum log(1+l_n) and
    # g(l) = 2(l - l^2/2 + l^3/3 - log(1+l)); so -2 log(1+l) = g(l) - 2l + l^2 - (2/3) l^3.
    tot = zero
    for n in range(L):
        cub = (k[n] ** 3 / 6 + k[n] * (l[n] ** 2 + l[(n - 2) % L] ** 2) / 2
               - l[n] ** 3 * QQ(2, 3) + k[n] * (m[n] ** 2 + m[(n - 1) % L] ** 2) / 2
               + m[n] * m[(n + 1) % L] * l[n])
        tot = tot + (X[n] ** 2 + Y[n] ** 2 + Z[n] ** 2) / 2 + cub
        tot = tot - (-2 * l[n] + l[n] ** 2 - l[n] ** 3 * QQ(2, 3))
    # free values: Phi(J_0)_{nn} = 20/6 - 6/2 - 2 = -5/3
    diff = lhs + one * L * QQ(5, 3) - tot
    print("(J) functional = sum 1/2(X^2+Y^2+Z^2) + cubic + g(l), exactly:", diff == 0)

    # exact relation for a_{n-1}
    ok = True
    for n in range(L):
        four_delta = (p[n] - p[(n + 1) % L]) ** 2 + q[n] ** 2
        a = (l[(n - 1) % L] + l[n]) / 2
        ok &= 4 * a == X[n] + Y[n] - four_delta
        b = (l[n] - l[(n + 1) % L]) / 2
        y1 = p[(n + 1) % L] - p[(n + 2) % L]
        y2 = p[(n + 2) % L] - p[(n + 3) % L]
        ok &= 2 * b == p[(n + 2) % L] * (y1 + y2)
        b1 = (l[(n + 1) % L] - l[(n + 2) % L]) / 2
        ok &= 2 * (b + b1) == -Y[(n + 2) % L]
    print("(J) 4a_{n-1} = X_n + Y_n - 4 delta_n, 2b_n = p_{n+2}(y_{n+1}+y_{n+2}), "
          "2(b_n+b_{n+1}) = -Y_{n+2}:", ok)


def circle_identity(L=8):
    """Complex Verblunsky coefficients alpha = a + i b; rho_j is kept as an independent
    symbol r_j and reduced by r_j^2 = 1 - a_j^2 - b_j^2.  L must be even (CMV)."""
    names = (["a%d" % i for i in range(L)] + ["b%d" % i for i in range(L)]
             + ["r%d" % i for i in range(L)] + ["I"])
    R, *g = ring(names, QQ)
    a, b, r, I = g[:L], g[L:2 * L], g[2 * L:3 * L], g[3 * L]
    zero, one = R.zero, R.one
    relations = [r[j] ** 2 + a[j] ** 2 + b[j] ** 2 - 1 for j in range(L)] + [I ** 2 + 1]

    def red(f):
        # replace even powers of r_j and I
        out = zero
        for mon, c in f.terms():
            term = one * c
            for j in range(L):
                e = mon[2 * L + j]
                term = term * (1 - a[j] ** 2 - b[j] ** 2) ** (e // 2)
                if e % 2:
                    term = term * r[j]
            e = mon[3 * L]
            term = term * (-1) ** (e // 2)
            if e % 2:
                term = term * I
            for j in range(L):
                if mon[j]:
                    term = term * a[j] ** mon[j]
                if mon[L + j]:
                    term = term * b[j] ** mon[L + j]
            out = out + term
        return out

    al = [a[j] + I * b[j] for j in range(L)]
    alb = [a[j] - I * b[j] for j in range(L)]

    # C = LM, periodic CMV with even period: Theta_j acts on (j, j+1)
    Lm = {i: {} for i in range(L)}
    Mm = {i: {} for i in range(L)}
    for j in range(L):
        T = Lm if j % 2 == 0 else Mm
        j1 = (j + 1) % L
        T[j][j] = alb[j]
        T[j][j1] = r[j]
        T[j1][j] = r[j]
        T[j1][j1] = -al[j]
    C = mat_mul(Lm, Mm, L, zero)

    def conj(f):
        out = zero
        for mon, c in f.terms():
            e = mon[3 * L]
            t = R({mon: c})
            out = out + (t if e % 2 == 0 else -t)
        return out

    K = {i: dict(C[i]) for i in range(L)}
    for i in range(L):
        for j, c in C[i].items():
            K[j][i] = K[j].get(i, zero) + conj(c)
    ok = True
    d = [al[(j + 1) % L] - al[(j - 1) % L] for j in range(L)]
    for j in range(L):
        kj = -(alb[j] * al[(j - 1) % L] + al[j] * alb[(j - 1) % L])
        ok &= red(K[j][j] - kj) == 0
        dd = d[j] if j % 2 == 1 else conj(d[j])
        ok &= red(K[j][(j + 1) % L] - r[j] * dd) == 0
        ok &= red(K[j][(j + 2) % L] - r[j] * r[(j + 1) % L]) == 0
    print("(C) entries of K = C + C^* as stated:", ok)

    # 2 Re tr C^m through tr K^m
    K2 = mat_mul(K, K, L, zero)
    trK = trace(K, L, zero)
    trK2 = trace(K2, L, zero)
    trK3 = trace_prod(K2, K, L, zero)
    lhs = red(trK2 - 2 * L + 2 * trK - trK3 / 3)

    k = [-(alb[j] * al[(j - 1) % L] + al[j] * alb[(j - 1) % L]) for j in range(L)]
    l = [r[j] * r[(j + 1) % L] - 1 for j in range(L)]
    tot = zero
    for j in range(L):
        jm, jp = (j - 1) % L, (j + 1) % L
        m0, m0b = r[j] * d[j], r[j] * conj(d[j])
        mm, mmb = r[jm] * d[jm], r[jm] * conj(d[jm])
        mp, mpb = r[jp] * d[jp], r[jp] * conj(d[jp])
        X = k[j] - l[j] - l[(j - 2) % L]
        Y = l[j] - l[(j - 2) % L]
        Z, Zb = mp - m0, mpb - m0b
        cub = (-k[j] ** 3 / 3 - k[j] * (l[j] ** 2 + l[(j - 2) % L] ** 2)
               - l[j] ** 3 * QQ(4, 3) - k[j] * (m0 * m0b + mm * mmb)
               - (m0b * mp + m0 * mpb) * l[j])
        # -4 log(1+l) = 2 g(l) - 4 l + 2 l^2 - (4/3) l^3
        tot = tot + X ** 2 + Y ** 2 + Z * Zb + cub
        tot = tot - (-4 * l[j] + 2 * l[j] ** 2 - l[j] ** 3 * QQ(4, 3))
    print("(C) 8*functional = sum X^2+Y^2+|Z|^2 + cubic + 2g(l), exactly:", red(lhs - tot) == 0)


if __name__ == "__main__":
    t = time.time()
    jacobi_identity(9)
    print("   time %.1f s" % (time.time() - t))
    t = time.time()
    circle_identity(8)
    print("   time %.1f s" % (time.time() - t))
