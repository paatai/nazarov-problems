"""Audit 3, Problem 11.3 of version 3: condition (H_T) (whole segments) on the line, for every kappa <= 1.
(H_T) at x in C:  |B n [x,T(x)]| <= delta |T(x)-x|,  B = K minus A,  T = increasing map from mu_C to mu.

Part 1  An explicit example with two gaps: uniform measure on (0,1), delta = 1/2, exact rational arithmetic.
Part 2  The construction of the proposition in optional_1.diff for the uniform measure, exact rational arithmetic:
        mu(C) = s and mu(A) <= max(s,1-delta) + 5 eps', and (H_T) holds at every point of C.
Part 3  The same construction for other densities (floating point).
Part 4  One gap: K=(-c_kappa,0), mu = reflection of nu_kappa (distribution function (1+kappa x)^{1/kappa}), C=[x_0,0),
        mu(C)=1-m, kappa<1.  With ell(t)=(1-t^kappa)/kappa and e(t)=((1+(1-m)t)^kappa-1)/kappa the supremum of mu(B)/m under
        (H_T) is delta + int_0^1 min{(1-delta) ell, delta e} (1-kappa) t^{-kappa} dt, while (1-phi(1-m))/m -> delta.
Run: python3 whole_segments.py"""
from fractions import Fraction as Q
from math import exp, log, sqrt, ceil, cos
import bisect
import numpy as np


# ------------------------------------------------------------------ Part 1
def comp(J, lo, hi):
    out, a = [], lo
    for u, v in J:
        out.append((a, u))
        a = v
    out.append((a, hi))
    return [(a, b) for a, b in out if b > a]


def check_uniform(J, B, delta):
    """K=(0,1), Lebesgue measure, C = K minus the open intervals J, B a union of intervals in K minus C.
    x -> |B n [x,T(x)]| - delta|T(x)-x| is affine between the points where x or T(x) is an end point of J or B, or
    T(x) = x; so it suffices to look at these points.  Returns mu(C), |B| and the maximum of this function on C."""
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
        x = (mass - a) / (s - 1)
        if a <= x <= b:
            pts.add(x)
        for x in pts:
            if 0 < x < 1:
                v = cap(x, T(x)) - delta * abs(T(x) - x)
                worst = v if worst is None else max(worst, v)
        mass += b - a
    return s, sum(d - c for c, d in B), worst


print("Part 1.  K=(0,1), Lebesgue measure, delta=1/2, C=(0,2/5] u [1/2,3/5], B=(2/5,1/2) u (3/5,33/50) u (43/50,1)")
J = [(Q(2, 5), Q(1, 2)), (Q(3, 5), Q(1))]
B = [(Q(2, 5), Q(1, 2)), (Q(3, 5), Q(33, 50)), (Q(43, 50), Q(1))]
s, mB, w = check_uniform(J, B, Q(1, 2))
print("  mu(C) = %s, mu(A) = %s; max over C of |B n [x,T(x)]| - delta|T(x)-x| = %s (must be <= 0)" % (s, 1 - mB, w))
print("  phi_{1,1/2}(mu(C)) = %s > mu(A);  phi_{0,1/2}(mu(C)) = %.6f > mu(A)" % (s / 2 + Q(1, 2), sqrt(s)))
assert w <= 0 and 1 - mB < s / 2 + Q(1, 2) and float(1 - mB) < sqrt(s)


# ------------------------------------------------------------------ the construction, in the coordinate v = F(x)
def construction(s, delta, e1, tau, n):
    """cells (j/n,(j+1)/n); the gap of cell j is its right part, of mass theta_j/n; B takes the left part, of mass
    (1-e1)*min(1-s,delta)/n, of every gap of the cells in (2*e1, 1-2*e1)"""
    k = e1 * n
    assert k == int(k) and 0 < tau < min(s, 1 - s) and tau <= s / 4
    k = int(k)
    beta1 = (1 - e1) * min(1 - s, delta)
    theta = [1 - s - tau if k <= j < 2 * k else 1 - s + tau if n - 2 * k <= j < n - k else 1 - s for j in range(n)]
    gaps = [((j + 1 - theta[j]) / n, Q(j + 1, n)) for j in range(n)]
    B = [(gaps[j][0], gaps[j][0] + beta1 / n) for j in range(2 * k, n - 2 * k)]
    return theta, gaps, B


def points(s, theta, gaps, B, n):
    """all pairs (v, F(T(x))), v = F(x), x in C, at which one of the two is an end point of a gap or of B"""
    ends = sorted({e for I in gaps + B for e in I} | {Q(0)})
    out, mass = [], Q(0)
    for j in range(n):
        a, b = Q(j, n), gaps[j][0]
        lo, hi = mass / s, (mass + b - a) / s
        i = bisect.bisect_left(ends, lo)
        vs = [a, b]
        while i < len(ends) and ends[i] <= hi:
            vs.append(a + s * ends[i] - mass)
            i += 1
        out += [(v, (mass + v - a) / s) for v in vs]
        mass += b - a
    assert mass == s
    return out


print("Part 2.  The construction of the proposition, uniform measure, exact rational arithmetic")
for s, delta, e1, tau in ((Q(1, 2), Q(1, 2), Q(1, 20), Q(1, 8)), (Q(9, 10), Q(1, 5), Q(1, 20), Q(1, 20)),
                          (Q(1, 4), Q(1, 2), Q(1, 40), Q(1, 16)), (Q(3, 5), Q(9, 10), Q(1, 100), Q(3, 20))):
    d0 = tau * e1 / s
    n = ceil(4 * (1 - e1) / (e1 * d0) / 200) * 200
    theta, gaps, B = construction(s, delta, e1, tau, n)
    left = [a for a, b in B]
    beta1 = B[0][1] - B[0][0]

    def G(v):                                   # |B n (0,v)|
        i = bisect.bisect_right(left, v)
        return i * beta1 - (max(Q(0), B[i - 1][1] - v) if i else 0)
    worst = max(G(t) - G(v) - delta * (t - v) for v, t in points(s, theta, gaps, B, n))
    mA = 1 - len(B) * beta1
    k1, k0 = delta * s + 1 - delta, float(s)**float(delta)
    print("  s=mu(C)=%s, delta=%s, eps'=%s, n=%d: mu(A) = %.4f (max(s,1-delta) = %.4f, phi_1(s) = %.4f, phi_0(s) = %.4f); "
          "max of |B n [x,T(x)]| - delta|T(x)-x| over C = %.1e" % (s, delta, e1, n, float(mA), float(max(s, 1 - delta)), float(k1), k0, float(worst)))
    assert worst <= 0 and mA <= max(s, 1 - delta) + 5 * e1

print("Part 3.  Other densities (floating point)")


def tab_inv(F):                                 # inverse of an increasing function on [0,1] by bisection (vectorized)
    def inv(u):
        a, b = np.zeros_like(u), np.ones_like(u)
        for _ in range(60):
            c = (a + b) / 2
            t = F(c) < u
            a, b = np.where(t, c, a), np.where(t, b, c)
        return (a + b) / 2
    return inv


Z3 = 1 - cos(5.) / 50 + 1 / 50
laws = {
    "exp(-x) on (0,oo)": lambda u: -np.log1p(-u),
    "exp(x) on (-oo,0)": lambda u: np.log(u),
    "nu_{1/2}": lambda u: 2 * (1 - np.sqrt(1 - u)),
    "reflected nu_{1/2}": lambda u: 2 * (np.sqrt(u) - 1),
    "nu_{-1}": lambda u: 1 / (1 - u) - 1,
    "exp(-|x|)/2": lambda u: np.where(u < .5, np.log(2 * u), -np.log(2 * (1 - u))),
    "c(1+sin(5x)/10) on (0,1)": tab_inv(lambda x: (x - np.cos(5 * x) / 50 + 1 / 50) / Z3),
}
for s, delta in ((.7, .5), (.4, .5)):
    e1, tau = .05, min(s, 1 - s) * .02
    d0 = tau * e1 / s
    n = ceil(20 * (1 - e1) / (e1 * d0) / 20) * 20
    k = n // 20
    beta1 = (1 - e1) * min(1 - s, delta)
    th = np.full(n, 1 - s)
    th[k:2 * k] -= tau
    th[n - 2 * k:n - k] += tau
    jj = np.arange(n)
    ga = (jj + 1 - th) / n
    bj = jj[2 * k:n - 2 * k]
    b0, b1 = ga[bj], ga[bj] + beta1 / n
    mass = np.concatenate(([0.], np.cumsum((1 - th) / n)))[:-1]
    v = np.concatenate([jj / n + (1 - th) / n * r for r in np.linspace(0, 1, 9)])
    t = np.concatenate([(mass + (1 - th) / n * r) / s for r in np.linspace(0, 1, 9)])
    ok = (v > 1e-9) & (t < 1 - 1e-9) & (t > v + 1e-12)
    v, t = v[ok], t[ok]
    for name, inv in laws.items():
        L0, L1 = inv(b0), inv(b1)
        cum = np.concatenate(([0.], np.cumsum(L1 - L0)))

        def H(u):                               # length of B to the left of the point with F = u
            i = np.searchsorted(b0, u, side='right')
            return cum[i] - np.where(i > 0, np.maximum(0, L1[np.maximum(i - 1, 0)] - inv(u)) * (u < b1[np.maximum(i - 1, 0)]), 0)
        X, Y = inv(v), inv(t)
        r = ((H(t) - H(v)) / (Y - X)).max()
        print("  s=%.1f delta=%.1f %-26s n=%6d: mu(A) = %.4f (max(s,1-delta) = %.1f, phi_1 = %.3f, phi_0 = %.3f); max of |B n [x,T(x)]|/|T(x)-x| = %.4f <= %.1f"
              % (s, delta, name, n, 1 - beta1 / n * len(bj), max(s, 1 - delta), delta * s + 1 - delta, s**delta, r, delta))
        assert r <= delta
print("Part 4.  One gap, reflection of nu_kappa, C=[x_0,0), mu(C)=1-m")
for kap in (.9, .5, .2, 0., -.5, -1., -3.):
    for delta in (.1, .5, .9):
        ell = (lambda t: -np.log(t)) if kap == 0 else (lambda t: (1 - t**kap) / kap)
        phi = (lambda u: u**delta) if kap == 0 else (lambda u: (delta * u**kap + 1 - delta)**(1 / kap))
        m = .5
        while True:                                       # the first m = 2^-i for which the supremum beats 1-phi(1-m)
            e = (lambda t: np.log(1 + (1 - m) * t)) if kap == 0 else (lambda t: ((1 + (1 - m) * t)**kap - 1) / kap)
            z = (np.arange(200000) + .5) / 200000         # t = z^a makes the integrand bounded
            a = 1. if kap <= 0 else 1 / (1 - kap)
            t = z**a
            sup = delta + (np.minimum((1 - delta) * ell(t), delta * e(t)) * (1 - kap) * t**(-kap) * a * z**(a - 1)).mean()
            if m * sup > 1.02 * (1 - phi(1 - m)):
                break
            m /= 2
        # an explicit comb, as in Section 7.2 of the paper; lengths in the unit m^kappa, y = distance from x_0
        tinv = (lambda y: np.exp(-y)) if kap == 0 else (lambda y: np.maximum(1 - kap * y, 0)**(1 / kap))
        h = lambda y: y + e(tinv(y))
        t1 = 1e-3 if kap <= 0 else 0.                    # for kappa<=0 the comb stops at the mass coordinate t1
        Y = 1 / kap if kap > 0 else float(ell(np.array(t1)))
        lo, hi = 0., Y
        for _ in range(200):
            c = (lo + hi) / 2
            lo, hi = (c, hi) if delta * h(np.array(c)) > c else (lo, c)
        y0 = lo
        n = 200000
        g = t1 + (tinv(np.array(y0)) - t1) * (1 - np.arange(n) / n)**(3 if kap <= 0 else 1)   # points c_j, by their mass coordinate
        c = ell(g)
        r = np.maximum(delta * np.diff(h(c)), 0)
        assert (r <= np.diff(c) + 1e-12).all()
        massB = (1 - tinv(np.array(y0))) + (tinv(c[1:] - r) - tinv(c[1:])).sum()
        N1 = y0 + np.cumsum(r)                            # |B' n (0,c_j]|, j>=1; at c_j - r_j the value is N1 - r
        yy = np.linspace(0, y0, 1000)
        slack = min((delta - N1 / h(c[1:])).min(), (delta - (N1 - r) / h(c[1:] - r)).min(), (delta - yy / h(yy)).min())
        print("  kappa=%4.1f delta=%.1f: m=%.5f, sup mu(B)/m = %.4f, comb %.4f, (1-phi(1-m))/m = %.4f; min of delta - N/h = %.1e"
              % (kap, delta, m, sup, massB, (1 - phi(1 - m)) / m, slack))
        assert massB * m > 1 - phi(1 - m) and slack > -1e-9 and massB <= sup + 1e-4
print("all assertions hold")
