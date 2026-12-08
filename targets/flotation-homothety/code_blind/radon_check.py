"""Evidence only: G4 identities on a Radon curve built by rotated polarity.

First-quadrant arc: support function h1(b) = 1 + e1 cos 4b + e2 cos 8b on normal angles [0, pi/2]
(h1'(0) = h1'(pi/2) = 0, so the arc runs from the positive x-axis to the positive y-axis).
Second arc (polar angles [pi/2, pi]): y(th) = (c / h1(th)) e(th + pi/2), c = h1(0) h1(pi/2).
The rest by central symmetry.  We check numerically, on a dense polygon of the whole curve:
  (i)  h(th) rho(th + pi/2) = c for all th (Radon);
  (ii) the tangent at y(th) is parallel to x(th) (so x** = -x);
  (iii) k(x(th)) k(y(th)) = c^-4, with k computed independently from the polygon of the second arc.
"""
import numpy as np

e1, e2 = 0.03, 0.004


def h1(b):
    return 1 + e1 * np.cos(4 * b) + e2 * np.cos(8 * b)


def h1p(b):
    return -4 * e1 * np.sin(4 * b) - 8 * e2 * np.sin(8 * b)


def h1pp(b):
    return -16 * e1 * np.cos(4 * b) - 64 * e2 * np.cos(8 * b)


c = h1(0.0) * h1(np.pi / 2)
N = 20000
th = np.linspace(0, np.pi / 2, N)
X = np.stack([h1(th) * np.cos(th) - h1p(th) * np.sin(th), h1(th) * np.sin(th) + h1p(th) * np.cos(th)], 1)
Y = (c / h1(th))[:, None] * np.stack([np.cos(th + np.pi / 2), np.sin(th + np.pi / 2)], 1)
curve = np.concatenate([X, Y[1:], -X[1:], -Y[1:-1]])

# (i) Radon identity via support and radial functions of the polygon
angs = np.linspace(0, 2 * np.pi, 721)
H = np.array([np.max(curve @ np.array([np.cos(a), np.sin(a)])) for a in angs])
polar = np.arctan2(curve[:, 1], curve[:, 0]) % (2 * np.pi)
order = np.argsort(polar)
rad = np.hypot(curve[:, 0], curve[:, 1])[order]
pol = polar[order]
rho = lambda a: np.interp(a % (2 * np.pi), pol, rad, period=2 * np.pi)
radon = H * rho(angs + np.pi / 2)
print("(i) max |h(th) rho(th+pi/2) - c| =", np.max(np.abs(radon - c)), " c =", c)

# (ii) tangent of the second arc at y(th) vs x(th)
dY = np.gradient(Y, th, axis=0)
cross = (dY[:, 0] * X[:, 1] - dY[:, 1] * X[:, 0]) / (np.linalg.norm(dY, axis=1) * np.linalg.norm(X, axis=1))
dot = np.sum(dY * X, 1)
print("(ii) max |sin angle(tangent at y, x)| =", np.max(np.abs(cross[5:-5])), "; tangent antiparallel to x:", np.all(dot < 0))

# (iii) centro-affine curvature: k(x(th)) = 1/(r h^3); k(y) from the polygon (finite differences)
kx = 1 / ((h1(th) + h1pp(th)) * h1(th) ** 3)
ddY = np.gradient(dY, th, axis=0)
kappa = np.abs(dY[:, 0] * ddY[:, 1] - dY[:, 1] * ddY[:, 0]) / np.linalg.norm(dY, axis=1) ** 3
nrm = np.stack([dY[:, 1], -dY[:, 0]], 1) / np.linalg.norm(dY, axis=1)[:, None]
supp = np.abs(np.sum(Y * nrm, 1))
ky = kappa / supp ** 3
print("(iii) max |k(x)k(y) c^4 - 1| =", np.max(np.abs(kx * ky * c ** 4 - 1)[10:-10]))
