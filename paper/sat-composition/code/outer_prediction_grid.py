"""Audit cross-check (evidence only): predictions m(E0 cap {beta > 1}) for the outer family phi_w of Example 6.5, computed on a
grid from the closed form beta = (w/2pi) g(x), g(x) = 4 sin x + pi cos 2x + 2 sin 2x log tan(x/2), x in (0, pi), WITHOUT assuming a
single crossing (code_A/outer_check.py uses brentq on (pi/2, pi)). Also checks monotonicity of g on (0, pi/2] and g < pi."""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
x = np.linspace(1e-7, np.pi - 1e-7, 4_000_001)
g = 4 * np.sin(x) + np.pi * np.cos(2 * x) + 2 * np.sin(2 * x) * np.log(np.tan(x / 2))
half = x <= np.pi / 2
dg = np.diff(g[half])
print("max g = %.10f (pi = %.10f); g < pi on grid: %s" % (g.max(), np.pi, bool(np.all(g < np.pi))))
print("g strictly decreasing on (0, pi/2] on the grid: %s; min g = %.10f at x = %.6f (4 - pi = %.10f)"
      % (bool(np.all(dg < 0)), g.min(), x[np.argmin(g)], 4 - np.pi))
for w in [1, 2, 2.2, 3, 4, 5, 7.3, 7.33, 10]:
    pred = 0.5 * np.mean((w / (2 * np.pi)) * g > 1)
    print("w = %5.2f: m(E0 cap {beta>1}) = %.5f" % (w, pred))
