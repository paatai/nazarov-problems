# Curated by Paata Ivanisvili
"""(F6) for all d >= 3000 at once: ball arithmetic (python-flint) for Section 8 of constructor_A3.md.

Parameters (balls): e1 = d r0^2/2 in (0,0.0726],  be = r0^2 in [0,4.9e-5],  et = 1/(d-2) in [0,3.34e-4].
D(om) = b(om) - int_{xs}^{x1} (1-et om x)^{1/et} G(x) dx,   om = (n-1) T r0,
G(x) = 3K (1-x^2) g1(x) exp( e1 [log(1+be)-log(1+be x^2)]/be ),   g1 = 1/(sqrtA sqrtB (sqrtA+sqrtB)), A = 1+be, B = 1+be x^2,
int_0^1 G = 1 defines K.   D(0) = D'(0) = 0 exactly.
Claim:  D'' > 0 for |om| <= OM1  and  D > 0 for the other om with x1 >= 0, xs <= 1.
"""
import sys, time
from flint import arb, arb_series, ctx

ctx.prec = 90
ctx.cap = 3
BE = arb(0).union(arb("4.9e-5"))
ET = arb(0).union(arb("3.34e-4"))
A = 1 + BE
SA = A.sqrt()


def B(a, b):
    return arb(a).union(arb(b))


def pm(r):
    return arb(0, 1) * arb(r)


def absup(x):
    return arb(abs(x).upper())


def quad(k, om, lo, hi, e1, N=20):
    """enclosure of int_lo^hi x^k exp(-om x)(1-x^2) exp(e1(1-x^2)) dx and of the same integral with absolute values; lo, hi balls"""
    a, b = arb(lo.mid()), arb(hi.mid())
    w = (b - a) / N
    tot, ab = arb(0), arb(0)
    for i in range(N):
        m = a + w * (2 * i + 1) / 2
        cell = m + w / 2 * arb(0, 1)
        fm = m ** k * (-om * m).exp() * (1 - m * m) * (e1 * (1 - m * m)).exp()
        X = arb_series([cell, 1], 3)
        F = X ** k * (-om * X).exp() * (1 - X * X) * (e1 * (1 - X * X)).exp() if k else (-om * X).exp() * (1 - X * X) * (e1 * (1 - X * X)).exp()
        tot += w * fm + w ** 3 / 12 * F[2]                                 # F[2] = f''/2
        ab += abs(w) * absup(F[0])
    def edge(x):
        c = x.mid() + arb(0, 1) * x.rad()
        return absup(c ** k * (-om * c).exp() * (1 - c * c) * (e1 * (1 - c * c)).exp()) * x.rad()
    r = edge(lo) + edge(hi)
    return tot + pm(r), ab + r


class Par:
    def __init__(q, e1):
        q.e1 = e1
        # factor 2 g1 * exp(e1(1-x^2)(l-1)) on [0,1]:  2 g1 in [(1+be)^{-3/2},1],  l in [1/(1+be),1]
        th = B((1 + arb("4.9e-5")) ** arb("-1.5") * (-arb("0.0726") * arb("4.9e-5")).exp(), 1)
        q0, _ = quad(0, arb(0), arb(0), arb(1), e1, 40)
        q1, _ = quad(1, arb(0), arb(0), arb(1), e1, 40)
        q.K = 2 / (3 * q0 * th)                                            # integrand >= 0
        q.I1 = 3 * q.K / 2 * q1 * th
        q.G0 = 3 * q.K / (SA * (SA + 1)) * (e1 * B(1 / (1 + arb("4.9e-5")), 1)).exp()
        q.nu = (1 + ET) * 2 * e1 / (3 * q.K)                               # 1/((n-1) r0)
        q.Cs = (1 + ET - q.I1 + q.nu * SA) / q.G0                          # xs = Cs om
        q.dinv = B(0, arb(1) / 3000)

    def G(q, x):
        """G and G' at the ball x, |x| <= 1.75"""
        Bx = 1 + BE * x * x
        sB = Bx.sqrt()
        g1 = 1 / (SA * sB * (SA + sB))
        l = B(1 / (1 + 4 * arb("4.9e-5")), 1)
        E = (q.e1 * (1 - x * x) * l).exp()
        g1p = pm(arb("4.9e-5")) * absup(x)
        Ep = E * (-2 * q.e1 * x / Bx)
        return 3 * q.K * (1 - x * x) * g1 * E, 3 * q.K * (-2 * x * g1 * E + (1 - x * x) * (g1p * E + g1 * Ep))

    def endpoint(q, om, order):
        """series in om (order 0: only the value) for s, x1^2, b"""
        O = arb_series([om, 1], 3)
        T = O * q.nu
        root = 1 / (1 + T * T).sqrt()
        s = T * root
        c = root
        sg = O * ((1 + ET) * 2 / (3 * q.K)) * root                         # s/e1
        vs = sg * (BE * SA / 2)
        x1sq = 1 + sg * (A * SA) * (1 - vs / 2) / ((1 - vs) * (1 - vs))
        return O, s, c, vs, x1sq

    def b_series(q, O, s, c, vs, x1):
        # f = d log(1-vs):  value -s sqrtA (1+[-|vs|,|vs|]), f_s = -sqrtA/(1-vs), f_ss = -A/(d (1-vs)^2)
        v0 = vs[0]
        f0 = -s[0] * SA * (1 + pm(absup(v0)))
        ds = s - s[0]
        f = f0 + (-SA / (1 - v0)) * ds + (-q.dinv * A / (1 - v0) ** 2 / 2) * ds * ds
        y = O * x1
        y0 = y[0]
        yy = absup(y0)
        g0 = -y0 + B(-(arb("3.34e-4") * yy * yy).upper(), 0)
        dy = y - y0
        g = g0 + (-1 / (1 - ET * y0)) * dy + (-ET / (1 - ET * y0) ** 2 / 2) * dy * dy
        return c * (1 - ET * y) * (f + g).exp()

    def integral(q, k, om, xs, x1):
        """int_{xs}^{x1} x^k (1-et om x)^{1/et} G dx, relative error factor theta"""
        val, ab = quad(k, om, xs, x1, q.e1)
        X = absup(xs) if absup(xs) > absup(x1) else absup(x1)
        Y = absup(om) * X
        lo = (1 + 4 * arb("4.9e-5")) ** arb("-1.5") * (-arb("0.0726") * 3 * 4 * arb("4.9e-5") - arb("3.34e-4") * Y * Y).exp()
        hi = (arb("0.0726") * 3 * 4 * arb("4.9e-5")).exp()
        d = absup(1 - lo) if absup(1 - lo) > absup(hi - 1) else absup(hi - 1)
        return 3 * q.K / 2 * (val + pm(d) * ab), Y

    def D(q, om):
        O, s, c, vs, x1sq = q.endpoint(om, 0)
        r = x1sq[0]
        if r.upper() <= 0:
            return None
        x1 = B(arb(max(arb(r.lower()), arb(0))).sqrt(), arb(r.upper()).sqrt())
        xs = q.Cs * om
        f0 = -s[0] * SA * (1 + pm(absup(vs[0])))
        y = om * x1
        yy = absup(y)
        b = c[0] * (1 - ET * y) * (f0 - y + B(-(arb("3.34e-4") * yy * yy).upper(), 0)).exp()
        I, _ = q.integral(0, om, xs, x1)
        return b - I

    def D2(q, om):
        O, s, c, vs, x1sq = q.endpoint(om, 2)
        x1 = x1sq.sqrt()
        b = q.b_series(O, s, c, vs, x1)
        x, xp, xpp = x1[0], x1[1], 2 * x1[2]
        xs = q.Cs * om
        def ph(x):
            y = om * x
            yy = absup(y)
            W = (-y + B(-(arb("3.34e-4") * yy * yy).upper(), 0)).exp()
            g, gp = q.G(x)
            f = W * g
            return f, -om / (1 - ET * y) * f + W * gp, -x / (1 - ET * y) * f
        f, fx, fo = ph(x)
        h, hx, ho = ph(xs)
        I2, Y = q.integral(2, om, xs, x)
        I2 = I2 * (1 - ET) / (1 - ET * Y * arb(0, 1)) ** 2
        Ipp = f * xpp + fx * xp * xp + 2 * fo * xp - hx * q.Cs * q.Cs - 2 * ho * q.Cs + I2
        return 2 * b[2] - Ipp


def main(ne=16, OM1="0.36", h1="0.004", h2="0.003"):
    t0 = time.time()
    om1 = arb(OM1)
    worst2, worst, cells = None, None, 0
    for i in range(ne):
        e1 = B(arb("0.0726") * i / ne, arb("0.0726") * (i + 1) / ne)
        q = Par(e1)
        # second derivative near 0
        m = int(float(om1) / float(h1)) + 1
        for j in range(-m, m):
            om = B(om1 * j / m, om1 * (j + 1) / m)
            v = q.D2(om)
            assert v > 0, ("D2", i, j, v)
            worst2 = float(v.lower()) if worst2 is None else min(worst2, float(v.lower()))
            cells += 1
        for sgn in (1, -1):
            o = om1
            while True:
                om = sgn * B(o, o + arb(h2))
                if sgn > 0 and q.Cs * om > 1:
                    break
                v = q.D(om)
                if v is None:
                    break
                assert v > 0, ("D", i, sgn, om, v)
                worst = float(v.lower()) if worst is None else min(worst, float(v.lower()))
                cells += 1
                o = o + arb(h2)
                assert o < 4
        print("e1 cell", i, "K", q.K.str(5), "Cs", q.Cs.str(5), "G0", q.G0.str(5), "min D''", round(worst2, 4), "min D", round(worst, 4), "%.0f s" % (time.time() - t0), flush=True)
    print("ALL VERIFIED for d >= 3000: D'' >= %.4f on |om| <= %s, D >= %.4f elsewhere; %d cells, %.0f s" % (worst2, OM1, worst, cells, time.time() - t0))


if __name__ == "__main__":
    main()
