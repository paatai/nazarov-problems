# Curated by Paata Ivanisvili
"""Section 21.3: C=c/A < 1.32 for every solution, 90<=n<=247 (and <1.35 for 41..89, <1.39 for 27..40), own subdivision, ball arithmetic.
Covariance position, I=1.  Uses the last display of Section 21.2, the Holder bound for G, the bound for delta_2 with own pairs (xi,lambda)."""
from ivl import *
import sys, time
ctx.prec = 100
half = Fraction(1, 2)


def beta(a, b):
    return (Q(a).lgamma() + Q(b).lgamma() - Q(a + b).lgamma()).exp()


# pairs (xi, lambda): f{lam (y-1)+(1-xi)^2} + {lam+5(1-xi)^2+6 xi(1-xi)}(1-f)/m >= f y^-5 (1-xi y^3)^2 for all y>0, m>=26.
# divide by f: T(y)= lam(y-1)+(1-xi)^2 + mu (y^{-m}-1)/m - y^-5 (1-xi y^3)^2 >= 0, mu as displayed (T(1)=T'(1)=0); (y^-m-1)/m increases with m.
def pair_ok(xi, lam, m, ymax=4):
    x, l = Q(xi), Q(lam)
    mu = l + 5 * (1 - x) ** 2 + 6 * x * (1 - x)

    def T(y):
        return l * (y - 1) + (1 - x) ** 2 + mu * (y ** -m - 1) / m - (1 - x * y ** 3) ** 2 / y ** 5

    def T2(y):   # second derivative
        g = 30 * y ** -7 - 2 * x * 6 * y ** -4 + 0 * y     # (y^-5 -2x y^-2 + x^2 y)'' = 30 y^-7 - 12 x y^-4
        return mu * (m + 1) * y ** (-m - 2) - g
    X = fival(Fraction(97, 100), Fraction(103, 100))
    try:
        # near 1 by convexity, elsewhere directly
        def near(x_):
            return bool(T2(x_) > 0)
        cover(near, Fraction(97, 100), Fraction(103, 100), maxdepth=30)
        cover(lambda y: bool(T(y) > 0), Fraction(103, 100), Fraction(ymax), maxdepth=30)
        # small y: y^-m dominates: check on [0.3,.97]; for y<.3: mu y^-m/m >= 2 y^-5 suffices together with constants
        cover(lambda y: bool(T(y) > 0), Fraction(3, 10), Fraction(97, 100), maxdepth=30)
        y = Q(Fraction(3, 10))
        assert mu * y ** (5 - m) / m > 1 + (l + mu / m) * y ** 5
    except (ArithmeticError, AssertionError):
        return False
    # y>=4: T' = l - x^2 - 4 x y^-3 + 5 y^-6 - mu y^(-m-1) >= l - x^2 - x/16 - mu 4^(-m-1) > 0, so T increases from T(4)>0
    return bool(l - x * x - x / 16 - mu / Q(4) ** (m + 1) > 0)


def pairs(m):
    out = []
    for xi in ("1", ".975", ".95", ".925", ".9", ".875", ".85", ".825", ".8", ".775", ".75", ".7", ".65", ".6"):
        lo_, hi_ = 0, 2000       # lambda in hundredths
        while hi_ - lo_ > 1:
            mid = (lo_ + hi_) // 2
            if pair_ok(xi, Fraction(mid, 100), m):
                hi_ = mid
            else:
                lo_ = mid
        if hi_ < 2000:
            out.append((Fraction(xi), Fraction(hi_, 100)))
    return out


def aratio(n):          # kappa_n/(2 kappa_{n-1})
    return arb.pi().sqrt() / 2 * (Q(Fraction(n + 1, 2)).lgamma() - Q(Fraction(n, 2) + 1).lgamma()).exp()


def L0(n, k):           # k ball/number in (0,1]:  I_0,I_2 closed forms
    m = n - 1
    e = (1 - k) ** n
    I0 = (1 - e) / (n * k)
    # int v^2 (1-kv)^m = [2 - (1-k)^n (2+2nk+n(n+1)k^2)]/(k^3 n(n+1)(n+2))
    I2 = (2 - e * (2 + 2 * n * k + n * (n + 1) * k * k)) / (k ** 3 * n * (n + 1) * (n + 2))
    return (I0 / ((n + 2) * I2)).sqrt(), I0


def remainder(n, P, cells=1500):
    """upper bound of ( E t^4 q^{-3P} L(q)^P )^{1/P}, q=sqrt(1-t^2), t=|<theta,theta'>| for the uniform law (L(q)^P kept inside the integral)"""
    e = Fraction(n - 3) - 3 * P; s = arb(0); q1 = arb(1)
    assert e > 0
    for i in range(cells):
        a, b = Fraction(i, cells), Fraction(i + 1, cells)
        q2 = Q(1 - b * b).sqrt() if b < 1 else arb(0)
        q = q2.union(q1)
        Lq = ((n - Q("4.5")) * (q ** 3 + 2 * q * q) + (n - 4) * (2 * q + 1)) / (1 + q) ** 2
        s += Q(b) ** 4 * q1 ** Q(e) * arb(Lq.upper()) ** Q(P)
        q1 = q2
    return (2 * s / cells / beta(half, Fraction(n - 1, 2))) ** Q(1 / P)


def check(n, Cmin, prs, nk=30, ns=8, depth=0):
    m = n - 1
    a0 = aratio(n)
    an = Q(Fraction(n, 2)) * (arb.pi() * (n + 2)).log() - Q(Fraction(n, 2) + 1).lgamma() - Q("1.2296") * n
    Sn = (an / m).exp()
    gam = beta(half, Fraction(n - 1, 2)) / beta(half, Fraction(n - 2, 2))
    P = Fraction(n + 4, 5)
    LB = (Q(Fraction(3 * n, 2) - Fraction(51, 8)) * (beta(Fraction(5, 2), (n - 1 - 3 * P) / 2) / beta(half, Fraction(n - 1, 2))) ** Q(1 / P)) if n >= 90 else remainder(n, P)
    # k with C=a0/I0(k): start below Cmin, end where L0>=1
    klo = Fraction(1, 1000)
    while not (a0 / L0(n, Q(klo + Fraction(1, 1000)))[1] > Q(Cmin)):
        klo += Fraction(1, 1000)
    khi = klo
    while not L0(n, Q(khi))[0] > 1:
        khi += Fraction(1, 200)
    boxes = 0
    stack = []
    Smax = Fraction(float(Sn.upper())).limit_denominator(10 ** 6) + Fraction(1, 10 ** 5)
    for i in range(nk):
        for j in range(ns):
            stack.append((klo + (khi - klo) * i / nk, klo + (khi - klo) * (i + 1) / nk, 1 + (Smax - 1) * j / ns, 1 + (Smax - 1) * (j + 1) / ns, Fraction(0), Fraction(1), 0))
    while stack:
        k0, k1, u, v, a_, b_, d = stack.pop()
        # A in [1+(u-1)*a_, 1+(v-1)*b_]  (all A in [1,s])
        Al, Ah = 1 + (u - 1) * a_, 1 + (v - 1) * b_
        l0, I00 = L0(n, Q(k0))
        C = a0 / I00                      # lower end of C on the box (C increases with k)
        C = C if C > Q(Cmin) else Q(Cmin)
        r = Q(u) * l0
        good = False
        if r >= 1:
            good = True
        else:
            As4 = Q(Ah * v ** 4)
            X = min([Q(l * (Ah - 1) + (1 - x) ** 2) for x, l in prs], key=lambda z: float(z))
            if n >= 27:                                   # xi=1 with the constant .476 (sec20_21_scalars.py)
                X2 = Q("0.476") * Q(Ah * (v * v - 1)); X = X2 if X2 < X else X
            dl2 = 8 * (n + 4) * As4 / (Q(n) * (n + 2) ** 2) * X
            D4 = 6 * (n + 1) * As4 / (Q(n) * (n + 2) * (n + 3))
            G = gam * (-1 + Q(Fraction(2 * n - 9, 2)) * (1 / Q(n) + dl2) + D4 ** Q(1 - 1 / P) * LB)
            Vz = Q(n) * (n + 2) * dl2 / (2 * m * m) + G / (4 * (n + 2))
            Amin = Q(u) ** n / Sn ** m          # entropy bound: n log s - log A <= m log S_n
            if Amin > Q(Ah):
                boxes += 1
                continue
            c = C * (Amin if Amin > Q(Al) else Q(Al))
            # <grad x.grad z>-<(x-<x>)(z-1)> has the multipliers l_j-1>=0, so 1<=<x><=(1+Vz)/c+sqrt((1/r^2-1) G)  (last display of Section 21.2)
            good = bool((1 + Vz) / c + ((1 / r ** 2 - 1) * G).sqrt() < 1)
        if good:
            boxes += 1
            continue
        if d > 24:
            return None
        w = [float(k1 - k0) * n / 4, float(v - u) * 4, float((v - 1) * (b_ - a_)) * 3]
        q = w.index(max(w))
        if q == 0:
            mid = (k0 + k1) / 2; stack += [(k0, mid, u, v, a_, b_, d + 1), (mid, k1, u, v, a_, b_, d + 1)]
        elif q == 1:
            mid = (u + v) / 2; stack += [(k0, k1, u, mid, a_, b_, d + 1), (k0, k1, mid, v, a_, b_, d + 1)]
        else:
            mid = (a_ + b_) / 2; stack += [(k0, k1, u, v, a_, mid, d + 1), (k0, k1, u, v, mid, b_, d + 1)]
        if len(stack) > 200000:
            return None
    return boxes


if __name__ == "__main__":
    t0 = time.time()
    rng_ = [int(x) for x in sys.argv[1:3]] or [90, 247]
    Cmin = Fraction(sys.argv[3]) if len(sys.argv) > 3 else Fraction(132, 100)
    m0 = max(26, rng_[0] - 1)                      # (y^-m-1)/m increases with m, so pairs for m0 serve for all m>=m0
    prs = pairs(m0)
    print("pairs (xi,lambda) valid for m>=%d:" % m0, [(float(a), float(b)) for a, b in prs])
    tot = 0
    for n in range(rng_[0], rng_[1] + 1):
        b = check(n, Cmin, prs)
        if b is None:
            print("n=%d: NOT proved" % n); continue
        tot += b
    print("C<%s for n=%d..%d, boxes %d, time %.0fs" % (float(Cmin), rng_[0], rng_[1], tot, time.time() - t0))
