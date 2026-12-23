# Curated by Paata Ivanisvili
"""Paper audit 1, floating point (evidence only): the numerical remark in "What remains open".
For a window (d,D): the largest lambda for which the program of Theorem 1 is feasible (with the symmetry (4.1)), and the best constant for one variable.
usage: evidence_wide_windows.py d D            maximize lambda
       evidence_wide_windows.py d D lambda     for this lambda maximize t such that all scaled matrices are >= t (t > 0: feasible)"""
import sys, time, numpy as np, scipy.sparse as sps, cvxpy as cp
from math import comb, factorial
from itertools import permutations
from scipy.optimize import minimize
d, D = int(sys.argv[1]), int(sys.argv[2]); t0 = time.time()
# one variable: E g^3 L g = 3 E g^2 g'^2 and E g^4 by Gauss quadrature, orthonormal Hermite functions
x, w = np.polynomial.hermite_e.hermegauss(4*D+4); w = w/w.sum(); H = np.zeros((D+2, len(x))); H[0], H[1] = 1, x
for n in range(1, D+1): H[n+1] = (x*H[n]-np.sqrt(n)*H[n-1])/np.sqrt(n+1)
B = H[d:D+1]; dB = np.array([np.sqrt(n)*H[n-1] for n in range(d, D+1)])
def F(c):
    g, h = c@B, c@dB; N, M = 3*(w*g*g*h*h).sum(), (w*g**4).sum(); return N/M, (6*(B@(w*g*h*h))+6*(dB@(w*g*g*h))-(N/M)*4*(B@(w*g**3)))/M
rng = np.random.default_rng(1); best = min((minimize(F, rng.normal(size=D-d+1)*np.exp(-.9*np.arange(D-d+1))+np.eye(D-d+1)[0]*(k % 2), jac=True, method="BFGS", options=dict(gtol=1e-11, maxiter=5000)) for k in range(60)), key=lambda r: r.fun)
print("window (%d,%d): one variable: %.6f" % (d, D, best.fun), flush=True)
def kappa(j, a, b, c, e): return sum((-1)**(j-r)*factorial(r)*factorial(j-r)*comb(a, r)*comb(b, r)*comb(c, j-r)*comb(e, j-r) for r in range(j+1))
classes = {}
for k12 in range(D+1):
    for k13 in range(D+1-k12):
        for k14 in range(max(0, d-k12-k13), D+1-k12-k13):
            for k23 in range(D+1-max(k12, k13)):
                for k24 in range(max(0, d-k12-k23), D+1-max(k12+k23, k14)):
                    for k34 in range(max(0, d-k13-k23, d-k14-k24), D+1-max(k13+k23, k14+k24)):
                        m = [[0, k12, k13, k14], [k12, 0, k23, k24], [k13, k23, 0, k34], [k14, k24, k34, 0]]; key = min(tuple(m[v[i]][v[k]] for i in range(4) for k in range(i+1, 4)) for v in ((0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 2, 1)))
                        if (k12, k13, k14, k23, k24, k34) not in classes: classes[k12, k13, k14, k23, k24, k34] = None
S4 = list(permutations(range(4))); reps = set()
for g in classes:
    k12, k13, k14, k23, k24, k34 = g; m = [[0, k12, k13, k14], [k12, 0, k23, k24], [k13, k23, 0, k34], [k14, k24, k34, 0]]; reps.add(min(tuple(m[v[i]][v[k]] for i in range(4) for k in range(i+1, 4)) for v in S4))
reps = sorted(reps); idx = {}; rows = []
for g in reps:
    k12, k13, k14, k23, k24, k34 = g; m = [[0, k12, k13, k14], [k12, 0, k23, k24], [k13, k23, 0, k34], [k14, k24, k34, 0]]; row = {}
    for v in ((0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 2, 1)):
        a, b, c, e = m[v[0]][v[2]], m[v[1]][v[3]], m[v[0]][v[3]], m[v[1]][v[2]]; p, q = m[v[0]][v[1]], m[v[2]][v[3]]; l = a+b+c+e; I, J = (p+a+c, p+b+e, p), (q+a+e, q+b+c, q)
        for j in range(l//2+1):
            if j % 2 and (I[0] == I[1] or J[0] == J[1]): continue        # these rows vanish by (4.1)
            s = kappa(j, a, b, c, e)*((-1)**j if I[0] < I[1] else 1)*((-1)**j if J[0] < J[1] else 1)
            if s: k = (l, j, (max(I[:2]), min(I[:2]), I[2]), (max(J[:2]), min(J[:2]), J[2])); row[k] = row.get(k, 0)+s
    rows.append(row)
blocks = {}
for r in rows:
    for l, j, I, J in r: blocks.setdefault((l, j), set()).update((I, J))
blocks = {k: sorted(v) for k, v in blocks.items()}
# scaling: the variable is X_{I,J} = s_I s_J A_{I,J} with s_I^2 = max |coefficient of A_{I,I}| (fallback: largest coefficient in the row of I)
dg, rw = {}, {}
for r in rows:
    for (l, j, I, J), v in r.items():
        for K in (I, J): rw[l, j, K] = max(rw.get((l, j, K), 0), abs(v))
        if I == J: dg[l, j, I] = max(dg.get((l, j, I), 0), abs(v))
sc = {k: float(dg.get(k, rw[k]))**.5 for k in rw}
lam = cp.Variable(); X = {k: cp.Variable((len(v), len(v)), PSD=True) for k, v in blocks.items()}; expr = 0
for k, v in blocks.items():
    pos = {I: i for i, I in enumerate(v)}; R, C, V = [], [], []
    for i, r in enumerate(rows):
        for q, z in r.items():
            if q[:2] == k: R.append(i); C.append(pos[q[2]]*len(v)+pos[q[3]]); V.append(z/(sc[k+(q[2],)]*sc[k+(q[3],)]))
    expr = expr+sps.csr_matrix((V, (R, C)), shape=(len(rows), len(v)**2))@cp.vec(X[k], order="C")
rhs = np.array([1.5*sum(g) for g in reps]); print("classes %d, blocks %d, largest %d (%.0f s)" % (len(reps), len(blocks), max(map(len, blocks.values())), time.time()-t0), flush=True)
if len(sys.argv) > 3:
    L0, t = float(sys.argv[3]), cp.Variable(); expr = 0
    for k, v in blocks.items():
        pos = {I: i for i, I in enumerate(v)}; R, C, V = [], [], []
        for i, r in enumerate(rows):
            for q, z in r.items():
                if q[:2] == k: R.append(i); C.append(pos[q[2]]*len(v)+pos[q[3]]); V.append(z/(sc[k+(q[2],)]*sc[k+(q[3],)]))
        M = sps.csr_matrix((V, (R, C)), shape=(len(rows), len(v)**2)); expr = expr+M@cp.vec(X[k], order="C")+t*(M@np.eye(len(v)).ravel())      # matrix = X + t*1
    P = cp.Problem(cp.Maximize(t), [expr == rhs-3*L0, t <= 1]); P.solve(solver=cp.CLARABEL, verbose=False, max_iter=200)
    print("lambda = %.6f (one variable %.6f, difference %.1e): largest t = %.2e, %s, residual %.1e  (%.0f s)" % (L0, best.fun, best.fun-L0, t.value, P.status, np.abs(P.constraints[0].violation()).max(), time.time()-t0)); sys.exit()
P = cp.Problem(cp.Maximize(lam), [expr+3*lam*np.ones(len(rows)) == rhs]); P.solve(solver=cp.CLARABEL, verbose=False, max_iter=200)
print("largest lambda of the program: %.6f (%s, residual %.1e); one variable %.6f; difference %.1e  (%.0f s)" % (lam.value, P.status, np.abs(P.constraints[0].violation()).max(), best.fun, best.fun-lam.value, time.time()-t0) if lam.value is not None else P.status, flush=True)
if lam.value is not None: print("smallest eigenvalue of the scaled matrices: %.1e" % min(np.linalg.eigvalsh((x.value+x.value.T)/2).min() for x in X.values()))
