"""Sanity check of constructor A, Example 6.2, in n = 3 (generator Delta, G = 1/(4 pi |x-z|)).

H = {z_3 > 0}, s_k = 2^-k, B_k = B(s_k e_3, s_k/4), q = b * sum_k s_k^-2 1_{B_k}, b = 1 (everything is linear in b).
theta_H(x) = G_H q(x) is computed exactly: G_H(1_B)(x) = Phi_B(x) - Phi_B(xbar), Phi_B the free potential of a
uniform unit-density ball (Newton), xbar the reflection of x.
m_K = E^y_x Y = int G_H(x,z) q(z) G_H(z,y) dz / G_H(x,y) at x = (s_K/2) e_3, y = e_3, by tensor Gauss quadrature
over each ball (balls B_k with k <= K do not contain x; B_{K+1} is centred at x and is handled by integrating
in spherical coordinates centred at x, which removes the 1/|x-z| singularity).
Claim to test: sup theta_H bounded (A_n b), while m_K grows linearly in K.
"""
import numpy as np

C3 = 1.0 / (4 * np.pi)
NK = 40  # number of bumps kept (s_40 ~ 1e-12; the tail is negligible for the points used)


def phi_ball(x, c, rho):
    """free potential of the unit-density ball B(c, rho), generator Delta (G = 1/(4 pi r))."""
    r = np.linalg.norm(x - c, axis=-1)
    inside = rho * rho / 2 - r * r / 6
    outside = rho ** 3 / (3 * np.maximum(r, 1e-300))
    return np.where(r <= rho, inside, outside)


def theta_H(x):
    xbar = x * np.array([1, 1, -1.0])
    tot = 0.0
    for k in range(1, NK + 1):
        s = 2.0 ** -k
        c = np.array([0, 0, s])
        tot = tot + s ** -2 * (phi_ball(x, c, s / 4) - phi_ball(xbar, c, s / 4))
    return tot


def G_H(x, z):
    zbar = z * np.array([1, 1, -1.0])
    return C3 * (1 / np.linalg.norm(x - z, axis=-1) - 1 / np.linalg.norm(x - zbar, axis=-1))


def ball_nodes(c, rho, nr=24, nt=24, nphi=24):
    """Gauss nodes/weights on B(c, rho) in spherical coordinates centred at c (weights include r^2 sin)."""
    gr, wr = np.polynomial.legendre.leggauss(nr)
    gt, wt = np.polynomial.legendre.leggauss(nt)
    r = rho * (gr + 1) / 2
    wr = wr * rho / 2
    ct = gt  # cos(theta) in [-1,1]
    ph = 2 * np.pi * (np.arange(nphi) + 0.5) / nphi
    wph = np.full(nphi, 2 * np.pi / nphi)
    R, CT, PH = np.meshgrid(r, ct, ph, indexing="ij")
    W = (wr[:, None, None] * R ** 2) * wt[None, :, None] * wph[None, None, :]
    ST = np.sqrt(1 - CT ** 2)
    pts = np.stack([R * ST * np.cos(PH), R * ST * np.sin(PH), R * CT], axis=-1) + c
    return pts.reshape(-1, 3), W.reshape(-1)


def m_K(K):
    x = np.array([0, 0, 2.0 ** -K / 2])
    y = np.array([0, 0, 1.0])
    gxy = G_H(x[None, :], y[None, :])[0]
    parts = []
    for k in range(1, NK + 1):
        s = 2.0 ** -k
        c = np.array([0, 0, s])
        pts, W = ball_nodes(c, s / 4)
        val = np.sum(W * G_H(x[None, :], pts) * G_H(pts, y[None, :])) * s ** -2 / gxy
        parts.append(val)
    parts = np.array(parts)
    return parts[:K].sum(), parts.sum()


if __name__ == "__main__":
    rng = np.random.default_rng(1)
    best = 0.0
    # candidate maximisers: ball centres, points on the axis, random points near the origin at all scales
    cands = [np.array([0, 0, 2.0 ** -k]) for k in range(1, 30)]
    cands += [np.array([0, 0, t]) for t in np.geomspace(1e-8, 2, 400)]
    for _ in range(4000):
        sc = 10 ** rng.uniform(-8, 0.3)
        v = rng.normal(size=3)
        v[2] = abs(v[2])
        cands.append(sc * v / np.linalg.norm(v))
    vals = np.array([theta_H(c) for c in cands])
    i = int(np.argmax(vals))
    print(f"sup theta_H over {len(cands)} points (b=1): {vals[i]:.6f} at x={cands[i]}")
    print(f"single-ball bound b/(32(n-2)) = {1/32:.6f}")
    print(" K   m_K(k<=K)   m_K(all k)   m_K/K")
    for K in [1, 2, 4, 6, 8, 10, 12, 14, 16]:
        a, t = m_K(K)
        print(f"{K:2d}  {a:10.5f}  {t:10.5f}  {a/K:8.5f}")
