"""Independent normalization check of R1 on SO(3) by exact quadrature.

g = [theta, tau, theta x tau] (columns); geodesic flow = right mult. by R3(t); fibre rotation d/dpsi = right mult. by R1(psi);
u = g e3.  IF(u) = int_0^{2pi} F(g_u R3(t)) dt.  Measures normalized.
Degree-l matrix coefficients realized as F(g) = <a, g c> (l=1) and F(g) = tr(A g S g^T) (l=2, A,S traceless symmetric).
For the extremizer c = (1 - ad_{L1}^2)^{-1} c_0 (c_0 = right R3-invariant vector) the ratio
  ||IF||_{H^{1/2}}^2 / (||F||^2 + ||d_psi F||^2)  should equal 4 pi^2 T_l, T_1 = sqrt(3)/2, T_2 = sqrt(7)*0.4.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss

L1 = np.array([[0, 0, 0], [0, 0, -1], [0, 1, 0]], float)
L3 = np.array([[0, -1, 0], [1, 0, 0], [0, 0, 0]], float)


def expm_so3(L, t):
    return np.eye(3) + np.sin(t) * L + (1 - np.cos(t)) * (L @ L)


def Rz(a):
    return expm_so3(L3, a)


def Ry(b):
    L2 = np.array([[0, 0, 1], [0, 0, 0], [-1, 0, 0]], float)
    return expm_so3(L2, b)


def so3_nodes(n_ang=12, n_leg=10):
    al = 2 * np.pi * np.arange(n_ang) / n_ang
    x, wl = leggauss(n_leg)
    be = np.arccos(x)
    G, W = [], []
    for a in al:
        for b, wb in zip(be, wl):
            for c in al:
                G.append(Rz(a) @ Ry(b) @ Rz(c))
                W.append(wb / 2 / n_ang ** 2)
    return np.array(G), np.array(W)


def s2_nodes(n_az=16, n_leg=12):
    x, wl = leggauss(n_leg)
    U, W = [], []
    for xi, wi in zip(x, wl):
        for k in range(n_az):
            ph = 2 * np.pi * k / n_az
            s = np.sqrt(1 - xi * xi)
            U.append([s * np.cos(ph), s * np.sin(ph), xi])
            W.append(wi / 2 / n_az)
    return np.array(U), np.array(W)


def frame_for(u):
    u = u / np.linalg.norm(u)
    a = np.array([1.0, 0, 0]) if abs(u[0]) < 0.9 else np.array([0, 1.0, 0])
    th = np.cross(a, u); th /= np.linalg.norm(th)
    ta = np.cross(u, th)
    return np.column_stack([th, ta, u])  # theta x tau = u


G, WG = so3_nodes()
U, WU = s2_nodes()
assert abs(WG.sum() - 1) < 1e-12 and abs(WU.sum() - 1) < 1e-12
nt = 16
ts = 2 * np.pi * np.arange(nt) / nt
R3s = [expm_so3(L3, t) for t in ts]


def check(Ffun, dFfun, l, label):
    nF = np.sum(WG * np.array([Ffun(g) ** 2 for g in G]))
    nD = np.sum(WG * np.array([dFfun(g) ** 2 for g in G]))
    IF = np.array([2 * np.pi / nt * sum(Ffun(frame_for(u) @ R) for R in R3s) for u in U])
    nI = np.sum(WU * IF ** 2)
    ratio = np.sqrt(1 + l * (l + 1)) * nI / (nF + nD)
    print("%-28s ||F||^2=%.6f ||dF||^2=%.6f ||IF||^2_{H1/2}/(..)/(4pi^2) = %.6f" % (label, nF, nD, ratio / (4 * np.pi ** 2)))
    return ratio / (4 * np.pi ** 2)


rng = np.random.default_rng(1)
# l = 1: right R3-invariant vector is e3; (1 - L1^2) e3 = 2 e3 -> extremizer c = e3
a = rng.normal(size=3)
c = np.array([0, 0, 1.0])
check(lambda g: a @ g @ c, lambda g: a @ g @ L1 @ c, 1, "l=1 extremizer")
print("   predicted T_1 = %.6f" % (np.sqrt(3) / 2))

# l = 2
def ad(S):
    return L1 @ S - S @ L1

basis = []
for (i, j) in [(0, 1), (0, 2), (1, 2)]:
    E = np.zeros((3, 3)); E[i, j] = E[j, i] = 1; basis.append(E)
basis.append(np.diag([1.0, -1, 0])); basis.append(np.diag([1.0, 1, -2]) / np.sqrt(3))
B = np.array([b.ravel() for b in basis]).T  # 9x5
M = np.linalg.lstsq(B, np.array([ad(b).ravel() for b in basis]).T, rcond=None)[0]  # matrix of ad on basis coords
S0 = np.diag([-1.0, -1, 2])
s0 = np.linalg.lstsq(B, S0.ravel(), rcond=None)[0]
Gram = B.T @ B
# solve (1 - ad^2) c = s0 in coordinates
cvec = np.linalg.solve(np.eye(5) - M @ M, s0)
Sc = (B @ cvec).reshape(3, 3)
A = rng.normal(size=(3, 3)); A = A + A.T; A -= np.trace(A) / 3 * np.eye(3)
check(lambda g: np.trace(A @ g @ Sc @ g.T), lambda g: np.trace(A @ g @ ad(Sc) @ g.T), 2, "l=2 extremizer")
print("   predicted T_2 = %.6f" % (np.sqrt(7) * 0.4))
# l=2 non-extremal right vectors: ratio must be <= T_2
for trial in range(3):
    S = rng.normal(size=(3, 3)); S = S + S.T; S -= np.trace(S) / 3 * np.eye(3)
    check(lambda g: np.trace(A @ g @ S @ g.T), lambda g: np.trace(A @ g @ ad(S) @ g.T), 2, "l=2 random right vector")
