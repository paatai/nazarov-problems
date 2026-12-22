# Curated by Paata Ivanisvili
"""Interval arithmetic check (mpmath.iv, outward rounding) of the numerical facts used in the proof of Theorem B (Problem 8 in R^3).
For x in [a,c]:  S(x,r) = 2 sqrt(r)/(sqrt(r+x)+sqrt(r+1)) >= S(c, max(sqrt(3/5), sqrt(3/10) a)),
P(x) = 1+x+x^2+x^3+x^4,  d = 20 S^2 - 0.36 - 14 (S - P/24)^2,  k = (2/3)(x+1/2) + 3.28 ((9/64)(x+1)^2 + (7/64)(x+1-P/6)^2).
Claim: 0.78 d - k > 0 in every row, and k <= 4.96."""
from mpmath import iv, mpf
iv.dps = 30
F = lambda p, q=1: iv.mpf(p)/iv.mpf(q)
P = lambda x: 1 + x + x**2 + x**3 + x**4
S = lambda x, r: 2*iv.sqrt(r)/(iv.sqrt(r + x) + iv.sqrt(r + 1))
up = lambda z: z.b
lo = lambda z: z.a


def imax(*z):
    return max(up(abs(t)) for t in z)


def row(a, c):
    A, C = F(*a), F(*c)
    r1, r2 = iv.sqrt(F(3, 5)), iv.sqrt(F(3, 10))*A
    Sm = max(lo(S(C, r1)), lo(S(C, r2)))
    s = iv.mpf(Sm)
    m = imax(s - P(A)/24, s - P(C)/24)
    d = lo(F(39, 50)*(20*s**2 - F(9, 25) - 14*iv.mpf(m)**2))
    q = imax(C + 1 - P(A)/6, A + 1 - P(C)/6)
    k = up(F(2, 3)*(C + F(1, 2)) + F(82, 25)*(F(9, 64)*(C + 1)**2 + F(7, 64)*iv.mpf(q)**2))
    return Sm, m, q, d, k


if __name__ == '__main__':
    pts = [77, 90, 100, 110, 120, 130, 140, 145, 150, 155, 160, 165, 168, 171]
    print('   a     c     S >=    |S-P/24| <=  |x+1-P/6| <=   0.78 d >=   k <=    difference >=')
    bad, kmax, dmin = 0, 0, 9
    for a, c in zip(pts[:-1], pts[1:]):
        Sm, m, q, d, k = row((a, 100), (c, 100))
        diff = lo(iv.mpf(d) - iv.mpf(k))
        bad += diff <= 0
        kmax, dmin = max(kmax, k), min(dmin, diff)
        print('%.2f  %.2f  %.4f     %.4f       %.4f        %.4f     %.4f     %.4f' % (a/100, c/100, Sm, m, q, d, k, diff))
    print('rows with a nonpositive difference:', bad, '; smallest difference %.4f; largest k %.4f' % (dmin, kmax))
    # scalar facts
    lam = 1/(F(3, 5) + F(7, 5)*(F(2, 5)*F(3, 5)*iv.sqrt(F(3, 5)))/(2*iv.sqrt(iv.mpf(2)) + F(2, 5)*F(3, 5)*iv.sqrt(F(3, 5))))
    print('lambda <=', up(lam), '; sqrt(2 lambda) <=', up(iv.sqrt(2*lam)), '; r <=', up(iv.sqrt(F(3, 5)*lam)))
    c1 = (iv.sqrt(iv.mpf(2)) - iv.sqrt(F(3, 5)))/F(7, 5)
    c0 = iv.sqrt(F(3, 5)) - F(3, 5)*c1
    print('c0 =', c0, ' c1 =', c1, ' 2 - 2(c0+c1) <=', up(2 - 2*(c0 + c1)))
    t = iv.sqrt(iv.mpf(2)) - 1
    print('c_J <=', up(2 + F(8, 3)*t + t*t))
    rm = iv.sqrt(F(3, 5)*lam)
    w1 = iv.sqrt(rm/(rm + 1))
    r0 = iv.sqrt(F(3, 5))
    rem = w1*(F(1, 2) + 1/(iv.sqrt(2*r0) + iv.sqrt(r0 + 1))**2)
    print('remainder constant <=', up(rem), '; 20 * const^2 * 0.0854 <=', up(20*iv.mpf(up(rem))**2*F(854, 10000)))
    print('log(1.6) >=', lo(iv.log(F(8, 5))), '; log(1.6)/0.6 >=', lo(iv.log(F(8, 5))/F(3, 5)), '; 0.0854 * max k <=', up(F(854, 10000)*iv.mpf(kmax)))
    # variance of t: (1-u x)(sqrt2 x-1) with u = (4/3) sqrt(5/12), 1/sqrt2 <= x <= 1 : maximum of a quadratic
    u = F(4, 3)*iv.sqrt(F(5, 12))
    s2 = iv.sqrt(iv.mpf(2))
    print('u =', u, ' max of (1-u x)(sqrt2 x-1) <=', up((s2 + u)**2/(4*u*s2) - 1), ' t_min >=', lo(u/s2 - 1))
