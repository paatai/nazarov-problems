# Curated by Paata Ivanisvili
# Single defect block: S = {i+f : 0<=i<L} between two integer runs, missing integers 0..L.  L2 norm (operator norm) of b -> sum b_j Psi_j
# and max_j sup|Psi_j| for the functions of Theorem 13 (constructor_A4.md). Floating point, evidence only.
import numpy as np
def coeff_matrix(L, f):
    # S = {i + f : i = 0..L-1}, missing integers 0..L; Psi_j^(y) = c_j sin(pi y) prod_{i != j}(y - i - f) / prod_{n=0}^{L}(y - n)
    i = np.arange(L); lam = i + f; n = np.arange(L + 1)
    X = np.empty((L + 1, L))
    for j in range(L):
        # x_n = pi (-1)^n rho_n, rho_n = c_j * prod_{i != j}(n - lam_i) / prod_{n' != n}(n - n')
        num = np.log(np.abs(lam[j] - n)).sum() - np.log(np.abs(np.sin(np.pi * lam[j])))
        oth = np.delete(lam, j)
        logc = num - np.log(np.abs(lam[j] - oth)).sum()
        sgnc = np.sign(np.sin(np.pi * lam[j])) * np.prod(np.sign(lam[j] - n)) * np.prod(np.sign(lam[j] - oth))
        for q in range(L + 1):
            a = n[q] - oth; b = n[q] - np.delete(n, q)
            X[q, j] = np.pi * (-1) ** q * sgnc * np.prod(np.sign(a)) * np.prod(np.sign(b)) * np.exp(logc + np.log(np.abs(a)).sum() - np.log(np.abs(b)).sum())
    return X
for f in [0.5, 0.25, 0.1]:
    row = []
    for L in [8, 32, 128, 512]:
        X = coeff_matrix(L, f)
        s = np.linalg.norm(X, 2)
        # sup of |Psi_j|: evaluate on a grid of size 8L
        t = np.arange(8 * L) / (8 * L)
        V = np.abs(np.exp(-2j * np.pi * np.outer(t, np.arange(L + 1))) @ X).max(axis=0)
        row.append(f"L={L}: Bessel^(1/2)={s:.2f}, max sup|Psi_j|={V.max():.2f}")
    print(f"f={f}: " + " | ".join(row), flush=True)
