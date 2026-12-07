"""Check of Theorem 4.1 (s = 1, measures on S^2): normal component = -M/2 on S^2, and sup_{S^2}|R| = sup_{supp}|R|."""
import numpy as np
from lp_axisym import Arc, make_panels, field_matrix

rng = np.random.default_rng(1)
cv = [Arc(0.0, 1.0, 0.0, np.pi)]
pan = make_panels(cv, 16)
n = len(pan)
w = np.zeros(n)
w[: n // 2] = rng.uniform(0.2, 2.0, n // 2)          # density on the southern half only (piecewise constant)
M = sum(2 * np.pi * wj * (np.cos(a) - np.cos(b)) for wj, (ci, a, b) in zip(w, pan))  # mass: int 2 pi sin(psi) dpsi
pts, on = [], []
for (ci, a, b) in pan:
    for t in np.linspace(a, b, 5)[:-1] + 1e-3:
        r, z = cv[0].pt(np.array([t])); pts.append((float(r[0]), float(z[0]))); on.append((0, float(t)))
F = np.einsum("ijc,j->ic", field_matrix(cv, pan, pts, 1.0, on), w)
P = np.array(pts)
normal = F[:, 0] * P[:, 0] + F[:, 1] * P[:, 1]
print("M/2 =", M / 2, " normal component min/max:", normal.min(), normal.max())
nrm = np.hypot(F[:, 0], F[:, 1])
supp = P[:, 1] < -1e-9 + 0.0
print("sup |R| on support (southern half):", nrm[supp].max(), "  sup on the rest of S^2:", nrm[~supp].max())
