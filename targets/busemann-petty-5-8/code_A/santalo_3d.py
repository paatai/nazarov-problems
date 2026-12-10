"""[numerical] Conjecture S in R^3 beyond bodies of revolution:  Psi(IK) >= Psi(K),  Psi = vol(K) vol(K^o) / vol(B)^2.

Sphere quadrature: Fibonacci lattice (equal weights).  rho_IK(theta) = (1/2) int_{S^1 in theta^perp} rho_K^2 (trapezoid, M points);
h_IK(u) = max_theta rho_IK(theta) <theta,u> over a finer Fibonacci grid, without local refinement, so h_IK is underestimated
by O(grid spacing^2) and Psi(IK) is biased upward; the ball and ellipsoid controls measure the total error.
Run:  nice -n 10 python3 santalo_3d.py   ->  santalo_3d.txt, santalo_3d.json
"""
import json
import numpy as np
from scipy.spatial import ConvexHull

rng = np.random.default_rng(0)


def fib(N):
    i = np.arange(N) + 0.5
    z = 1 - 2 * i / N
    phi = np.pi * (1 + 5 ** 0.5) * i
    r = np.sqrt(1 - z * z)
    return np.stack([r * np.cos(phi), r * np.sin(phi), z], 1)


def polytope(V):
    """origin-symmetric polytope conv(+-V): (rho, h) callables on arrays of unit vectors (..., 3)."""
    P = np.concatenate([V, -V])
    eq = ConvexHull(P).equations
    Nn, b = eq[:, :3], -eq[:, 3]

    def rho(X):
        d = X @ Nn.T
        with np.errstate(divide="ignore"):
            c = np.where(d > 1e-15, b / d, np.inf)
        return c.min(-1)

    def h(X):
        return np.abs(X @ V.T).max(-1)
    return rho, h


def lp(p):
    q = p / (p - 1)
    return (lambda X: 1 / (np.abs(X) ** p).sum(-1) ** (1 / p)), (lambda X: (np.abs(X) ** q).sum(-1) ** (1 / q))


def ellipsoid(a):
    a = np.asarray(a, float)
    return (lambda X: 1 / np.sqrt(((X / a) ** 2).sum(-1))), (lambda X: np.sqrt(((X * a) ** 2).sum(-1)))


def cylinder():
    return (lambda X: 1 / np.maximum(np.hypot(X[..., 0], X[..., 1]), np.abs(X[..., 2]))), \
           (lambda X: np.hypot(X[..., 0], X[..., 1]) + np.abs(X[..., 2]))


def psi_terms(rho_vals, h_vals):
    return (rho_vals ** 3).mean() * (h_vals ** -3.0).mean()


def section_radial(rho, T, M=512):
    """rho_IK on directions T (k,3): (1/2) int rho^2 over the great circle theta^perp."""
    out = np.empty(len(T))
    t = 2 * np.pi * np.arange(M) / M
    c, s = np.cos(t), np.sin(t)
    for j0 in range(0, len(T), 500):
        Tb = T[j0:j0 + 500]
        a = np.where(np.abs(Tb[:, [0]]) < 0.9, np.array([[1.0, 0, 0]]), np.array([[0, 1.0, 0]]))
        e1 = a - (a * Tb).sum(1, keepdims=True) * Tb
        e1 /= np.linalg.norm(e1, axis=1, keepdims=True)
        e2 = np.cross(Tb, e1)
        X = c[None, :, None] * e1[:, None, :] + s[None, :, None] * e2[:, None, :]
        out[j0:j0 + 500] = 0.5 * (rho(X) ** 2).mean(1) * 2 * np.pi
    return out


def support_from_radial(T, r, U):
    pts = T * r[:, None]
    out = np.empty(len(U))
    for j0 in range(0, len(U), 400):
        out[j0:j0 + 400] = (U[j0:j0 + 400] @ pts.T).max(1)
    return out


if __name__ == "__main__":
    NQ, NT = 6000, 40000
    U = fib(NQ)
    T = fib(NT)
    bodies = {"ball": ellipsoid([1, 1, 1]), "ellipsoid_1_2_0.5": ellipsoid([1, 2, 0.5]),
              "cube": polytope(np.array([[s1, s2, 1.0] for s1 in (1, -1) for s2 in (1, -1)])),
              "octahedron": polytope(np.eye(3)), "cylinder": cylinder()}
    bodies.update({f"l{p}": lp(p) for p in (1.2, 1.5, 3.0, 6.0)})
    bodies["cuboctahedron"] = polytope(np.array([[1, 1, 0], [1, -1, 0], [1, 0, 1], [1, 0, -1], [0, 1, 1], [0, 1, -1.0]]))
    bodies["prism_hex"] = polytope(np.array([[np.cos(k * np.pi / 3), np.sin(k * np.pi / 3), 0.8] for k in range(6)]))
    for s in range(6):
        V = rng.normal(size=(int(rng.integers(5, 16)), 3)) * np.array([1, 1 + s / 3, 1 / (1 + s / 4)])
        bodies[f"random_polytope_{s}"] = polytope(V)
    out, lines = {}, []
    for name, (rho, h) in bodies.items():
        pk = psi_terms(rho(U), h(U))
        rI = section_radial(rho, T)
        rIU = section_radial(rho, U)
        hI = support_from_radial(T, rI, U)
        pl = psi_terms(rIU, hI)
        q = np.log(pl) / np.log(pk) if pk < 1 - 1e-4 else float("nan")
        out[name] = dict(Psi_K=float(pk), Psi_IK=float(pl), q=float(q))
        m = pl - pk
        flag = "OK" if m > 2e-3 else ("MARGINAL" if m > -2e-3 else "FAIL")
        line = f"{name:20s} Psi(K)={pk:.5f} Psi(IK)={pl:.5f} margin={m:+.4f} q={q:.3f} {flag}"
        print(line, flush=True)
        lines.append(line)
        json.dump(out, open("santalo_3d.json", "w"), indent=1)
        open("santalo_3d.txt", "w").write("\n".join(lines) + "\n")
