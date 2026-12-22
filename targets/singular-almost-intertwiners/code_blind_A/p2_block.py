# Blocks b^(n) of Lemma 2: balance, norm, and the two one-sided averages of |v_n^|^2.
import numpy as np
F = lambda r: (1 - (2 * r * r + 2 * r + 1) * np.exp(-2 * r)) / r
print("F(1), F(2) =", F(1.0), F(2.0))
for n in (4, 16, 64, 256, 1024):
    k = np.arange(1, n + 1)
    b = -1 / np.tan(np.pi * (k - 0.5) / n)
    v = (b + 1j) / (b - 1j)
    M = np.conj(v)[:, None] * v[None, :] + 1.0 / (n - 1)
    np.fill_diagonal(M, 0)
    res = max(abs(M.sum(0)).max(), abs(M.sum(1)).max())
    nrm = np.linalg.norm(M / n, 2)
    dx = 0.002
    xs = np.arange(0, 400, dx)
    def hat(x):
        out = np.empty(len(x), complex)
        for s in range(0, len(x), 4000):
            out[s:s + 4000] = (np.exp(-1j * np.outer(x[s:s + 4000], b)) * v).mean(1)
        return out
    pos = np.abs(hat(xs)) ** 2
    neg = np.abs(hat(-xs)) ** 2
    cp = np.cumsum(pos) * dx / (xs + dx)
    cn = np.cumsum(neg) * dx / (xs + dx)
    print(f"n={n:5d} balance {res:.1e} norm {nrm:.4f}  sup_rho mean over x>0: {cp.max():.4f} (at {xs[cp.argmax()]:.2f})   means over x<0 at rho=1,2: {cn[int(1/dx)]:.4f} {cn[int(2/dx)]:.4f}")
