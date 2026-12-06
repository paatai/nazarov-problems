"""Section 7 and Section 6.3: exact verification of the explicit hexagon Q1 (admissibility of the heptagon
Omega = Q1 + apex, exact area centroid, rigorous enclosure of the boundary centroid), the hand check, and
certified values of the near-extremal hexagons.  Exact rational arithmetic only.  Usage: python3 example.py
"""
from fractions import Fraction as Fr
from math import isqrt

K = 200  # square roots are enclosed with absolute error below 2^-200 (relative to the scaled integer)


def cross(o, a, b):
    return (a[0] - o[0])*(b[1] - o[1]) - (a[1] - o[1])*(b[0] - o[0])


def is_strictly_convex_ccw(V):
    n = len(V)
    return all(cross(V[i], V[(i + 1) % n], V[(i + 2) % n]) > 0 for i in range(n))


def chord(V, x0):
    ys = []
    n = len(V)
    for i in range(n):
        (x1, y1), (x2, y2) = V[i], V[(i + 1) % n]
        if x1 == x2 == x0:
            ys += [y1, y2]
        elif min(x1, x2) <= x0 <= max(x1, x2) and x1 != x2:
            ys.append(y1 + (y2 - y1)*(x0 - x1)/(x2 - x1))
    return (min(ys), max(ys)) if ys else None


def clip_left(V, x0=0):  # Sutherland-Hodgman clipping of a convex polygon to {x <= x0}
    out, n = [], len(V)
    for i in range(n):
        p, q = V[i], V[(i + 1) % n]
        if p[0] <= x0:
            out.append(p)
        if (p[0] - x0)*(q[0] - x0) < 0:
            out.append((Fr(x0), p[1] + (q[1] - p[1])*(x0 - p[0])/(q[0] - p[0])))
    return out


def sqrt_iv(r):  # [lo, hi] containing sqrt(r) for a rational r >= 0
    N = r.numerator*r.denominator
    a = isqrt(N << (2*K))
    return Fr(a, r.denominator << K), Fr(a + 1, r.denominator << K)


def values(V):
    """exact area A, exact c_a, and a rigorous enclosure [lo, hi] of c_p for the polygon V (ccw)."""
    n = len(V)
    A2 = sum(cross((0, 0), V[i], V[(i + 1) % n]) for i in range(n))
    Mx = sum((V[i][0] + V[(i + 1) % n][0])*cross((0, 0), V[i], V[(i + 1) % n]) for i in range(n))
    A, ca = A2/2, Mx/(3*A2)
    nlo = nhi = dlo = dhi = Fr(0)
    for i in range(n):
        (x1, y1), (x2, y2) = V[i], V[(i + 1) % n]
        lo, hi = sqrt_iv((x2 - x1)**2 + (y2 - y1)**2)
        xm = (x1 + x2)/2
        nlo += min(lo*xm, hi*xm)
        nhi += max(lo*xm, hi*xm)
        dlo, dhi = dlo + lo, dhi + hi
    q = [nlo/dlo, nlo/dhi, nhi/dlo, nhi/dhi]
    return A, ca, (min(q), max(q))


def dec(x, d=30):
    sgn = '-' if x < 0 else ''
    x = abs(x)
    ip = x.numerator//x.denominator
    fp = (x - ip)*10**d
    return '%s%d.%0*d' % (sgn, ip, d, fp.numerator//fp.denominator)


def check_admissible(Om, E, slope):
    """Omega: ccw vertices.  E = (y_lo, y_hi): the chord at x = 0.  slope: common slope of the support lines."""
    xs = [v[0] for v in Om]
    n = len(Om)
    assert is_strictly_convex_ccw(Om)
    assert all(Om[i][0] != Om[(i + 1) % n][0] for i in range(n))          # no vertical side
    assert min(xs) == -1 and xs.count(-1) == 1 and max(xs) > 0             # projection [-1, omega], one leftmost point
    assert chord(Om, 0) == E
    ell = E[1] - E[0]
    assert all(chord(Om, x)[1] - chord(Om, x)[0] <= ell for x in xs)      # chord length is concave, piecewise linear
    assert all(E[0] + slope*x <= y <= E[1] + slope*x for x, y in Om)       # parallel support lines through E's ends
    return clip_left(Om)


F = Fr
# ---- the hexagon Q1 and the heptagon Omega (Section 7) ----
Q1 = [(F(-1), F(10)), (F(-99, 100), F(0)), (F(-1, 5), F(0)), (F(0), F(20)), (F(0), F(120)), (F(-99, 100), F(21))]
Om = [(F(-1), F(10)), (F(-99, 100), F(0)), (F(-1, 5), F(0)), (F(0), F(20)), (F(1), F(170)), (F(0), F(120)),
      (F(-99, 100), F(21))]
left = check_admissible(Om, (F(20), F(120)), F(100))
assert set(left) == set(Q1) and is_strictly_convex_ccw(Q1)
A, ca, (lo, hi) = values(Q1)
print('Q1: A =', A, ' c_a =', ca, ' c_p in [%s, %s]' % (dec(lo), dec(hi)))
print('    c_p - c_a in [%s, %s]' % (dec(lo - ca, 35), dec(hi - ca, 35)))
assert lo - ca > F(1, 12) + F(54, 10000)
print('    certified: c_p - c_a > 1/12 + 0.0054')

# hand check with three-digit-style bounds of the square roots (Section 7)
r10001 = (F(100004999, 10**6), F(100005, 10**3))
r1000001 = (F(10000004999, 10**7), F(10000005, 10**4))
r1210001 = (F(1100000454, 10**6), F(1100000455, 10**6))
for (a, b), N in ((r10001, 10001), (r1000001, 1000001), (r1210001, 1210001)):
    assert a*a < N < b*b
Lb = [(r1000001[0]/100, r1000001[1]/100), (F(79, 100), F(79, 100)), (r10001[0]/5, r10001[1]/5), (F(100), F(100)),
      (99*r10001[0]/100, 99*r10001[1]/100), (r1210001[0]/100, r1210001[1]/100)]
xm = [F(-199, 200), F(-119, 200), F(-1, 10), F(0), F(-99, 200), F(-199, 200)]
cp_hand = sum(L[1]*x for L, x in zip(Lb, xm))/sum(L[0] for L in Lb)
print('    hand check: c_p >=', cp_hand, '=', dec(cp_hand, 12), '; c_p - c_a - 1/12 >=', dec(cp_hand - ca - F(1, 12), 10))
assert cp_hand - ca > F(1, 12)

# variant with a unique longest chord: (-1/5, 0) -> (-1/5, 1/10); feasible slopes [199/2, 100]
Q1b = [Q1[0], Q1[1], (F(-1, 5), F(1, 10))] + Q1[3:]
Omb = [Om[0], Om[1], (F(-1, 5), F(1, 10))] + Om[3:]
left = check_admissible(Omb, (F(20), F(120)), F(100))
assert set(left) == set(Q1b)
assert all(chord(Omb, x)[1] - chord(Omb, x)[0] < 100 for x in (F(-1, 5), F(-1, 10), F(-1, 1000)))
A, ca, (lo, hi) = values(Q1b)
print('Q1 variant (unique longest chord): c_p - c_a in [%s, %s]' % (dec(lo - ca), dec(hi - ca)))
assert lo - ca > F(1, 12)


# ---- near-extremal hexagons H(l, delta) of Section 6.3 with delta = 1/l, and pentagons P_l ----
def p6(x): return x**6 + 2*x**5 + 8*x**4 + 6*x**3 + 7*x**2 + 16*x - 4


tl, th = F(0), F(1)
for _ in range(120):
    m = (tl + th)/2
    tl, th = (m, th) if p6(m) < 0 else (tl, m)
ts = tl
ss = (ts**5 - 3*ts**4 + 5*ts**3 - 19*ts**2 + 48*ts + 28)/36
kap = (2*ts**5 + 3*ts**4 + 2*ts**3 + ts**2 + 6*ts + 4)/60  # differs from kappa by less than 1e-35
a = 1 - ss*(1 - ts)
for e in (2, 3, 4, 6, 8):
    l = F(10)**e
    d = 1/l
    Hx = [(F(-1), a*l/2), (-1 + d, F(0)), (-ts, F(0)), (F(0), ss*l*ts), (F(0), ss*l*ts + l), (-1 + d, a*l + ss*l*d)]
    apex = (F(1), ss*l*ts + l/2 + ss*l)
    Omx = Hx[:4] + [apex] + Hx[4:]
    left = check_admissible(Omx, (ss*l*ts, ss*l*ts + l), ss*l)
    assert set(left) == set(Hx)
    A, ca, (lo, hi) = values(Hx)
    Px = [(F(-1), F(0)), (-ts, F(0)), (F(0), ss*l*ts), (F(0), ss*l*ts + l), (F(-1), a*l)]
    A2, ca2, (lo2, hi2) = values(Px)
    print('l = 1e%d: hexagon kappa - (c_p - c_a) = %.6e (times l: %.5f);  pentagon: %.6e (times l: %.5f)'
          % (e, float(kap - (lo - ca)), float((kap - (lo - ca))*l), float(kap - (lo2 - ca2)),
             float((kap - (lo2 - ca2))*l)))
    assert lo - ca < kap and hi - ca < kap
