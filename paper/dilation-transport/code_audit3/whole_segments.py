"""Audit 3, Problem 11.3 of version 3: condition (H_T) (whole segments) on the line, for every kappa <= 1.

Part 1  An explicit example for the uniform measure on (0,1), delta = 1/2, in exact rational arithmetic.
Part 2  The construction of the proposition in optional_1.diff for the uniform measure, exact rational arithmetic:
        1 - mu(A) >= (1-eps)(1-mu(C)) and (H_T) at every point of C.
Part 3  The same construction for other densities (floating point): exponential, nu_kappa, two-sided exponential,
        and one density that is not log-concave.
(H_T) at x in C:  |B cap [x,T(x)]| <= delta |T(x)-x|.
Run: python3 whole_segments.py"""
from fractions import Fraction as Q
from math import exp, log, floor, sqrt
import bisect


def comp(J, lo, hi):
    """components of [lo,hi] minus the disjoint open intervals J (sorted)"""
    out, a = [], lo
    for u, v in J:
        out.append((a, u))
        a = v
    out.append((a, hi))
    return [(a, b) for a, b in out if b > a]


def check_uniform(J, B, delta):
    """K=(0,1), mu = Lebesgue measure, C = K minus the union of J, B a union of intervals in K minus C.
    x -> |B cap [x,T(x)]| - delta|T(x)-x| is affine between the points where x or T(x) meets an end point of J or B,
    or T(x) = x; so it suffices to look at these points.  Returns s, |B| and the maximum of this function on C."""
    C = comp(J, Q(0), Q(1))
    s = sum(b - a for a, b in C)
    ends = sorted({e for I in list(J) + list(B) for e in I} | {Q(0), Q(1)})

    def cap(u, v):
        u, v = min(u, v), max(u, v)
        return sum(max(Q(0), min(v, d) - max(u, c)) for c, d in B)
    worst, mass = None, Q(0)
    for a, b in C:
        T = lambda x: (mass + x - a) / s
        pts = {a, b} | {e for e in ends if a <= e <= b}
        pts |= {x for x in (s * e - mass + a for e in ends) if a <= x <= b}
        if s != 1:
            x = (mass - a) / (s - 1)
            if a <= x <= b:
                pts.add(x)
        for x in pts:
            if 0 < x < 1:
                v = cap(x, T(x)) - delta * abs(T(x) - x)
                worst = v if worst is None else max(worst, v)
        mass += b - a
    return s, sum(d - c for c, d in B), worst


print("Part 1.  K=(0,1), Lebesgue measure, delta=1/2, C=(0,2/5] u [1/2,3/5]")
J = [(Q(2, 5), Q(1, 2)), (Q(3, 5), Q(1))]
B = [(Q(2, 5), Q(1, 2)), (Q(3, 5), Q(33, 50)), (Q(43, 50), Q(1))]
s, mB, w = check_uniform(J, B, Q(1, 2))
print("  mu(C) = %s, mu(A) = %s; max over C of |B n [x,T(x)]| - delta|T(x)-x| = %s (must be <= 0)" % (s, 1 - mB, w))
print("  phi_{1,1/2}(mu(C)) = %s > mu(A);  phi_{0,1/2}(mu(C)) = %.6f > mu(A)" % (s / 2 + Q(1, 2), sqrt(s)))
assert w <= 0 and 1 - mB < s / 2 + Q(1, 2) and float(1 - mB) < sqrt(s)
for k in (-1, -2, -3, -5):
    print("  phi_{%d,1/2}(mu(C)) = %.6f" % (k, (float(s)**k / 2 + .5)**(1 / k)))


def parameters(delta, eps):
    e1 = eps / 4
    m = floor(2 / (delta * e1)) + 1
    M = floor((1 - 3 * e1) * m)
    return e1, m, M


print("Part 2.  The construction of the proposition, uniform measure, exact")
for delta, eps in ((Q(1, 2), Q(1, 4)), (Q(1, 10), Q(1, 5)), (Q(9, 10), Q(1, 20))):
    e1, m, M = parameters(delta, eps)
    g = e1 / (8 * m)
    v = [1 - e1 + i * e1 / (2 * m) for i in range(1, m + 1)]
    J = [(x, x + g / m) for x in v]
    s, mB, w = check_uniform(J, J[:M], delta)
    print("  delta=%s eps=%s: m=%d gaps, %d filled, 1-mu(C)=%.2e, (1-mu(A))/(1-mu(C)) = %.4f >= 1-eps = %.4f; max of the excess %.1e"
          % (delta, eps, m, M, float(1 - s), float(mB / (1 - s)), float(1 - eps), float(w)))
    assert w <= 0 and mB >= (1 - eps) * (1 - s)

print("Part 3.  Other densities (floating point; 20 points near each gap and a grid)")


def bisect_inv(F, lo, hi):
    def inv(u):
        a, b = lo, hi
        for _ in range(200):
            c = (a + b) / 2
            if F(c) < u:
                a = c
            else:
                b = c
        return (a + b) / 2
    return inv


def dens3(x):  # c(1+sin(5x)/10) on (0,1): kappa=0 tails, not log-concave (Remark 6.2)
    from math import cos
    return (x - cos(5 * x) / 50 + 1 / 50) / (1 - cos(5.) / 50 + 1 / 50)


laws = {
    "exp(-x) on (0,oo)": (lambda x: 1 - exp(-x), lambda u: -log(1 - u)),
    "exp(x) on (-oo,0)": (lambda x: exp(x), lambda u: log(u)),
    "nu_{1/2}": (lambda x: 1 - (1 - x / 2)**2, lambda u: 2 * (1 - sqrt(1 - u))),
    "reflected nu_{1/2}": (lambda x: (1 + x / 2)**2, lambda u: 2 * (sqrt(u) - 1)),
    "nu_{-1}": (lambda x: 1 - 1 / (1 + x), lambda u: 1 / (1 - u) - 1),
    "reflected nu_{-1}": (lambda x: 1 / (1 - x), lambda u: 1 - 1 / u),
    "exp(-|x|)/2": (lambda x: exp(x) / 2 if x < 0 else 1 - exp(-x) / 2,
                    lambda u: log(2 * u) if u < .5 else -log(2 * (1 - u))),
    "c(1+sin(5x)/10) on (0,1)": (dens3, bisect_inv(dens3, 0., 1.)),
}
for name, (F, Finv) in laws.items():
    for delta in (.5, .1):
        eps = .2
        e1, m, M = parameters(delta, eps)
        g = e1 / (64 * m)
        v = [1 - e1 + i * e1 / (2 * m) for i in range(1, m + 1)]
        J = [(Finv(x), Finv(x + g / m)) for x in v]
        left = [a for a, b in J]
        s = 1 - g

        def T(x):
            return Finv((F(x) - bisect.bisect_left(left, x) * g / m) / s)

        def cap(u, w):
            u, w = min(u, w), max(u, w)
            i = max(bisect.bisect_left(left, u) - 1, 0)
            t = 0.
            while i < M and J[i][0] < w:
                t += max(0., min(w, J[i][1]) - max(u, J[i][0]))
                i += 1
            return t
        worst = -9.
        us = [i / 2000 for i in range(1, 2000)]
        for x in v:
            us += [x - 3 * g * j / 10 for j in range(11)] + [x + g / m + 3 * g * j / 10 for j in range(11)]
        for u in us:
            x = Finv(u)
            i = bisect.bisect_left(left, x) - 1
            if i >= 0 and J[i][0] < x < J[i][1]:
                continue
            y = T(x)
            if y != x:
                worst = max(worst, cap(x, y) / abs(y - x) - delta)
        print("  %-26s delta=%.1f: m=%3d, (1-mu(A))/(1-mu(C)) = %.3f; max of |B n [x,T(x)]|/|T(x)-x| - delta = %.3f"
              % (name, delta, m, M / m, worst))
        assert worst <= 0
print("all assertions hold")
