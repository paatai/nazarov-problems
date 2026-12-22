"""Paper audit 1: all decimal expansions and numerical inequalities of the paper, checked by
comparisons of integers only (no code of the paper is used).

mpmath proposes rational test points with small denominators; every enclosure is then proved
by an exact comparison:
  * u < log A/log B < v  is checked as  B^a < A^N  and  A^M < B^b  for u = a/N, v = b/M;
  * b^x for rational x = a/N is enclosed by an integer N-th root (gmpy2.iroot, exact floor);
  * a zero of an increasing function is enclosed by two test points with certified signs.
"""
from fractions import Fraction as Q
from gmpy2 import mpz, iroot
import mpmath as mp

mp.mp.dps = 40
K = 20                                     # decimal digits kept for b^x
DEL = mp.mpf(10) ** -9


def simplest(lo, hi):
    """A fraction with small denominator in the open interval (lo, hi), 0 < lo < hi."""
    f = int(mp.floor(lo))
    if f + 1 < hi: return Q(f + 1)
    if lo == f: return f + Q(1, int(mp.floor(1 / (hi - f))) + 1)
    return f + 1 / simplest(1 / (hi - f), 1 / (lo - f))


def around(v):
    return simplest(v - 2 * DEL, v - DEL), simplest(v + DEL, v + 2 * DEL)


def ilog(A, B):
    """Enclosure of log A/log B for rationals A, B > 1."""
    A, B = Q(A), Q(B)
    g = lambda x: mp.log(mp.mpf(x.numerator) / x.denominator)
    u, v = around(g(A) / g(B))
    P = lambda x, n: (mpz(x.numerator) ** n, mpz(x.denominator) ** n)

    def cmp(k, n):                         # sign of A^n - B^k
        a, b = P(A, n), P(B, k)
        d = a[0] * b[1] - b[0] * a[1]
        return (d > 0) - (d < 0)
    assert cmp(u.numerator, u.denominator) > 0 > cmp(v.numerator, v.denominator)
    return u, v


def pw(b, x):
    """Enclosure of b^x, b a positive rational, x a rational (any sign)."""
    b, x = Q(b), Q(x)
    if x < 0: b, x = 1 / b, -x
    a, N = x.numerator, x.denominator
    num = mpz(b.numerator) ** a * mpz(10) ** (K * N) // mpz(b.denominator) ** a
    r = int(iroot(num, N)[0])
    return Q(r, 10 ** K), Q(r + 1, 10 ** K)


def root(f, g, x0):
    """Zero of an increasing function: f gives enclosures, g is its mpmath version."""
    u, v = around(mp.findroot(g, x0))
    assert f(u)[1] < 0 < f(v)[0]
    return u, v


def lin(c0, *terms):
    """Interval c0 + sum c_i [l_i, u_i]."""
    lo = hi = Q(c0)
    for c, (l, u) in terms:
        c = Q(c); lo += min(c * l, c * u); hi += max(c * l, c * u)
    return lo, hi


def show(name, iv, digits):
    n = len(digits.split('.')[1]); d = Q(digits)
    ok = d <= iv[0] and iv[1] <= d + Q(1, 10 ** n)
    print(f"{'ok ' if ok else 'BAD'} {name:46s} {digits}...   in [{float(iv[0]):.9f}, {float(iv[1]):.9f}]", flush=True)
    assert ok


l23, l224 = ilog(2, 3), ilog(2, 24)

print('Theorem 1')
show('(a) bound', ilog(Q(3200, 1083), 3), '0.98616'); assert 3200 < 3 * 1083
D = root(lambda x: lin(-1, (Q(361, 800), pw(3, x)), (Q(1, 400), pw(4, x))),
         lambda x: mp.mpf(361) / 800 * 3 ** x + mp.mpf(4) ** x / 400 - 1, 0.7)
show('(a) D(mu)', D, '0.71812'); show('(a) D(mu)+D(mu\')', lin(0, (1, D), (1, l23)), '1.34905')
assert 3 ** 7 * 10 ** 20 < 216 ** 10 and 4 ** 7 * 10 ** 20 < 264 ** 10
assert Q(45125, 10 ** 5) * Q(216, 100) + Q(25, 10 ** 4) * Q(264, 100) < 1 and 2 ** 100 > 3 ** 63
s0 = lin(1, (Q(-1, 2), l23)); show('(c) s_0', s0, '0.68453')
assert 2 ** 3 < 3 ** 2 and s0[0] > Q(2, 3)
assert Q(47, 1000) ** 3 > Q(1, 10 ** 4) and 8 * 10 ** 6 < 2829 ** 2 and 1 - Q(2829, 3000) == Q(57, 1000)
sq = Q(int(iroot(mpz(8) * 10 ** 40, 2)[0]), 10 ** 20)                  # floor of 2 sqrt 2
gap = (1 - (sq + Q(1, 10 ** 20)) / 3, 1 - sq / 3)
lo, hi = simplest(mp.mpf('0.68453'), mp.mpf('0.684535')), simplest(mp.mpf('0.6845354'), mp.mpf('0.68454'))
assert lo < s0[0] and s0[1] < hi
assert pw(Q(152, 10 ** 4), lo)[1] < gap[0] and gap[1] < pw(Q(153, 10 ** 4), hi)[0]
print('ok  (c) the critical c lies in (0.0152, 0.0153)')

print('Theorem 2')


def dec(c, b1, b2, x0):                    # zero of c - b1^(-x) - b2^(-x)
    return root(lambda x: lin(c, (-1, pw(b1, -x)), (-1, pw(b2, -x))),
                lambda x: mp.mpf(c.numerator) / c.denominator - mp.mpf(b1) ** -x - mp.mpf(b2) ** -x, x0)


sg = dec(Q(1), 16, 36, 0.2); show('(b)(i) sigma', sg, '0.21934')
S = lin(0, (2, sg), (1, l224)); show('(b)(i) D(mu)+D(mu\')', S, '0.65679')
l98 = ilog(Q(9, 8), 24); show('(b)(i) log(9/8)/(2 log 24)', lin(0, (Q(1, 2), l98)), '0.01853')
show('(b)(i) bound', lin(0, (1, S), (Q(-1, 2), l98)), '0.63826')
s = dec(Q(1, 2), 16, 36, 0.44); show('(b)(ii) s', s, '0.44121')
show('(b)(ii) alpha', (2 * pw(16, -s[1])[0], 2 * pw(16, -s[0])[1]), '0.58850')
show('(b)(ii) D(mu)+D(mu\')', lin(0, (1, s), (1, l224)), '0.65932')
# alpha(1-alpha) = 4*24^(-2s), so the bound in (b)(ii) is 2s - log(9/2)/(2 log 24)
B = lin(0, (2, s), (Q(-1, 2), ilog(Q(9, 2), 24)))
show('(b)(ii) bound = 2s - log(9/2)/(2 log 24)', B, '0.64579'); assert B[1] < Q(6458, 10 ** 4)
assert Q(2, 4) + Q(2, 6) == Q(5, 6) and 2 ** 4 < 24 and Q(9, 8) < 2      # s_0 < 1/2, s' < 1/4

print('Remark 4.2')
s2 = dec(Q(1, 3), 20, 21, 0.6)
show('s+s\'', lin(0, (1, s2), (1, ilog(9, 420))), '0.95707')
show('bound', lin(0, (2, s2), (-1, ilog(Q(361, 81), 420))), '0.93920')

print('Theorem 8, Remark 7.1')
r2 = int(iroot(mpz(2) * 10 ** 24, 2)[0])   # sqrt 2 in (r2, r2+1)/10^12
L = (ilog(Q(10 ** 12 + r2, 2 * 10 ** 12), 2)[0], ilog(Q(10 ** 12 + r2 + 1, 2 * 10 ** 12), 2)[1])
show('bound for q = 2, lambda = 1/4', lin(Q(1, 2), (Q(-1, 4), L)), '0.43211')
assert 128 < 9 * 16
print('all comparisons certified with integers')
