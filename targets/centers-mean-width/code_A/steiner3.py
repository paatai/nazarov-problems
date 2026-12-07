"""Steiner point versus centroid / boundary centroid in R^3 with the width normalization (claims C5, C7, C8).

Wedge W(L,a,tau) = {0<=t<=1, |y| <= L + a t, |z| <= tau (1-t)}: x-width 1.
"""
import numpy as np
from scipy.spatial import ConvexHull
from scipy.integrate import quad
from poly3 import volume_centroid, boundary_centroid, steiner_point, width


def Phi3(a):
    return 0.5 * (1 + a / np.sqrt(1 + a * a))


def wedge_vertices(L, a, tau):
    V = [(0, sy * L, sz * tau) for sy in (-1, 1) for sz in (-1, 1)] + [(1, sy * (L + a), 0) for sy in (-1, 1)]
    return np.array(V, float)


def wedge_exact(L, a, tau):
    cx = (2 * L + a) / (6 * L + 2 * a)
    # s_x = E_omega Phi_3(a|cos| - tau|sin|), omega uniform on the circle; by symmetry average over [0, pi/2]
    sx = quad(lambda p: Phi3(a * np.cos(p) - tau * np.sin(p)), 0, np.pi / 2, limit=400, points=[np.arctan2(a, tau)])[0] / (np.pi / 2)
    top = np.sqrt(1 + tau**2) * (2 * L + a)          # area of each of the faces z = +-tau(1-t)
    top_x = (L / 2 + a / 3) / (L + a / 2)
    side = np.sqrt(1 + a**2) * tau                    # area of each of the faces y = +-(L + a t)
    back = 4 * L * tau
    cbx = (2 * top * top_x + 2 * side / 3) / (back + 2 * top + 2 * side)
    return sx, cx, cbx


if __name__ == "__main__":
    print("check of the closed forms against the polytope code (moderate parameters):")
    for (L, a, tau) in [(3.0, 2.0, 0.7), (20.0, 5.0, 2.0), (50.0, 30.0, 4.0)]:
        P = wedge_vertices(L, a, tau)
        s, _ = steiner_point(P)
        c, _ = volume_centroid(P)
        cb, _ = boundary_centroid(P)
        sx, cx, cbx = wedge_exact(L, a, tau)
        print(f"  L={L},a={a},tau={tau}:  s_x {s[0]:.10f} vs {sx:.10f};  c_x {c[0]:.10f} vs {cx:.10f};  c_dx {cb[0]:.10f} vs {cbx:.10f}")
    print("\n(s - c)/w along the wedge sequence tau=1, a=10^k, L=10^(2k)  (conjectured limit 2/3):")
    for k in range(1, 7):
        sx, cx, cbx = wedge_exact(10.0 ** (2 * k), 10.0**k, 1.0)
        print(f"  k={k}: s_x={sx:.8f}  c_x={cx:.8f}  s_x - c_x = {sx - cx:.8f}")
    print("\n(s - c_d)/w along tau=10^k, a=10^(2k), L=10^(3k)  (limit 3/4):")
    for k in range(1, 6):
        sx, cx, cbx = wedge_exact(10.0 ** (3 * k), 10.0 ** (2 * k), 10.0**k)
        print(f"  k={k}: s_x={sx:.8f}  c_dx={cbx:.8f}  s_x - c_dx = {sx - cbx:.8f}")

    # random prismatoids conv(P0 x {0}, P1 x {1}) with multi-scale anisotropic polygons
    rng = np.random.default_rng(7)

    def rand_poly(k):
        th = np.sort(rng.uniform(0, 2 * np.pi, k))
        pts = np.stack([np.cos(th), np.sin(th)], 1) * np.exp(rng.normal(size=(1, 2)) * 2.5)
        R = rng.normal(size=(2, 2))
        Q, _ = np.linalg.qr(R)
        return pts @ Q.T * np.exp(rng.normal() * 2) + rng.normal(size=(1, 2)) * np.exp(rng.normal() * 2)

    best_sc, best_scb = -1, -1
    for trial in range(6000):
        P0, P1 = rand_poly(rng.integers(3, 7)), rand_poly(rng.integers(1, 7))
        P = np.vstack([np.hstack([np.zeros((len(P0), 1)), P0]), np.hstack([np.ones((len(P1), 1)), P1])])
        try:
            P = P[ConvexHull(P).vertices]
            s, _ = steiner_point(P)
            c, _ = volume_centroid(P)
            cb, _ = boundary_centroid(P)
        except Exception:
            continue
        for sgn in (1, -1):
            best_sc = max(best_sc, sgn * (s[0] - c[0]))
            best_scb = max(best_scb, sgn * (s[0] - cb[0]))
    print(f"\nrandom prismatoids (6000): max (s-c)_x = {best_sc:.5f} (conj. sup 2/3),  max (s-c_d)_x = {best_scb:.5f} (lower bound 3/4)")
