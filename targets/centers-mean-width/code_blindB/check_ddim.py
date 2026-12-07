"""d-dimensional check (d = 4, 5) of the two-scale family K_eps = {0<=t<=1, |y|_inf<=eps l(t), 0<=z<=eps^2 t}:
centroid and boundary centroid from a Qhull triangulation, versus the closed forms of blind_reconstruction_B.md §2.
Mean width by Monte Carlo over directions (evidence only).
"""
import itertools
import numpy as np
from math import factorial, sqrt
from scipy.spatial import ConvexHull
from check_families import I, gamma_d, D


def centers(V):
    H = ConvexHull(V)
    d = V.shape[1]
    p = V[H.vertices].mean(axis=0)
    vol = 0.0
    mom = np.zeros(d)
    area = 0.0
    bmom = np.zeros(d)
    for simp in H.simplices:
        P = V[simp]
        tv = abs(np.linalg.det(P - p)) / factorial(d)
        vol += tv
        mom += tv * (p + P.sum(axis=0)) / (d + 1)
        E = P[1:] - P[0]
        G = E @ E.T
        ta = sqrt(max(np.linalg.det(G), 0.0)) / factorial(d - 1)
        area += ta
        bmom += ta * P.mean(axis=0)
    return mom / vol, bmom / area


def body(d, lam, eps):
    n = d - 2
    pts = []
    for t in (0.0, 1.0):
        l = (1 - lam) * (1 - t) + lam * t
        for signs in itertools.product((-1, 1), repeat=n):
            for z in sorted({0.0, eps ** 2 * t}):
                pts.append([t] + [s * eps * l for s in signs] + [z])
    return np.unique(np.array(pts), axis=0)


def closed_form(d, lam, eps):
    n = d - 2
    I0, I1, I2 = I(0, lam, n), I(1, lam, n), I(2, lam, n)
    J1, J2 = I(1, lam, n - 1), I(2, lam, n - 1)
    lp = 2 * lam - 1
    s4 = sqrt(1 + eps ** 4)
    sl = sqrt(1 + eps ** 2 * lp ** 2)
    num = (1 + s4) * I1 + lam ** n * eps ** 2 + n * eps * sl * J2
    den = (1 + s4) * I0 + lam ** n * eps ** 2 + n * eps * sl * J1
    return I2 / I1, num / den


def mc_wbar(V, n=400000, seed=1):
    rng = np.random.default_rng(seed)
    U = rng.standard_normal((n, V.shape[1]))
    U /= np.linalg.norm(U, axis=1, keepdims=True)
    S = V @ U.T
    return (S.max(axis=0) - S.min(axis=0)).mean()


if __name__ == "__main__":
    for d in (4, 5):
        Dd, lam = D(d)
        for eps in (0.1, 0.03, 0.01):
            V = body(d, lam, eps)
            c, cb = centers(V)
            ct, cbt = closed_form(d, lam, eps)
            w = mc_wbar(V)
            print(f"d={d} lam={lam:.5f} eps={eps}: c_t={c[0]:.9f} (closed {ct:.9f}) cb_t={cb[0]:.9f} (closed {cbt:.9f}) "
                  f"|c_y|max={np.abs(c[1:-1]).max():.1e} |c-cb|={np.linalg.norm(c-cb):.6f} wbar_MC={w:.5f} ratio={np.linalg.norm(c-cb)/w:.5f}")
        print(f"   limits: D_d={Dd:.6f}, gamma_d={gamma_d(d):.6f}, D_d/gamma_d={Dd/gamma_d(d):.6f}")
