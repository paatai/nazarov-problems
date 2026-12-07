"""Numerical sanity checks for the paper
"Non-uniqueness of rough-data solutions of the critical fractal Burgers equation".

Single-threaded; uses only the Python standard library and mpmath. Run:  python3 check_rough_burgers.py
Numbering refers to the compiled paper. Conventions: T = R/Z, Lambda has symbol 2 pi |k|, the conjugate
function Ht has symbol -i sgn k, so that  Ht f(x) = p.v. int_0^1 f(y) cot(pi (x - y)) dy
                                                  = int_0^{1/2} (f(x - s) - f(x + s)) cot(pi s) ds.
V(x) = (2/pi) log cot(pi x / 2) on (0, 1), extended 1-periodically;  q(z) = 1 + (8/pi^2) artanh(sqrt z)^2.
"""
from fractions import Fraction
import math
import random

from mpmath import mp, mpf, mpc, pi, log, cot, tan, atan, sin, cos, exp, sqrt, atanh, cosh, asinh, quad, sign

mp.dps = 30
TOL = mpf(10) ** -18
results = []


def report(name, err, tol=TOL):
    ok = abs(err) <= tol
    results.append(ok)
    print("%-72s err = %.2e  %s" % (name, float(abs(err)), "ok" if ok else "FAIL"))


def V(x):
    x = mpf(x) % 1
    return (2 / pi) * log(cot(pi * x / 2))


def q(z):
    return 1 + (8 / pi ** 2) * atanh(sqrt(z)) ** 2


def Ht(f, x, sing):
    """Conjugate function at x by the symmetric principal-value formula; `sing` lists the points
    s in (0, 1/2) where the integrand has an integrable (logarithmic) singularity."""
    pts = sorted(set([mpf(0)] + [mpf(s) for s in sing if 0 < s < 0.5] + [mpf(1) / 2]))
    return quad(lambda s: (f(x - s) - f(x + s)) * cot(pi * s), pts)


def O(n):
    return sum(Fraction(1, 2 * m + 1) for m in range(n))


print("Lemma 3.1(a): Taylor coefficients of artanh(w)^2 equal O_n/n (exact rational arithmetic, n <= 40)")
N = 40
a = [Fraction(0)] * (2 * N + 2)
for m in range(N + 1):
    a[2 * m + 1] = Fraction(1, 2 * m + 1)
worst = 0
for n in range(1, N + 1):
    c = sum(a[i] * a[2 * n - i] for i in range(2 * n + 1))
    worst = max(worst, abs(c - O(n) / n))
report("  max |coef(w^{2n}) - O_n/n|", mpf(worst), 0)

print("Lemma 3.1(a): (1/2) log(2n+1) <= O_n <= 1 + (1/2) log(2n-1) for n <= 10^5")
s, bad = 0.0, 0
for n in range(1, 100001):
    s += 1.0 / (2 * n - 1)
    if not (0.5 * math.log(2 * n + 1) - 1e-12 <= s <= 1 + 0.5 * math.log(2 * n - 1) + 1e-12):
        bad += 1
report("  number of violations", mpf(bad), 0)

print("Lemma 3.1(b): q(r e^{2 pi i x}) -> 1/2 + V^2/2 + iV as r -> 1 (closed form, principal branches)")
worst = 0
for x in [mpf("0.01"), mpf("0.2"), mpf("0.5"), mpf("0.77"), mpf("0.999")]:
    target = mpf(1) / 2 + V(x) ** 2 / 2 + 1j * V(x)
    val = q((1 - mpf(10) ** -25) * exp(2j * pi * x))
    worst = max(worst, abs(val - target))
report("  max deviation at r = 1 - 1e-25", worst, mpf(10) ** -10)

print("Lemma 3.2: q maps random points of the disc into Omega = {X > 1/2 + Y^2/2}")
random.seed(1)
bad = 0
for _ in range(2000):
    rho, th = math.sqrt(random.random()) * 0.999999, 2 * math.pi * random.random()
    w = q(mpc(rho * math.cos(th), rho * math.sin(th)))
    if not (w.real > mpf(1) / 2 + w.imag ** 2 / 2):
        bad += 1
report("  points outside Omega (of 2000)", mpf(bad), 0)

print("Theorem 3.3(a): bounds (3.1) for V on (0, 1/2]")
bad = 0
for j in range(1, 501):
    x = mpf(j) / 1000
    if not ((2 / pi) * log(sqrt(2) / (pi * x)) <= V(x) <= (2 / pi) * log(2 / (pi * x)) and V(x) >= 0):
        bad += 1
report("  violations at x = j/1000", mpf(bad), 0)

print("Theorem 3.3(b): sine coefficients 2 int_0^1 V(x) sin(2 pi k x) dx = (8/pi^2) O_k / k")
for k in [1, 2, 3, 10, 50]:
    pts = [mpf(j) / (4 * k) for j in range(4 * k + 1)]
    val = 2 * quad(lambda x: V(x) * sin(2 * pi * k * x), pts)
    report("  k = %d" % k, val - (8 / pi ** 2) * mpf(O(k).numerator) / O(k).denominator / k)

print("Theorem 3.3(c): (1/2) V(x)^2 + Ht V(x) = 1/2")
for x in [mpf("0.03"), mpf("0.1"), mpf("0.25"), mpf("0.37"), mpf("0.5"), mpf("0.81")]:
    sing = [x, 1 - x]
    report("  x = %s" % x, V(x) ** 2 / 2 + Ht(V, x, sing) - mpf(1) / 2)

print("Theorem 3.3(c): ||V||_2^2 = 2 int_0^{1/2} V^2 = 1")
report("  ||V||_2^2 - 1", 2 * quad(lambda x: V(x) ** 2, [0, mpf(1) / 4, mpf(1) / 2]) - 1)

print("Theorem 3.3(d): int (V^2/2) phi' = int V Lambda phi for phi = cos(2 pi k x), sin(2 pi k x)")
for k in [1, 2, 5]:
    pts = [mpf(j) / (4 * k) for j in range(4 * k + 1)]
    for name, phi, dphi in [
        ("cos", lambda x: cos(2 * pi * k * x), lambda x: -2 * pi * k * sin(2 * pi * k * x)),
        ("sin", lambda x: sin(2 * pi * k * x), lambda x: 2 * pi * k * cos(2 * pi * k * x)),
    ]:
        lhs = quad(lambda x: V(x) ** 2 / 2 * dphi(x), pts)
        rhs = quad(lambda x: V(x) * 2 * pi * k * phi(x), pts)
        report("  k = %d, %s" % (k, name), lhs - rhs)

print("Remark 4.2(ii): (1/r) int_0^r V >= (2/pi)(log(sqrt2/(pi r)) + 1), so U is not in BMO")
bad = 0
for e in range(1, 12):
    r = mpf(10) ** -e
    if not (quad(V, [0, r]) / r >= (2 / pi) * (log(sqrt(2) / (pi * r)) + 1)):
        bad += 1
report("  violations for r = 10^-1, ..., 10^-11", mpf(bad), 0)

print("Remark 5.1(a): Moebius members u = Im q(I*), I(z) = (z-a)/(1-az), versus V(x') and [JD, eq. (35)]")
for aa in [mpf("0.05"), mpf("0.4"), mpf("0.8")]:
    A = (1 - aa) / (1 + aa)
    worst1 = worst2 = 0
    for x in [mpf("0.013"), mpf("0.1"), mpf("0.27"), mpf("0.44"), mpf("-0.2"), mpf("-0.47")]:
        z = exp(2j * pi * x)
        u = q((1 - mpf(10) ** -25) * (z - aa) / (1 - aa * z)).imag
        xp = atan((1 + aa) / (1 - aa) * tan(pi * x)) / pi
        xi = asinh(tan(pi * x) / A)
        phix = -(1 / pi) * sign(xi) * log((cosh(xi) + 1) / (cosh(xi) - 1))
        worst1 = max(worst1, abs(u - V(xp)))
        worst2 = max(worst2, abs(u + phix))
    report("  a = %s: max |Im q(I*) - V(x')|" % aa, worst1, mpf(10) ** -10)
    report("  a = %s: max |Im q(I*) + phi_x(JD (35), A = (1-a)/(1+a))|" % aa, worst2, mpf(10) ** -10)

print("Theorem 1.4 for a Moebius member: (1/2) u^2 + Ht u = Re q(-a) - 1/2, and int u = 0")
aa = mpf("0.4")
tq = (1 + aa) / (1 - aa)


def u_mob(x):
    x = mpf(x) % 1
    xp = atan(tq * tan(pi * x)) / pi
    return V(xp)


C = q(-aa).real - mpf(1) / 2
for x in [mpf("0.11"), mpf("0.3"), mpf("0.62")]:
    report("  a = 0.4, x = %s" % x, u_mob(x) ** 2 / 2 + Ht(u_mob, x, [x, 1 - x]) - C)
report("  a = 0.4, int u", quad(u_mob, [0, mpf(1) / 4, mpf(1) / 2, mpf(3) / 4, 1]))

print("Remark 6.3: ||K f||^2/||f||^2 for f = e^{2 pi i k x} 1_(0,T)(t), versus the closed form, < 1 and >= 1 - 2/L")
Tt = mpf("0.7")
for k in [1, 2, 3, 10]:
    alpha = 2 * pi * k
    L = alpha * Tt
    num = quad(lambda t: (1 - exp(-alpha * t)) ** 2, [0, Tt])
    ratio = num / Tt
    closed = 1 - 2 * (1 - exp(-L)) / L + (1 - exp(-2 * L)) / (2 * L)
    report("  k = %d: ratio - closed form" % k, ratio - closed)
    ok = (ratio < 1) and (ratio >= 1 - 2 / L)
    report("  k = %d: 1 - 2/L <= ratio < 1 (0 = true)" % k, mpf(0 if ok else 1), 0)

print()
print("all checks passed" if all(results) else "SOME CHECKS FAILED", "(%d checks)" % len(results))
