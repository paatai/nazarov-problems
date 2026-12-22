"""Test of the identity behind the proof of Claim 3 (evidence only).  A g(S) = E g(St), density of t: c_d (1-t^2)^(k-1), k = (d-2)/2.
kappa(S,x) = (c_d/S)(1-x^2/S^2)^(k-1).  N(S;x,y), x<y<S, is defined by
   int_y^S kappa(S,z) N(z;x,y) dz + kappa(S,y) kappa(y,x) = kappa(S,x) kappa(S,y),
and is given by a derivative of order k in s = S^2:  N(sqrt Z)/(2 sqrt Z) = (c_d/Gamma(k)) D^k[(s-Y)^(k-1)(U(s)-U(Y))](Z), U(s) = s^(1/2-k)(s-X)^(k-1).
Checks: the identity, and sup |N| on sigma <= x < y < S <= T."""
import mpmath as mp
mp.mp.dps = 25


def setup(d):
    k = mp.mpf(d - 2) / 2
    c = 1 / mp.quad(lambda t: (1 - t * t) ** (k - 1), [0, .5, 1])
    return k, c


def dU(s, X, k, j):
    """j-th derivative of s^(1/2-k) (s-X)^(k-1), Leibniz"""
    a, b = mp.mpf(1) / 2 - k, k - 1
    return sum(mp.binomial(j, i) * mp.ff(a, i) * s ** (a - i) * mp.ff(b, j - i) * (s - X) ** (b - j + i) for i in range(j + 1))


def dH(s, X, Y, k, q):
    """q-th derivative of (s-Y)^(k-1) (U(s)-U(Y))"""
    b = k - 1
    r = mp.ff(b, q) * (s - Y) ** (b - q) * (dU(s, X, k, 0) - dU(Y, X, k, 0))
    return r + sum(mp.binomial(q, j) * mp.ff(b, q - j) * (s - Y) ** (b - q + j) * dU(s, X, k, j) for j in range(1, q + 1))


def N(d, S, x, y):
    k, c = setup(d)
    X, Y, Z = mp.mpf(x) ** 2, mp.mpf(y) ** 2, mp.mpf(S) ** 2
    p = int(mp.floor(k))
    if k == p:
        val = dH(Z, X, Y, k, p)
    else:                                      # D^k = I^(1/2) D^(p+1), s = Y + (Z-Y) sin^2 a
        f = lambda a: dH(Y + (Z - Y) * mp.sin(a) ** 2, X, Y, k, p + 1) * 2 * mp.sqrt(Z - Y) * mp.sin(a)
        val = mp.quad(f, [0, mp.pi / 2], method='gauss-legendre', maxdegree=4) / mp.gamma(mp.mpf(1) / 2)
    return 2 * S * c / mp.gamma(k) * val


for d in (4, 6, 7, 8, 9, 10):
    k, c = setup(d)
    kap = lambda S, x: c / S * (1 - mp.mpf(x) ** 2 / mp.mpf(S) ** 2) ** (k - 1)
    x, y, S = mp.mpf('0.3'), mp.mpf('0.42'), mp.mpf('0.8')
    lhs = mp.quad(lambda z: kap(S, z) * N(d, z, x, y), [y, S], method='gauss-legendre', maxdegree=3) + kap(S, y) * kap(y, x)
    print(f"d={d}: identity {mp.nstr(lhs, 10)} = {mp.nstr(kap(S, x) * kap(S, y), 10)}", flush=True)
    m = 0
    for S in (.3, .5, .7, .9, .95):
        for y in (.21, .25, .29, .45, .499, .69, .699, .89, .94):
            if y < S:
                for x in (.2, y - .05, y - .001):
                    if .2 <= x < y: m = max(m, abs(N(d, mp.mpf(S), mp.mpf(x), mp.mpf(y))))
    print(f"      sup |N| on the test points (0.2 <= x < y < S <= 0.95): {mp.nstr(m, 5)}", flush=True)
