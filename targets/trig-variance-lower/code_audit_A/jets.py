"""Audit numerics (evidence only): the 2-jet constant of Lemma 4.1 and the two-point determinant of Lemma 4.2, m = 2.

Part 1. Independently of the moment formula Var_{mu_L}(q_A) used by the constructor, build the covariance of the 2-jet
(F, dF, d2F) of the rescaled field at a point directly from the spectral sum over Lambda_L / L, take the Schur complement
of the Hessian block given the 1-jet, express it in Frobenius-orthonormal coordinates of Sym_2, and report its smallest
eigenvalue gamma_L.  Also report the gap between the Schur complement and Cov_{mu_L}(psi) (the identity of Lemma 4.1).

Part 2. det Cov(U(0), U(w)), U = (F, dF), minimised over a grid of w in Q_L with r <= |w| <= 3 (and, separately, over
|w| >= 3 on a coarser grid), for several L and r.  Lemma 4.2 asserts a positive lower bound c(r) uniform in L >= 2.
"""
import itertools

import numpy as np


def lattice(L, cutoff, m=2):
    r = np.arange(-L, L + 1)
    pts = np.array(list(itertools.product(r, repeat=m)), dtype=float)
    if cutoff == "ball":
        pts = pts[(pts ** 2).sum(1) <= L * L + 1e-9]
    return pts / L


def jet_rows(lam):
    """Rows: the 'symbols' of F, d1F, d2F, d11F, d12F, d22F at frequency lam (times e^{i lam.u})."""
    l1, l2 = lam[:, 0], lam[:, 1]
    one = np.ones_like(l1)
    return np.stack([one + 0j, 1j * l1, 1j * l2, -(l1 ** 2) + 0j, -(l1 * l2) + 0j, -(l2 ** 2) + 0j], 1)


def gamma_two_jet(L, cutoff):
    lam = lattice(L, cutoff)
    S = jet_rows(lam)
    C = (S.T @ S.conj()).real / len(lam)  # covariance of (F, dF, d2F) at one point
    C11, C12, C22 = C[:3, :3], C[:3, 3:], C[3:, 3:]
    schur = C22 - C12.T @ np.linalg.solve(C11, C12)
    # coordinates x=(A11, sqrt2 A12, A22): <A, Hess> = A11 H11 + 2 A12 H12 + A22 H22 = x . (H11, sqrt2 H12, H22)
    T = np.diag([1.0, np.sqrt(2.0), 1.0])
    schurF = T @ schur @ T
    g = np.linalg.eigvalsh(schurF)[0]
    psi = np.stack([lam[:, 0] ** 2, np.sqrt(2) * lam[:, 0] * lam[:, 1], lam[:, 1] ** 2], 1)
    covpsi = np.cov(psi, rowvar=False, bias=True)
    return g, np.abs(schurF - covpsi).max()


def two_point_det(L, cutoff, W):
    lam = lattice(L, cutoff)
    S = jet_rows(lam)[:, :3]  # symbols of U = (F, d1F, d2F)
    A = (S.T @ S.conj()).real / len(lam)
    out = np.empty(len(W))
    for n, w in enumerate(W):
        e = np.exp(1j * lam @ w)
        B = ((S * e[:, None]).T @ S.conj()).real / len(lam)  # Cov(U(w), U(0))
        Sig = np.block([[A, B.T], [B, A]])
        out[n] = np.linalg.det(Sig)
    return out


if __name__ == "__main__":
    print("Part 1: gamma_L = smallest eigenvalue of Var(Hess | 1-jet) in Frobenius coordinates; |Schur - Cov(psi)|_max")
    for cutoff in ["cube", "ball"]:
        row = []
        for L in [2, 3, 4, 5, 6, 8, 12, 16, 24, 32, 48, 64, 128]:
            g, err = gamma_two_jet(L, cutoff)
            row.append(f"L={L}:{g:.4f}({err:.0e})")
        print(cutoff, " ".join(row), flush=True)

    print("Part 2: min det Cov(U(0),U(w)) over w in Q_L, r<=|w|<=3 (fine polar grid) and |w|>=3 (coarse grid)")
    for cutoff in ["cube", "ball"]:
        for r in [1 / 16, 1 / 4, 1.0]:
            row = []
            for L in [2, 3, 4, 8, 16, 32]:
                rad = np.linspace(r, min(3.0, np.pi * L), 60)
                ang = np.linspace(0, np.pi / 4, 25)  # the hyperoctahedral group reduces to this sector
                W = np.array([[a * np.cos(t), a * np.sin(t)] for a in rad for t in ang])
                d_near = two_point_det(L, cutoff, W).min()
                g = np.linspace(-np.pi * L, np.pi * L, 4 * L + 1)
                G = np.array([[x, y] for x in g for y in g if 0 <= y <= x and np.hypot(x, y) >= 3.0])
                d_far = two_point_det(L, cutoff, G).min() if len(G) else np.nan
                row.append(f"L={L}:{d_near:.2e}/{d_far:.2e}")
            print(f"{cutoff} r={r:.4f}: " + " ".join(row), flush=True)
