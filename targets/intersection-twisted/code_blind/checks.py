"""Numerical evidence (not proof) for the blind reconstruction of target intersection-twisted.

Checks, in R^3 (n = 3):
  (1) decay exponent of the Funk-Hecke multipliers v_{n,k} of the normalized spherical Radon transform;
  (2) spectral evaluation of rho_{IK} = pi * R(rho_K^2) agrees with direct great-circle quadrature;
  (3) T1: |IK|^3 <= |K|^2 |I^2K| and beta(I^j K) non-decreasing, for non-symmetric star bodies;
  (4) T4: I^m(A B_3) = c_m(A) A^{(m)} B_3 with c_m(A) = pi^{e_m} |det A|^{f_m}, e_m = 2^m - 1, f_m = (2^m - (-1)^m)/3.
Single-threaded numpy/scipy; runs in about a minute.
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import eval_legendre, gammaln, sph_harm_y

np.set_printoptions(precision=6)


def v_gamma(n, k):
    return np.exp(gammaln((k + 1) / 2) + gammaln((n - 1) / 2) - gammaln(0.5) - gammaln((k + n - 1) / 2))


def v_product(n, k):
    num = np.prod(np.arange(1, k, 2, dtype=float))
    den = np.prod(np.arange(n - 1, n + k - 2, 2, dtype=float))
    return num / den


print("(1) multipliers v_{n,k}: product formula vs Gamma formula, and k^{(n-2)/2} v_{n,k}")
for n in (3, 4, 5, 7):
    assert all(abs(v_product(n, k) / v_gamma(n, k) - 1) < 1e-12 for k in range(2, 40, 2))
    row = [v_gamma(n, k) * k ** ((n - 2) / 2) for k in (10, 100, 1000, 10**5)]
    lim = 2 ** ((n - 2) / 2) * np.exp(gammaln((n - 1) / 2) - gammaln(0.5))
    print(f"  n={n}: k^((n-2)/2) v = {np.array(row)}  predicted limit {lim:.6f};"
          f"  k^(n-2) v at k=1e5: {v_gamma(n, 10**5) * 1e5 ** (n - 2):.3e}")
for k in (2, 4, 6, 8):
    assert abs(v_product(3, k) - abs(eval_legendre(k, 0.0))) < 1e-14

# ---------------------------------------------------------------- spectral machinery on S^2
LMAX, NZ, NA = 40, 64, 128
z, wz = leggauss(NZ)
TH, PH = np.meshgrid(np.arccos(z), 2 * np.pi * np.arange(NA) / NA, indexing="ij")
W = np.outer(wz, np.full(NA, 2 * np.pi / NA)).ravel()
X = np.stack([np.sin(TH) * np.cos(PH), np.sin(TH) * np.sin(PH), np.cos(TH)], -1).reshape(-1, 3)
cols, degs = [], []
for l in range(LMAX + 1):
    for m in range(-l, l + 1):
        Y = sph_harm_y(l, abs(m), TH.ravel(), PH.ravel())
        y = Y.real if m == 0 else np.sqrt(2) * (-1) ** m * (Y.real if m > 0 else Y.imag)
        cols.append(y)
        degs.append(l)
YM = np.array(cols).T
DEG = np.array(degs)
gram = YM.T @ (W[:, None] * YM)
print(f"\n(2) real SH basis up to degree {LMAX}: max |Gram - Id| = {np.abs(gram - np.eye(len(DEG))).max():.2e}")
MU = np.array([eval_legendre(l, 0.0) for l in range(LMAX + 1)])[DEG]


def I_spectral(rho_vals):
    """rho_{IK} on the grid from rho_K on the grid (n = 3): rho_IK = pi * R(rho_K^2)."""
    c = YM.T @ (W * rho_vals**2)
    return YM @ (np.pi * MU * c), c


def vol(rho_vals):
    return (W * rho_vals**3).sum() / 3.0


def beta(rho_vals, rhoI_vals):
    return vol(rhoI_vals) / vol(rho_vals) ** 2


def rhoI_direct(rho_fun, u, nc=2048):
    u = u / np.linalg.norm(u)
    a = np.cross(u, [1.0, 0.0, 0.0] if abs(u[0]) < 0.9 else [0.0, 1.0, 0.0])
    a /= np.linalg.norm(a)
    b = np.cross(u, a)
    t = 2 * np.pi * np.arange(nc) / nc
    pts = np.cos(t)[:, None] * a + np.sin(t)[:, None] * b
    return 0.5 * (2 * np.pi / nc) * (rho_fun(pts) ** 2).sum()


rng = np.random.default_rng(20261207)


def make_body(scale, seed_shift=0):
    """rho = exp(p(theta)), p a random polynomial of degree <= 3 (not even): a non-symmetric star body."""
    g = np.random.default_rng(1000 + seed_shift)
    lin = g.normal(size=3)
    quad = g.normal(size=(3, 3))
    cub = g.normal(size=(3, 3, 3))

    def rho(P):
        P = P / np.linalg.norm(P, axis=-1, keepdims=True)
        p = P @ lin + np.einsum("...i,ij,...j->...", P, quad, P) + np.einsum("...i,...j,...k,ijk->...", P, P, P, cub)
        return np.exp(scale * p)

    return rho


BETA_BALL = 3 * np.pi**2 / 4
print(f"    beta(B_3) = 3 pi^2/4 = {BETA_BALL:.10f}")

rho_test = make_body(0.25, 0)
r0 = rho_test(X)
rI, _ = I_spectral(r0)
idx = rng.choice(len(X), 6, replace=False)
err = max(abs(rI[i] - rhoI_direct(rho_test, X[i])) / rI[i] for i in idx)
print(f"    spectral vs direct great-circle quadrature for rho_IK: max rel. error at 6 points = {err:.2e}")
r0_odd = r0 - rho_test(-X)
print(f"    test body is not origin-symmetric: max|rho(x)-rho(-x)| = {np.abs(r0_odd).max():.3f}")

def eval_sh(coef, P):
    """Evaluate a real SH expansion (degree <= LMAX) at unit vectors P."""
    th = np.arccos(np.clip(P[:, 2], -1, 1))
    ph = np.arctan2(P[:, 1], P[:, 0])
    out = np.zeros(len(P))
    i = 0
    for l in range(LMAX + 1):
        for m in range(-l, l + 1):
            Y = sph_harm_y(l, abs(m), th, ph)
            y = Y.real if m == 0 else np.sqrt(2) * (-1) ** m * (Y.real if m > 0 else Y.imag)
            out += coef[i] * y
            i += 1
    return out


def dbm_upper(rho_vals):
    """Upper bound for d_BM(K, B_3): max/min of rho_{TK} with TK in isotropic (inertia) position.
    Uses the SH interpolant of rho_K (accurate for the smooth iterates I^j K, j >= 1)."""
    M = np.einsum("p,pa,pb->ab", W * rho_vals**5, X, X) / 5.0
    ev, U = np.linalg.eigh(M)
    T = U @ np.diag(ev**-0.5) @ U.T
    P = X @ np.linalg.inv(T).T
    nP = np.linalg.norm(P, axis=1)
    coef = YM.T @ (W * rho_vals)
    r = eval_sh(coef, P / nP[:, None]) / nP
    return r.max() / r.min()


print("\n(3) T1: beta(I^j K), j = 0..7, and the defect |K|^2|I^2K| / |IK|^3 - 1 >= 0;"
      " each iterate rescaled to volume |B_3| (beta and d_BM are scale-invariant)")
for s, (scale, shift) in enumerate([(0.15, 1), (0.25, 2), (0.35, 3), (0.45, 4)]):
    rho = make_body(scale, shift)
    k0 = rho(X)
    k1 = I_spectral(k0)[0]
    k2 = I_spectral(k1)[0]
    defect = vol(k0) ** 2 * vol(k2) / vol(k1) ** 3 - 1
    vals = [k0 * (4 * np.pi / 3 / vol(k0)) ** (1 / 3)]
    for j in range(8):
        nxt = I_spectral(vals[-1])[0]
        vals.append(nxt * (4 * np.pi / 3 / vol(nxt)) ** (1 / 3))
    betas = [beta(vals[j], I_spectral(vals[j])[0]) for j in range(8)]
    ratio = vals[0].max() / vals[0].min()
    print(f"  body {s} (max/min rho_K = {ratio:.2f}): defect = {defect:.3e}")
    print(f"    beta_j - beta(B_3) = {np.array(betas) - BETA_BALL}")
    if s in (1, 2):
        print(f"    d_BM(I^j K, B_3) <= {np.array([dbm_upper(vals[j]) for j in (1, 2, 4, 6, 8)])}  (j = 1, 2, 4, 6, 8)")
    assert np.isfinite(betas).all() and defect > -1e-10 and all(np.diff(betas) > -1e-10)

print("\n(4) T4: ellipsoids, I^m(A B_3) = c_m(A) A^{(m)} B_3")
Q1, _ = np.linalg.qr(rng.normal(size=(3, 3)))
Q2, _ = np.linalg.qr(rng.normal(size=(3, 3)))
A = Q1 @ np.diag([1.0, 1.35, 0.75]) @ Q2
detA = abs(np.linalg.det(A))


def rho_ell(M, P):
    G = np.linalg.inv(M @ M.T)
    return 1.0 / np.sqrt(np.einsum("...i,ij,...j->...", P, G, P))


vals = [rho_ell(A, X)]
for m in range(1, 4):
    vals.append(I_spectral(vals[-1])[0])
    e_m, f_m = 2**m - 1, (2**m - (-1) ** m) / 3
    Am = A if m % 2 == 0 else np.linalg.inv(A).T
    pred = np.pi**e_m * detA**f_m * rho_ell(Am, X)
    print(f"  m={m}: e_m={e_m}, f_m={f_m:.0f}, max rel. error vs c_m(A) A^(m) B_3 = {np.abs(vals[-1] / pred - 1).max():.2e}")
s_star = np.pi ** (-3 / 1)  # I^2(sB_3) = sB_3 iff s^{(n-1)^2-1} pi^n = 1, i.e. s^3 = pi^{-3}
s_star = s_star ** (1 / 3)
for s in (1.0, s_star):
    r2 = I_spectral(I_spectral(s * np.ones(len(X)))[0])[0]
    print(f"  T = Id, m = 2: K = {s:.6f} B_3 gives max|rho_(I^2K) / rho_K - 1| = {np.abs(r2 / s - 1).max():.3e}")
