# Curated by Paata Ivanisvili
# N121, audit 2: exact ratios for convex polygons (hull of a point set).  case 1: |c(K)-o|/w, 5: |s-c(bd K)|/D, 7: |s-c(bd K)|/R.
import numpy as np
from scipy.spatial import ConvexHull
CLAIM = {1: 0.2634902001, 5: 0.0405778812, 7: 0.0811557624}
def circ(H):
    n = len(H); I, J = np.triu_indices(n, 1); C = [(H[I]+H[J])/2]; R = [np.hypot(*(H[I]-H[J]).T)/2]
    T = np.array([(i, j, k) for i in range(n) for j in range(i+1, n) for k in range(j+1, n)])
    if len(T):
        A, B, D = H[T[:, 0]], H[T[:, 1]], H[T[:, 2]]; d = 2*((B-A)[:, 0]*(D-A)[:, 1]-(B-A)[:, 1]*(D-A)[:, 0]); ok = np.abs(d) > 1e-12; A, B, D, d = A[ok], B[ok], D[ok], d[ok]
        b2, c2 = ((B-A)**2).sum(1), ((D-A)**2).sum(1); o = A+np.stack([(D-A)[:, 1]*b2-(B-A)[:, 1]*c2, (B-A)[:, 0]*c2-(D-A)[:, 0]*b2], 1)/d[:, None]; C.append(o); R.append(np.hypot(*(o-A).T))
    C, R = np.concatenate(C), np.concatenate(R)
    for i in np.argsort(R):
        if np.max(np.hypot(*(H-C[i]).T)) <= R[i]*(1+1e-10)+1e-13: return C[i], R[i]
def parts(H):
    W = np.roll(H, -1, 0); l = np.hypot(*(W-H).T); L = l.sum(); b = (l[:, None]*(H+W)/2).sum(0)/L; cr = H[:, 0]*W[:, 1]-H[:, 1]*W[:, 0]; A = cr.sum()/2; g = ((H+W)*cr[:, None]).sum(0)/(6*A)
    a = np.arctan2(*(W-H).T[::-1]); d = (a-np.roll(a, 1)+np.pi) % (2*np.pi)-np.pi; s = (d[:, None]*H).sum(0)/(2*np.pi); return L, A, g, b, s
def ratio(case, V):
    H = V[ConvexHull(V).vertices]; H = H-H.mean(0); L, A, g, b, s = parts(H)
    if case == 1: o, R = circ(H); return np.hypot(*(g-o))*np.pi/L
    if case == 5: return np.hypot(*(b-s))/np.max(np.hypot(*(H[:, None]-H[None]).transpose(2, 0, 1)))
    return np.hypot(*(b-s))/circ(H)[1]
