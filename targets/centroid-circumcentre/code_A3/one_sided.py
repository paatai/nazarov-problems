# Curated by Paata Ivanisvili
"""Rigorous check (ball arithmetic, python-flint) of the facts (F0)-(F7) of constructor_A3.md for given dimensions d (Section 7).

n = d-1, h = (d+1)c_d/d, eps = d(1-h), a0 = arccos h, r0 = tan a0,
rho = ( 1/n - h^n (1-sin a0)/d )/(1-h) - 1,  kap = 1+rho,  T = s/c, c = sqrt(1-s^2), phi = arcsin s,
psi*(s) = arctan(rho T),  psi1(s) = arccos(h - s/d),  smax: rho T = r0.
E(s) = int_{psi*}^{psi1} cos^{d-2}(phi+psi)(cos psi - h) dpsi - (h-s/d) cos^n(phi+psi1)/(nd).
E(0) = E'(0) = 0 exactly (definitions of h and rho).
Claims: E(s) < 0 for 0 < |s|, -min(eps,smax) <= s <= smax (F6); (F0)-(F5); for d = 3 also (F7), function `window`.
Method: on [s, s+D]:  E(t) <= E(s) + E'(s)(t-s) + U (t-s)^2/2, U >= sup E'' ; the right side is convex in t (U >= 0) or U < 0.
"""
import sys, time
from flint import arb, ctx

ctx.prec = 200
PI2 = arb.pi() / 2


def C0(m, a):
    x, y = a.sin(), a.cos()
    return x * y ** (m + 1) * (x * x).hypgeom_2f1(arb(1), arb(m + 2) / 2, arb(3) / 2)


def C(m, a):
    """int_0^a cos^m t dt, |a| < pi/2.  Increasing in a: a wide ball is evaluated at its two ends."""
    if float(a.rad()) < 1e-25:
        return C0(m, a)
    return C0(m, arb(a.lower())).union(C0(m, arb(a.upper())))


def acos1(x):
    """arccos for a quantity that is known to be <= 1"""
    if x.upper() >= 1:
        return arb(0).union(arb(arb(x.lower()).acos().upper()))
    return x.acos()


def enclose_h(d):
    n = d - 1
    def Xi(h):
        a0 = h.acos()
        return n * d * (C(d - 1, a0) - h * C(d - 2, a0)) - h ** d
    lo, hi = 1 - arb("0.9") / d, arb(1) - arb(10) ** (-9)
    lo, hi = arb(lo.mid()), arb(hi.mid())
    assert Xi(lo) > 0 and Xi(hi) < 0
    for _ in range(140):
        m = arb(((lo + hi) / 2).mid())
        v = Xi(m)
        if v > 0:
            lo = m
        elif v < 0:
            hi = m
        else:
            break
    assert Xi(lo) > 0 and Xi(hi) < 0
    return lo.union(hi)


class Dim:
    def __init__(q, d):
        q.d, q.n = d, d - 1
        q.h = h = enclose_h(d)
        q.eps = d * (1 - h)
        S = (1 - h * h).sqrt()
        q.S = S
        q.r0 = S / h
        q.rho = (arb(1) / q.n - h ** q.n * (1 - S) / d) / (1 - h) - 1
        q.kap = 1 + q.rho
        q.g = d * h / (d + 1)
        t = q.r0 / q.rho
        q.smax = t / (1 + t * t).sqrt()

    def geo(q, s):
        c = (1 - s * s).sqrt()
        phi = s.asin()
        hp = q.h - s / q.d
        psi1 = acos1(hp)
        T = s / c
        psis = (q.rho * T).atan()
        return c, phi, hp, psi1, T, psis, phi + psis, phi + psi1

    def E(q, s):
        d, n, h = q.d, q.n, q.h
        c, phi, hp, psi1, T, psis, a, b = q.geo(s)
        val = c * (C(d - 1, b) - C(d - 1, a)) + s * (a.cos() ** n - b.cos() ** n) / n - h * (C(d - 2, b) - C(d - 2, a))
        return val - hp * b.cos() ** n / (n * d)

    def E1(q, s):
        """derivative: envelope in the end point b; explicit dependence of the start point a"""
        d, n, h = q.d, q.n, q.h
        c, phi, hp, psi1, T, psis, a, b = q.geo(s)
        ya, yb = a.cos(), b.cos()
        integ = (ya ** n - yb ** n) / n - T * (C(d - 1, b) - C(d - 1, a))
        tri = yb ** n * (arb(1) / n + b.sin() - T * yb) / d
        da = 1 / c + q.rho / (c * (c * c + (q.rho * s) ** 2))
        return integ + tri - ya ** (d - 2) * (psis.cos() - h) * da

    def E2(q, s):
        """second derivative (formula (7.2) of the text)"""
        d, n, h, rho = q.d, q.n, q.h, q.rho
        c, phi, hp, psi1, T, psis, a, b = q.geo(s)
        ya, yb, sa = a.cos(), b.cos(), a.sin()
        S1 = psi1.sin()
        P2 = yb ** (d - 2) * (1 - b.sin()) * (d * S1 / c + 1) ** 2 / (d * S1) - (1 + d * C(d - 1, b) + yb ** d - 1) / c ** 3
        # int_0^b cos t dmu = C_{d-1}(b) + (cos^d b - 1)/d ; the summand 1/c^3 of (1-c)'' is included
        w = c * c + (rho * s) ** 2
        da = 1 / c + rho / (c * w)
        dda = s / c ** 3 + rho * (s / (c ** 3 * w) - (2 * rho * rho * s - 2 * s) / (c * w * w))
        qq = ya ** (d - 2) * (psis.cos() - h)
        if d == 3:
            qa = -sa * (psis.cos() - h) - ya * psis.sin()
        else:
            qa = -(d - 2) * ya ** (d - 3) * sa * (psis.cos() - h) - ya ** (d - 2) * psis.sin()
        qs = ya ** (d - 2) * psis.sin() / c
        Q2 = qa * da * da + 2 * qs * da + qq * dda - C(d - 1, a) / c ** 3
        return P2 / d - Q2


def cell(x, y):
    return arb(x).union(arb(y))


def run_side(q, sign, end):
    """verify E < 0 on (0, end] (sign=1) or [-end, 0) (sign=-1); end is a ball"""
    F = lambda t: q.E(sign * t)
    F1 = lambda t: sign * q.E1(sign * t)
    F2 = lambda t: q.E2(sign * t)
    end_up = arb(end.upper())
    # first interval: E'' < 0 on [0, s1], in subcells
    s1 = arb((end / 8).mid())
    m = 8
    while True:
        ok = all(F2(cell(s1 * k / m, s1 * (k + 1) / m)) < 0 for k in range(m))
        if ok:
            break
        if m < 256:
            m *= 2
        else:
            s1 = s1 / 2
            m = 32
            if s1 < end / 10 ** 4:
                return False, 0
    cnt = m
    s = arb(s1.mid())
    step = s1 / 2
    while True:
        v, dv = F(s), F1(s)
        if not v < 0:
            return False, cnt
        done = False
        for _ in range(60):
            t = s + step
            last = t > end_up
            t = end_up if last else arb(t.mid())
            U = F2(cell(s, t))
            D = arb((t - s).upper())
            bound = v + dv * D + arb(max(arb(U.upper()), arb(0)).upper()) * D * D / 2
            if U.is_finite() and bound < 0:
                done = True
                break
            V = F1(cell(s, t))                                            # near s = -eps: E'' is unbounded, E' is not
            if V.is_finite() and v + arb(max(arb(V.upper()), arb(0)).upper()) * D < 0:
                done = True
                break
            step = step / 2
        if not done:
            return False, cnt
        cnt += 1
        if last:
            return True, cnt
        s = t
        step = step * arb("1.6")


def facts(q):
    d, n, h, eps, rho, kap, r0 = q.d, q.n, q.h, q.eps, q.rho, q.kap, q.r0
    F0 = rho > 0 and eps < h
    F1 = kap * eps * eps < 1
    F2 = r0 * r0 < rho
    F3 = 1 / kap.sqrt() < h and q.smax < q.g
    # (F4) kap s d (t-h) <= 1 - kap s^2 and (F5) n t <= d h - s,  t = 1/sqrt(1+rho^2T^2), 0 < s <= smax
    m = 200
    top = arb(q.smax.upper())
    F4 = F5 = True
    for k in range(m):
        s = cell(top * k / m, top * (k + 1) / m)
        c = (1 - s * s).sqrt()
        t = 1 / (1 + (rho * s / c) ** 2).sqrt()
        F4 &= bool(kap * s * d * (t - h) < 1 - kap * s * s)
        F5 &= bool(n * t < d * h - s)
    return F0, F1, F2, F3, F4, F5


def window(q):
    """only if smax < eps (d = 3): -eps <= s <= -smax, start at the left end psi = -arccos h of the positive arc"""
    d, n, h = q.d, q.n, q.h
    if q.smax > q.eps:
        return True
    lo, hi = arb(q.smax.lower()), arb(q.eps.upper())
    m = 64
    for k in range(m):
        s = -cell(lo + (hi - lo) * k / m, lo + (hi - lo) * (k + 1) / m)
        c = (1 - s * s).sqrt()
        phi = s.asin()
        a, b = phi - h.acos(), phi + acos1(h - s / d)
        val = c * (C(d - 1, b) - C(d - 1, a)) + s * (a.cos() ** n - b.cos() ** n) / n - h * (C(d - 2, b) - C(d - 2, a)) - (h - s / d) * b.cos() ** n / (n * d)
        if not val < 0:
            return False
    return True


def main(lo, hi):
    t0 = time.time()
    allok, total = True, 0
    for d in range(lo, hi):
        q = Dim(d)
        f = facts(q)
        okp, cp = run_side(q, 1, q.smax)
        neg = q.smax if q.smax < q.eps else q.eps
        okn, cn = run_side(q, -1, neg)
        w = window(q)
        good = all(f) and okp and okn and w
        allok &= good
        total += cp + cn
        if not good or d < 10 or d % 100 == 0:
            print(d, "h", h_str(q.h), "eps", h_str(q.eps), "rho", h_str(q.rho), "smax", h_str(q.smax), "F0-F5", f, "s>0", okp, cp, "s<0", okn, cn, "window", w, flush=True)
    print("d from", lo, "to", hi - 1, ": ALL VERIFIED" if allok else ": FAILED", "; cells", total, "; %.0f s" % (time.time() - t0))


def h_str(x):
    return "%.8f" % float(x.mid())


if __name__ == "__main__":
    a = [int(x) for x in sys.argv[1:]] or [3, 1000]
    main(*a)
