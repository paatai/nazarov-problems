# Curated by Paata Ivanisvili
"""Constants of Proposition 11.3 (b): expansion of c3^ at the resonant triples that contain 0 or pi, A with double zeros at 2, -2 and 2cos(theta)."""
import numpy as np
from audit_forms import sym, poly_from_zeros
th = 0.9; A = poly_from_zeros([(2 * np.cos(th), 2), (2.0, 2), (-2.0, 2)], extra=np.array([1.5, 0.3, 0.6]))
A2 = lambda x: np.polyval(np.polyder(np.polyder(A[::-1])), x)
D = 2 * np.sin(th) ** 2 * A2(2 * np.cos(th)); B0, Bp = 0.5 * A2(2.0), 0.5 * A2(-2.0)
for e in (1e-2, 1e-3):
    x2, x3 = 0.7 * e, -0.2 * e; x1 = -x2 - x3; s2 = x1 ** 2 + x2 ** 2 + x3 ** 2
    a = sym(A, [x1, th + x2, -th + x3]).real / (D / np.tan(th / 2) * (x3 - x2) / 6)
    b = sym(A, [np.pi + x1, th + x2, -th + x3]).real / (-D * np.tan(th / 2) * (x3 - x2) / 6)
    c = sym(A, [x1, x2, x3]).real / (-10 / 12 * B0 * s2)
    d = sym(A, [np.pi + x1, np.pi + x2, np.pi + x3]).real / (-10 / 12 * Bp * s2)
    f = sym(A, [x1, np.pi + x2, np.pi + x3]).real / e ** 3; g = sym(A, [np.pi + x1, x2, x3]).real / e ** 3
    A3 = poly_from_zeros([(2 * np.cos(th), 2), (-2 * np.cos(th), 2), (2.0, 2), (-2.0, 2)])   # both th and pi-th critical: order 2 expected
    h = sym(A3, [x1, th + x2, np.pi - th + x3]).real / e ** 2
    print("e=%g ratios (0,th,-th): %.5f  (pi,th,-th): %.5f  (0,0,0): %.5f  (pi,pi,pi): %.5f ;  (0,pi,pi)/e^3: %.4f  (pi,0,0)/e^3: %.4f ; (0,th,pi-th)/e^2: %.4f" % (e, a, b, c, d, f, g, h))
