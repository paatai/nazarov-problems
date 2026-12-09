"""Diagnostics for a designed gauge: coefficient sizes and true gradient magnitudes of F on S (finite differences)."""
import sys
import numpy as np
sys.argv = [sys.argv[0], sys.argv[2], sys.argv[3], sys.argv[4], "1.15", "0"] + [sys.argv[1]]
COEF = sys.argv[-1]
import importlib.util
spec = importlib.util.spec_from_file_location("dg", "design_gauge.py")
dg = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dg)
c = np.loadtxt(COEF)
print("coef: max|c| =", np.abs(c).max(), " sum|c| =", np.abs(c).sum(), " n at bound 5:", int((np.abs(c) > 4.999).sum()))
zs = np.linspace(-0.1962, 0.8, 500)
xs = np.linspace(0, np.pi, 1000, endpoint=False)
Z, X = np.meshgrid(zs, xs, indexing="ij")
R = np.sqrt(1 - Z ** 2)
m = Z + 0.002 > R * dg.psi(X)
zf, xf = Z[m], X[m]
b = 1.15
h = 1e-5
F0 = dg.F_values(c, zf, xf, b)
Fz = (dg.F_values(c, zf + h, xf, b) - dg.F_values(c, zf - h, xf, b)) / (2 * h)
Fx = (dg.F_values(c, zf, xf + h, b) - dg.F_values(c, zf, xf - h, b)) / (2 * h)
Fb = (dg.F_values(c, zf, xf, b + h) - dg.F_values(c, zf, xf, b - h)) / (2 * h)
G, Gx, Gz = dg.basis(zf, xf)
u, v = Gx @ c, Gz @ c
print("max F", F0.max(), " max|u|", np.abs(u).max(), " max|v|", np.abs(v).max())
for name, a in (("F_z", Fz), ("F_x", Fx), ("F_b", Fb)):
    print(name, "max", np.abs(a).max(), " 99%", np.quantile(np.abs(a), 0.99), " median", np.median(np.abs(a)))
near = F0 > 1.85
print("near-critical points:", near.sum(), " max|F_z| there", np.abs(Fz[near]).max(), " max|F_x| there", np.abs(Fx[near]).max())
