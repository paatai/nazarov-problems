"""Paper audit 1, re-review round 1: independent checks of two statements of the Method paragraph of Section 8 of ../main.tex,
and an illustration of the corner localisation for W_O.

(a) closed square: grid value of L_N on the M x M grid, M = 8(3N+1), against the exact value ||{0,...,N}||^2;
(b) ||Q_8|| = ||{0,...,7}||^2 on the grids M = 256 and M = 1024, against the exact value.
Both norms factor over the coordinates, so only one-dimensional sums are needed.  The exact one-dimensional norm
int_0^1 |sin(pi K t)/sin(pi t)| dt is computed by 30-point Gauss-Legendre quadrature between consecutive zeros t = j/K.
(c) W_O coincides with [0,1]^2 on (1-eta, 1+eta)^2, eta = 1/2 - 1/e.  For Phi = Phi1 x Phi1 with Phi1 smooth, supported in
(0.87, 1.13), equal to 1 on [0.95, 1.05], and phi1 the inverse Fourier transform of Phi1, Young's inequality gives
L_N(W_O) >= (||K_N||_1 / ||phi1||_{L^1(R)})^2 with K_N(t) = sum_{k <= N} Phi1(k/N) e(kt).  Printed: this explicit bound
next to ln^2 N (numerical values; the bound is of order ln^2 N because ||K_N||_1 >= c ln N).
Single-threaded numpy, under a minute.  Usage: python3 rereview1_checks.py
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np

X, Wt = np.polynomial.legendre.leggauss(30)


def dirichlet_abs(K, t):
    """|sum_{k=0}^{K-1} e(kt)| = |sin(pi K t) / sin(pi t)|, with value K at integers."""
    t = np.asarray(t, dtype=float)
    s = np.sin(np.pi * t)
    out = np.full_like(t, float(K))
    nz = np.abs(s) > 1e-15
    out[nz] = np.abs(np.sin(np.pi * K * t[nz]) / s[nz])
    return out


def exact_norm_1d(K):
    total = 0.0
    for j in range(K):
        a, b = j / K, (j + 1) / K
        t = 0.5 * (b - a) * X + 0.5 * (a + b)
        total += 0.5 * (b - a) * np.dot(Wt, dirichlet_abs(K, t))
    return total


def grid_norm_1d(K, M):
    return dirichlet_abs(K, np.arange(M) / M).mean()


print("(a) closed square, K = N+1 points per side, grid M = 8(3N+1)")
print("N | grid ||{0..N}||^2 | exact ||{0..N}||^2 | grid - exact")
for N in (16, 32, 64, 128, 256, 384):
    M = 8 * (3 * N + 1)
    g, e = grid_norm_1d(N + 1, M) ** 2, exact_norm_1d(N + 1) ** 2
    print(f"{N} | {g:.5f} | {e:.5f} | {g - e:+.5f}")
print("(b) ||Q_8|| = ||{0..7}||^2")
e8 = exact_norm_1d(8) ** 2
print(f"exact {e8:.5f}")
for M in (256, 1024, 2048):
    print(f"grid M = {M}: {grid_norm_1d(8, M) ** 2:.5f}")


def smooth_step(x):
    x = np.clip(x, 0.0, 1.0)
    a = np.where(x > 0, np.exp(-1.0 / np.maximum(x, 1e-300)), 0.0)
    b = np.where(x < 1, np.exp(-1.0 / np.maximum(1.0 - x, 1e-300)), 0.0)
    return a / (a + b)


A_, B_, C_, D_ = 0.87, 0.95, 1.05, 1.13


def Phi1(u):
    u = np.asarray(u, dtype=float)
    return np.where(u <= 1.0, smooth_step((u - A_) / (B_ - A_)), smooth_step((D_ - u) / (D_ - C_)))


print("(c) corner localisation for W_O; eta = 1/2 - 1/e =", f"{0.5 - np.exp(-1):.4f}", "(support of Phi1 inside (1-eta, 1+eta))")
du = 1e-4
u = np.arange(A_, D_ + du / 2, du)
w = Phi1(u) * du
dy = 0.005
y = np.arange(-600.0, 600.0, dy)
phi_abs = np.empty_like(y)
for i in range(0, len(y), 2000):
    yy = y[i:i + 2000]
    phi_abs[i:i + 2000] = np.abs(np.exp(2j * np.pi * np.outer(yy, u - 1.0)) @ w)
norm_phi = phi_abs.sum() * dy
print(f"||phi1||_L1(R) = {norm_phi:.4f}")
print("N | ||K_N||_1 | explicit lower bound for L_N(W_O) | ln^2 N")
for N in (16, 32, 64, 128, 256, 384, 1024, 4096):
    k = np.arange(int(np.ceil(A_ * N)), N + 1)
    c = Phi1(k / N)
    M = 64 * N
    coef = np.zeros(M, dtype=complex)
    coef[k] = c
    KN = np.abs(np.fft.ifft(coef)) * M
    nk = KN.mean()
    print(f"{N} | {nk:.4f} | {(nk / norm_phi) ** 2:.4f} | {np.log(N) ** 2:.4f}")
