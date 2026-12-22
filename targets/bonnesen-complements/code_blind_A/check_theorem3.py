# Curated by Paata Ivanisvili
"""Exact (rational) test of the expansion at the equator used for Theorem 3.

S(k) = sqrt(1+k^2) H(k/sqrt(1+k^2)) = R + A k^2/2 + ...,   profile f(z) = min_k (S(k) - k z).
Projected section volume / |S^{d-2}|:
    v(s,t) = sum_m s^{2m} mu_{2m} / ((2m)! (2m+d-1)) * (d/dt)^{2m} f(t)^{2m+d-1},
mu_n = mean of omega_1^n over S^{d-2};  m(s) = max_t v(s,t).
Claims:  S2 = S1 + c k^p, S1 with first odd coefficient b k^q, p > q >= 3 odd:
    m2 - m1 = A p q alpha gamma R^{d-2} R^{p+q-2} (mu_{p-1} mu_{q-1} - mu_{p+q-2}) s^{p+q-2} + ...,
    alpha = b/A^q, gamma = c/A^p.
One body, even part S_E plus b k^q + ...:
    m - m_E = (A/2) q^2 alpha^2 R^{d-2} R^{2q-2} (mu_{q-1}^2 - mu_{2q-2}) s^{2q-2} + ...
Series are lists of Fractions, index = power.
"""
from fractions import Fraction as Fr
from math import factorial


def mul(a, b, N):
    c = [Fr(0)] * (N + 1)
    for i, x in enumerate(a[:N + 1]):
        if x:
            for j, y in enumerate(b[:N + 1 - i]):
                if y:
                    c[i + j] += x * y
    return c


def power(a, n, N):
    r = [Fr(1)] + [Fr(0)] * N
    while n:
        if n & 1:
            r = mul(r, a, N)
        a = mul(a, a, N); n >>= 1
    return r


def compose(a, b, N):
    r = [Fr(0)] * (N + 1)
    for x in reversed(a[:N + 1]):
        r = mul(r, b, N); r[0] += x
    return r


def deriv(a):
    return [i * a[i] for i in range(1, len(a))]


def profile(S, N):
    """f(z) = S(k)-k z at z = S'(k): invert z = S'(k) by Newton-free iteration"""
    dS = deriv(S) + [Fr(0)] * (N + 2 - len(S)); A = dS[1]
    k = [Fr(0), 1 / A] + [Fr(0)] * (N - 1)
    for _ in range(N):                                    # k = (z - higher terms(k))/A
        h = compose([Fr(0), Fr(0)] + dS[2:N + 1], k, N)
        k = [((1 if i == 1 else 0) - h[i]) / A for i in range(N + 1)]
    Sk = compose(S + [Fr(0)] * (N + 1 - len(S)), k, N)
    return [Sk[i] - (k[i - 1] if i else 0) for i in range(N + 1)]


def mu(n, d):                                             # mean of omega_1^n on S^{d-2} in R^{d-1}
    if n % 2:
        return Fr(0)
    r = Fr(1)
    for j in range(n // 2):
        r *= Fr(2 * j + 1, d - 1 + 2 * j)
    return r


def maximum(S, d, order):
    """Taylor coefficients of m(s) up to s^order"""
    N = order + 4
    f = profile(S, N)
    V = {}                                                # V[(i,j)] = coefficient of s^i t^j
    for i in range(0, order + 1, 2):
        g = power(f, i + d - 1, N)
        c = mu(i, d) / (factorial(i) * (i + d - 1))
        for j in range(0, N - i + 1):
            V[i, j] = c * g[i + j] * Fr(factorial(i + j), factorial(j))
    t = [Fr(0)] * (order + 1)                             # solve v_t(s,t(s)) = 0
    P = lambda u: [power(u, j, order) for j in range(0, 6)]
    for _ in range(order):
        Q = P(t); r = [Fr(0)] * (order + 1)
        for (i, j), c in V.items():
            if 1 <= j <= 5 and c:
                for l in range(0, order + 1 - i):
                    r[i + l] += c * j * Q[j - 1][l]
        t = [t[l] - r[l] / (2 * V[0, 2]) for l in range(order + 1)]
    Q = P(t); m = [Fr(0)] * (order + 1)
    for (i, j), c in V.items():
        if j <= 5 and c:
            for l in range(0, order + 1 - i):
                m[i + l] += c * Q[j][l]
    return m                                              # t = O(s^{q-1}), q >= 3: j <= 5 is enough for order <= 10


bad = 0
even = [Fr(3, 2), 0, Fr(7, 10), 0, Fr(-1, 7), 0, Fr(2, 9), 0, Fr(1, 5), 0, Fr(-1, 3)]   # R, A/2, s4, s6, ...
for d in (3, 4, 5, 6, 7):
    R, A = even[0], 2 * even[2]
    for q in (3, 5):
        b = Fr(4, 11)
        S1 = [Fr(x) for x in even]; S1[q] = b; S1[q + 2] = Fr(-2, 7)
        SE = [Fr(x) for x in even]
        o = 2 * q - 2
        diff = [x - y for x, y in zip(maximum(S1, d, o), maximum(SE, d, o))]
        al = b / A ** q
        claim = A / 2 * q * q * al ** 2 * R ** (d - 2 + 2 * q - 2) * (mu(q - 1, d) ** 2 - mu(2 * q - 2, d))
        ok = all(x == 0 for x in diff[:o]) and diff[o] == claim; bad += not ok
        print("d=%d q=%d      order %2d  %s  leading coefficient %.6g" % (d, q, o, ok, float(diff[o])))
        for p in (q + 2, q + 4):
            o = p + q - 2
            if o > 10:
                continue
            c = Fr(5, 13); S2 = list(S1); S2[p] += c
            diff = [x - y for x, y in zip(maximum(S2, d, o), maximum(S1, d, o))]
            ga = c / A ** p
            claim = A * p * q * al * ga * R ** (d - 2 + p + q - 2) * (mu(p - 1, d) * mu(q - 1, d) - mu(p + q - 2, d))
            ok = all(x == 0 for x in diff[:o]) and diff[o] == claim; bad += not ok
            print("d=%d q=%d p=%d  order %2d  %s  leading coefficient %.6g" % (d, q, p, o, ok, float(diff[o])))
print("all exact" if not bad else "FAILURES: %d" % bad)

# Second test, without the series for v: the sections are computed from the profile by quadrature.
import numpy as np

X, W = np.polynomial.legendre.leggauss(60)


def direct_maximum(S, d, s):
    p = np.poly1d([float(x) for x in S][::-1]); p1 = p.deriv(); p2 = p1.deriv()

    def f(z):
        k = z / p2(0.0)
        for _ in range(12):
            k = k - (p1(k) - z) / p2(k)
        return p(k) - k * z
    chi = np.pi / 2 * (X + 1); w = W * np.sin(chi) ** (d - 3); w /= w.sum()

    def v(t):
        r = np.full_like(chi, p(0.0))
        for _ in range(60):
            r = f(s * np.cos(chi) * r + t)
        return np.dot(w, r ** (d - 1)) / (d - 1)
    t, h = 0.0, 1e-4
    for _ in range(6):
        a, b, c = v(t - h), v(t), v(t + h); t -= h * (c - a) / 2 / (c - 2 * b + a)
    return v(t)


print("direct sections: (m2-m1)/(claimed leading term)")
base = [Fr(1), 0, Fr(1, 2), 0, Fr(-1, 20), 0, Fr(1, 50)]
for d in (3, 4, 5):
    for q, p in ((3, 5), (3, 7)):
        A, R, b, c = 2 * base[2], base[0], Fr(1, 10), Fr(1, 10)
        S1 = [Fr(x) for x in base] + [Fr(0)] * 3; S1[q] = b; S2 = list(S1); S2[p] += c
        o = p + q - 2
        claim = float(A * p * q * (b / A ** q) * (c / A ** p) * R ** (d - 4 + p + q) * (mu(p - 1, d) * mu(q - 1, d) - mu(o, d)))
        print("d=%d q=%d p=%d " % (d, q, p), "  ".join("s=%.3f: %.5f" % (s, (direct_maximum(S2, d, s) - direct_maximum(S1, d, s)) / (claim * s ** o)) for s in (0.2, 0.1, 0.05)))
