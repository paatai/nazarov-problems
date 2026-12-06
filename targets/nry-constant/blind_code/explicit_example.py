"""Certified explicit example in the paper's class.

Omega = heptagon with vertices (listed clockwise)
  (-1, 55/6), (-99/100, 55/3), (-2/9, 55/3), (0, -499/100), (1/10, -55),
  (0, -105), (-99/100, -21/20)
-- no vertical sides; Omega_0 = Omega cap {x<=0} is the hexagon obtained by
replacing (1/10,-55) by the vertical side E_0 = {0} x [-105, -499/100].
We certify: convexity of Omega, l(t) < l(0) for t != 0, projection [-1, 1/10],
and c_p - c_a for Omega_0 (ball arithmetic, exact rationals except sqrt).
"""
from fractions import Fraction as Fr
from flint import arb, fmpq, ctx

ctx.prec = 200
Om = [(Fr(-1), Fr(55, 6)), (Fr(-99, 100), Fr(55, 3)), (Fr(-2, 9), Fr(55, 3)),
      (Fr(0), Fr(-499, 100)), (Fr(1, 10), Fr(-55)), (Fr(0), Fr(-105)),
      (Fr(-99, 100), Fr(-21, 20))]


def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


n = len(Om)
crs = [cross(Om[i], Om[(i + 1) % n], Om[(i + 2) % n]) for i in range(n)]
print("strictly convex (all turns same sign):", all(c < 0 for c in crs) or all(c > 0 for c in crs))
print("no vertical sides of Omega:", all(Om[i][0] != Om[(i + 1) % n][0] for i in range(n)))
# Omega_0 polygon (exact), replacing the right apex by E_0
O0 = [Om[0], Om[1], Om[2], Om[3], Om[5], Om[6]]


def section(P, t):
    ys = []
    m = len(P)
    for i in range(m):
        (x0, y0), (x1, y1) = P[i], P[(i + 1) % m]
        if x0 == x1:
            if x0 == t:
                ys += [y0, y1]
            continue
        if min(x0, x1) <= t <= max(x0, x1):
            ys.append(y0 + (y1 - y0) * (t - x0) / (x1 - x0))
    return max(ys) - min(ys)


# l is piecewise linear between vertex abscissae -> check at breakpoints
bps = sorted({p[0] for p in Om})
ls = [(t, section(Om, t)) for t in bps]
print("sections at breakpoints:", [(str(t), str(l)) for t, l in ls])
print("l(0) strictly maximal:", all(l < section(Om, Fr(0)) for t, l in ls if t != 0))


def q(f):
    return arb(fmpq(f.numerator, f.denominator))


L = arb(0); Lx = arb(0); A2 = arb(0); M6 = arb(0)
m = len(O0)
for i in range(m):
    (x0, y0), (x1, y1) = O0[i], O0[(i + 1) % m]
    dx, dy = q(x1 - x0), q(y1 - y0)
    le = (dx * dx + dy * dy).sqrt()
    L += le
    Lx += le * q((x0 + x1) / 2)
    cr = q(x0 * y1 - x1 * y0)
    A2 += cr
    M6 += q(x0 + x1) * cr
F = Lx / L - M6 / (3 * A2)
print("c_p - c_a (Omega_0) =", F.str(20))
print("> 1/12 certified:", F > arb(fmpq(1, 12)), "   1/12 =", arb(fmpq(1, 12)).str(10))
