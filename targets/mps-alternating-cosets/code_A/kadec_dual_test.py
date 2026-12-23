# Curated by Paata Ivanisvili
# Evidence only (no proof uses this file).  Two cosets Z and theta+Z with alternating runs of length ell (1-separated, first run in Z).
# Computes the norm of the map b -> T_k of constructor_A2.md, Proposition 4 (l^2(J_k) -> L^2(I), ALL data b), with finite sections of the
# completed sequence (z_m).  Theorem 2 predicts a bound that depends on theta only (not on ell and k) for theta != 1/2.
import numpy as np, sys
def seq(theta, ell, X):
    """completed sequence z_m (m = -X..X), z_m = m for m <= 1; and the mask of the points that belong to Lambda (runs, starting at 1)"""
    z = list(range(-X, 1)); lam = [False] * len(z)
    pos = 1.0; cos = 0.0; run = 0
    while pos < X:
        c = 0.0 if run % 2 == 0 else theta
        start = np.ceil(pos - c - 1e-12) + c
        if run > 0 and start - z[-1] < 1 - 1e-12: start += 1
        x = z[-1] + 1
        while start - x > 1 - 1e-9 and x < start - 1e-9:        # fill the gap in the old coset (final gap in (1/2, 3/2))
            z.append(x); lam.append(False); x += 1
        for i in range(ell):
            z.append(start + i); lam.append(True)
        pos = z[-1] + 1; run += 1
    z = np.array(z); lam = np.array(lam); keep = (z <= X) & (z >= -X)
    return z[keep], lam[keep]
def Vk(y, k):
    D = max(2 ** k, 16); M = 2 * D + 2; n = np.arange(1, M, dtype=float)
    beta = np.clip(np.log(np.maximum(n, 1e-300) / (D / 2)) / np.log(2), 0, 2)
    y = np.asarray(y, float); L = -np.log(np.abs((y + M) * (y + M + 1))); s = np.sign((y + M) * (y + M + 1))
    r = (y[:, None] + n + beta) / (y[:, None] + n); L += np.log(np.abs(r)).sum(1); s *= np.prod(np.sign(r), axis=1)
    return s * np.exp(L)
def norm(theta, ell, k, fac=4):
    X = fac * 2 ** k; z, lam = seq(theta, ell, X)
    ranks = np.cumsum(lam) * lam; J = np.where((ranks >= 2 ** k) & (ranks < 2 ** (k + 1)))[0]
    G = np.sinc(z[:, None] - z[None, :]); P = np.zeros((len(z), len(J))); P[J, np.arange(len(J))] = 1 / Vk(z[J], k)
    c = np.linalg.solve(G, P); y = 0.5 + np.arange(-X, X)
    K = Vk(y, k)[:, None] * (np.sinc(y[:, None] - z[None, :]) @ c)
    chk = np.abs(np.sinc(z[J][:, None] - z[None, :]) @ c * Vk(z[J], k)[:, None] - np.eye(len(J))).max()
    return np.linalg.norm(K, 2), len(J), chk
if __name__ == "__main__":
    print("norm of b -> T_k (l^2 -> L^2) on finite sections; last column: max error of T_k^(lambda) = b_lambda on J_k")
    for theta in (0.0, 0.25, 0.4, 0.5):
        for k in (4, 5, 6, 7, 8):
            row = []
            for ell in sorted({4, 2 ** (k - 1)}):
                v, m, chk = norm(theta, ell, k); row.append("ell=%3d: %8.2f (%.0e)" % (ell, v, chk))
            print("theta=%.2f k=%d  " % (theta, k) + "   ".join(row), flush=True)
