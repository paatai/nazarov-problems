# Curated by Paata Ivanisvili
# LOCAL PROBLEM of Theorem 8 at s = 1 (limit of m close levels, h -> 0), exactly at h = 0:
# unknown Taylor coefficients alpha_ijkl, beta_ijkl (i,j,k,l < m) in t_i = s_i-1; for 0 < u < 4 the Taylor matrix (row (i,j) of (t1,t2), column (l,k) of (t4,t3)) of
#   K_u = S/4-c+alpha+u*beta'-(S/2)*beta+(u/2)*beta+(t1-t2)(t4-t3)*beta/(2u)   has to be PSD, and that of beta, too.
import sys; sys.path.insert(0, '/tmp/pyx')
import numpy as np, itertools, time, sdpap, os, tempfile
from ncmp import write
def build(m, U, r=1.):
    G = [((0,1,2,3),1),((1,2,3,0),-1),((2,3,0,1),1),((3,0,1,2),-1),((3,2,1,0),1),((1,0,3,2),1),((2,1,0,3),-1),((0,3,2,1),-1)]
    var = {}; rep = {}; vb = {}; rb = {}
    for q in itertools.product(range(m), repeat=4):
        im = [(tuple(q[g[i]] for i in range(4)), s) for g, s in G]; k = min(z[0] for z in im); sg = set(s for z, s in im if z == k)
        if len(sg) == 1: rep[q] = (var.setdefault(k, len(var)), sg.pop())
        rb[q] = vb.setdefault(min(z[0] for z in im if z[1] == 1), len(vb))
    nb = len(vb); off = 1+nb; nv = off+len(var); I = [(i, j) for i in range(m) for j in range(m)]; N = len(I); idx = {p: k for k, p in enumerate(I)}
    T = {1: [], -1: []}
    for (i, j) in I:
        if i < j:
            for par in (1, -1): v = np.zeros(N); v[idx[i, j]] = 1; v[idx[j, i]] = par; T[par].append(v/np.sqrt(2))
        elif i == j: v = np.zeros(N); v[idx[i, j]] = 1; T[1].append(v)
    T = {k: np.array(v) for k, v in T.items() if v}; AL = {}; B = {}; Bp = {}
    for x, (i, j) in enumerate(I):
        for y, (l, k) in enumerate(I):
            z = rep.get((i, j, k, l))
            if z: AL.setdefault(z[0], np.zeros((N, N)))[x, y] = z[1]
            B.setdefault(rb[i, j, k, l], np.zeros((N, N)))[x, y] = 1; Bp.setdefault(rb[j, k, l, i], np.zeros((N, N)))[x, y] = 1
    J1 = np.zeros((N, N)); J2 = np.zeros((N, N)); D = np.diag([r**(i+j) for i, j in I])
    for (i, j) in I:
        if i: J1[idx[i, j], idx[i-1, j]] = 1
        if j: J2[idx[i, j], idx[i, j-1]] = 1
    Jp, Jm = J1+J2, J1-J2; e0 = np.zeros(N); e0[0] = 1; e1 = Jp @ e0; S4 = np.outer(e0, e0)+(np.outer(e0, e1)+np.outer(e1, e0))/4
    blocks = []; F0 = []; F = [[] for _ in range(nv)]
    for par, V in T.items():
        bn = len(blocks); blocks.append(len(V))
        for k, M in B.items(): F[1+k].append((bn, V @ D @ M @ D @ V.T))
    JB = {k: (-2*M-(Jp @ M+M @ Jp.T)/2, M/2, Jm @ M @ Jm.T/2) for k, M in B.items()}
    for u in U:
        for par, V in T.items():
            bn = len(blocks); blocks.append(len(V)); W = V @ D
            if par == 1: F0.append((bn, -W @ S4 @ W.T)); F[0].append((bn, -W @ np.outer(e0, e0) @ W.T))
            acc = {k: W @ (X+u*Y+Z/u) @ W.T for k, (X, Y, Z) in JB.items()}
            for k, M in Bp.items(): acc[k] = acc.get(k, 0)+u*(W @ M @ W.T)
            for k, M in acc.items():
                if np.abs(M).max() > 0: F[1+k].append((bn, M))
            for k, M in AL.items():
                X = W @ M @ W.T
                if np.abs(X).max() > 0: F[off+k].append((bn, X))
    return nv, blocks, F0, F, off, var, vb
def solve(m, nu=16, prec=250, eps=1e-14, it=300, r=1., U=None):
    U = 2*(1-np.cos(np.pi*(np.arange(nu)+.5)/nu)) if U is None else U
    nv, blocks, F0, F, off, var, vb = build(m, U, r); fn = tempfile.mktemp('.dat-s'); write(fn, ['c'], nv, blocks+[1], F0+[(len(blocks), -np.ones((1, 1)))], F)
    A, b, c, K, J = sdpap.importsdpa(fn); os.remove(fn); x, y, info, ti, si = sdpap.solve(A, b, c, K, J, dict(print='no', epsilonStar=eps, epsilonDash=eps, mpfPrecision=prec, maxIteration=it)); Y = np.asarray(y.todense()).ravel()[:nv]
    acc = {}
    for bn, M in F0: acc[bn] = -M.copy()
    for k in range(nv):
        for bn, M in F[k]: acc[bn] = acc.get(bn, 0)+Y[k]*M
    return Y, min(np.linalg.eigvalsh(M)[0] for M in acc.values()), info, off, var, vb, len(blocks)
if __name__ == '__main__':
    for m, nu in ((1, 16), (2, 16), (2, 32), (3, 16), (3, 32), (4, 16), (5, 16)):
        t = time.time(); r = solve(m, nu); print(f'm={m} nu={nu}: c_loc = {r[0][0]:.8f} viol {r[1]:.0e} {r[2].get("phasevalue")} unknowns {r[3]+len(r[4])} {time.time()-t:.1f}s', flush=True)
