"""Check of the identity (Lemma 7.1) for odd phi on S^2:
   V_phi(u) + (Q phi(u))^2/(2 pi) = int_{C_u} (d_u phi)^2
       = R[ 1/2 |grad phi|^2 + (Delta+2)^{-1}((Delta phi)^2 + <grad phi, grad Delta phi>) ](u).
phi = random mixture of degrees 3..L; spherical harmonic expansion by product quadrature.
"""
import numpy as np
import sympy as sp
from scipy.special import sph_harm_y, eval_legendre
from lemmaV_search import solid_harmonics, x, y, z
from topdegree_check import quad


def run(L, seed, n_test=5):
    rng = np.random.default_rng(seed)
    comps = []
    for k in range(3, L + 1, 2):
        hs = solid_harmonics(k)
        c = rng.normal(size=len(hs))
        comps.append((k, sum(ci * h for ci, h in zip(c, hs))))
    Phi = sum(p for _, p in comps)
    LapPhi = sum(-k * (k + 1) * p for k, p in comps)   # homogeneous of degree k each: extension of Delta_S phi
    gP = [sp.lambdify((x, y, z), sp.diff(Phi, v), 'numpy') for v in (x, y, z)]
    gL = [sp.lambdify((x, y, z), sp.diff(LapPhi, v), 'numpy') for v in (x, y, z)]
    fL = sp.lambdify((x, y, z), LapPhi, 'numpy')

    def tang_grad(gfun, P):
        G = np.stack([np.asarray(g(P[:, 0], P[:, 1], P[:, 2]) * np.ones(len(P))) for g in gfun], 1)
        return G - P * np.sum(G * P, 1, keepdims=True)

    nmax = 2 * L
    U, W = quad(2 * nmax + 2)
    gp = tang_grad(gP, U); gl = tang_grad(gL, U)
    lap = fL(U[:, 0], U[:, 1], U[:, 2])
    dens = 0.5 * np.sum(gp**2, 1)
    src = lap**2 + np.sum(gp * gl, 1)
    th = np.arccos(np.clip(U[:, 2], -1, 1)); ph = np.arctan2(U[:, 1], U[:, 0])
    ut = rng.normal(size=(n_test, 3)); ut /= np.linalg.norm(ut, axis=1, keepdims=True)
    tth = np.arccos(ut[:, 2]); tph = np.arctan2(ut[:, 1], ut[:, 0])
    rhs = np.zeros(n_test, dtype=complex)
    for n in range(0, nmax + 1):
        mult_R = 2 * np.pi * eval_legendre(n, 0)
        for m in range(-n, n + 1):
            Y = sph_harm_y(n, m, th, ph); Yt = sph_harm_y(n, m, tth, tph)
            a = np.sum(W * dens * np.conj(Y))
            b = np.sum(W * src * np.conj(Y))
            inv = 0.0 if n == 1 else -1.0 / ((n - 1) * (n + 2))
            rhs += mult_R * (a + inv * b) * Yt
    # left side by direct circle quadrature
    n_th = 4 * L + 4
    al = np.arange(n_th) * 2 * np.pi / n_th
    lhs = []
    for u in ut:
        a = np.array([1.0, 0, 0]) if abs(u[0]) < 0.9 else np.array([0, 1.0, 0])
        e1 = a - u * (a @ u); e1 /= np.linalg.norm(e1); e2 = np.cross(u, e1)
        TH = np.cos(al)[:, None] * e1 + np.sin(al)[:, None] * e2
        G = np.stack([np.asarray(g(TH[:, 0], TH[:, 1], TH[:, 2]) * np.ones(n_th)) for g in gP], 1)
        lhs.append((2 * np.pi / n_th) * np.sum((G @ u)**2))
    lhs = np.array(lhs)
    print(f"L={L} seed={seed}: max |lhs-rhs|/|lhs| = {np.max(np.abs(lhs - rhs.real) / np.abs(lhs)):.2e}; "
          f"max |Im rhs| = {np.max(np.abs(rhs.imag)):.1e}")


if __name__ == "__main__":
    for L in (3, 5, 7):
        run(L, 0); run(L, 1)
