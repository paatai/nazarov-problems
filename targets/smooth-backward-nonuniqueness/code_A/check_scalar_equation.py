# Curated by Paata Ivanisvili
"""Numerical check of the scalar version of the explicit example (constructor_A3.md, Part VIII).

W(tau,y) = (1/(2 pi i)) int_{Re lambda = r} exp(lambda tau + i sqrt(lambda) y - lambda^theta) d lambda,  y(x) = x + i kappa (1-cos x),
b = 1/y',  U = zeta(x) W(tau, y(x)) on |x|<=pi, 2 pi-periodic, tau = t_* - t,  u(t,x) = U(t,x) + U(t,pi-x),
F = U_t - (b d_x)^2 U,   q(t,x) = (F(t,x)+F(t,pi-x))/u(t,x) on the two disjoint supports, 0 elsewhere.
Claim: u_t = (b d_x)^2 u + q(t,x) u  (ONE scalar equation), q exponentially small as tau -> 0.
Checks: (1) residual, u differentiated by finite differences, at points of all regions; (2) size of q, |u| on supp q;
(3) u and u_x agree at x = pi and x = -pi.   60-digit arithmetic (python-flint), trapezoidal rule on the line Re lambda = r.
"""
import flint
from flint import arb, acb
flint.ctx.dps = 60
I = acb(0, 1)
pi = arb.pi()
theta, kappa = arb(3) / 4, arb(3) / 10
cache = {}


def nodes(tau):
    key = str(tau.mid())
    if key not in cache:
        r = (theta / tau) ** (1 / (1 - theta))
        N = r ** theta
        h = arb(float(0.35 / float(N) ** 0.5))
        out = []
        for sgn in (1, -1):
            j = 0 if sgn == 1 else 1
            while True:
                lam = r * acb(1, sgn * j * h)
                e = (lam - r) * tau - lam ** acb(theta) + N
                if float(e.real) < -170:
                    break
                out.append((e.exp(), I * lam.sqrt(), lam))
                j += 1
        cache[key] = (out, r, N, r * h / (2 * pi) * (r * tau - N).exp())
    return cache[key]


def W(tau, y, k=0):
    out, r, N, c = nodes(tau)
    s = acb(0)
    for e, a, lam in out:
        s += e * (a * y).exp() * a ** k
    return s * c


def step(x):
    if x <= 0:
        return arb(0)
    if x >= 1:
        return arb(1)
    a, b_ = (-1 / x).exp(), (-1 / (1 - x)).exp()
    return a / (a + b_)


zeta = lambda x: step((5 * pi / 6 - abs(x)) / (pi / 6))
yy = lambda x: acb(x, kappa * (1 - x.cos()))
b = lambda x: 1 / acb(1, kappa * x.sin())


def wrap(x):
    n = int(((float(x) + 3.141592653589793) / 6.283185307179586) // 1)
    return x - 2 * pi * n


def d1(f, x, h):
    return ((f(x + h) - f(x - h)) * 3 / 4 - (f(x + 2 * h) - f(x - 2 * h)) * 3 / 20 + (f(x + 3 * h) - f(x - 3 * h)) / 60) / h


Lop = lambda f, x, h: b(x) * d1(lambda s: b(s) * d1(f, s, h), x, h)


def U(tau, x):
    x = wrap(x)
    z = zeta(x)
    return z * W(tau, yy(x)) if not z == 0 else acb(0)


u = lambda tau, x: U(tau, x) + U(tau, pi - x)


def F(tau, x):
    x = wrap(x)
    if not (2.0943951 < abs(float(x)) < 2.6179939):
        return acb(0)
    h = arb(10) ** (-9)
    return -(2 * b(x) * d1(zeta, x, h) * W(tau, yy(x), 1) + Lop(zeta, x, h) * W(tau, yy(x)))


q = lambda tau, x: (F(tau, x) + F(tau, pi - x)) / u(tau, x)
m = lambda z: float(abs(z).mid())

print("(1) residual of u_t=(b d_x)^2 u + q u, relative to |(b d_x)^2 u|+|q u|, tau=0.15")
tau = arb("0.15")
for xs in ("0.3", "0.55", "0.8", "-0.95", "1.4", "2.3", "2.55", "-2.45", "3.1", "-1.7"):
    x, h = arb(xs), arb(10) ** (-7)
    ut = -d1(lambda s: u(s, x), tau, h * tau)
    Lu = Lop(lambda s: u(tau, s), x, h)
    qu = q(tau, x) * u(tau, x)
    print("   x=%6s: residual %.1e   |q u|/|Lu| = %.3g" % (xs, m(ut - Lu - qu) / (m(Lu) + m(qu)), m(qu) / m(Lu)))

print("(2) max |q(tau,.)|; min over supp q of |u| / max(|U(x)|,|U(pi-x)|)")
import math
for ts in ("0.15", "0.10", "0.07", "0.05", "0.04"):
    tau = arb(ts)
    r = float((theta / tau) ** (1 / (1 - theta)))
    pts = [s * (pi / 6 * a + (pi / 6) * i / 12) for i in range(1, 12) for a in (1, 4) for s in (1, -1)]
    mx = max(m(q(tau, x)) for x in pts)
    mi = min(min(m(u(tau, x) / w) for w in (U(tau, x), U(tau, pi - x)) if not w == 0) for x in pts)
    print("   tau=%s sqrt(r)=%.1f max|q|=%.3e log(max|q|)/sqrt(r)=%.3f (limit <= -kappa=-0.3)   min ratio=%.4f" % (ts, r ** 0.5, mx, math.log(mx) / r ** 0.5, mi))

print("(3) periodicity at x=pi, tau=0.15")
tau, h = arb("0.15"), arb(10) ** (-7)
e = arb(10) ** (-30)
print("   |u(pi-)-u(-pi-)| = %.1e,  |u_x(pi)-u_x(-pi)| = %.1e,  |u(0)| = %.3g" % (m(u(tau, pi - e) - u(tau, -pi - e)), m(d1(lambda s: u(tau, s), pi + e, h) - d1(lambda s: u(tau, s), -pi + e, h)), m(u(tau, arb(0)))))
