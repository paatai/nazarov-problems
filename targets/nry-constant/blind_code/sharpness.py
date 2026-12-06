"""Certified values of c_p - c_a for explicit polygons Omega_0 (ball arithmetic).

Pentagon P(k,tau,H): vertices (-1,0),(-1,aH),(-tau,aH),(0,aH-k H tau),(0,-kH),
a = 1-k(1-tau)  (left vertical side; tall limit of the extremal family).
Hexagon X(k,tau,H,d): conv{(-1,aH/2)} u (P cap {x>=-1+d}); single leftmost
vertex, so it is Omega_0 of a polygon Omega without vertical sides.
Quadrilateral Q(k,H): a=0 member, conv{(-1,0),(-tau,0),(0,-k H tau),(0,-kH)}.
"""
from flint import arb, ctx, fmpq

ctx.prec = 200


def R(a, b=1):
    return arb(fmpq(a, b))


def functional(V):
    """V: list of vertices (arb pairs) in counterclockwise or clockwise order."""
    n = len(V)
    L = arb(0)
    Lx = arb(0)
    A2 = arb(0)
    Mx6 = arb(0)
    for i in range(n):
        x0, y0 = V[i]
        x1, y1 = V[(i + 1) % n]
        dx = x1 - x0
        dy = y1 - y0
        le = (dx * dx + dy * dy).sqrt()
        L += le
        Lx += le * (x0 + x1) / 2
        cr = x0 * y1 - x1 * y0
        A2 += cr
        Mx6 += (x0 + x1) * cr
    cp = Lx / L
    ca = Mx6 / (3 * A2)
    return cp - ca


def pentagon(k, tau, H):
    a = 1 - k * (1 - tau)
    return [(R(-1), R(0)), (R(0), -k * H), (R(0), a * H - k * H * tau),
            (-tau, a * H), (R(-1), a * H)]


def hexagon(k, tau, H, d):
    a = 1 - k * (1 - tau)
    return [(R(-1), a * H / 2), (-1 + d, -k * H * d), (R(0), -k * H),
            (R(0), a * H - k * H * tau), (-tau, a * H), (-1 + d, a * H)]


def quad(k, H):
    tau = 1 - 1 / k
    return [(R(-1), R(0)), (R(0), -k * H), (R(0), -k * H * tau), (-tau, R(0))]


k, tau = R(21, 20), R(2, 9)
print("a =", (1 - k * (1 - tau)).str(10), " (needs a>=0)")
print("pentagon (k=21/20, tau=2/9):")
for H in [10, 100, 1000, 10**4, 10**5, 10**6]:
    print(f"  H={H:>8}: c_p-c_a =", functional(pentagon(k, tau, R(H))).str(15))
print("hexagon (k=21/20, tau=2/9, d=1/10^6):")
for H in [10, 100, 1000, 10**4, 10**5]:
    v = functional(hexagon(k, tau, R(H), R(1, 10**6)))
    print(f"  H={H:>8}: c_p-c_a =", v.str(15), " >1/12:", v > R(1, 12))
print("hexagon H=1000, d=1/100:", functional(hexagon(k, tau, R(1000), R(1, 100))).str(15))
print("hexagon H=40, d=1/100:", functional(hexagon(k, tau, R(40), R(1, 100))).str(15))
print("quadrilateral (k=9/7, tau=2/9):")
for H in [10, 100, 1000, 10**5]:
    v = functional(quad(R(9, 7), R(H)))
    print(f"  H={H:>8}: c_p-c_a =", v.str(15), " >1/12:", v > R(1, 12))
# optimal irrational parameters (tall-limit value = kappa)
ks, ts = arb("1.050015107362527279784604056518918105319"), arb("0.2228210516304186383938151785709557758452")
for H in [10**3, 10**5, 10**7, 10**9]:
    print(f"opt pentagon H=1e{len(str(H))-1}:", functional(pentagon(ks, ts, arb(H))).str(20))
