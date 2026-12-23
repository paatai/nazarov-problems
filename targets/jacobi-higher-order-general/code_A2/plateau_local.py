# Curated by Paata Ivanisvili
# Evidence only: plateaus. xi_j = h * ramp(j) * e^{i theta j}; x = 2 Re xi + B (first line) or x = 2 Re xi (second line).
# Printed: H_A(x) and the two sides of Theorem D' for A = (x-2c)^4 with and without the correction B in the condition.
import sys, numpy as np
sys.argv = [sys.argv[0]] + sys.argv[1:3] + [sys.argv[3], "0"]
exec(open("ratio_local.py").read().split("rng = np.random")[0])
th = np.arccos(c); h = delta; j = np.arange(L); r = int(4 / h)
ramp = np.minimum(1, np.minimum(j + 1, L - j) / r); ramp = 3 * ramp ** 2 - 2 * ramp ** 3
xi = h * ramp * np.exp(1j * th * j); im = xi.imag
B = -0.5 * ((im / np.tan(th / 2)) ** 2 + (-1.0) ** j * (im * np.tan(th / 2)) ** 2)
for name, x in (("x = waves + B", 2 * xi.real + B), ("x = waves    ", 2 * xi.real)):
    v = H(x)[0]
    print(f"c={c} h={h} L={L} {name}: H = {v:.5e}; ratio with B {v / G(x, 1)[0]:.4f}; ratio without B {v / G(x, 0)[0]:.4f}")
