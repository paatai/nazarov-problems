# Curated by Paata Ivanisvili
# Step 1 of constructor_A.md: H_m(x) = int W_m d(varpi_x), one positive measure for all m.
# Circle: varpi = log|a|^2 dtheta/2pi.  Line: varpi = (1/2pi) log|a|^2 sqrt(4-y^2) dy on (-2,2)
# plus n(y) sqrt(y^2-4) dy outside (n = number of eigenvalues beyond y).
# We compare the coefficient side (exact local terms) with the integral, for A=1 and A=(4-y^2)^{2m}, and A not even,
# for random finite x that DO have eigenvalues outside [-2,2]; also Hoelder (1) and H_0 are tested.
from common_A import *
import random

mp.dps = 40
random.seed(1)


def a_circle(alpha, th):
    z = mpm.expj(th)
    b, a = mpf(0), mpf(1)
    lr = mpf(0)
    for al in reversed(alpha):
        b, a = z * b + al * a, mpm.conj(al) * z * b + a
        lr += mpm.log(1 - abs(al) ** 2)
    return abs(a) ** 2 / mpm.exp(lr)


def circle_integral(alpha, points, n=4000):
    W = weight_circle(points)
    s = mpf(0)
    for k in range(n):
        th = 2 * mpm.pi * (k + mpf(1) / 2) / n
        w = mpm.re(mpm.fsum(c * mpm.expj(j * th) for j, c in W.items()))
        s += w * mpm.log(a_circle(alpha, th))
    return s / n


def jost(x, y):
    """|a|^2 for y in (-2,2) and the Jost-type function a(z) for real y outside, by the exact recursion"""
    js = sorted(x)
    n1, n2 = js[0] // 2 - 2, js[-1] // 2 + 2
    return n1, n2


def log_abs_a2(x, phi):
    n1, n2 = jost(x, None)
    z = mpm.expj(phi)
    y = 2 * mpm.cos(phi)
    u1, u0 = z ** (n2 + 1), z ** n2  # u_{n+1}, u_n
    for n in range(n2, n1, -1):
        p = 1 + mpf(x.get(2 * n, 0)) / 2
        pp = 1 + mpf(x.get(2 * n + 2, 0)) / 2
        q = x.get(2 * n + 1, 0)
        um = ((y - q) * u0 - pp * u1) / p
        u1, u0 = u0, um
    # u_n = a z^n + b z^-n at n1, n1+1
    A = matrix([[z ** n1, z ** (-n1)], [z ** (n1 + 1), z ** (-n1 - 1)]])
    det = A[0, 0] * A[1, 1] - A[0, 1] * A[1, 0]
    a = (u0 * A[1, 1] - A[0, 1] * u1) / det
    return mpm.log(abs(a) ** 2)


def a_real(x, beta):
    """a(z) at z = 1/beta real, |z|<1, E = z+1/z; u_n = a z^n + b z^-n is separated exactly to the left of the support"""
    n1, n2 = jost(x, None)
    z = 1 / beta
    y = z + 1 / z
    u1, u0 = z ** (n2 + 1), z ** n2
    for n in range(n2, n1, -1):
        p = 1 + mpf(x.get(2 * n, 0)) / 2
        pp = 1 + mpf(x.get(2 * n + 2, 0)) / 2
        q = x.get(2 * n + 1, 0)
        um = ((y - q) * u0 - pp * u1) / p
        u1, u0 = u0, um
    # u0 = u_{n1}, u1 = u_{n1+1}
    return (u0 * z ** (-n1 - 1) - z ** (-n1) * u1) / (z ** (-1) - z)


def eigenvalues(x):
    """zeros of a in (-1,0) and (0,1) -> eigenvalues"""
    E = []
    for sg in (1, -1):
        f = lambda s: a_real(x, sg * (1 + s))
        grid = [mpf(10) ** (mpf(-6) + mpf(i) * 7 / 600) for i in range(600)]
        v = [f(s) for s in grid]
        for i in range(599):
            if v[i] * v[i + 1] < 0:
                lo, hi, vlo = grid[i], grid[i + 1], v[i]
                for _ in range(150):  # plain bisection
                    s = (lo + hi) / 2
                    vs = f(s)
                    if vs * vlo > 0:
                        lo, vlo = s, vs
                    else:
                        hi = s
                b = sg * (1 + s)
                E.append(b + 1 / b)
    return E


def Aval(c, y):
    return mpm.polyval(list(reversed(c)), y)


def line_integral(x, Acoef, E):
    f = lambda ph: 4 * mpm.sin(ph) ** 2 * Aval(Acoef, 2 * mpm.cos(ph)) * log_abs_a2(x, ph)
    I = mpm.quad(f, mpm.linspace(0, mpm.pi, 9)) / (2 * mpm.pi)
    G = mpf(0)
    for e in E:
        s = 1 if e > 0 else -1
        G += abs(mpm.quad(lambda t: Aval(Acoef, t) * mpm.sqrt(t * t - 4), [2 * s, e]))
    return I, G


print("CIRCLE: coefficient side, integral, relative difference")
for trial in range(3):
    alpha = [mpc(random.uniform(-1, 1), random.uniform(-1, 1)) * mpf("0.3") for _ in range(12)]
    for N, m, th0 in ((1, 1, 0), (1, 3, 0), (2, 2, 0.3), (3, 2, 1.1)):
        pts = [(mpf(th0) + 2 * mpm.pi * l / N, m) for l in range(N)]
        c = H_circle_full(alpha, weight_circle(pts))
        i = circle_integral(alpha, pts, 400)
        print("  N=%d m=%d" % (N, m), mpm.nstr(c, 15), mpm.nstr(i, 15), mpm.nstr(abs(c - i) / c, 3))
    H0 = -mpm.fsum(mpm.log(1 - abs(a) ** 2) for a in alpha)
    Hs = [H0] + [H_circle_full(alpha, weight_circle([(mpf(0), m)])) for m in range(1, 5)]
    for m in range(2, 5):
        rhs = Hs[m - 1] ** (mpf(m) / (m - 1)) * Hs[0] ** (-mpf(1) / (m - 1))
        print("  Hoelder (1), N=1, m=%d: H_m / rhs = %s" % (m, mpm.nstr(Hs[m] / rhs, 8)))

print("LINE: coefficient side, integral over (-2,2), eigenvalue part, relative difference of the sum")
for trial in range(3):
    amp = mpf("0.6")
    x = {j: amp * mpf(random.uniform(-1, 1)) for j in range(0, 14)}
    if trial == 1:
        x = {j: mpf("0.35") for j in range(0, 14)}  # many attractive sites: eigenvalues beyond 2
    E = eigenvalues(x)
    print(" trial", trial, "eigenvalues outside [-2,2]:", [mpm.nstr(e, 10) for e in E])
    weights = {"1": [1], "(4-y^2)^2": poly_from_roots_pow([4, 0, -1], 2), "(4-y^2)^4": poly_from_roots_pow([4, 0, -1], 4),
               "(4-y^2)^6": poly_from_roots_pow([4, 0, -1], 6), "(2-y)^4": poly_from_roots_pow([2, -1], 4), "(y(4-y^2))^4": poly_from_roots_pow([0, 4, 0, -1], 4)}
    H = {}
    for name, A in weights.items():
        c = H_line_full(x, A)
        H[name] = c
        i, g = line_integral(x, A, E)
        print("   A=%-13s" % name, mpm.nstr(c, 15), mpm.nstr(i, 12), mpm.nstr(g, 12), mpm.nstr(abs(c - i - g) / abs(c), 3))
    H0 = mpm.fsum((mpf(x[j]) ** 2) / 2 for j in x if j % 2 == 1) + mpm.fsum((1 + x[j] / 2) ** 2 - 1 - 2 * mpm.log(1 + x[j] / 2) for j in x if j % 2 == 0)
    print("   H_0 formula:", mpm.nstr(H0, 15), " H_0/|x|_2^2 =", mpm.nstr(H0 / mpm.fsum(v * v for v in x.values()), 6))
    HH = [H["1"], H["(4-y^2)^2"], H["(4-y^2)^4"], H["(4-y^2)^6"]]
    for m in (2, 3):
        rhs = HH[m - 1] ** (mpf(m) / (m - 1)) * HH[0] ** (-mpf(1) / (m - 1))
        print("   Hoelder (1), line, m=%d: H_m / rhs = %s" % (m, mpm.nstr(HH[m] / rhs, 8)))
