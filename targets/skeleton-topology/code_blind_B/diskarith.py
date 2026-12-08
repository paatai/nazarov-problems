"""Rigorous complex disk ("circular") arithmetic in numpy, binary64, own error analysis.

A disk X = (c, r) is the set {c + t : |t| <= r}, c complex128, r float64 >= 0 (arrays, vectorized).
Floating point model: IEEE binary64 round-to-nearest, u = 2^-53.  Bounds used:
  * complex add:  |fl(x+y) - (x+y)| <= sqrt(2) u |x+y|  <= 2u |fl(x+y)|  (componentwise rounding)
  * complex mul:  |fl(x*y) - x*y| <= 2.01*sqrt(2) u |x||y| <= 3u |x||y|  (with or without FMA contraction)
  * |c| (hypot):  true |c| <= fl|c| (1+4u)
  * 1/c computed as conj(c)/(re^2+im^2): normwise relative error <= 6u
  * radius arithmetic: nonnegative terms, <= 12 roundings, final factor (1+2^-40) and +1e-300 (underflow).
Exactness of comparisons: for floats x, y, fl(x - y) > 0 iff x > y, so comparing computed floats is exact.
"""
import numpy as np

U = 2.0 ** -53
UPF = 1.0 + 2.0 ** -40      # radius safety factor
TINY = 1e-300
A4 = 1.0 + 4 * U


def up(r):
    return r * UPF + TINY


class D:
    __slots__ = ('c', 'r')

    def __init__(self, c, r=None):
        self.c = np.asarray(c, dtype=np.complex128)
        self.r = np.zeros(self.c.shape) if r is None else np.asarray(r, dtype=np.float64) + np.zeros(self.c.shape)

    def __getitem__(self, k):
        return D(self.c[k], self.r[k])

    def absup(self):          # upper bound of |X|
        return up(np.abs(self.c) * A4 + self.r)

    def abslo(self):          # lower bound of |X| (may be negative => contains 0)
        return np.abs(self.c) * (1 - 4 * U) - self.r * UPF - TINY

    def excludes0(self):
        return self.abslo() > 0


def add(X, Y):
    c = X.c + Y.c
    return D(c, up(X.r + Y.r + 2 * U * np.abs(c) * A4))


def sub(X, Y):
    c = X.c - Y.c
    return D(c, up(X.r + Y.r + 2 * U * np.abs(c) * A4))


def mul(X, Y):
    c = X.c * Y.c
    ax = np.abs(X.c) * A4
    ay = np.abs(Y.c) * A4
    return D(c, up(ax * Y.r + X.r * ay + X.r * Y.r + 3 * U * ax * ay))


def mulc(X, k):
    """X times an exact complex (or real) float constant k (array or scalar)."""
    k = np.asarray(k, dtype=np.complex128)
    c = X.c * k
    ak = np.abs(k) * A4
    ax = np.abs(X.c) * A4
    return D(c, up(X.r * ak + 3 * U * ax * ak))


def addc(X, k):
    k = np.asarray(k, dtype=np.complex128)
    c = X.c + k
    return D(c, up(X.r + 2 * U * np.abs(c) * A4))


def conj(X):
    return D(np.conj(X.c), X.r)


def neg(X):
    return D(-X.c, X.r)


def inv(X):
    """1/X; requires 0 not in X (else returns radius inf)."""
    a, b = X.c.real, X.c.imag
    n2 = a * a + b * b
    c = np.conj(X.c) / n2
    acl = np.sqrt(n2) * (1 - 4 * U)          # lower bound of |c|  (sqrt correctly rounded, n2 rel err <= 2.01u)
    acl = acl * (1 - 4 * U)
    den = acl * (acl - X.r * UPF)
    with np.errstate(divide='ignore', invalid='ignore'):
        r = np.where((acl - X.r * UPF) > 0, up(X.r * UPF / (den * (1 - 4 * U)) + 6 * U / acl * UPF), np.inf)
    return D(c, r)


def div(X, Y):
    return mul(X, inv(Y))


def re_lo(X):   # lower bound for Re over X  (float compare exactness: use fl(Re c - r) only via comparisons)
    return X.c.real - X.r * UPF - TINY


def re_hi(X):
    return X.c.real + X.r * UPF + TINY


def horner(coef, Z, nder):
    """Disk enclosures of p, p', p''/2, p'''/6 (up to nder) for real exact coefficients coef[k] (ascending powers)
    on the disks Z.  Standard simultaneous Horner scheme in disk arithmetic."""
    n = len(coef) - 1
    shape = Z.c.shape
    P = [D(np.full(shape, coef[n], dtype=np.complex128))] + [D(np.zeros(shape, dtype=np.complex128)) for _ in range(nder)]
    for k in range(n - 1, -1, -1):
        for j in range(nder, 0, -1):
            P[j] = add(mul(P[j], Z), P[j - 1])
        P[0] = addc(mul(P[0], Z), coef[k])
    return P


def load_coeffs(path):
    vals = [float(l) for l in open(path).read().split()]
    return np.array(vals, dtype=np.float64)


def fields(coef, Z, need_wp=False):
    """Return dict of disk enclosures over Z: g, g1, g2 (=g''), L=g'/g, w=L', Y=conj(L)-z, G=g'-conj(z)g,
    and (if need_wp) wp = L''."""
    nd = 3 if need_wp else 2
    P = horner(coef, Z, nd)
    g, g1 = P[0], P[1]
    g2 = mulc(P[2], 2.0)
    out = {'g': g, 'g1': g1, 'g2': g2}
    out['G'] = sub(g1, mul(conj(Z), g))
    ig = inv(g)
    L = mul(g1, ig)
    q2 = mul(g2, ig)                    # g''/g
    w = sub(q2, mul(L, L))
    out['L'] = L
    out['w'] = w
    out['Y'] = sub(conj(L), Z)
    if need_wp:
        g3 = mulc(P[3], 6.0)
        q3 = mul(g3, ig)                # g'''/g
        # L'' = g'''/g - 3 (g''/g) L + 2 L^3
        wp = add(sub(q3, mulc(mul(q2, L), 3.0)), mulc(mul(L, mul(L, L)), 2.0))
        out['wp'] = wp
    return out
