# Curated by Paata Ivanisvili
# Exact check of Lemma 10.1 of paper/averaged-wave-operators (four clusters, one generation),
# and a check of the whole construction on finite trees (floating point, evidence only).
# Usage: OPENBLAS_NUM_THREADS=1 nice -n 10 python3 check_one_generation.py
from fractions import Fraction as F
import numpy as np

t = [-12, -3, 4, 6]; a0 = [6, 7, 0, 0]; g0 = [F(1, x) for x in t]; h0 = [86, 15, 22, 40]
R4 = range(4)

def rank(A):
    A = [r[:] for r in A]; r = 0
    for c in range(len(A[0])):
        p = next((i for i in range(r, len(A)) if A[i][c] != 0), None)
        if p is None: continue
        A[r], A[p] = A[p], A[r]
        for i in range(r + 1, len(A)):
            f = A[i][c] / A[r][c]; A[i] = [x - f * y for x, y in zip(A[i], A[r])]
        r += 1
        if r == len(A): break
    return r

K = [[(a0[i] - a0[j] + h0[j] * (g0[i] - g0[j])) / F(t[i] - t[j]) if i != j else F(0) for j in R4] for i in R4]
print("36 K =", [[int(36 * x) for x in r] for r in K])
print("row sums", [str(sum(r)) for r in K], "column sums", [str(sum(K[i][j] for i in R4)) for j in R4])
print("signed sum", sum(K[i][j] * (1 if i > j else -1) for i in R4 for j in R4 if i != j))

J = []
for s in (0, 1):                      # rows (s=0), columns (s=1); variables da, dg, dh
    for p in R4:
        row = [F(0)] * 12
        for q in R4:
            if p == q: continue
            i, j = (p, q) if s == 0 else (q, p)
            w = F(1, t[i] - t[j])
            row[i] += w; row[j] -= w; row[4 + i] += w * h0[j]; row[4 + j] -= w * h0[j]; row[8 + j] += w * (g0[i] - g0[j])
        J.append(row)
print("rank of the derivative (exact):", rank(J))
M = [[4, -1, -9], [23, -25, 83], [1, 4, -2]]
print("determinant:", M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1]) - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0]) + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))

T = np.array(t, float); z0 = np.array([float(x) for x in a0 + g0 + h0])
B = np.linalg.pinv(np.array([[float(x) for x in r] for r in J]))

def tree(kap, n):
    ks = np.array([kap, kap, kap, kap ** 2 ** .5]); P = 4 ** n; r = np.arange(P)
    dig = np.array([[(w // 4 ** (n - 1 - m)) % 4 for m in range(n)] for w in range(P)])
    D = np.zeros((P, n + 1)); D[:, 0] = kap
    for m in range(n): D[:, m + 1] = D[:, m] * ks[dig[:, m]]
    x = sum(D[:, m] * T[dig[:, m]] for m in range(n)); G = np.sqrt(4.0 ** np.arange(n + 1) * D)
    idx = [r // 4 ** (n - m) for m in range(n + 1)]
    lev = np.zeros((P, P), int)
    for m in range(n): lev[idx[m][:, None] == idx[m][None, :]] = m + 1
    np.fill_diagonal(lev, n + 1)
    dx = x[:, None] - x[None, :]; den = 2 * np.sin(dx / 2); np.fill_diagonal(den, 1.0)
    z = [np.tile(z0, (4 ** m, 1)) for m in range(n)]; best = None
    for it in range(80):
        g = np.zeros(P); h = np.zeros(P); a = np.zeros(P)
        for m in range(n):
            zz = z[m][idx[m]]; d = dig[:, m]
            a += G[:, m] ** 2 * zz[r, d] - h * G[:, m] * zz[r, 4 + d]; g += G[:, m] * zz[r, 4 + d]; h += G[:, m] * zz[r, 8 + d]
        k = a[:, None] - a[None, :] + h[None, :] * (g[:, None] - g[None, :]); KK = k / den; np.fill_diagonal(KK, 0)
        s = np.zeros(P); ss = np.zeros(P); p = np.zeros(1); q = np.zeros(1); new = []; err = 0
        for m in range(n):
            Q = np.where(lev == m + 1, KK, 0) / P; s = s + Q.sum(1); ss = ss + Q.sum(0)
            c = s.reshape(4 ** (m + 1), -1).mean(1); e = ss.reshape(4 ** (m + 1), -1).mean(1)
            L = 4 * np.concatenate([c.reshape(4 ** m, 4) - p[:, None], e.reshape(4 ** m, 4) - q[:, None]], 1)
            err = max(err, abs(L).max()); new.append(z[m] - L @ B.T); p = c; q = e
        if it == 79 or err < 1e-11: break
        z = new
    sv = np.linalg.svd(k / P, compute_uv=False)
    ys = np.linspace(np.log(1e-3), np.log(1e3 / D.min()), 3000); v = []
    for y in ys:
        u = np.exp(y) * dx; v.append(2 * (KK * np.where(u != 0, (1 - np.cos(u)) / np.where(u == 0, 1, u), 0)).sum() / P ** 2)
    print("kappa %g, depth %d: residual %.1e, max|z-z0| %.2f, norms of X_1..X_n %s, singular values 3, 4 of k (relative) %.1e %.1e, log-integral of (D_N 1,1)/i per generation %.4f (limit for kappa -> 0: %.4f)"
          % (kap, n, err, max(abs(zz - z0).max() for zz in z), [round(float(np.linalg.norm(np.where(lev <= m, KK, 0) / P, 2)), 3) for m in range(1, n + 1)],
             sv[2] / sv[0], sv[3] / sv[0], np.trapezoid(v, ys) / n, np.pi * (-11 / 9) / 16))

tree(0.0025, 4); tree(0.001, 3); tree(0.0003, 3)
