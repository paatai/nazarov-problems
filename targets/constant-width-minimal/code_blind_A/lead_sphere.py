# Curated by Paata Ivanisvili
"""Numbers for the lead in Remark 5 of Section 6 (sphere, width w = pi - w0).  Nothing in the report depends on this file.

kappa = sin(w0/2), c = cos w0.  Points z = a nu + b y(nu) + e p with |y|^2 = 1 - kappa^2, G_K(p) >= sqrt(c), G_K(nu) = -kappa, G_K(x(nu)) >= c.
Condition: b c - (a - b kappa) kappa + e sqrt(c) >= 0.   Value: sqrt(a^2 - b^2 kappa^2)/|z|.
worst:   |z|^2 <= a^2 + (b sqrt(1-kappa^2) + e)^2.
example: K containing the orthant part of the sphere of radius arccos sqrt(c) about p; there <y,p> = sqrt(c).
"""
import numpy as np
from math import sqrt, sin, cos, pi, log, exp
from scipy.optimize import minimize

for deg in (30, 45, 60, 75):
    w0 = pi * deg / 180
    k, c = sin(w0 / 2), cos(w0)
    b = np.linspace(0, 1, 100001)
    e = (k - b * (c + k * k)) / sqrt(c)
    ok = (e >= 0) & (b * k < 1)
    num = 1 - b * b * k * k
    val = lambda m: np.where(ok, np.sqrt(np.maximum(num, 0) / (1 + b * b * (1 - k * k) + e * e + 2 * b * e * m)), 0)
    v1, v2 = val(sqrt(1 - k * k)), val(sqrt(c))

    def f(z):                                  # exponent of the polar of the example: |v_-| <= z0 sqrt(c)/sqrt(1-c)
        p, be = 1 / (1 + exp(-z[0])), 1 / (1 + exp(-z[1]))
        H = -p * log(p) - (1 - p) * log(1 - p)
        E = H - log(2) + 0.5 * (p * log(be / p) + (1 - p) * log((1 - be) / (1 - p)))
        ct2 = c / (1 - c)
        return -(E - 0.5 * log(1 + be / ct2))
    ex = exp(-min(minimize(f, s, method="Nelder-Mead").fun for s in ([0, 0], [-.5, -1], [-1, -2])))
    print("w=%d deg: b=0 (Schramm) %.4f; lower bound, worst case %.4f at b=%.2f; lower bound for the example %.4f <= its polar %.4f; sin(w/2)=%.4f"
          % (180 - deg, v1[0], v1.max(), b[v1.argmax()], v2.max(), ex, cos(w0 / 2)))
print("w=120: 1/0.8165 = %.4f = sqrt(3/2), 1/worst = %.4f" % (1 / sqrt(2 / 3), 1 / 0.829657))
