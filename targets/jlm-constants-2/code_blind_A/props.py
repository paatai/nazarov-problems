# Consistency of the closed-form bounds printed in Propositions 3 and 4 with the optimized numerical bounds:
#     -(right side of Prop. 4) <= LB(point) <= UB(tail) <= log(right side of Prop. 3)
# and size of the error terms relative to d^3 r^{3a-2}.
import numpy as np
from squeeze_core import rel_logb2, ub, lbd


def psi1(x):  # psi(1+x)
    return (1 + x) * np.log1p(x) - x if x > -1 else 1.0


def endpoints(y):
    """a<b with psi(a)=psi(b)=y (a=0 if y>=1), by bisection in s=x-1."""
    lo, hi = 0.0, 1.0
    while psi1(hi) < y:
        hi *= 2
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if psi1(mid) < y else (lo, mid)
    b = hi
    if y >= 1:
        return -1.0, b
    lo, hi = -1.0, 0.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if psi1(mid) > y else (lo, mid)
    return lo, b


def Zy(y):
    a, b = endpoints(y)
    if b < 1e-2:  # series Z_{1+e} = (2/3)e^3 - (1/3)e^4 + O(e^5): use fine quadrature instead
        t = np.linspace(a, b, 200001)
        f = y - ((1 + t) * np.log1p(t) - t)
        return np.trapezoid(f, t)
    H = lambda s: (1 + s) ** 2 / 2 * np.log1p(s) - (1 + s) ** 2 / 4 if s > -1 else 0.0
    return H(b) - H(a)


def prop3(R, N):
    r, y = np.sqrt(R), psi1((N - R) / R)
    a, b = endpoints(y)
    k0, k1 = int(np.ceil(R * (1 + a))), int(np.floor(R * (1 + b)))
    m = k1 - k0 + 1
    B = 3 * np.log(r)
    main = -(R**2) * Zy(y)
    return np.logaddexp(np.log(3) - np.exp(2 * B) / 2, main + 2 * R * y + m * (2 + 2 * B + 0.5 * np.log(k1 + 1) + np.log(2 * R * y))), main


def prop4(R, N):
    r, y = np.sqrt(R), psi1((N - R) / R)
    a, b = endpoints(y + 20 * np.log(r) / R)
    J = int(np.floor(R * (1 + b))) - max(0, int(np.ceil(R * (1 + a)))) + 1
    return -(R**2 * Zy(y) + 2 * R * y + J * (1 + 0.5 * np.log(N + 1) + np.log(8.0 * J * J)) + 2)


print("entries divided by d^3 r^{3a-2}; target -0.6667")
print("   a     d  sign      r |  -Prop4      LB       UB    log Prop3 |  -r^4 Z")
for al, d, rs in [(1.2, 2.0, [1000, 30000]), (4 / 3, 2.0, [1000, 30000]), (1.5, 2.0, [1000, 6000]), (1.8, 1.0, [100, 700])]:
    for r in rs:
        for sg in (1, -1):
            R, X = r * r, d * r**al
            N = int(np.floor(R + X)) + 1 if sg > 0 else int(np.ceil(R - X)) - 1
            k, lb = rel_logb2(R, int(3 * X + 60 * r))
            nrm = d**3 * r ** (3 * al - 2)
            p4, L, Up, (p3, main) = prop4(R, N), lbd(R, N, k, lb), ub(R, N, lb), prop3(R, N)
            assert p4 <= L <= Up <= p3
            print("%.3f  %.0f   %+d  %6d | %8.3f %8.3f %8.3f %8.3f   | %7.4f" % (al, d, sg, r, p4 / nrm, L / nrm, Up / nrm, p3 / nrm, main / nrm))
print("closed forms alone, for very large r (a=1.2, d=1):")
for e in [6, 10, 15, 20, 30, 40]:
    r = 10.0**e
    R, x = r * r, r ** (1.2 - 2)
    y = x * x / 2 - x**3 / 6
    nrm = r ** (1.6)
    m = 2 * r**1.2
    er3 = 2 * R * y + m * (2 + 6 * np.log(r) + np.log(r) + 0.7 + np.log(2 * R * y))
    J = 2 * np.sqrt(2 * (y + 20 * np.log(r) / R)) * R
    er4 = 2 * R * y + J * (1 + np.log(r) + np.log(8) + 2 * np.log(J)) + 2
    print("   r=1e%-2d : -2/3 - %.4f <= log P / r^{1.6} <= -2/3 + %.4f" % (e, er4 / nrm, er3 / nrm))
