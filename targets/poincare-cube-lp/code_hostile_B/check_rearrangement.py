"""Hostile audit B: numerical sanity check (evidence only) of Theorem 1 of constructor_B.md,
    int |(u^#)'|^p dgamma_1 <= int |grad u|^p dgamma_n,   u^# = F_u^{-1} o Phi,
on explicit functions on R^2 whose law is computable by 1D quadrature.
LHS is computed as int I(mu(t))^p f(t)^{1-p} dt (f = density of the law, I = phi o Phi^{-1}),
which equals int |(u^#)'|^p dgamma_1 by the change of variables t = u^#(s) (u^#' = phi(s)/f(u^#(s))).
Cases: (a) u=|x|^2 (n=2); (b) u = x + 2 sin y (signed); (c) u = x*y (signed, symmetric, log-singular density);
(d) a 1D monotone function (equality case u = u^#) as a control of the quadrature.
"""
import numpy as np
from scipy import integrate, special
from scipy.stats import norm

phi = lambda x: np.exp(-x * x / 2) / np.sqrt(2 * np.pi)

def I_of_tail(mu):
    # I(mu) = phi(Phi^{-1}(mu)) = phi(Phi^{-1}(1-mu)), computed from the smaller tail for accuracy
    m = np.minimum(mu, 1 - mu)
    return phi(norm.isf(m))

def lhs_generic(tail, dens, a, b, pts=None):
    """int_a^b I(mu(t))^p f(t)^{1-p} dt for several p (returns a function of p)."""
    def val(p):
        g = lambda t: I_of_tail(tail(t)) ** p * dens(t) ** (1 - p)
        return integrate.quad(g, a, b, points=pts, limit=400, epsabs=1e-13, epsrel=1e-11)[0]
    return val

ps = [1.2, 1.5, 1.9, 1.999999, 2.0, 3.0]
out = []

# (a) u = |x|^2 on R^2: mu(t) = e^{-t/2}, f(t) = e^{-t/2}/2;  |grad u| = 2|x|, E|2X|^p = 2^p 2^{p/2} Gamma(1+p/2)
for p in ps:
    # substitution theta = e^{-t/2}: LHS = 2^p int_0^1 (I(theta)/theta)^p dtheta
    L = 2 ** p * integrate.quad(lambda th: (phi(norm.ppf(th)) / th) ** p, 0, 1, limit=400)[0]
    R = 2 ** p * 2 ** (p / 2) * special.gamma(1 + p / 2)
    out.append(("(a) |x|^2", p, L, R))

# (b) u = x + 2 sin y: tail(t) = int barPhi(t - 2 sin y) phi(y) dy, dens(t) = int phi(t - 2 sin y) phi(y) dy
h = lambda y: 2 * np.sin(y)
dh = lambda y: 2 * np.cos(y)
def tail_b(t):
    return integrate.quad(lambda y: norm.sf(t - h(y)) * phi(y), -12, 12, limit=200, epsabs=1e-16)[0] if t > 0 else \
        1 - integrate.quad(lambda y: norm.cdf(t - h(y)) * phi(y), -12, 12, limit=200, epsabs=1e-16)[0]
def tail_b_small(t):
    # returns min(mu, 1-mu) accurately: mu(t) for t>0 and 1-mu(t) = F(t) for t<0
    if t > 0:
        return integrate.quad(lambda y: norm.sf(t - h(y)) * phi(y), -12, 12, limit=200, epsabs=1e-300)[0]
    return integrate.quad(lambda y: norm.cdf(t - h(y)) * phi(y), -12, 12, limit=200, epsabs=1e-300)[0]
dens_b = lambda t: integrate.quad(lambda y: phi(t - h(y)) * phi(y), -12, 12, limit=200, epsabs=1e-300)[0]
for p in ps:
    g = lambda t: phi(norm.isf(tail_b_small(t))) ** p * dens_b(t) ** (1 - p)
    L = integrate.quad(g, -11, 0, limit=200)[0] + integrate.quad(g, 0, 11, limit=200)[0]
    R = integrate.quad(lambda y: (1 + dh(y) ** 2) ** (p / 2) * phi(y), -12, 12, limit=200)[0]
    out.append(("(b) x+2sin y", p, L, R))

# (c) u = x y: density K0(|t|)/pi; mu(t) = P(XY>t) = 2 int_0^inf barPhi(t/x) phi(x) dx (t>0), symmetric law
def tail_c(t):  # t > 0
    return 2 * integrate.quad(lambda x: norm.sf(t / x) * phi(x), 0, np.inf, limit=400, epsabs=1e-300)[0]
dens_c = lambda t: special.k0(abs(t)) / np.pi
for p in ps:
    g = lambda t: phi(norm.isf(tail_c(t))) ** p * dens_c(t) ** (1 - p)
    L = 2 * (integrate.quad(g, 0, 1, limit=400)[0] + integrate.quad(g, 1, 40, limit=400)[0])
    R = 2 ** (p / 2) * special.gamma(1 + p / 2)
    out.append(("(c) x*y", p, L, R))

# (d) control: u(x) = x + x^3/3 on R (monotone, u = u^#): LHS must equal RHS = E (1+Z^2)^p
for p in ps:
    # law: t = u(s), s = u^{-1}(t); mu(t) = barPhi(s), f(t) = phi(s)/u'(s); I(mu) = phi(s)
    # integral over t = int phi(s)^p (phi(s)/u'(s))^{1-p} u'(s) ds = int u'(s)^p phi(s) ds
    sgrid = lambda s: phi(s) ** p * (phi(s) / (1 + s * s)) ** (1 - p) * (1 + s * s)
    L = integrate.quad(sgrid, -12, 12, limit=200)[0]
    R = integrate.quad(lambda s: (1 + s * s) ** p * phi(s), -12, 12, limit=200)[0]
    out.append(("(d) control 1D", p, L, R))

print(f"{'case':16s} {'p':>9s} {'LHS=int|u#`|^p':>16s} {'RHS=int|grad u|^p':>18s} {'RHS-LHS':>12s}")
for c, p, L, R in out:
    print(f"{c:16s} {p:9.6f} {L:16.10f} {R:18.10f} {R - L:12.3e}")
