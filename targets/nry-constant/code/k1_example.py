"""K1: explicit admissible examples, verified rigorously.

For each example we give the full polygon Omega (no vertical sides, projection [-1, omega]) and Q = Omega_0.
Exact rational arithmetic (fractions) checks: convexity of Q and Omega, no vertical sides of Omega, the
cross-section of Omega at x=0 is E_0 = {0} x [y0, y0+ell], Omega lies in the strip between the two parallel
lines through the endpoints of E_0 (so ell(t) <= ell for all t, i.e. E_0 is a longest vertical chord),
and Omega_{-1} is a single point.  c_a is computed exactly (rational); c_p involves square roots and is
enclosed with arb ball arithmetic (python-flint), which gives a rigorous enclosure of c_p - c_a.
"""
from fractions import Fraction as Fr
from flint import arb, ctx

ctx.prec = 300


def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def strictly_convex_ccw(V):
    n = len(V)
    return all(cross(V[i], V[(i + 1) % n], V[(i + 2) % n]) > 0 for i in range(n))


def area_centroid_x(V):
    n = len(V)
    A2 = Fr(0)
    M = Fr(0)
    for i in range(n):
        (x0, y0), (x1, y1) = V[i], V[(i + 1) % n]
        cr = x0 * y1 - x1 * y0
        A2 += cr
        M += (x0 + x1) * cr
    return A2 / 2, M / (3 * A2)


def perimeter_centroid_x(V):
    """Returns arb enclosures of the perimeter and the x-coordinate of the boundary centroid."""
    n = len(V)
    P = arb(0)
    M = arb(0)
    for i in range(n):
        (x0, y0), (x1, y1) = V[i], V[(i + 1) % n]
        sq = (x1 - x0) ** 2 + (y1 - y0) ** 2
        L = (arb(sq.numerator) / sq.denominator).sqrt()
        xm = (x0 + x1) / 2
        P += L
        M += L * (arb(xm.numerator) / xm.denominator)
    return P, M / P


def chord_at(V, x):
    """Vertical cross-section of the convex polygon V at abscissa x: (ymin, ymax) (exact)."""
    ys = []
    n = len(V)
    for i in range(n):
        (x0, y0), (x1, y1) = V[i], V[(i + 1) % n]
        if x0 == x1 == x:
            ys += [y0, y1]
        elif min(x0, x1) <= x <= max(x0, x1) and x0 != x1:
            ys.append(y0 + (y1 - y0) * (x - x0) / (x1 - x0))
    return min(ys), max(ys)


def verify(name, Q, apex, slope, ell, y0):
    """Q: ccw vertex list of Omega_0 (two consecutive vertices (0,y0),(0,y0+ell) form E_0).
    apex: extra vertex at x = omega > 0 such that Omega = conv(Q, apex) = Q u conv(E_0, apex)."""
    print("=" * 100)
    print(name)
    lo = lambda x: y0 + slope * x
    hi = lambda x: y0 + ell + slope * x
    # Q
    assert strictly_convex_ccw(Q), "Q not strictly convex/ccw"
    assert min(v[0] for v in Q) == -1 and max(v[0] for v in Q) == 0
    assert sum(1 for v in Q if v[0] == -1) == 1, "Q_{-1} must be a single point"
    assert chord_at(Q, Fr(0)) == (y0, y0 + ell)
    assert all(lo(x) <= y <= hi(x) for x, y in Q), "Q not inside the strip"
    # Omega: insert apex between (0,y0) and (0,y0+ell)
    i0 = Q.index((Fr(0), y0))
    assert Q[(i0 + 1) % len(Q)] == (Fr(0), y0 + ell)
    Om = Q[:i0 + 1] + [apex] + Q[i0 + 1:]
    assert strictly_convex_ccw(Om), "Omega not strictly convex"
    assert lo(apex[0]) < apex[1] < hi(apex[0]) and apex[0] > 0
    n = len(Om)
    assert all(Om[i][0] != Om[(i + 1) % n][0] for i in range(n)), "Omega has a vertical side"
    assert chord_at(Om, Fr(0)) == (y0, y0 + ell), "cross-section of Omega at 0 is not E_0"
    assert all(lo(x) <= y <= hi(x) for x, y in Om), "Omega not inside the strip"
    # every vertical chord of Omega has length <= ell (it lies in the strip, whose vertical chords have length ell)
    print("admissibility: Q, Omega strictly convex; Omega has no vertical sides; projection [-1, %s];" % apex[0])
    print("  Omega_{-1} is one point; E_0 = {0} x [%s, %s], ell = %s; Omega in strip y0+%s x <= y <= y0+ell+%s x" % (
        y0, y0 + ell, ell, slope, slope))
    A, ca = area_centroid_x(Q)
    P, cp = perimeter_centroid_x(Q)
    d = cp - (arb(ca.numerator) / ca.denominator)
    print("  vertices of Q:", [(str(x), str(y)) for x, y in Q])
    print("  area A =", A, " c_a =", ca, "=", float(ca))
    print("  c_p in", cp.str(40))
    print("  c_p - c_a in", d.str(40))
    gap12 = d - arb(1) / 12
    print("  c_p - c_a - 1/12 in", gap12.str(20), " certified > 0:", gap12 > 0)
    trap = (2 - arb(3).sqrt()) / 3
    gapT = d - trap
    print("  c_p - c_a - (2-sqrt3)/3 in", gapT.str(20), " certified > 0:", gapT > 0, "; certified < 0:", gapT < 0)
    return d


if __name__ == "__main__":
    # Example 1 (s=1, t=1/5, ell=100, left side replaced by a vertex): integers up to /100
    Q1 = [(Fr(-1), Fr(10)), (Fr(-99, 100), Fr(0)), (Fr(-1, 5), Fr(0)), (Fr(0), Fr(20)), (Fr(0), Fr(120)),
          (Fr(-99, 100), Fr(21))]
    d1 = verify("Example 1 (hexagon, ell = 100)", Q1, apex=(Fr(1), Fr(170)), slope=Fr(100), ell=Fr(100), y0=Fr(20))
    assert d1 > arb(1) / 12
    # Example 2 (s=21/20, t=11/50, ell=1000): beats the unsheared wide-limit value (2-sqrt3)/3
    s, t, ell, dl = Fr(21, 20), Fr(11, 50), Fr(1000), Fr(1, 1000)
    a = 1 - s * (1 - t)
    Q2 = [(Fr(-1), a * ell / 2), (-1 + dl, Fr(0)), (-t, Fr(0)), (Fr(0), s * ell * t), (Fr(0), s * ell * t + ell),
          (-1 + dl, a * ell + s * ell * dl)]
    d2 = verify("Example 2 (hexagon, ell = 1000)", Q2, apex=(Fr(1), s * ell * t + ell / 2 + s * ell), slope=s * ell,
                ell=ell, y0=s * ell * t)
    assert d2 > (2 - arb(3).sqrt()) / 3
    # Example 3: the openness-checker pentagon (has a vertical left side; admissible in the closed class of NOTE.md)
    Q3 = [(Fr(-1), Fr(0)), (Fr(-2, 9), Fr(0)), (Fr(0), Fr(700, 3)), (Fr(0), Fr(3700, 3)), (Fr(-1), Fr(550, 3))]
    A3, ca3 = area_centroid_x(Q3)
    P3, cp3 = perimeter_centroid_x(Q3)
    print("=" * 100)
    print("Example 3 (catalog pentagon, vertical left side): c_p - c_a in", (cp3 - arb(ca3.numerator) / ca3.denominator).str(30))
