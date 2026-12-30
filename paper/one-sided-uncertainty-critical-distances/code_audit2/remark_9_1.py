# Curated by Paata Ivanisvili
# Paper audit 2 of N130, part III: numerical test of Remark 9.1 (the function f_1 = (1+H)^{-1} sum delta_n).
import numpy as np
from math import pi, log
u, wu = np.polynomial.legendre.leggauss(60)


def f1(x):
    # int_0^oo e^{-t} (sinh t)^{-1/2} sum_m exp(-pi (x-m)^2/sinh t - pi (x^2+m^2) tanh(t/2)) dt, substitution t=e^s
    s = []
    w = []
    edges = np.linspace(-14, 5, 40)
    for a, b in zip(edges[:-1], edges[1:]):
        s.append(a + (u + 1) * (b - a) / 2)
        w.append(wu * (b - a) / 2)
    s = np.concatenate(s)
    w = np.concatenate(w)
    t = np.exp(s)
    m = np.arange(-60, 61)[:, None]
    sh = np.sinh(np.minimum(t, 300))
    x = np.atleast_1d(x)
    out = []
    for xx in x:
        E = -pi * (xx - m) ** 2 / sh - pi * (xx ** 2 + m ** 2) * np.tanh(t / 2) - t - .5 * np.log(sh)
        out.append((np.exp(E).sum(0) * w * t).sum())
    return np.array(out)


print("f_1(-n+tau): quotient -log(n f_1(-n+tau))/(2 pi n |tau|)")
for n in (6, 12, 24):
    print("  n=%d: n f_1(-n)=%.4f;" % (n, n * f1(-n)[0]), " ".join("tau=%.2f: %.3f" % (a, -log(n * f1(-n + a)[0]) / (2 * pi * n * abs(a))) for a in (-.5, -.3, .3, .5)))
# f_1^ = f_1, and the energy density at the points (-n,-n')
h = 1 / 400
x = np.arange(-14, 14 + h / 2, h)
f = f1(x)
for xi in (0., 1., 2.3, -3.):
    print("  f_1^(%.1f)=%.6f, f_1=%.6f" % (xi, ((f * np.exp(-2j * pi * x * xi)).sum() * h).real, f1(xi)[0]))
for (n, k) in [(3, 3), (5, 5), (8, 8)]:
    V = (f * 2 ** .25 * np.exp(-pi * (x + n) ** 2) * np.exp(2j * pi * x * k)).sum() * h
    print("  |V f_1(-%d,-%d)| = %.3e, times 1+pi(n^2+k^2): %.3f" % (n, k, abs(V), abs(V) * (1 + pi * (n * n + k * k))))
