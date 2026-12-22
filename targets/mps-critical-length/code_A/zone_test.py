# Curated by Paata Ivanisvili
# One half-integer run S = {i + 1/2: 0 <= i < L} whose neighbourhood is cleared: all integers in [-g, L + g] are available, g = delta L.
# Best Bessel constant of a system biorthogonal to S, frequencies in that range, functions vanishing at t = +-1/2: 1/sigma_min (see removed_points_test.py).
import numpy as np
def one_over_sigma(S, A):
    M = np.sinc(S[:, None] - A[None, :]); v = (-1.0) ** (A.astype(int) % 2); v /= np.linalg.norm(v)
    MP = M - np.outer(M @ v, v)
    return 1.0 / np.linalg.svd(MP, compute_uv=False)[len(S) - 1]
for delta in [0.25, 1 / 16, 1 / 64, 1 / 256]:
    row = []
    for L in [64, 256, 1024, 2048]:
        g = int(round(delta * L))
        if g < 1: continue
        row.append(f"L={L}: {one_over_sigma(np.arange(L) + 0.5, np.arange(-g, L + g + 1).astype(float)):.3f}")
    print(f"delta={delta:.4f}: " + "  ".join(row), flush=True)
print("no zone:  " + "  ".join(f"L={L}: {one_over_sigma(np.arange(L) + 0.5, np.arange(0, L + 1).astype(float)):.3f}" for L in [64, 256, 1024, 2048]))
