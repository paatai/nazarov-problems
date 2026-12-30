# Curated by Paata Ivanisvili
# smallest enclosing circle of a small point set by enumeration of pairs and triples
import numpy as np
def circ(H):
    n = len(H); I, J = np.triu_indices(n, 1); C = [(H[I]+H[J])/2]; R = [np.hypot(*(H[I]-H[J]).T)/2]
    T = np.array([(i, j, k) for i in range(n) for j in range(i+1, n) for k in range(j+1, n)])
    if len(T):
        A, B, D = H[T[:, 0]], H[T[:, 1]], H[T[:, 2]]; d = 2*((B-A)[:, 0]*(D-A)[:, 1]-(B-A)[:, 1]*(D-A)[:, 0]); ok = np.abs(d) > 1e-12; A, B, D, d = A[ok], B[ok], D[ok], d[ok]
        b2, c2 = ((B-A)**2).sum(1), ((D-A)**2).sum(1); o = A+np.stack([(D-A)[:, 1]*b2-(B-A)[:, 1]*c2, (B-A)[:, 0]*c2-(D-A)[:, 0]*b2], 1)/d[:, None]; C.append(o); R.append(np.hypot(*(o-A).T))
    C, R = np.concatenate(C), np.concatenate(R)
    for i in np.argsort(R):
        if np.max(np.hypot(*(H-C[i]).T)) <= R[i]*(1+1e-10): return C[i], R[i]
