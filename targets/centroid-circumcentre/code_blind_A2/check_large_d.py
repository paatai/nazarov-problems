# Curated by Paata Ivanisvili
"""N121, blind reconstruction A2: numerical control (not rigorous) of the analytic part of the proof, d >= 100.
For several d and a the script evaluates the function xi(t) of the proof and compares every estimate with the true value."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from verify_small_d import approx_h
gx, gw = leggauss(60)


def run(d):
    k = d - 1; h = float(approx_h(d).mid()) if d <= 4000 else None
    eps = float((1 - approx_h(d)).mid()); h = 1 - eps; E = d * eps; g = d * h / (d + 1); x3 = d ** (-1 / 3)
    # variable: y = 1-t = eps u^2, u in [0,1]; t - g = 1/(d+1) + d eps/(d+1) - y  (no cancellation)
    N = 400; ug = np.linspace(0, 1, N + 1); U = (ug[:-1, None] + ug[1:, None]) / 2 + (ug[1:, None] - ug[:-1, None]) / 2 * gx; WG = (ug[1:, None] - ug[:-1, None]) / 2 * gw
    W = lambda y: np.exp((k - 1) * np.log1p(-y)) * ((1 + E) / (d + 1) - y); r = lambda y: np.sqrt(y * (2 - y)); Y = eps * U**2; J = 2 * eps * U * WG
    c0 = np.concatenate([[0], np.cumsum((r(Y) * W(Y) * J).sum(1))]); c2 = np.concatenate([[0], np.cumsum((r(Y) ** 3 * W(Y) * J).sum(1))]); m2 = c2[-1] / c0[-1]
    y = eps * ug[1:] ** 2; t = 1 - y; rr = r(y); norm = k * c0[-1] / (h**k * (h / (d + 1))); out = []
    for f in (.02, .1, .3, .6, .9, 1.0):
        a = f * E; b = np.sqrt(1 - a * a); tau = a / b; tm = a**3 / (b * (1 + b))                      # tm = tau - a
        xi = k * (tau * c0[1:] - tm * c2[1:] / m2) / (t * W(y)); th = tau - tm * rr**2 / m2
        dxi = k * (xi + th * rr) / t + xi / ((1 + E) / (d + 1) - y)                                     # = - xi'
        rp = np.sqrt(np.maximum((y - xi) * (2 - y + xi), 0)); rm = np.sqrt((y + xi) * (2 - y - xi)); w = tau * (rm - rp) / (2 * t); Z = (xi + tau * (rp + rm) / 2) / (t * (1 - w))
        lhs = np.tanh(k * np.arctanh(Z)); rhs = k * (xi + th * rr) / t; kY = k * (xi + tau * rr) / t; Th = np.tanh(k * np.arctanh(Z) + np.arctanh(xi / ((1 + E) / (d + 1) - y)))
        out.append((f, xi[-1] * d / a, (xi / y)[:-1].max(), ((rhs - lhs) / kY**3).min(), ((dxi - Th) / kY**3).min(), kY.max(), w.max(), (xi / (k * tau * rr**3)).max()))
    print('d=%d  nu check %.10f  E/x=%.4f (.829..1.0401)  m2/eps=%.4f (>= .7593)  k^2 m2=%.2f' % (d, norm * d, E / x3, m2 / eps, k * k * m2))
    for o in out:
        print('   a/E=%.2f  xi(h)d/a=%.8f  max xi/(1-t)=%.4f  min gain/(kY)^3=%.4f  min(-xi\'-tanh)/(kY)^3=%.4f  max kY=%.3f (1.767)  max w=%.4f (.02)  max xi/(k tau r^3)=%.4f (.412)' % o)


for d in (100, 150, 300, 1000, 10000, 1000000):
    run(d)
