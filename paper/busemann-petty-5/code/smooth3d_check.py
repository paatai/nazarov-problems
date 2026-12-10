"""Paper audit 1: convergence check for the five bodies of Section 5.4 in R^3 that are not polytopes (l_p balls,
p = 1.2, 1.5, 3, 6, and the cylinder B^2 x [-1,1]).

Psi_bar(K): vol(K) = mean(rho^3) vol(B) and vol(K^o) = mean(h^-3) vol(B) on a Fibonacci grid of 10^6 points, with the
exact radial and support functions.  Psi_bar(IK): A(theta) = (1/2) int rho^2 over the great circle theta^perp
(trapezoid rule, M points); IK is approximated from inside by the convex hull of A(theta_j) theta_j on Fibonacci grids
of N points and (IK)^o by its polar polytope, as in polytope3d_check.py.  If IK has no ridges the products converge
like 1/N; a slower drift indicates the first-order bias of a discrete maximum.  Stored values are read from
santalo_3d.json in this directory if present, otherwise from ../code/.
Run:  python3 -B smooth3d_check.py  >  smooth3d_check.txt
"""
import json
import os

import numpy as np
from scipy.spatial import ConvexHull

from polytope3d_check import VB, fibonacci

HERE = os.path.dirname(os.path.abspath(__file__))
STORED = os.path.join(HERE, "santalo_3d.json")
if not os.path.exists(STORED):
    STORED = os.path.join(HERE, "..", "code", "santalo_3d.json")


def lp(p):
    q = p / (p - 1)
    return (lambda X: 1 / (np.abs(X) ** p).sum(-1) ** (1 / p)), (lambda X: (np.abs(X) ** q).sum(-1) ** (1 / q))


def cylinder():
    return (lambda X: 1 / np.maximum(np.hypot(X[..., 0], X[..., 1]), np.abs(X[..., 2]))), \
           (lambda X: np.hypot(X[..., 0], X[..., 1]) + np.abs(X[..., 2]))


def section_radial(rho, T, M):
    out = np.empty(len(T))
    t = 2 * np.pi * (np.arange(M) + 0.5) / M
    c, s = np.cos(t), np.sin(t)
    for j0 in range(0, len(T), 400):
        Tb = T[j0:j0 + 400]
        a = np.where(np.abs(Tb[:, [0]]) < 0.9, np.array([[1.0, 0, 0]]), np.array([[0, 1.0, 0]]))
        e1 = a - (a * Tb).sum(1, keepdims=True) * Tb
        e1 /= np.linalg.norm(e1, axis=1, keepdims=True)
        e2 = np.cross(Tb, e1)
        X = c[None, :, None] * e1[:, None, :] + s[None, :, None] * e2[:, None, :]
        out[j0:j0 + 400] = np.pi * (rho(X) ** 2).mean(1)
    return out


def psibar_hull(points):
    hull = ConvexHull(points)
    polar = ConvexHull(hull.equations[:, :3] / -hull.equations[:, 3:])
    return hull.volume * polar.volume / VB ** 2


if __name__ == "__main__":
    stored = json.load(open(STORED))
    U = fibonacci(1000000)
    bodies = {f"l{p}": lp(p) for p in (1.2, 1.5, 3.0, 6.0)}
    bodies["cylinder"] = cylinder()
    for name, (rho, h) in bodies.items():
        pk = (rho(U) ** 3).mean() * (h(U) ** -3.0).mean()
        vals = []
        for N in (25000, 100000, 400000):
            T = fibonacci(N)
            vals.append(psibar_hull(section_radial(rho, T, 1024)[:, None] * T))
        ext = (4 * vals[-1] - vals[-2]) / 3
        st = stored[name]
        print(f"{name:9s} Psi(K) = {pk:.5f} (stored {st['Psi_K']:.5f});  Psi(IK) hull, N = 25k, 100k, 400k: "
              + ", ".join(f"{v:.6f}" for v in vals) + f";  1/N-extrapolated {ext:.6f} (stored {st['Psi_IK']:.5f});  "
              f"deficit ratio {(1 - ext) / (1 - pk):.4f} (stored {(1 - st['Psi_IK']) / (1 - st['Psi_K']):.4f});  "
              f"exponent {np.log(ext) / np.log(pk):.4f} (stored {st['q']:.4f})", flush=True)
