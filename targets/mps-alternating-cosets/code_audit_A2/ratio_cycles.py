"""Curated by Paata Ivanisvili
Audit A2, check 8 (remark R1): smallest ratio int_I|f| / sum |a_j|/j found for runs of L consecutive elements with the same gap g between consecutive runs.
For g > 3/2 the lower L^2 bound degenerates like a power of L (gram_cycles.txt).  Additional start vectors: the lowest eigenvectors of the Gram matrix.
Every value is an upper bound of the infimum for this set.  Usage: ratio_cycles.py g1 g2 ..."""
import os; os.environ['OMP_NUM_THREADS'] = '1'
from ratio_search import *
from scipy.linalg import eigh
if __name__ == "__main__":
    rnd = np.random.default_rng(4); gs = [float(x) for x in sys.argv[1:]]
    for N in (32, 64, 128, 256):
        for L in (2, 4, 8, 16, 32):
            if L > N // 4: continue
            row = []
            for g in gs:
                lam = np.concatenate([i * (L - 1 + g) + np.arange(L) for i in range(N // L)]); ev = eigh(np.sinc(lam[:, None] - lam[None, :]), subset_by_index=[0, 1])[1]
                b, a, fine = search(lam, starts(lam, L, rnd) + [ev[:, 0], ev[:, 1]], it=40 if N > 100 else 60, outer=5); row.append("%.4f" % fine)
            print("N=%3d L=%2d  gaps %s:  " % (N, L, " ".join("%.3f" % g for g in gs)), "  ".join(row), flush=True)
