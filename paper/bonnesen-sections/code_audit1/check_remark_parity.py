"""Auditor 1: independent numerical check of Remark 6.6(2) (and Theorem C for mixed parity).

For a random real spherical polynomial phi = sum_{k=0}^{L} phi_k of mixed parity (all degrees present),
compute V_phi(u) = int_{C_u} (d_u phi)^2 ds - (1/2pi) (int_{C_u} d_u phi ds)^2 by quadrature that is exact
for the degrees involved, project onto complex spherical harmonics, and check
  (i)   pi_n V_phi = 0 for n = 2L+1, ..., 2L+4,
  (ii)  pi_{2L} V_phi = beta_{L,L} pi_{2L}(phi_L^2), beta_{L,L} = 2 pi L^2 (P_{2L-2}(0) - P_{L-1}(0)^2),
  (iii) beta_{L,L} != 0 for every L >= 2 (even L: beta_{L,L} = 2 pi L^2 P_{2L-2}(0) < 0 when L-1 is odd).
"""
import numpy as np
import sympy as sp
from scipy.special import sph_harm_y, eval_legendre

x, y, z, t = sp.symbols('x y z t', real=True)


def real_solid_harmonics(k):
    if k == 0:
        return [sp.Integer(1)]
    Pk = sp.legendre(k, t)
    r2 = x**2 + y**2 + z**2
    out = []
    for m in range(0, k + 1):
        Q = sp.Poly(sp.diff(Pk, t, m), t)
        hom = 0
        for (i,), q in Q.terms():
            hom += q * z**i * r2**((k - m - i) // 2)
        p = sp.expand(sp.expand((x + sp.I * y)**m) * hom)
        out.append(sp.expand(sp.re(p)))
        if m > 0:
            out.append(sp.expand(sp.im(p)))
    return out


def sphere_grid(n_gl, n_az):
    ct, wt = np.polynomial.legendre.leggauss(n_gl)
    az = np.arange(n_az) * 2 * np.pi / n_az
    th = np.arccos(ct)
    TH, AZ = np.meshgrid(th, az, indexing='ij')
    W = np.outer(wt, np.full(n_az, 2 * np.pi / n_az))
    U = np.stack([np.sin(TH) * np.cos(AZ), np.sin(TH) * np.sin(AZ), np.cos(TH)], -1)
    return U.reshape(-1, 3), W.reshape(-1), TH.reshape(-1), AZ.reshape(-1)


def beta(k, l):
    return 2 * np.pi * k * l * (eval_legendre(k + l - 2, 0.0) - eval_legendre(k - 1, 0.0) * eval_legendre(l - 1, 0.0))


def run(L, rng):
    terms = []
    for k in range(0, L + 1):
        for h in real_solid_harmonics(k):
            terms.append((k, rng.normal(), h))
    Phi = sum(c * h for (k, c, h) in terms)
    PhiL = sum(c * h for (k, c, h) in terms if k == L)
    grad = sp.lambdify((x, y, z), [sp.diff(Phi, v) for v in (x, y, z)], 'numpy')
    fL = sp.lambdify((x, y, z), PhiL, 'numpy')

    n_gl, n_az = 2 * L + 8, 4 * L + 16
    U, W, TH, AZ = sphere_grid(n_gl, n_az)
    n_c = 2 * L + 4
    a = np.where(np.abs(U[:, 0:1]) < 0.9, np.array([[1.0, 0, 0]]), np.array([[0, 1.0, 0]]))
    e1 = a - U * np.sum(a * U, 1, keepdims=True)
    e1 /= np.linalg.norm(e1, axis=1, keepdims=True)
    e2 = np.cross(U, e1)
    al = np.arange(n_c) * 2 * np.pi / n_c
    P = np.cos(al)[None, :, None] * e1[:, None, :] + np.sin(al)[None, :, None] * e2[:, None, :]
    g = grad(P[..., 0], P[..., 1], P[..., 2])
    g = [gi * np.ones(P.shape[:2]) for gi in g]
    du = g[0] * U[:, None, 0] + g[1] * U[:, None, 1] + g[2] * U[:, None, 2]
    ds = 2 * np.pi / n_c
    V = ds * np.sum(du**2, 1) - (ds * np.sum(du, 1))**2 / (2 * np.pi)
    sq = fL(U[:, 0], U[:, 1], U[:, 2])**2 * np.ones(len(W))

    def proj(f, n):
        return np.array([np.sum(W * f * np.conj(sph_harm_y(n, m, TH, AZ))) for m in range(-n, n + 1)])

    cV = proj(V, 2 * L)
    cS = proj(sq, 2 * L)
    b = beta(L, L)
    rel = np.linalg.norm(cV - b * cS) / np.linalg.norm(b * cS)
    above = max(np.linalg.norm(proj(V, n)) for n in range(2 * L + 1, 2 * L + 5))
    scale = np.sqrt(np.sum(W * V**2))
    return b, rel, above / scale, np.linalg.norm(cS)


if __name__ == "__main__":
    rng = np.random.default_rng(2026)
    print("Remark 6.6(2) check: random real spherical polynomials with all degrees 0..L (mixed parity)")
    for L in range(2, 9):
        b, rel, above, nS = run(L, rng)
        print(f"L={L} ({'even' if L % 2 == 0 else 'odd '}): beta_LL = {b:+.10f} = {b / np.pi:+.10f} pi; "
              f"|pi_2L V - beta pi_2L(phi_L^2)| / |beta pi_2L(phi_L^2)| = {rel:.2e}; "
              f"max_(2L<n<=2L+4) |pi_n V| / |V| = {above:.2e}; |pi_2L(phi_L^2)| = {nS:.3e}")
    print("Even L closed form beta_LL = 2 pi L^2 P_{2L-2}(0):")
    for L in range(2, 21, 2):
        print(f"  L={L}: 2 pi L^2 P_(2L-2)(0) = {2 * np.pi * L**2 * eval_legendre(2 * L - 2, 0.0):+.6e}, "
              f"beta(L,L) = {beta(L, L):+.6e}")
