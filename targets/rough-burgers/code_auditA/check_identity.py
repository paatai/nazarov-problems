"""Hostile audit A: independent checks of the stationary identity for V(x) = (2/pi) log cot(pi x / 2).

Checks (evidence only):
 1. kernel convention: p.v. int_0^1 f(y) cot(pi(x-y)) dy maps cos(2 pi x) -> sin(2 pi x) (symbol -i sgn k);
 2. V^2/2 + Ht V = 1/2 at points including x = 1e-3, 1e-2 (near the singularity), while V^2/2 - Ht V is not constant;
 3. weak stationary form int (V^2/2) phi' = int V Lambda phi for NON-trigonometric phi(x) = exp(cos 2 pi (x - a)),
    with Lambda phi from the exact Bessel series phi = I_0(1) + 2 sum_k I_k(1) cos 2 pi k (x - a);
    no use is made of the Fourier series of V claimed in constructor_A.md.
"""
from mpmath import mp, mpf, quad, log, cot, pi, sin, cos, exp, besseli, nsum, inf

mp.dps = 30
V = lambda x: (2 / pi) * log(cot(pi * x / 2))


def Ht(f, x):
    # p.v. int_0^1 f(y) cot(pi(x-y)) dy = int_0^1 (f(y)-f(x)) cot(pi(x-y)) dy, since p.v. int cot = 0 over a period
    g = lambda y: (f(y) - f(x)) * cot(pi * (x - y))
    return quad(g, [0, x / 2, x, (1 + x) / 2, 1])


print("1. kernel convention: Ht cos(2 pi x) vs sin(2 pi x)")
for x in [mpf("0.1"), mpf("0.37")]:
    print("   x =", x, mp.nstr(Ht(lambda y: cos(2 * pi * y), x), 20), mp.nstr(sin(2 * pi * x), 20))

print("2. pointwise identity")
for x in [mpf("0.001"), mpf("0.01"), mpf("0.1"), mpf("0.3"), mpf("0.5"), mpf("0.77"), mpf("0.999")]:
    h = Ht(V, x)
    print("   x =", mp.nstr(x, 4), " V^2/2+HtV =", mp.nstr(V(x) ** 2 / 2 + h, 22),
          "  V^2/2-HtV =", mp.nstr(V(x) ** 2 / 2 - h, 8))

print("3. weak form with phi = exp(cos 2 pi (x-a))")
for a in [mpf("0.13"), mpf("0.4"), mpf("0.71")]:
    phi_x = lambda x: -2 * pi * sin(2 * pi * (x - a)) * exp(cos(2 * pi * (x - a)))
    # Lambda phi = 2 sum_k I_k(1) (2 pi k) cos 2 pi k (x-a)
    Lphi = lambda x: 2 * nsum(lambda k: besseli(k, 1) * 2 * pi * k * cos(2 * pi * k * (x - a)), [1, inf])
    pts = [mpf(0), mpf("0.25"), mpf("0.5"), mpf("0.75"), mpf(1)]
    lhs = quad(lambda x: V(x) ** 2 / 2 * phi_x(x), pts)
    rhs = quad(lambda x: V(x) * Lphi(x), pts)
    print("   a =", a, " int V^2/2 phi' =", mp.nstr(lhs, 20), " int V Lambda phi =", mp.nstr(rhs, 20),
          " diff =", mp.nstr(lhs - rhs, 3))
    # KNS (79) form for U = -V: int(-U^2/2 phi' - U Lambda phi) should vanish too
    print("      (79) form for U=-V:", mp.nstr(-lhs + rhs, 3))
