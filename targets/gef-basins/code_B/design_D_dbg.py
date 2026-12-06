import numpy as np
from design_D import L, Lp, grad, Ufun, saddle_y, rotated_curve, C
ys = saddle_y()
# flow lines (theta=0) from several starting points
for y0 in [0.27, 0.28, 0.30, 0.318, 0.35, 0.40, 0.5, 0.7, 1.0]:
    W, ok = rotated_curve(0.005 + 1j * y0, 0.0, 0.05)
    print("flow from (0.005,%.3f): reached zero %s end %s maxImag %.3f" % (y0, ok, np.round(W[-1], 3), W.imag.max()))
# side saddle and its ascending separatrices
from scipy.optimize import fsolve
def F(v):
    z = v[0] + 1j * v[1]; g = grad(z); return [g.real, g.imag]
v = fsolve(F, [1.358, 0.434], xtol=1e-14)
s2 = v[0] + 1j * v[1]
w = Lp(s2)
print("side saddle", s2, "|w|", abs(w), "U", Ufun(s2))
asc = np.exp(-0.5j * np.angle(w))
for sgn in [1, -1]:
    z = s2 + sgn * 1e-6 * asc
    pts = [z]
    for it in range(200000):
        g = grad(z)
        z = z + 1e-3 * g / abs(g)
        if it % 100 == 0: pts.append(z)
        if abs(z) > 4: break
    pts = np.array(pts)
    print("asc branch", sgn, ":", " ".join("%s" % np.round(p, 3) for p in pts[::max(1, len(pts) // 15)]))
