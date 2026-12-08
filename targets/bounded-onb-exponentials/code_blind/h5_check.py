"""Evidence only, for the H5 proof (blind_reconstruction.md section 5).

(1) identity  I_kl(L) := int_{-1}^1 U_k U_l sqrt(1-t^2) e^{iLt} dt = sum_{j<=min(k,l)} pi i^m (m+1) J_{m+1}(L)/L, m=|k-l|+2j
(2) Bessel bound |J_nu(L)| <= 2^{11/4}/pi * L^{-1/2} when nu + 2^{1/4} L^{1/2} <= L/sqrt2
(3) end-to-end: semicircle weight on 3I, blocks e^{i eta_i x} U_k(t), gaps g = c n^2: eps = ||E||_{1->1} vs the bound
    eps <= 2 zeta(3/2) (2/3)^{3/2} (2^{11/4}/pi) n^2 (n+1) g^{-3/2}, and the final good-pair constant.
"""
import numpy as np
from scipy.special import jv, eval_chebyu, zeta
from numpy.polynomial.legendre import leggauss

B = 2 ** 2.75 / np.pi
KAPPA = 2 * zeta(1.5) * (2 / 3) ** 1.5 * B


def I_quad(k, l, L, nq=4000):
    x, w = leggauss(nq)
    phi = (x + 1) * np.pi / 2
    wp = w * np.pi / 2
    # t = cos phi: U_k U_l sqrt(1-t^2) dt = sin((k+1)phi) sin((l+1)phi) dphi
    return np.sum(wp * np.sin((k + 1) * phi) * np.sin((l + 1) * phi) * np.exp(1j * L * np.cos(phi)))


def I_bessel(k, l, L):
    return sum(np.pi * 1j ** m * (m + 1) * jv(m + 1, L) / L for m in [abs(k - l) + 2 * j for j in range(min(k, l) + 1)])


def main():
    err = max(abs(I_quad(k, l, L) - I_bessel(k, l, L)) for k in range(6) for l in range(6) for L in [-37.2, 3.3, 50.0])
    print(f"(1) max |quadrature - Bessel formula| = {err:.2e}")

    worst = 0
    Ls = np.linspace(1, 4000, 100000)
    for nu in range(0, 61):
        ok = nu + 2 ** 0.25 * np.sqrt(Ls) <= Ls / np.sqrt(2)
        if ok.any():
            worst = max(worst, np.max(np.abs(jv(nu, Ls[ok])) * np.sqrt(Ls[ok])))
    print(f"(2) max |J_nu(L)| sqrt(L) over admissible (nu<=60, L<=4000) = {worst:.4f}  vs bound {B:.4f}")

    # (3) end-to-end; Gram entries from the exact identity (1): <f_{i',l}, f_{i,k}> = e^{i D/2} (2/pi) I_kl(3D/2)
    tI = np.linspace(-1 / 3, 1 / 3, 1201)
    xI = (3 * tI + 1) / 2
    M, m = 4 / (3 * np.pi), 4 / (3 * np.pi) * np.sqrt(8 / 9)
    lam = 1 / np.sqrt(M * m)
    print("(3)  n  K  c    eps(num)  eps(bound)  supI|u|*lam^-1/2   C_final")
    for n in [1, 2, 3, 5, 8]:
        for K in [2, 5, 9]:
            for c in [8.0, 4.0, 2.0]:
                g = c * n * n
                etas = g * np.arange(K)
                idx = [(i, k) for i in range(K) for k in range(n)]
                fI = np.array([np.exp(1j * etas[i] * xI) * eval_chebyu(k, tI) for (i, k) in idx])
                G = np.eye(len(idx), dtype=complex)
                for a_, (i, k) in enumerate(idx):          # row (i,k), column (i',l): <f_{i',l}, f_{i,k}>
                    for b_, (ip, l) in enumerate(idx):
                        if ip != i:
                            D = etas[ip] - etas[i]
                            G[a_, b_] = np.exp(1j * D / 2) * 2 / np.pi * I_bessel(k, l, 1.5 * D)
                Emat = G - np.eye(len(G))
                eps = np.max(np.sum(np.abs(Emat), axis=0))
                bound = KAPPA * n * n * (n + 1) * g ** -1.5
                ev, V = np.linalg.eigh(G)
                Gmh = V @ np.diag(ev ** -0.5) @ V.conj().T
                U = Gmh.T @ fI          # u_j = sum_k (G^{-1/2})_{kj} f_k
                sup = np.max(np.abs(U)) / np.sqrt(lam)
                C = max((M / m) ** 0.5, sup)
                print(f"   {n:2d} {K:2d} {c:4.1f}  {eps:8.4f}  {bound:9.4f}   {sup:12.4f}      {C:.5f}")


if __name__ == "__main__":
    main()
