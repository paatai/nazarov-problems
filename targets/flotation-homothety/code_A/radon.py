"""Numerical smooth Radon bodies (h(theta) rho(theta+pi/2) = c) by iterating the involution
T(K) = c R^{-1} K°, i.e. h_new = (h + c / rho(. + pi/2)) / 2, and tests of Lemmas 6-8:
  * conjugacy: normal at y(theta) is perpendicular to x(theta);
  * centro-affine relation k(x) k(x*) = c^{-4}, k = kappa / h^3;
  * Psi_2 = -(1/6)|x|^3 kappa(y) on Radon bodies;
  * the order-lam^2 solvability defect  Psi_2 - Psi_2 o psi  (nonzero unless ellipse).
"""
import numpy as np
from body import Body

N = 256  # grid size on [0, 2pi)
TH = 2 * np.pi * np.arange(N) / N


def coeffs(vals, kmax):
    c = np.fft.rfft(vals) / N
    a = 2 * c.real; b = -2 * c.imag
    a[0] = c[0].real
    a, b = a[:kmax + 1].copy(), b[:kmax + 1].copy()
    a[1::2] = 0; b[1::2] = 0  # origin-symmetric
    return a, b


def radon_from(h0, kmax=60, iters=60, verbose=False):
    a, b = coeffs(h0(TH), kmax)
    for it in range(iters):
        K = Body(a, b)
        rho_perp = np.array([K.rho(t + np.pi / 2) for t in TH])
        F = K.h(TH) * rho_perp
        c = np.exp(np.mean(np.log(F)))
        hn = 0.5 * (K.h(TH) + c / rho_perp)
        a, b = coeffs(hn, kmax)
        dev = np.max(np.abs(F / c - 1))
        if verbose:
            print(it, "max|F/c-1| =", dev)
        if dev < 1e-12:
            break
    return Body(a, b), c


def analyse(K, c, M=48):
    out = []
    for t in 2 * np.pi * np.arange(M) / M * 0.5:  # theta in [0, pi)
        x = K.x(t)
        py = K.normal_of_direction(t + np.pi / 2)  # psi(theta)
        y = K.x(py)
        F = x[0] * y[1] - x[1] * y[0]
        perp = np.dot(np.array([np.cos(py), np.sin(py)]), x) / np.linalg.norm(x)  # normal at y . x/|x|
        kx = 1 / K.r(t) / K.h(t) ** 3
        ky = 1 / K.r(py) / K.h(py) ** 3
        P2 = K.Psi2(t)
        P2alt = -np.linalg.norm(x) ** 3 / K.r(py) / 6
        P2psi = K.Psi2(py)
        out.append((t, F / c - 1, perp, kx * ky * c ** 4 - 1, P2, P2alt, P2 - P2psi, kx, ky))
    return np.array(out)


if __name__ == "__main__":
    for eps in [0.01, 0.02]:
        K, c = radon_from(lambda t: 1 + eps * np.cos(6 * t) + 0.3 * eps * np.sin(10 * t), verbose=False)
        th = np.linspace(0, 2 * np.pi, 4000)
        print(f"eps={eps}: c={c:.12f}, min radius of curvature {np.min(K.r(th)):.4f}")
        print("  coefficients a_k (k=0..16):", np.round(K.a[:17], 8))
        A = analyse(K, c)
        print("  max |F/c - 1|           =", np.max(np.abs(A[:, 1])))
        print("  max |<n_y, x/|x|>|       =", np.max(np.abs(A[:, 2])), " (conjugacy: normal at y perp x)")
        print("  max |k(x)k(y)c^4 - 1|    =", np.max(np.abs(A[:, 3])), " (centro-affine relation)")
        print("  max |Psi2 - (-|x|^3 kappa(y)/6)| =", np.max(np.abs(A[:, 4] - A[:, 5])))
        print("  max |Psi2 - Psi2 o psi|  =", np.max(np.abs(A[:, 6])), " (order-lam^2 solvability defect)")
        print("  max |k(x) - k(y)|/k      =", np.max(np.abs(A[:, 7] - A[:, 8]) / A[:, 7]))
        # linear prediction near the disc: Psi2 - Psi2 o psi ~ (k^2-4)/3 * f_2, f_2 = 2 mod 4 part of h - 1
        f2 = lambda t: sum(K.a[k] * np.cos(k * t) + K.b[k] * np.sin(k * t) for k in range(2, len(K.a), 4))
        pred = np.array([sum(((k * k - 4) / 3) * (K.a[k] * np.cos(k * t) + K.b[k] * np.sin(k * t))
                             for k in range(2, len(K.a), 4)) for t in A[:, 0]])
        print("  linear prediction check: max|defect - pred| / max|pred| =",
              np.max(np.abs(A[:, 6] - pred)) / np.max(np.abs(pred)))
