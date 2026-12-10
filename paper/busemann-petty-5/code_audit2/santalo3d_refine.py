"""Grid dependence of the non-revolution values of Section 5.4 (cube and octahedron in R^3).

By Lemma 2.2 the section function of a polytope K in R^3 is not differentiable at the directions u for which u^perp
contains a pair of opposite edges of K (cube: the 12 directions (+-1,+-1,0)/sqrt2 and permutations; octahedron: +-e_i).
There IK has conical points, so a support function computed as a discrete maximum over grid points errs to first order
in the grid spacing on a set of directions of positive measure.

(a) The paper's own routines (code/santalo_3d.py: Fibonacci grids, discrete maximum) with the h-grid NT refined from
    40000 to 640000 points and the paper's quadrature grid NQ = 6000.
(b) Inner hull approximations P_m of IK (cube-sphere grids, exact section areas of the polytope) with the conical
    points of IK added to the point set; Psi(P_m) = vol(P_m) vol(P_m^o).
Run: python3 santalo3d_refine.py a|b ball|cube|octahedron [N ...]  ->  santalo3d_refine_<a|b>_<body>.txt
"""
import sys
import os
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "code"))
import numpy as np
from scipy.spatial import ConvexHull
from santalo_3d import fib, polytope, section_radial, psi_terms, ellipsoid

out = []


def support_from_radial(T, r, U, chunk=40):
    """Same discrete maximum as code/santalo_3d.py, in smaller chunks."""
    pts = T * r[:, None]
    return np.concatenate([(U[j:j + chunk] @ pts.T).max(1) for j in range(0, len(U), chunk)])


def section_areas(V, E, TH):
    """Areas of conv(V) cap theta^perp for unit vectors TH (m x 3), by intersecting the edges with the plane."""
    d = TH @ V.T
    pts, valid = [], []
    for i, j in E:
        di, dj = d[:, i], d[:, j]
        cross = di * dj < 0
        s = np.where(cross, di / np.where(cross, di - dj, 1), 0)
        pts.append(V[i][None, :] + s[:, None] * (V[j] - V[i])[None, :])
        valid.append(cross)
    for i in range(len(V)):
        pts.append(np.repeat(V[i][None, :], len(TH), 0))
        valid.append(np.abs(d[:, i]) < 1e-14)
    P = np.stack(pts, 1)
    M = np.stack(valid, 1)
    a = np.where(np.abs(TH[:, :1]) < 0.9, np.array([[1.0, 0, 0]]), np.array([[0, 1.0, 0]]))
    b1 = a - np.sum(a * TH, 1, keepdims=True) * TH
    b1 /= np.linalg.norm(b1, axis=1, keepdims=True)
    b2 = np.cross(TH, b1)
    x = np.einsum("mkd,md->mk", P, b1)
    y = np.einsum("mkd,md->mk", P, b2)
    cnt = M.sum(1, keepdims=True)
    cx = np.where(M, x, 0).sum(1, keepdims=True) / cnt
    cy = np.where(M, y, 0).sum(1, keepdims=True) / cnt
    order = np.argsort(np.where(M, np.arctan2(y - cy, x - cx), np.inf), 1)
    xs, ys = np.take_along_axis(x, order, 1), np.take_along_axis(y, order, 1)
    idx = np.arange(P.shape[1])[None, :]
    nxt = np.where(idx + 1 < cnt, idx + 1, 0)
    term = np.where(idx < cnt, xs * np.take_along_axis(ys, nxt, 1) - ys * np.take_along_axis(xs, nxt, 1), 0.0)
    return 0.5 * np.abs(term.sum(1))


def cube_sphere(N):
    g = np.tan(np.pi / 4 * (2 * (np.arange(N) + 0.5) / N - 1))
    U, W = np.meshgrid(g, g)
    U, W = U.ravel(), W.ravel()
    faces = []
    for ax in range(3):
        for sg in (1, -1):
            X = np.zeros((len(U), 3))
            X[:, ax] = sg
            X[:, (ax + 1) % 3] = U
            X[:, (ax + 2) % 3] = W
            faces.append(X)
    X = np.concatenate(faces)
    return X / np.linalg.norm(X, axis=1, keepdims=True)


Vc = np.array([[sx, sy, sz] for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)], float)
Ec = [(i, j) for i in range(8) for j in range(i + 1, 8) if np.sum(np.abs(Vc[i] - Vc[j])) == 2]
Vo = np.concatenate([np.eye(3), -np.eye(3)])
Eo = [(i, j) for i in range(6) for j in range(i + 1, 6) if abs(Vo[i] @ Vo[j]) < 0.5]


def say(s=""):
    print(s, flush=True)
    out.append(s)


psiB = (4 * np.pi / 3) ** 2
bodies = {"cube": (polytope(np.array([[s1, s2, 1.0] for s1 in (1, -1) for s2 in (1, -1)])), Vc, Ec),
          "octahedron": (polytope(np.eye(3)), Vo, Eo)}
special = {"cube": np.array([[a, b, 0] for a in (1, -1) for b in (1, -1)] + [[a, 0, b] for a in (1, -1) for b in (1, -1)]
                            + [[0, a, b] for a in (1, -1) for b in (1, -1)], float) / np.sqrt(2),
           "octahedron": np.concatenate([np.eye(3), -np.eye(3)])}

def main(part, name, Ns):
    pk = 6 / np.pi ** 2
    if part == "a":
        say(f"(a) paper's routines, h_IK by discrete maximum over a Fibonacci grid of NT points ({name})")
        NQ = 6000
        U = fib(NQ)
        rho, h = ellipsoid([1, 1, 1]) if name == "ball" else bodies[name][0]
        rIU = section_radial(rho, U)
        row = []
        for NT in (40000, 160000, 640000):
            T = fib(NT)
            rI = section_radial(rho, T)
            row.append(psi_terms(rIU, support_from_radial(T, rI, U)))
            say(f"  NQ={NQ} NT={NT:6d} {name:10s} Psi(K)={psi_terms(rho(U), h(U)):.5f}  Psi(IK)={row[-1]:.5f}")
        if name != "ball":
            say(f"  {name}: deficit ratio with NT = 640000: {(1-row[-1])/(1-pk):.4f} (paper, NT = 40000: see santalo_3d.txt)")
    else:
        say(f"(b) inner hull approximations with the conical points of IK added ({name})")
        q, _ = np.linalg.qr(np.random.default_rng(3).normal(size=(3, 3)))
        _, V, E = bodies[name]
        vals = []
        for N in Ns:
            TH = np.concatenate([cube_sphere(N) @ q.T, special[name]])
            A = np.concatenate([section_areas(V, E, TH[i:i + 20000]) for i in range(0, len(TH), 20000)])
            hull = ConvexHull(A[:, None] * TH)
            eq = hull.equations
            vals.append(hull.volume * ConvexHull(eq[:, :3] / (-eq[:, 3:4])).volume / psiB)
            say(f"  {name:10s} N={N:4d} ({len(TH)} directions): Psi(P_m)/Psi(B) = {vals[-1]:.6f}")
        rich = [(4 * vals[i + 1] - vals[i]) / 3 for i in range(len(vals) - 1)]
        say(f"  {name:10s} Richardson (N^-2) from successive pairs: " + ", ".join(f"{v:.6f}" for v in rich))
        best = rich[-1]
        say(f"  {name:10s} Psi(K)/Psi(B) = 6/pi^2 = {pk:.6f}; with the last Richardson value: deficit ratio "
            f"{(1-best)/(1-pk):.4f}, exponent log Psi(IK)/log Psi(K) = {np.log(best)/np.log(pk):.4f}")
        say("  paper: cube 0.81033, octahedron 0.73721, ratio 0.670 (octahedron), exponent at most 0.613")
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f"santalo3d_refine_{part}_{name}.txt"), "w").write(
        "\n".join(out) + "\n")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], [int(a) for a in sys.argv[3:]] or [64, 128, 256])
