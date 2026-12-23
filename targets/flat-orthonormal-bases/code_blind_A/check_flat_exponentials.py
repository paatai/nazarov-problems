"""Theorem 3 and Corollary 4 end to end, double precision (illustration, not part of the proof).

1. A numerically stable orthonormal basis of H(Xi) in L^2(-1,2): q_1 = e^{i xi_1 x}/norm, and q_{j+1} is obtained
   from the solution of f' - i xi_{j+1} f = q_j, f(-1) = 0, by orthogonalization.  (Works with multiplicities.)
2. Point evaluations at a net of I = [0,1], divided by sqrt(N), are the vectors a_y.
3. Vectors are removed one after another as in the proof of Theorem 1, then the absorption matrix is applied.
Printed: max_j sup_I |u_j| for (a) the basis from step 1, (b) a random basis, (c) the constructed basis.
"""
import sys
import numpy as np
from check_absorption import absorption_matrix
from check_pipeline import theta, gauss


def legendre_table(x, n):
    P = np.zeros((n + 1, len(x)))
    P[0] = 1
    P[1] = x
    for k in range(2, n + 1):
        P[k] = ((2 * k - 1) * x * P[k - 1] - (k - 1) * P[k - 2]) / k
    return P


class Grid:
    def __init__(self, M):
        t, w = np.polynomial.legendre.leggauss(M)
        self.M = M
        self.x = 0.5 + 1.5 * t                  # nodes in [-1,2]
        self.w = 1.5 * w
        P = legendre_table(t, M)
        self.coef = (P[:M] * w) * ((2 * np.arange(M) + 1) / 2)[:, None]     # values -> Legendre coefficients
        ant = np.zeros((M, M))                  # antiderivative vanishing at t = -1, at the nodes
        ant[0] = t + 1
        for k in range(1, M):
            ant[k] = (P[k + 1] - P[k - 1]) / (2 * k + 1)
        self.S = 1.5 * ant.T @ self.coef

    def evaluate(self, x):
        P = legendre_table((x - 0.5) / 1.5, self.M - 1)
        return P.T @ self.coef


def onb(grid, xi):
    N = len(xi)
    Q = np.zeros((grid.M, N), complex)
    for j in range(N):
        e = np.exp(1j * xi[j] * grid.x)
        f = e if j == 0 else e * (grid.S @ (np.conj(e) * Q[:, j - 1]))
        for _ in range(3):
            f = f - Q[:, :j] @ (Q[:, :j].conj().T @ (grid.w * f))
        Q[:, j] = f / np.sqrt((grid.w * abs(f) ** 2).sum())
    G = Q.conj().T @ (grid.w[:, None] * Q)
    assert np.abs(G - np.eye(N)).max() < 1e-8
    # check of the space: the exponentials of simple points lie in the span
    for x0 in xi[:: max(1, N // 5)]:
        f = np.exp(1j * x0 * grid.x)
        r = f - Q @ (Q.conj().T @ (grid.w * f))
        assert np.sqrt((grid.w * abs(r) ** 2).sum()) < 1e-7
    return Q


def construct(rng, A, cand=6, p=8):
    """A[y,:] = values at y of the orthonormal basis, divided by sqrt(N); returns a unitary matrix."""
    N = A.shape[1]
    B = max(1.0, np.linalg.eigvalsh(A.conj().T @ A)[-1])
    A = A / max(1.0, np.sqrt((abs(A) ** 2).sum(1).max()))
    Q = np.eye(N, dtype=complex)
    AE = A.copy()
    U = []
    for k in range(N, 0, -1):
        w = (np.abs(AE) ** 2).sum(1)
        tau = w.max()
        T = np.sqrt(2 * tau * max(np.log(B / tau), 0.5))
        best = None
        while best is None:
            g = gauss(rng, (k, 64), True)
            z = AE @ g / T
            ok = np.nonzero(rng.random(64) < (theta(z.real) * theta(z.imag)).prod(0))[0]
            for i in ok[:cand]:
                c = g[:, i] / np.linalg.norm(g[:, i])
                pot = (np.maximum(w - np.abs(AE @ c) ** 2, 0) ** p).sum()
                if best is None or pot < best[0]:
                    best = (pot, c)
            T *= 1.02
        c = best[1]
        U.append(Q @ c)
        ph = c[0] / abs(c[0]) if abs(c[0]) > 0 else 1.0
        h = c.copy(); h[0] += ph; h /= np.linalg.norm(h)
        Q = (Q - 2 * np.outer(Q @ h, h.conj()))[:, 1:]
        AE = (AE - 2 * np.outer(AE @ h, h.conj()))[:, 1:]
    U = np.array(U).T
    M = np.abs(A @ U).max(0)
    O, _ = absorption_matrix(M)
    return U @ O.T, B


def run(rng, name, xi, K):
    N = len(xi)
    xi = np.asarray(xi, float)
    grid = Grid(int(max(160, 2.2 * K * N + 3 * N + 80)))
    Q = onb(grid, xi)
    fine = grid.evaluate(np.linspace(0, 1, 40 * int(K * N) + 1)) @ Q       # values on a fine net of I
    A = fine[::4] / np.sqrt(N)                                            # net of spacing 1/(10 K N)
    V, B = construct(rng, A)
    R = np.linalg.qr(gauss(rng, (N, N), True))[0]
    print(f"{name:26s} N={N:3d} K={K:2d}  Bessel const={B:6.1f}  sup_I k(x,x)/N={(abs(fine) ** 2).sum(1).max() / N:5.2f}"
          f"   max_j sup_I|u_j|: start {abs(fine).max():6.2f}  random {abs(fine @ R).max():5.2f}  constructed {abs(fine @ V).max():5.2f}",
          flush=True)


if __name__ == "__main__":
    rng = np.random.default_rng(11)
    for N in [int(a) for a in sys.argv[1:]] or [16, 32, 64]:
        for K in (1, 4):
            h = K * N / 2
            run(rng, "one point", [0.0] * N, K)
            run(rng, "two clusters n=m", [-h] * (N // 2) + [h] * (N - N // 2), K)
            run(rng, "two clusters n=1", [-h] + [h] * (N - 1), K)
            run(rng, "random", np.sort(rng.uniform(-h, h, N)), K)
            run(rng, "sqrt(N) random clusters", np.sort(np.repeat(rng.uniform(-h, h, int(N ** 0.5)), int(np.ceil(N / int(N ** 0.5))))[:N]), K)
