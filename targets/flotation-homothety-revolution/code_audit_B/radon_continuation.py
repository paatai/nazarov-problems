# Curated by Paata Ivanisvili
# Branches from lambda = 0: Newton's method for K_delta = lambda K started from non-elliptic Radon bodies, far from the disc.
# Radon body: an l_p arc G1 in the first quadrant, the conjugate arc Y = X'/det(X,X') in the second quadrant, and their negatives.
import sys
import numpy as np
from common import Body, gauss_newton, cap_residual

N = 20
KS = np.arange(4, 2 * N + 1, 2).astype(float)
nk = len(KS)
PHI = np.pi * np.arange(200) / 200
q = np.linspace(0, np.pi, 721)


def radon_start(p, tilt):
    """even Fourier modes 4..2N of h after a linear map that removes the second harmonics."""
    u = np.linspace(0, np.pi / 2, 4001)[1:-1]
    x, y = np.cos(u) ** (2 / p), np.sin(u) ** (2 / p)
    n1, n2 = x ** (p - 1), y ** (p - 1)            # gradient; X' is parallel to (-n2, n1), det(X, (-n2,n1)) = 1
    pts = np.concatenate([np.stack([x, y], 1), np.stack([-n2, n1], 1)])
    c, s = np.cos(tilt), np.sin(tilt)
    pts = pts @ np.array([[1, 0.5], [0, 1.0]]) @ np.array([[c, s], [-s, c]])
    ph = np.pi * np.arange(2048) / 2048
    th = np.stack([np.cos(ph), np.sin(ph)])
    T = np.eye(2)
    for _ in range(200):                          # perimeter-minimising position: second harmonics of h vanish
        h = np.abs(pts @ T @ th).max(0)
        c2, s2 = 2 * np.mean(h * np.cos(2 * ph)), 2 * np.mean(h * np.sin(2 * ph))
        A = np.array([[c2, s2], [s2, -c2]]) / h.mean()
        T = T @ (np.eye(2) - A)
        T /= np.sqrt(np.linalg.det(T))
    h = np.abs(pts @ T @ th).max(0)
    F = np.fft.rfft(h / h.mean()) / 2048
    idx = (KS / 2).astype(int)
    v = np.concatenate([2 * F.real[idx], -2 * F.imag[idx]])
    damp = np.exp(-0.002 * KS ** 2)
    v *= np.tile(damp, 2)
    while Body(KS, v[:nk], v[nk:]).R(q).min() < 0.03:
        v *= 0.97
    return v, abs(F[1])


for p in (2.3, 3.0, 5.0, 20.0):
    v, c2 = radon_start(p, 0.3)
    a0 = np.abs(Body(KS, v[:nk], v[nk:]).h(q) - 1).max()
    print(f"Radon start p={p}: max|h-1|={a0:.4f}, second harmonic {c2:.1e}", flush=True)
    for lam in (0.03, 0.1, 0.2, 0.35, 0.6):
        r0 = np.linalg.norm(cap_residual(v, lam, KS, PHI, jac=False)[0])
        x, r, amp, mr = gauss_newton(v, lam, KS, PHI)
        print(f"    lambda={lam}: residual {r0:.1e} -> {r:.1e}, max|h-1| at the end {amp:.1e}, min R {mr:.3f}", flush=True)
