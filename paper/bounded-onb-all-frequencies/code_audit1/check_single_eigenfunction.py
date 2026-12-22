# Curated by Paata Ivanisvili
# evidence only: Z = {2 pi j + i kappa : 1 <= j <= N}, J = (0,2); eigenfunction of A_s = (D+D*)/2 + s(Q_a+Q_b) with the
# largest eigenvalue: (lambda - 2 pi N)/N, |v(1)|^2/N, sup_J d|v|^2; and the check A_s v = lambda v at a few points.
import numpy as np


def run(N, kap, s):
    j = np.arange(1, N + 1); q = np.exp(-2 * kap)
    n = j[None, :] - j[:, None]                           # G[r,c] = <e_c,e_r>
    G = (1 - np.exp(-4 * kap)) / (2 * kap - 2j * np.pi * n)   # int_0^2 e^{-2 kap x + 2 pi i n x} dx
    Dm = G * (2 * np.pi * j + 1j * kap)[None, :]
    A = (Dm + Dm.conj().T) / 2 + s * (1 + q ** 2) * np.ones((N, N))
    C = np.linalg.cholesky((G + G.conj().T) / 2); Ci = np.linalg.inv(C)
    lam, U = np.linalg.eigh(Ci @ A @ Ci.conj().T)
    c = Ci.conj().T @ U[:, -1]
    x = np.unique(np.concatenate([np.linspace(0, 2, 4001), 1 + np.linspace(-.03, .03, 1201)]))
    v = np.exp(-kap * x) * (np.exp(2j * np.pi * np.outer(x, j)) @ c)
    v1 = abs(c.sum()) ** 2 * np.exp(-2 * kap)
    # residual of (D - lambda) v + (s+i/2) v(2) k_b + (s-i/2) v(0) k_a = 0
    ka = np.linalg.solve(G, np.ones(N)); kb = np.linalg.solve(G, q * np.ones(N))      # coefficients of K(.,0), K(.,2)
    v0 = c.sum(); v2 = q * v0
    res = (2 * np.pi * j + 1j * kap - lam[-1]) * c + (s + .5j) * v2 * kb + (s - .5j) * v0 * ka
    return (lam[-1] - 2 * np.pi * N) / N, v1 / N, (np.minimum(x, 2 - x) * abs(v) ** 2).max(), np.abs(res).max() / (N * np.abs(c).max())


for kap in (2.0, 3.0):
    for s in (0.0, 0.5, 1.0):
        for N in (50, 100, 200, 400):
            r = run(N, kap, s)
            print('kappa %.0f s %.1f N %4d  (lambda-2 pi N)/N = %.4f  |v(1)|^2/N = %.5f  sup d|v|^2 = %.3f  residual %.1e' % (kap, s, N, *r))
