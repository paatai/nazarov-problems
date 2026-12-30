# Curated by Paata Ivanisvili
# Test of the estimate (13.13) in the proof of Proposition 13.9: the half-strip {d>0} of width pi N, made of N columns of width pi; the columns N/4 and 3N/4+1 end at d = pi N.
# Resistance between the side d=0 and these two ends: with the folds (columns connected) it grows like (log N)/(4 pi); without the folds the two columns alone have the resistance N/2.
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
def resistance(N, k=6, depth=2.0):
    nx = N * k; h = np.pi / k; ny = int(depth * N * k); end = N * k; col = lambda i: i // k                    # nodes = cell centres, unit conductances
    ends = (N // 4 - 1, 3 * N // 4); act = np.ones((ny, nx), bool)
    for e in ends: act[end:, e * k:(e + 1) * k] = False
    idx = -np.ones((ny, nx), int); idx[act] = np.arange(act.sum()); n = act.sum(); I, J = [], []
    a = act[:-1] & act[1:]; I.append(idx[:-1][a]); J.append(idx[1:][a]); b = act[:, :-1] & act[:, 1:]; I.append(idx[:, :-1][b]); J.append(idx[:, 1:][b])
    I = np.concatenate(I); J = np.concatenate(J); A = sp.coo_matrix((np.ones(len(I)), (I, J)), shape=(n, n)); A = (A + A.T).tocsr(); g = np.zeros(n); f = np.zeros(n)
    g[idx[0]] += 2; f[idx[0]] += 2                                                                              # potential 1 on d=0, at half a step
    for e in ends: g[idx[end - 1, e * k:(e + 1) * k]] += 2                                                       # potential 0 at the ends
    L = sp.diags(np.asarray(A.sum(1)).ravel() + g) - A; x = sl.spsolve(L.tocsc(), f); return 1 / (2 * (1 - x[idx[0]])).sum()
r = [resistance(N) for N in (16, 32, 64)]
print("N=16,32,64: resistance", np.round(r, 3), " increments", np.round(np.diff(r), 3), " log(2)/(4 pi) =", round(np.log(2) / 4 / np.pi, 3), " without folds", [8, 16, 32])
