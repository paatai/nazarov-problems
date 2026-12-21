"""Curated by Paata Ivanisvili.

Numerical sanity checks (evidence only, never proof) for the examples of claim P4 and for the
conference-matrix system of Section 7 of blind_reconstruction_A.md.

Norms are computed on a uniform grid; L^2 products are exact (up to rounding) when the grid has more
points than the degree of the product, L^p norms for p != 2 are Riemann sums.
"""
import numpy as np
from scipy.optimize import minimize_scalar


def fejer_normalised(m, x):
    """phi_m = F_m/||F_m||_2 with F_m the Fejer kernel."""
    s = np.sin(x / 2)
    small = np.abs(s) < 1e-12
    with np.errstate(divide="ignore", invalid="ignore"):
        F = (np.sin((m + 1) * x / 2) / s) ** 2 / (m + 1)
    F[small] = m + 1
    norm2 = 1 + m * (2 * m + 1) / (3 * (m + 1))
    return F / np.sqrt(norm2), 1 / np.sqrt(norm2)


def nrm(f, p):
    return np.mean(np.abs(f) ** p) ** (1 / p)


def grid(M):
    return 2 * np.pi * np.arange(M) / M


def example_i_iii():
    print("Examples (i) and (iii): psi = cos(Nx)(1+phi)/2 and psi^+- = cos(Nx) +- sin(Nx) phi")
    print("    m      N | (i): L1    L2    L2.5   L3     L4    | (iii): L1(+)  L1(-)  |<+,->|  |L2-1| "
          "| min_c ||psi^+ - c psi^-||_1.5   2||phi||_1.5")
    for m, N in ((21, 400), (100, 1600), (1000, 6400), (10000, 102400)):
        M = 2 ** 20
        x = grid(M)
        phi, l1 = fejer_normalised(m, x)
        assert abs(np.mean(phi ** 2) - 1) < 1e-9 and abs(np.mean(phi) - l1) < 1e-9
        c, s = np.cos(N * x), np.sin(N * x)
        psi = c * (1 + phi) / 2
        pp, pm = c + s * phi, c - s * phi
        d = minimize_scalar(lambda t: nrm(pp - t * pm, 1.5), bounds=(-3, 3), method="bounded").fun
        print(f"{m:6d} {N:6d} | {nrm(psi,1):.4f} {nrm(psi,2):.4f} {nrm(psi,2.5):.4f} {nrm(psi,3):.4f} "
              f"{nrm(psi,4):.4f} | {nrm(pp,1):.4f} {nrm(pm,1):.4f} {abs(np.mean(pp*pm)):.1e} "
              f"{abs(nrm(pp,2)-1):.1e} | {d:.4f}   {2*nrm(phi,1.5):.4f}")


def example_ii(J=12):
    print("\nExample (ii): psi_j = (2/3)(e_j + e_{j+1}/2)")
    M = 4096
    x = grid(M)
    e = {i: np.sqrt(2) * np.cos(i * x) for i in range(1, J + 2)}
    psi = np.array([(2 / 3) * (e[j] + e[j + 1] / 2) for j in range(1, J + 1)])
    G = np.array([sum((-0.5) ** (j - i) * e[i] for i in range(1, j + 1)) for j in range(1, J + 1)])
    gram = psi @ psi.T / M
    print("  largest eigenvalue of the Gram matrix (<= 1 is (B)):", np.linalg.eigvalsh(gram).max())
    print("  off-diagonal Gram entry:", gram[0, 1], " expected 2/9 =", 2 / 9)
    print("  max |(G_j,psi_i) - (2/3) delta_ij|:", np.abs(G @ psi.T / M - (2 / 3) * np.eye(J)).max())
    print("  max ||G_j||_inf:", np.abs(G).max(), "<= 2 sqrt 2 =", 2 * np.sqrt(2))


def conference_matrix(q):
    """Symmetric Paley conference matrix of order q+1, q prime, q = 1 mod 4."""
    residues = {(a * a) % q for a in range(1, q)}
    chi = lambda a: 0 if a % q == 0 else (1 if a % q in residues else -1)
    C = np.zeros((q + 1, q + 1))
    C[0, 1:] = C[1:, 0] = 1
    for a in range(q):
        for b in range(q):
            C[a + 1, b + 1] = chi(a - b)
    assert np.allclose(C, C.T) and np.allclose(C @ C.T, q * np.eye(q + 1))
    return C


def conference_blocks(q=101, trials=300, seed=0):
    """For random blocks B of size n: the vector w in ran Pi with w = e_j on B has bounded norm."""
    print("\nConference-matrix system: worst ||w||_2 over random blocks (the proof needs <= 4 for 4n^2 <= N-1)")
    rng = np.random.default_rng(seed)
    N = q + 1
    Pi = 0.5 * (np.eye(N) + conference_matrix(q) / np.sqrt(q))
    assert np.allclose(Pi @ Pi, Pi) and round(np.trace(Pi)) == N // 2
    P = np.eye(N) - Pi
    for n in (1, 2, 3, 5, 10, 20):
        worst = 0
        for _ in range(trials):
            B = rng.choice(N, n, replace=False)
            ej = np.zeros(n)
            ej[0] = 1
            z = np.zeros(N)
            z[B] = np.linalg.solve(Pi[np.ix_(B, B)], ej)
            w = Pi @ z
            assert np.allclose(w[B], ej) and np.allclose(P @ w, 0)
            worst = max(worst, np.linalg.norm(w))
        print(f"  N={N} n={n:2d}: worst ||w||_2 = {worst:.3f}")


if __name__ == "__main__":
    example_i_iii()
    example_ii()
    conference_blocks()
