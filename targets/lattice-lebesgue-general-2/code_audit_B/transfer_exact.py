"""Curated by Paata Ivanisvili
Audit of N223, part 3, Theorem B1: the identity (2.1) and the choice of x_0, in exact rational arithmetic.
W = Koch snowflake polygon (4 generations, dimension-like boundary) with a rational affine position; T = a generic real matrix, rounded to rationals.
For random b (all translates!) and random b'': x_0 is the lattice point next to b - A b''; the sets {m : x_0 + A m in N W + b} and Z^2 cap (lam T W + b'')
are compared by an exact point-in-polygon test.  Printed: how often they are equal, and the expected number of m with (m-b'')/lam in the C_5/H-neighbourhood."""
from fractions import Fraction as Fr
import random, math
random.seed(5)


def koch(g):
    P = [(Fr(0), Fr(0)), (Fr(1), Fr(0)), (Fr(1, 2), Fr(866, 1000))]; P = P[::-1]
    for _ in range(g):
        Q = []
        for i, a in enumerate(P):
            b = P[(i + 1) % len(P)]; d = ((b[0] - a[0]) / 3, (b[1] - a[1]) / 3); u = (a[0] + d[0], a[1] + d[1]); w = (a[0] + 2 * d[0], a[1] + 2 * d[1])
            h = Fr(866, 1000); t = ((u[0] + w[0]) / 2 - h * d[1], (u[1] + w[1]) / 2 + h * d[0]); Q += [a, u, t, w]
        P = Q
    return P


def inside(P, x, y):                                                         # exact crossing test for the open polygon (points on the boundary: False)
    c = False; n = len(P)
    for i in range(n):
        (x1, y1), (x2, y2) = P[i], P[(i + 1) % n]
        if (y1 > y) != (y2 > y):
            s = x1 + (y - y1) * (x2 - x1) / (y2 - y1)
            if s == x: return False
            c ^= s > x
    return c


W = koch(3); area = abs(sum(W[i][0] * W[(i + 1) % len(W)][1] - W[(i + 1) % len(W)][0] * W[i][1] for i in range(len(W)))) / 2
T = ((Fr(1307, 1000), Fr(-611, 1000)), (Fr(423, 1000), Fr(941, 1000))); det = T[0][0] * T[1][1] - T[0][1] * T[1][0]
Ti = ((T[1][1] / det, -T[0][1] / det), (-T[1][0] / det, T[0][0] / det)); V = [(T[0][0] * x + T[0][1] * y, T[1][0] * x + T[1][1] * y) for x, y in W]
print(f'snowflake with {len(W)} edges, area {float(area):.4f}, |det T| = {float(det):.3f}')
for e, kap in ((8, .15), (12, .12), (16, .1)):
    N = Fr(10) ** e + Fr(1, 3); H = int(float(N) ** (1 - kap)); lam = N / H; A = [[round(H * Ti[i][j]) for j in range(2)] for i in range(2)]; eq = pts = 0; trials = 12; worst = 0
    for _ in range(trials):
        b = [Fr(random.getrandbits(80), 2 ** 70) for _ in range(2)]; b2 = [Fr(random.getrandbits(60), 2 ** 60) for _ in range(2)]
        x0 = [round(b[i] - A[i][0] * b2[0] - A[i][1] * b2[1]) for i in range(2)]; r = int(2.2 * float(lam)) + 2; diff = 0
        for m1 in range(-r, r + 1):
            for m2 in range(-r, r + 1):
                p = [(x0[i] + A[i][0] * m1 + A[i][1] * m2 - b[i]) / N for i in range(2)]; q = ((m1 - b2[0]) / lam, (m2 - b2[1]) / lam)
                u, v = inside(W, *p), inside(V, *q); diff += u != v; pts += v
        eq += diff == 0; worst = max(worst, diff)
    print(f'N = 1e{e}, H = {H}, lam = {float(lam):.2f}: equal for {eq} of {trials} pairs (b, b2); largest difference {worst}; mean number of points {pts/trials:.1f}, lam^2 |V| = {float(lam**2*area*det):.1f}', flush=True)
