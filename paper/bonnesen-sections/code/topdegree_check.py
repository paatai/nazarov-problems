"""Cross-check of Theorem 5.1 / (B2)-(B3): for odd phi = sum_{k<=L} phi_k (random real coefficients),
   proj_n V_phi = 0 for n > 2L, and proj_{2L} V_phi = beta_L proj_{2L}(phi_L^2),
   beta_L = 2 pi L^2 (P_{2L-2}(0) - P_{L-1}(0)^2).
High-resolution product quadrature (exact for the degrees involved); harmonics from lemmaV_search.solid_harmonics.
"""
import numpy as np
import sympy as sp
from scipy.special import sph_harm_y, eval_legendre
from lemmaV_search import solid_harmonics, x, y, z


def quad(nmax):
    n_gl = nmax + 2; n_az = 2 * nmax + 4
    ct, wt = np.polynomial.legendre.leggauss(n_gl)
    az = np.arange(n_az) * 2 * np.pi / n_az
    st = np.sqrt(1 - ct**2)
    U = np.stack([np.outer(st, np.cos(az)), np.outer(st, np.sin(az)), np.outer(ct, np.ones(n_az))], -1).reshape(-1, 3)
    W = np.outer(wt, np.full(n_az, 2 * np.pi / n_az)).reshape(-1)
    return U, W


def proj_norms(F, U, W, nmax):
    th = np.arccos(np.clip(U[:, 2], -1, 1)); ph = np.arctan2(U[:, 1], U[:, 0])
    out = {}
    for n in range(0, nmax + 1):
        s = 0.0
        coefs = []
        for m in range(-n, n + 1):
            Y = sph_harm_y(n, m, th, ph)
            coefs.append(np.sum(W * F * np.conj(Y)))
        out[n] = np.array(coefs)
    return out


def run(L, seed):
    rng = np.random.default_rng(seed)
    polys, degs = [], []
    for k in range(3, L + 1, 2):
        hs = solid_harmonics(k); polys += hs; degs += [k] * len(hs)
    coef = rng.normal(size=len(polys))
    phi = sum(c * p for c, p in zip(coef, polys))
    phiL = sum(c * p for c, p, d in zip(coef, polys, degs) if d == L)
    gphi = [sp.lambdify((x, y, z), sp.diff(phi, v), 'numpy') for v in (x, y, z)]
    fphiL = sp.lambdify((x, y, z), phiL, 'numpy')
    nmax = 2 * L + 4
    U, W = quad(2 * nmax)
    n_th = 2 * L + 2
    a = np.where(np.abs(U[:, 0:1]) < 0.9, np.array([[1.0, 0, 0]]), np.array([[0, 1.0, 0]]))
    e1 = a - U * np.sum(a * U, 1, keepdims=True); e1 /= np.linalg.norm(e1, axis=1, keepdims=True)
    e2 = np.cross(U, e1)
    al = np.arange(n_th) * 2 * np.pi / n_th
    TH = np.cos(al)[None, :, None] * e1[:, None, :] + np.sin(al)[None, :, None] * e2[:, None, :]
    g = [gi(TH[..., 0], TH[..., 1], TH[..., 2]) * np.ones(TH.shape[:2]) for gi in gphi]
    du = g[0] * U[:, None, 0] + g[1] * U[:, None, 1] + g[2] * U[:, None, 2]
    V = (2 * np.pi / n_th) * np.sum((du - du.mean(1, keepdims=True))**2, 1)
    S = fphiL(U[:, 0], U[:, 1], U[:, 2])**2
    PV = proj_norms(V, U, W, nmax); PS = proj_norms(S, U, W, nmax)
    beta = 2 * np.pi * L**2 * (eval_legendre(2 * L - 2, 0) - eval_legendre(L - 1, 0)**2)
    above = max(np.max(np.abs(PV[n])) for n in range(2 * L + 1, nmax + 1))
    odd = max(np.max(np.abs(PV[n])) for n in range(1, 2 * L, 2))
    rel = np.linalg.norm(PV[2 * L] - beta * PS[2 * L]) / np.linalg.norm(PV[2 * L])
    print(f"L={L} seed={seed}: |proj_n V| max over n>2L: {above:.2e}; odd n: {odd:.2e}; "
          f"|proj_2L V| = {np.linalg.norm(PV[2*L]):.4f}; rel. error vs beta_L proj_2L(phi_L^2): {rel:.2e}")


if __name__ == "__main__":
    for L in (3, 5, 7):
        for seed in (0, 1):
            run(L, seed)
