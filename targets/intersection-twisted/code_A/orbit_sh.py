"""Orbit experiment (evidence only) for I on non-convex star bodies in R^3.

rho_{IK} = (1/2) * Radon_unnormalized(rho_K^2);  Funk-Hecke: Radon_un Y_l = 2*pi*P_l(0) Y_l.
Representation: real-valued functions on a Gauss-Legendre (z) x uniform (phi) grid, spherical-harmonic transforms with
orthonormal associated Legendre functions up to degree L.
Tracked along the orbit K_j = I^j K:
  beta_j = |I K_j| / |K_j|^2            (non-decreasing by Lemma 1; = 3 pi^2/4 iff ellipsoid)
  D_j    = max/min of the radial function of M_j^{-1/2} K_j, M_j = inertia matrix of K_j; D_j >= d_BM(K_j, B_3).
Single-threaded numpy.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import numpy as np

L = int(sys.argv[1]) if len(sys.argv) > 1 else 96
NZ = (3 * L) // 2 + 2
NPHI = 3 * L + 2
z, wz = np.polynomial.legendre.leggauss(NZ)
phi = 2 * np.pi * np.arange(NPHI) / NPHI
Z, PHI = np.meshgrid(z, phi, indexing="ij")
S = np.sqrt(1 - Z ** 2)
X = np.stack([S * np.cos(PHI), S * np.sin(PHI), Z], axis=-1)      # (NZ, NPHI, 3)
W = wz[:, None] * (2 * np.pi / NPHI) * np.ones((1, NPHI))           # quadrature weights, sum = 4 pi


def plm_table(x, Lmax):
    """Orthonormal P_l^m(x) (sphere-normalized, Condon-Shortley), shape (Lmax+1, Lmax+1, len(x)) indexed [l, m]."""
    x = np.asarray(x)
    P = np.zeros((Lmax + 1, Lmax + 1, x.size))
    sx = np.sqrt(np.maximum(0.0, 1 - x ** 2))
    pmm = np.full(x.size, np.sqrt(1 / (4 * np.pi)))
    for m in range(Lmax + 1):
        if m > 0:
            pmm = -np.sqrt((2 * m + 1) / (2 * m)) * sx * pmm
        P[m, m] = pmm
        if m + 1 <= Lmax:
            P[m + 1, m] = x * np.sqrt(2 * m + 3) * pmm
        for l in range(m + 2, Lmax + 1):
            a = np.sqrt((4 * l * l - 1) / (l * l - m * m))
            b = np.sqrt(((l - 1) ** 2 - m * m) / (4 * (l - 1) ** 2 - 1))
            P[l, m] = a * (x * P[l - 1, m] - b * P[l - 2, m])
    return P


PT = plm_table(z, L)                                   # [l, m, iz]
ls = np.arange(L + 1)
P0 = np.zeros(L + 1)                                   # Legendre P_l(0)
P0[0] = 1.0
for l in range(2, L + 1, 2):
    P0[l] = -P0[l - 2] * (l - 1) / l
MULT = np.pi * P0                                      # rho_{IK} coefficients = MULT[l] * coeffs(rho^2)


def analysis(f):
    """f real on grid -> complex coefficients a[l, m] (m >= 0) w.r.t. Y_lm = P_lm(z) e^{i m phi}."""
    F = np.fft.rfft(f, axis=1)[:, :L + 1] * (2 * np.pi / NPHI)   # int f e^{-im phi} dphi, shape (NZ, L+1)
    return np.einsum("lmi,i,im->lm", PT, wz, F)


def synthesis(a):
    G = np.einsum("lmi,lm->im", PT, a)                           # (NZ, L+1)
    full = np.zeros((NZ, NPHI // 2 + 1), dtype=complex)
    full[:, :L + 1] = G
    full[:, 1:L + 1] *= 1.0                                       # irfft handles the conjugate half
    return np.fft.irfft(full, n=NPHI, axis=1) * NPHI


def eval_at(a, P3, chunk=1500):
    """Evaluate the expansion a at arbitrary unit vectors P3 (N, 3)."""
    out = np.empty(len(P3))
    m = np.arange(L + 1)[:, None]
    for i in range(0, len(P3), chunk):
        Q = P3[i:i + chunk]
        zz = np.clip(Q[:, 2], -1, 1)
        ph = np.arctan2(Q[:, 1], Q[:, 0])
        Pz = plm_table(zz, L)                                     # [l, m, N]
        G = np.einsum("lmn,lm->mn", Pz, a)                        # (L+1, N)
        E = np.exp(1j * m * ph[None, :])
        out[i:i + chunk] = G[0].real + 2 * np.real((G[1:] * E[1:]).sum(axis=0))
    return out


def fibonacci(N=6000):
    k = np.arange(N) + 0.5
    zz = 1 - 2 * k / N
    ph = np.pi * (1 + 5 ** 0.5) * k
    s = np.sqrt(1 - zz ** 2)
    return np.stack([s * np.cos(ph), s * np.sin(ph), zz], axis=1)


FIB = fibonacci()


def vol(rho):
    return (rho ** 3 * W).sum() / 3


def bm_proxy(rho, a_rho):
    # inertia matrix M = int_K x x^T dx = (1/5) int rho^5 theta theta^T
    th = X.reshape(-1, 3)
    w = (rho ** 5 * W).reshape(-1) / 5
    M = (th * w[:, None]).T @ th
    evals, evecs = np.linalg.eigh(M)
    Ainv = evecs @ np.diag(np.sqrt(evals)) @ evecs.T              # A = M^{-1/2}, A^{-1} = M^{1/2}
    v = FIB @ Ainv.T                                              # A^{-1} theta
    nv = np.linalg.norm(v, axis=1)
    psi = v / nv[:, None]
    r = eval_at(a_rho, psi) / nv                                  # rho_{AK}(theta) = rho_K(A^{-1} theta)
    return r.max() / r.min(), np.sqrt(evals.max() / evals.min())


def bodies():
    def spikes(dirs, amp, s):
        def f(P):
            out = np.ones(P.shape[:-1])
            for d in dirs:
                d = np.asarray(d, float) / np.linalg.norm(d)
                c = np.abs(P @ d)
                out = out + amp * np.exp(-(1 - c) / s ** 2)
            return out
        return f

    rng = np.random.default_rng(7)
    expo = [(i, j, k) for i in range(5) for j in range(5) for k in range(5) if 1 <= i + j + k <= 4]
    coef = rng.normal(size=len(expo))

    def random_smooth(P):
        # exp of a random polynomial of degree <= 4 in the coordinates: smooth, non-symmetric, non-convex
        s = sum(c * P[..., 0] ** i * P[..., 1] ** j * P[..., 2] ** k for c, (i, j, k) in zip(coef, expo))
        return np.exp(0.8 * s)

    return {
        "2 spikes (+-e1,+-e2), amp 4, width 0.15": spikes([(1, 0, 0), (0, 1, 0)], 4.0, 0.15),
        "3 spikes (axes), amp 6, width 0.1": spikes([(1, 0, 0), (0, 1, 0), (0, 0, 1)], 6.0, 0.1),
        "1 spike (+-e3), amp 8, width 0.08": spikes([(0, 0, 1)], 8.0, 0.08),
        "random smooth exp(poly)": random_smooth,
    }


def main(nsteps=25):
    beta_ball = 3 * np.pi ** 2 / 4
    # sanity: orthonormality and exactness on a known case
    a1 = analysis(np.ones((NZ, NPHI)))
    print(f"L={L} grid {NZ}x{NPHI};  a00(1)={a1[0,0].real:.12f} (expect {np.sqrt(4*np.pi):.12f})")
    for name, f in bodies().items():
        rho = f(X)
        a_rho = analysis(rho)
        print(f"\n# {name}")
        print(f"{'j':>3s} {'beta_j':>14s} {'beta_ball-beta_j':>17s} {'D_j (>= d_BM)':>14s} {'inertia cond':>13s} {'min rho/mean':>13s}")
        for j in range(nsteps + 1):
            D, cond = bm_proxy(rho, a_rho)
            a_next = MULT[:, None] * analysis(rho ** 2)
            rho_next = synthesis(a_next)
            beta = vol(rho_next) / vol(rho) ** 2
            print(f"{j:3d} {beta:14.10f} {beta_ball - beta:17.3e} {D:14.6f} {cond:13.4f} {rho.min() / rho.mean():13.4e}")
            s = 1.0 / np.mean(rho_next)
            rho, a_rho = rho_next * s, a_next * s


if __name__ == "__main__":
    main()
