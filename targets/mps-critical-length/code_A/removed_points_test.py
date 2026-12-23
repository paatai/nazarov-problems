# Curated by Paata Ivanisvili
# One defect run S = {i + f : 0 <= i < L} between integer runs.  Available frequencies: the missing integers 0..L, plus integers freed by
# removing points of the neighbouring integer runs at distances 4^j from the junctions; optionally also removing points of S at distances
# 4^j from its ends (which frees integers inside).  Best possible Bessel constant of a system biorthogonal to S, with functions vanishing at
# t = +-1/2: 1 / (smallest singular value of the sinc matrix M = (sinc(lambda - n)) on the subspace sum (-1)^n x_n = 0).
import numpy as np
def sigma_min(S, A):
    M = np.sinc(S[:, None] - A[None, :]); v = (-1.0) ** (A.astype(int) % 2); v /= np.linalg.norm(v)
    MP = M - np.outer(M @ v, v)
    return np.linalg.svd(MP, compute_uv=False)[len(S) - 1]
for f in [0.5, 0.25]:
    for L in [16, 64, 256, 1024]:
        S0 = np.arange(L) + f; A0 = np.arange(0, L + 1).astype(float)
        J = int(np.floor(np.log(L) / np.log(4)))
        freed = np.concatenate([-4.0 ** np.arange(0, J + 1), L + 4.0 ** np.arange(0, J + 1)])   # removed integer points
        k = np.concatenate([4 ** np.arange(1, J + 1) - 1, L - 4 ** np.arange(1, J + 1)])         # removed points of S (indices)
        k = np.unique(k[(k >= 0) & (k < L)]); S1 = np.delete(S0, k)
        a = sigma_min(S0, A0); b = sigma_min(S0, np.unique(np.concatenate([A0, freed])))
        c = sigma_min(S1, np.unique(np.concatenate([A0, freed])))
        print(f"f={f} L={L}: 1/sigma  none removed {1/a:.3f} | integer points removed {1/b:.3f} | integer and S points removed ({len(k)}) {1/c:.3f}", flush=True)
