# Curated by Paata Ivanisvili
"""Uniformity in Corollaries 9 and 10: smallest eigenvalue of the Gram matrix on |t|<=T'/2 for 1-separated sets with lam_{k+M}-lam_k >= M+delta.
T'=(1+q')/2 with q'=(1+q)/2, q=M/(M+delta) (as in Corollaries 9, 10 with T=1).  Sets: periodic extremal patterns (delta split at random over M gaps),
aperiodic sets built greedily with the constraint attained, and the pattern that puts the whole excess in one gap, with random phases of the pattern.
The compactness argument says that the infimum over the class is positive; here: the minimum found as N grows.  Evidence only."""
import numpy as np


def greedy(M, dl, N, rng):
    """random gaps >= 1 with every M consecutive gaps adding up to >= M+delta, as tight as possible"""
    g = []
    for i in range(N - 1):
        need = 1.0
        if i >= M - 1:
            need = max(1.0, M + dl - sum(g[i - M + 1:i]))
        g.append(need if (i >= M - 1 or rng.random() < .8) else 1 + dl * rng.random())
    return np.array(g)


if __name__ == '__main__':
    rng = np.random.default_rng(3)
    for M, dl in ((2, .5), (4, .5), (8, .5), (8, .1)):
        q = M / (M + dl); th = (1 + q) / 2; Tp = (1 + th) / 2; row = []
        for N in (50, 100, 200, 400, 800):
            worst = 9.
            for tr in range(12 if N > 300 else 40):
                if tr % 3 == 0:
                    g = np.resize(np.roll(np.r_[np.ones(M - 1), 1 + dl], rng.integers(M)), N - 1)
                elif tr % 3 == 1:
                    g = np.resize(1 + dl * rng.dirichlet(np.full(M, .3)), N - 1)
                else:
                    g = greedy(M, dl, N, rng)
                lam = np.r_[0, np.cumsum(g)]; assert np.all(lam[M:] - lam[:-M] >= M + dl - 1e-9) and g.min() >= 1 - 1e-12
                worst = min(worst, np.linalg.eigvalsh(Tp * np.sinc(Tp * (lam[:, None] - lam[None, :])))[0])
            row.append("N=%d: %.2e" % (N, worst))
        print("M=%d delta=%.1f T'=%.4f density<=%.4f  smallest A found:  %s" % (M, dl, Tp, q, "  ".join(row)), flush=True)
