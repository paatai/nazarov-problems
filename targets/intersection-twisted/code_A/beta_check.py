"""Numerical check (evidence only) of the Busemann-ratio monotonicity in R^3.

beta(K) = |IK| / |K|^{n-1};  claim: beta(K) <= beta(IK) <= beta(ball) = 3 pi^2 / 4  (n = 3),
and the Lutwak identity  V~_1(K, I^2 K) = |IK|.

rho_{IK}(u) = (1/(n-1)) * int_{S^{n-1} cap u^perp} rho_K^{n-1}  (n = 3: (1/2) int_0^{2pi} rho^2 dt).
Single-threaded numpy.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np

NT = 96          # points on each great circle (trapezoid; spectral for smooth data)
NZ, NPHI = 48, 96  # sphere quadrature: Gauss-Legendre in z times trapezoid in phi


def sphere_quad(nz=NZ, nphi=NPHI):
    z, wz = np.polynomial.legendre.leggauss(nz)
    phi = 2 * np.pi * np.arange(nphi) / nphi
    Z, PHI = np.meshgrid(z, phi, indexing="ij")
    s = np.sqrt(1 - Z ** 2)
    X = np.stack([s * np.cos(PHI), s * np.sin(PHI), Z], axis=-1).reshape(-1, 3)
    W = (wz[:, None] * np.full(nphi, 2 * np.pi / nphi)[None, :]).reshape(-1)
    return X, W


def circle_frames(U):
    """Orthonormal e1, e2 spanning U^perp for each row of U."""
    a = np.where(np.abs(U[:, [0]]) < 0.9, np.array([[1.0, 0, 0]]), np.array([[0, 1.0, 0]]))
    e1 = np.cross(U, a)
    e1 /= np.linalg.norm(e1, axis=1, keepdims=True)
    e2 = np.cross(U, e1)
    return e1, e2


T = 2 * np.pi * np.arange(NT) / NT
CT, ST = np.cos(T), np.sin(T)


def radon_power(f, U, power=2, chunk=4000):
    """(1/2) * int_{S^2 cap u^perp} f^power, for each row u of U (n = 3)."""
    out = np.empty(len(U))
    for i in range(0, len(U), chunk):
        Uc = U[i:i + chunk]
        e1, e2 = circle_frames(Uc)
        P = e1[:, None, :] * CT[None, :, None] + e2[:, None, :] * ST[None, :, None]
        vals = f(P.reshape(-1, 3)).reshape(len(Uc), NT)
        out[i:i + chunk] = 0.5 * (vals ** power).sum(axis=1) * (2 * np.pi / NT)
    return out


def make_I(f):
    return lambda P: radon_power(f, P)


def vol(f, X, W):
    return (f(X) ** 3 * W).sum() / 3.0


def bodies():
    def lp(p, a=(1.0, 1.0, 1.0)):
        a = np.array(a)
        return lambda P: 1.0 / (np.sum(np.abs(P / a) ** p, axis=1) ** (1.0 / p))

    def harm(eps):
        # smooth, NOT origin-symmetric, non-ellipsoidal star body
        return lambda P: 1.0 + eps * (P[:, 0] ** 4 - 0.75 * P[:, 1] ** 2 * P[:, 2] ** 2) + 0.3 * eps * P[:, 0] * P[:, 1] ** 2

    def ell(a):
        a = np.array(a)
        return lambda P: 1.0 / np.sqrt(np.sum((P / a) ** 2, axis=1))

    return {
        "ball": ell((1, 1, 1)),
        "ellipsoid(1,2,0.5)": ell((1, 2, 0.5)),
        "l4-ball": lp(4),
        "l1.5-ball": lp(1.5),
        "l6-box(1,1.5,0.7)": lp(6, (1, 1.5, 0.7)),
        "harmonic eps=0.5 (non-symmetric)": harm(0.5),
        "harmonic eps=1.5 (non-symmetric)": harm(1.5),
    }


def main():
    X, W = sphere_quad()
    beta_ball = 3 * np.pi ** 2 / 4
    print(f"beta(ball) = 3 pi^2/4 = {beta_ball:.10f};  NT={NT}, sphere grid {NZ}x{NPHI}")
    print(f"{'body':36s} {'beta(K)':>14s} {'beta(IK)':>14s} {'beta(I^2K)':>14s} {'|IK|-V1(K,I2K)':>16s}")
    for name, f in bodies().items():
        fI = make_I(f)
        fII = make_I(fI)
        vK = vol(f, X, W)
        rI = fI(X)
        vI = (rI ** 3 * W).sum() / 3
        rII = fII(X)
        vII = (rII ** 3 * W).sum() / 3
        V1 = (f(X) ** 2 * rII * W).sum() / 3
        fIII = make_I(fII)
        # beta(I^2 K) needs |I^3 K|; evaluate on a coarser sphere grid to keep the cost moderate
        X2, W2 = sphere_quad(24, 48)
        vII_c = (fII(X2) ** 3 * W2).sum() / 3
        vIII_c = (fIII(X2) ** 3 * W2).sum() / 3
        b0, b1, b2 = vI / vK ** 2, vII / vI ** 2, vIII_c / vII_c ** 2
        print(f"{name:36s} {b0:14.10f} {b1:14.10f} {b2:14.10f} {vI - V1:16.3e}")


if __name__ == "__main__":
    main()
