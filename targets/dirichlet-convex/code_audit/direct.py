"""Independent direct computation of L_lambda and L~_lambda for an axis-parallel centred ellipse
{x^2/A^2 + y^2/B^2 <= 1} (A = lambda*a, B = lambda*b in lattice units).

L  = int_Q |sum_{k in Z^2, k in ellipse} e(k.xi)| dxi, computed as: for each xi_2 on a midpoint grid of [0,1/2]
     (|D| is even in xi_2), column coefficients c_m = D_{N_m}(xi_2) (Dirichlet kernel), then the cosine series in
     xi_1 on an oversampled FFT grid; mean of |D|.
L~ = int_Q |D~|, D~(xi) = A B J_1(2 pi H)/H, H = sqrt(A^2 xi_1^2 + B^2 xi_2^2); after zeta = (A xi_1, B xi_2):
     L~ = int_0^Rmax |J_1(2 pi r)| Theta(r) dr, Theta(r) = angular measure of the circle of radius r inside
     [-A/2,A/2]x[-B/2,B/2]  (a radial formula, different from the constructor's angular one).
"""
import sys
import numpy as np
from scipy.special import j0, j1


def L_direct(A, B, over=8, chunk=64):
    M = int(np.floor(A))
    m = np.arange(-M, M + 1)
    Nm = np.floor(B * np.sqrt(np.maximum(0.0, 1.0 - (m / A) ** 2)) + 1e-12).astype(np.int64)
    # FFT length in xi_1
    n1 = 1
    while n1 < over * (2 * M + 1):
        n1 *= 2
    Nmax = Nm.max()
    n2 = int(np.ceil(over * (2 * Nmax + 1) / 2.0))  # points on [0,1/2]
    xi2 = (np.arange(n2) + 0.5) / (2.0 * n2)
    total = 0.0
    for s in range(0, n2, chunk):
        x2 = xi2[s:s + chunk]
        sx = np.sin(np.pi * x2)[:, None]
        # Dirichlet kernel D_N(t) = sin((2N+1) pi t)/sin(pi t)
        c = np.sin((2 * Nm[None, :] + 1) * np.pi * x2[:, None]) / sx
        arr = np.zeros((len(x2), n1))
        arr[:, :2 * M + 1] = c  # coefficient of e(m xi_1) for m=-M..M, placed at index m+M
        F = np.fft.fft(arr, axis=1)  # sum_j c_j e(-j xi), xi = k/n1 ; |.| invariant under shift and conj
        total += np.abs(F).mean(axis=1).sum()
    return total / n2, int(Nm.sum() * 1)  # (L, rough count)


def j1_zeros_r(Rmax):
    """Zeros of J_1(2 pi r) in (0, Rmax): McMahon start, Newton refinement."""
    K = int(2 * Rmax) + 3
    beta = (np.arange(1, K + 1) + 0.25) * np.pi
    x = beta - 0.375 / beta
    for _ in range(4):
        x = x - j1(x) / (j0(x) - j1(x) / x)
    r = x / (2 * np.pi)
    return r[r < Rmax]


def Ltilde(A, B):
    Rmax = 0.5 * np.hypot(A, B)
    # panels end at the kinks of |J_1(2 pi r)| (its zeros) and of the angular measure (r = B/2, A/2)
    xg, wg = np.polynomial.legendre.leggauss(24)
    edges = np.unique(np.concatenate([[0.0, Rmax, 0.5 * B, 0.5 * A], j1_zeros_r(Rmax)]))
    edges = edges[edges <= Rmax]
    lo, hi = edges[:-1], edges[1:]
    r = (0.5 * (hi - lo))[:, None] * xg[None, :] + (0.5 * (hi + lo))[:, None]
    w = (0.5 * (hi - lo))[:, None] * wg[None, :]
    th = np.empty_like(r)
    a2, b2 = 0.5 * A, 0.5 * B
    th[:] = 2 * np.pi
    m1 = (r > b2) & (r <= a2)
    th[m1] = 4 * np.arcsin(b2 / r[m1])
    m2 = r > a2
    th[m2] = 4 * (np.arcsin(np.minimum(1, b2 / r[m2])) - np.arccos(np.minimum(1, a2 / r[m2])))
    return float(np.sum(w * np.abs(j1(2 * np.pi * r)) * th))


if __name__ == "__main__":
    over = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    ratios = [int(x) for x in sys.argv[2].split(",")] if len(sys.argv) > 2 else [1, 4, 16, 64]
    Ys = [float(x) for x in sys.argv[3].split(",")] if len(sys.argv) > 3 else [25.0, 50.0, 100.0]
    for ratio in ratios:
        for Y in Ys:
            B = Y + 0.37          # lambda = B, b = 1, a = ratio (exact aspect ratio)
            A = ratio * B
            L, _ = L_direct(A, B, over=over)
            Lt = Ltilde(A, B)
            line = (f"a/b={ratio:4d} lam=B={B:8.2f} A={A:9.2f}  L={L:10.4f}  Lt={Lt:10.4f}  L/Lt={L/Lt:7.4f}  "
                    f"L/sqrt(lam)={L/np.sqrt(B):7.4f}  Lt/sqrt(lam)={Lt/np.sqrt(B):7.4f}  over={over}")
            print(line, flush=True)
