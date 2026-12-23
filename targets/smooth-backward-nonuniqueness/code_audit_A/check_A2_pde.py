# Curated by Paata Ivanisvili
"""Hostile audit A, check 8 (optional file constructor_A2.md, Part VI, Theorem 10).

W(tau,y) = (1/(2 pi i)) int exp(lambda tau + i sqrt(lambda) y - lambda^theta) d lambda,  y(x) = x + i kappa (1-cos x),
u(t,x) = zeta(x) W(t_*-t, y(x)),  v(t,x) = u(t,x-pi),  b = 1/y'.
Independent implementation: W by the trapezoidal rule on a smooth contour through the exact saddle point, 60 digits, real
and complex tau.  The derivatives of u in the test of the equation are finite differences of u only.
Checks:
 (0) the quadrature: two different contours / steps agree;
 (1) W_tau + W_yy = 0 by finite differences;  W = 0 for tau <= 0 (vertical lines moved to the right);
 (2) (VI.2): (log|W| - Re[-(1-th) r^th + i sqrt(r) y]) / |r|^{1-th} is bounded, real and complex tau, |y| <= 2 pi
     (in particular W has no zeros there: this is needed because the coupling is a quotient by W);
 (3) both equations of (VI.1), q as defined in the text;
 (4) max_x |q| against exp(-kappa sqrt r), and the Gevrey bounds of d_t^m q (Cauchy integrals over circles in tau).
Usage: python3 check_A2_pde.py [theta] [kappa]
"""
import sys, math, cmath
from flint import arb, acb, ctx

ctx.prec = 420
theta = arb(sys.argv[1]) if len(sys.argv) > 1 else arb(3) / 4
kappa = arb(sys.argv[2]) if len(sys.argv) > 2 else arb(3) / 10
J = acb(0, 1)
PI = arb.pi()
th = acb(theta)


def mid(z):
    """drop the radii: this is a floating point check, not a proof"""
    z = acb(z)
    return acb(z.real.mid(), z.imag.mid())


def rr(tau):
    return mid((theta / acb(tau)) ** (1 / (1 - theta)))


def W(tau, y, l=0, slope=arb("0.35"), step=arb("0.015")):
    """d_y^l W(tau,y)"""
    y = acb(y)
    r = rr(tau)
    N = mid(r ** th)
    z = mid(r ** (arb(1) / 2 - theta) * y)
    m = acb(1)
    for _ in range(80):
        f = theta - theta * m ** (th - 1) + J * z / (2 * m.sqrt())
        df = -theta * (theta - 1) * m ** (th - 2) - J * z / (4 * m * m.sqrt())
        dm = mid(f / df)
        m = mid(m - dm)
        if abs(dm) < arb(10) ** (-100):
            break
    if not (m.real > arb("0.45") and m.real < 4 and abs(m.imag) < 2 * m.real):
        m = acb(1)                                  # no good saddle: any contour to the right of 0 with the same ends is
                                                    # allowed; cancellation is covered by the working precision
    V = mid(theta * m - m ** th + J * z * m.sqrt())
    w = 1 / abs(N).sqrt().mid()
    tot = acb(0)
    n = int(float(arb(9) / step))
    sr = r.sqrt()
    for k in range(-n, n + 1):
        x = step * k
        ex = x.exp()
        sh, ch = (ex - 1 / ex) / 2, (ex + 1 / ex) / 2
        s = w * sh                                  # contour mu = m + i s - slope (sqrt(w^2+s^2) - w)
        rt = (w * w + s * s).sqrt()
        mu = m + J * s - slope * (rt - w)
        dmu = (J - slope * s / rt) * w * ch
        sq = mu.sqrt()
        g = N * (theta * mu - mu ** th + J * z * sq - V)
        if g.real < -400:
            continue
        t = g.exp() * dmu
        if l:
            t = t * (J * sr * sq) ** l
        tot += t
        tot = mid(tot)
    return mid(r * (N * V).exp() * tot * step / (2 * PI * J))


def lg(z):
    return float(abs(acb(z)).log())


def line(tau, y, sigma):
    """vertical line Re lambda = sigma, trapezoidal rule in s = sigma sinh(x)"""
    tot = acb(0)
    h = arb("0.01")
    for k in range(-1400, 1401):
        x = h * k
        ex = x.exp()
        s = sigma * (ex - 1 / ex) / 2
        lam = acb(sigma, s)
        g = lam * tau + J * lam.sqrt() * y - lam ** th
        if g.real < -400:
            continue
        tot = mid(tot + g.exp() * sigma * (ex + 1 / ex) / 2)
    return tot * h / (2 * PI)


print("theta=%.4f (Gevrey order s=%.4f) kappa=%.3f" % (float(theta), float(3 - 2 * theta), float(kappa)))
for tau, y in [(arb("0.1"), acb("0.7", "0.3")), (arb("0.05"), acb(-3, 2))]:
    a = W(tau, y)
    b2 = W(tau, y, 0, arb("0.25"), arb("0.011"))
    extra = " ; against the vertical line Re lambda = 1/tau: 10^%.1f" % (lg((a - line(tau, y, 1 / tau)) / a) / math.log(10)) if tau > arb("0.09") else ""
    print("(0) two contours: relative difference 10^%.1f%s" % (lg((a - b2) / a) / math.log(10), extra))
h_ = arb(10) ** (-8)
for tau, y in [(arb("0.12"), acb("0.7", "0.3")), (arb("0.05"), acb(-3, "0.5"))]:
    wt = (W(tau + h_, y) - W(tau - h_, y)) / (2 * h_)
    wyy = (W(tau, y + h_) - 2 * W(tau, y) + W(tau, y - h_)) / h_ ** 2
    print("(1) tau=%s: log10 |W_tau+W_yy|/|W_yy| = %.1f" % (tau.str(3, radius=False), lg((wt + wyy) / wyy) / math.log(10)))
for tau in (arb(0), arb("-0.02")):
    print("(1) tau=%.2f: log10|W(tau,1)| on the lines Re lambda = 10, 100, 400: %s" % (float(tau), ["%.0f" % (lg(line(tau, acb(1), arb(s))) / math.log(10)) for s in (10, 100, 400)]))
lo, hi, cnt = 1e9, -1e9, 0
for tau0 in ("0.1", "0.06", "0.04", "0.03", "0.02"):
    for arg in (0, 0.03, -0.03):
        tau = arb(tau0) * (J * arb(arg)).exp() if arg else acb(arb(tau0))
        r = rr(tau)
        for y in (0, 3, -3, acb(0, 6), acb(4, 4), acb(-4, -4), acb("5.2", "0.6"), acb(-6, "0.3"), acb(1, -6), acb("6.1", 0)):
            lead = -(1 - theta) * r ** th + J * r.sqrt() * acb(y)
            val = (lg(W(tau, y)) - float(lead.real)) / float(abs(r) ** (1 - theta))
            lo, hi, cnt = min(lo, val), max(hi, val), cnt + 1
print("(2) [log|W| - leading term]/|r|^{1-theta} in [%.3f, %.3f] at %d points (tau real and complex, |y| <= 6.1): bounded, no zeros" % (lo, hi, cnt))


def g0(x):
    return (-1 / x).exp() if x > 0 else arb(0)


def wrap(x):
    k = ((x + PI) / (2 * PI)).floor().mid()
    return (x - 2 * PI * k).mid()


def zeta(x):
    s = (5 * PI / 6 - abs(wrap(x))) / (PI / 6)
    if s <= 0:
        return arb(0)
    if s >= 1:
        return arb(1)
    return (g0(s) / (g0(s) + g0(1 - s))).mid()


def yy(x):
    return acb(x, kappa * (1 - x.cos()))


def b(x):
    return mid(1 / acb(1, kappa * x.sin()))


def u(tau, x):
    x = wrap(x)
    zt = zeta(x)
    return acb(0) if zt == 0 else mid(zt * W(tau, yy(x)))


def v(tau, x):
    return u(tau, x - PI)


C1 = [arb(4) / 5, -arb(1) / 5, arb(4) / 105, -arb(1) / 280]
C2 = [arb(8) / 5, -arb(1) / 5, arb(8) / 315, -arb(1) / 560]


def d1(f, x, h):
    return mid(sum((C1[k - 1] * (f(x + k * h) - f(x - k * h)) for k in range(1, 5)), acb(0)) / h)


def d2(f, x, h):
    return mid((-arb(205) / 72 * f(x) + sum((C2[k - 1] * (f(x + k * h) + f(x - k * h)) for k in range(1, 5)), acb(0))) / h ** 2)


HX = arb(10) ** (-6)


def q(tau, x):
    x = wrap(x)
    if not (2 * PI / 3 < abs(x) < 5 * PI / 6):
        return acb(0)
    z1 = d1(zeta, x, HX)
    z2 = b(x) * (b(x) * d2(zeta, x, HX) + d1(b, x, HX) * z1)
    xf = x - PI if x > 0 else x + PI
    F = -2 * b(x) * z1 * W(tau, yy(x), 1) - z2 * W(tau, yy(x))
    return mid(F / W(tau, yy(xf)))


worst, nontriv = -1e9, 0
for tau in (arb("0.06"), arb("0.045")):
    for xx in ("0.4", "2.3", "-2.45", "1.9", "2.9", "-0.9"):
        x = arb(xx)
        ht = arb(10) ** (-8)
        for (f, bb, coupl) in ((u, b, lambda: q(tau, x) * v(tau, x)), (v, lambda s: b(s - PI), lambda: q(tau, x - PI) * u(tau, x))):
            ft = -d1(lambda s: f(s, x), tau, ht)
            prin = bb(x) ** 2 * d2(lambda s: f(tau, s), x, HX) + bb(x) * d1(bb, x, HX) * d1(lambda s: f(tau, s), x, HX)
            cp = coupl()
            sc = abs(ft) + abs(prin) + abs(cp)
            if not sc > 0:
                continue
            res = lg((ft - prin - cp) / sc) / math.log(10)
            worst = max(worst, res)
            if abs(cp) > 0:
                nontriv += 1
                print("(3) tau=%.3f x=%s (%s-equation): log10 residual %.1f ; |coupling term|/|principal term| = %.2e" % (float(tau), xx, "u" if f is u else "v", res, float(abs(cp) / abs(prin))))
print("(3) worst log10 of the relative residual of the two equations: %.1f (%d points with an active coupling)" % (worst, nontriv))
xs = [arb(a) for a in ("2.15", "2.2", "2.25", "2.3", "2.35", "2.4", "2.5", "-2.2", "-2.4")]
for tau in (arb("0.08"), arb("0.06"), arb("0.05"), arb("0.04"), arb("0.03")):
    s = rr(tau).real.sqrt()
    mq = max(lg(q(tau, x)) for x in xs)
    print("(4) tau=%.3f sqrt(r)=%.1f  log max|q| = %.2f  = %.3f * (-kappa sqrt r)" % (float(tau), float(s), mq, mq / float(-kappa * s)))
M = 32
x = arb("2.3")
s_ = float(3 - 2 * theta)
for tau in (arb("0.08"), arb("0.06"), arb("0.05"), arb("0.04")):
    R = tau * arb("0.02")
    vals = [q(tau + R * (2 * PI * J * k / M).exp(), x) for k in range(M)]
    row = []
    for m in (1, 2, 4, 8, 12, 16):
        cm = sum((vals[k] * (-2 * PI * J * k * m / M).exp() for k in range(M)), acb(0)) / M
        row.append("%d: %.1f" % (m, math.exp((lg(cm) - m * float(R.log()) + (1 - s_) * math.lgamma(m + 1)) / m)))
    print("(4) tau=%.3f (|d_t^m q|/(m!)^s)^{1/m}:  %s" % (float(tau), "  ".join(row)))
