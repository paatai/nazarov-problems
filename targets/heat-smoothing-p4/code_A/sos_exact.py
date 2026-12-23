# Curated by Paata Ivanisvili
# EXACT certificates, p = 4, Gauss space, every dimension:  E f^3 Lf >= lam E f^4  for all real f on R^m with Hermite
# degrees in [d, D], all m >= 1 (lam rational).
# Representation (see constructor_A.md, Section on certificates): f = sum_n f_n, f_n = :<T_n, x^n>: with symmetric tensors T_n, then
#   E f^3 Lf - lam E f^4 = sum_{patterns k} (K/2 - lam) (prod n_i!/prod k_ij!) C_k(T),  K = sum k_ij,
# and for rational symmetric matrices B_{l,j} (l = p+q legs, j = Young shape (l-j, j), index I = (a,b,k), a>=b, p=a-k, q=b-k >= j)
#   sum_{I,J} B[I,J] sum_i w_{IJ}(i) C_{pattern(i)},
#   w_{IJ}(i) = K^{(j)}_{p,p'}(i) l!/(i!(p-i)!(p'-i)!(q-p'+i)!),
# is >= 0 for every f if B_{l,j} >= 0. The script finds rational B with equality in every S_4-orbit of patterns and checks
# B_{l,j} > 0 by exact LDL^T. Everything after the rounding is exact rational arithmetic.
# usage: python3 sos_exact.py d D lam_num/lam_den [save.json]
import sys
import json
from fractions import Fraction as Fr
from math import comb, factorial
import numpy as np
import cvxpy as cp
from sos_all_dim import canon

d, D = int(sys.argv[1]), int(sys.argv[2])
lam = Fr(sys.argv[3])


def h_exact(l, j):
    h = [Fr((-1) ** t * comb(l - 2 * j + t, t), comb(j, t)) for t in range(j + 1)]
    return [x / h[j] for x in h]


def kernel(l, j, p, p2, i, cache={}):
    key = (l, j, p, p2, i)
    if key in cache:
        return cache[key]
    hr = h_exact(l, j)
    s = Fr(0)
    for t in range(min(i, j) + 1):
        for u in range(min(i - t, j - t) + 1):
            if j - t - u > p - i:
                continue
            for v in range(min(i - t - u, j - t) + 1):
                if j - t - v > p2 - i:
                    continue
                s += hr[t] * comb(i, t) * comb(i - t, u) * comb(p - i, j - t - u) * comb(i - t - u, v) * comb(p2 - i, j - t - v)
    cache[key] = s
    return s


# 1. targets
target = {}
for k12 in range(D + 1):
    for k13 in range(D + 1 - k12):
        for k14 in range(max(0, d - k12 - k13), D + 1 - k12 - k13):
            for k23 in range(D + 1 - max(k12, k13)):
                for k24 in range(max(0, d - k12 - k23), D + 1 - k12 - k23):
                    for k34 in range(max(0, d - k13 - k23, d - k14 - k24), D + 1 - max(k13 + k23, k14 + k24)):
                        k = (k12, k13, k14, k23, k24, k34)
                        c, size = canon(k)
                        if c not in target:
                            n = (k12 + k13 + k14, k12 + k23 + k24, k13 + k23 + k34, k14 + k24 + k34)
                            num = 1
                            for v in n:
                                num *= factorial(v)
                            den = 1
                            for v in k:
                                den *= factorial(v)
                            target[c] = size * Fr(num, den) * (Fr(sum(k), 2) - lam)
orb = list(target)
oi = {o: i for i, o in enumerate(orb)}

# 2. contributions (exact)
blocks = {}
for a in range(d, D + 1):
    for b in range(d, a + 1):
        for k in range(b + 1):
            p, q = a - k, b - k
            for j in range(min(p, q) + 1):
                if a == b and j % 2:
                    continue
                blocks.setdefault((p + q, j), []).append((a, b, k))
contrib = {}     # (block, I, J) with I <= J -> {orbit: coefficient}, both (I,J) and (J,I) included
for key, idx in blocks.items():
    l, j = key
    for I, (a, b, k) in enumerate(idx):
        p, q = a - k, b - k
        for J in range(I, len(idx)):
            c, e, k2 = idx[J]
            p2 = c - k2
            q2 = e - k2
            acc = {}
            for (P, Q, P2, Q2, kk, kk2) in ((p, q, p2, q2, k, k2), (p2, q2, p, q, k2, k)) if I != J else ((p, q, p2, q2, k, k2),):
                for i in range(max(0, P2 - Q), min(P, P2) + 1):
                    w = kernel(l, j, P, P2, i) * Fr(factorial(l), factorial(i) * factorial(P - i) * factorial(P2 - i) * factorial(Q - P2 + i))
                    if w:
                        o = oi[canon((kk, i, P - i, P2 - i, Q - P2 + i, kk2))[0]]
                        acc[o] = acc.get(o, Fr(0)) + w
            acc = {o: v for o, v in acc.items() if v}
            if acc:
                contrib[(key, I, J)] = acc

# 3. numerical SDP with scaling, maximizing the margin
# scaling: index I=(a,b,k) by sqrt(a! b! / sum_i |w_II(i)|) (L2-normalized tensors), equation of an orbit by its coefficient in E f^4
scale = {}
for key, idx in blocks.items():
    l, j = key
    s = []
    for I, (a, b, k) in enumerate(idx):
        p, q = a - k, b - k
        v = sum(abs(float(kernel(l, j, p, p, i) * Fr(factorial(l), factorial(i) * factorial(p - i) ** 2 * factorial(q - p + i))))
                for i in range(max(0, p - q), p + 1)) or 1.0
        s.append(np.sqrt(factorial(a) * factorial(b) / v))
    scale[key] = np.array(s)
Bv = {key: cp.Variable((len(v), len(v)), PSD=True) for key, v in blocks.items()}
s = cp.Variable()
tscale = []
for o in orb:
    n = (o[0] + o[1] + o[2], o[0] + o[3] + o[4], o[1] + o[3] + o[5], o[2] + o[4] + o[5])
    val = canon(o)[1]
    for v in n: val *= factorial(v)
    for v in o: val /= factorial(v)
    tscale.append(float(val))
tscale = np.array(tscale)
lhs = [[] for _ in orb]
for (key, I, J), acc in contrib.items():
    for o, v in acc.items():
        lhs[o].append(float(v) * scale[key][I] * scale[key][J] / tscale[o] * Bv[key][I, J])
cons = [cp.sum(cp.hstack(lhs[o])) == float(target[orb[o]]) / tscale[o] for o in range(len(orb))]
tr = sum(len(v) for v in blocks.values())
cons += [Bv[key] >> s * np.eye(len(v)) for key, v in blocks.items()] + [s <= 1]
prob = cp.Problem(cp.Maximize(s), cons)
prob.solve(solver=cp.CLARABEL, tol_gap_abs=1e-9, tol_gap_rel=1e-9, tol_feas=1e-9)
if s.value is None:
    sys.exit('solver failed: ' + str(prob.status))
print("d=%d D=%d lam=%s: %d orbits, %d Gram entries; margin %.3e (%s)" % (d, D, lam, len(orb), len(contrib), s.value, prob.status), flush=True)
if s.value is None or s.value <= 0:
    sys.exit("no strictly feasible certificate found at this lambda")

# 4. rounding and exact correction
B = {}
for key, idx in blocks.items():
    M = Bv[key].value
    M = (M + M.T) / 2
    n = len(idx)
    B[key] = [[Fr(int(round(M[I, J] * 2 ** 30)), 2 ** 30) * Fr(float(scale[key][I])).limit_denominator(10 ** 6) * Fr(float(scale[key][J])).limit_denominator(10 ** 6)
               for J in range(n)] for I in range(n)]
# residuals
res = [target[o] for o in orb]
for (key, I, J), acc in contrib.items():
    for o, v in acc.items():
        res[o] -= v * B[key][I][J]
# choose for each orbit a pivot variable by exact elimination on the sparse system (weights favour well-scaled variables)
rows = [{} for _ in orb]
for var, acc in contrib.items():
    sc = Fr(float(scale[var[0]][var[1]] * scale[var[0]][var[2]])).limit_denominator(10 ** 9) or Fr(1)
    for o, v in acc.items():
        rows[o][var] = v * sc       # solve for normalized corrections x_var = dB / sc
# least-norm correction: solve (L L^T) y = res, dx = L^T y (exact)
m = len(orb)
G = [[Fr(0)] * m for _ in range(m)]
bycol = {}
for o in range(m):
    for var, v in rows[o].items():
        bycol.setdefault(var, []).append((o, v))
for var, lst in bycol.items():
    for o1, v1 in lst:
        for o2, v2 in lst:
            G[o1][o2] += v1 * v2
y = [r for r in res]
A = [G[i][:] + [y[i]] for i in range(m)]
# exact Gaussian elimination (G is positive definite if the constraints are independent)
for c in range(m):
    piv = next((r for r in range(c, m) if A[r][c] != 0), None)
    if piv is None:
        sys.exit("dependent constraints")
    A[c], A[piv] = A[piv], A[c]
    inv = 1 / A[c][c]
    for r in range(c + 1, m):
        if A[r][c] != 0:
            f = A[r][c] * inv
            A[r] = [x - f * z for x, z in zip(A[r], A[c])]
ysol = [Fr(0)] * m
for c in range(m - 1, -1, -1):
    ysol[c] = (A[c][m] - sum(A[c][r] * ysol[r] for r in range(c + 1, m))) / A[c][c]
for var, lst in bycol.items():
    key, I, J = var
    sc = Fr(float(scale[key][I] * scale[key][J])).limit_denominator(10 ** 9) or Fr(1)
    dx = sum(v * ysol[o] for o, v in lst) * sc
    B[key][I][J] += dx
    if I != J:
        B[key][J][I] += dx

# 5. exact verification
chk = [Fr(0)] * m
for (key, I, J), acc in contrib.items():
    for o, v in acc.items():
        chk[o] += v * B[key][I][J]
eq_ok = all(chk[o] == target[orb[o]] for o in range(m))
pd_ok = True
for key, M in B.items():
    n = len(M)
    M = [row[:] for row in M]
    for c in range(n):
        if M[c][c] <= 0:
            pd_ok = False
            break
        for r in range(c + 1, n):
            if M[r][c] != 0:
                f = M[r][c] / M[c][c]
                M[r] = [x - f * z for x, z in zip(M[r], M[c])]
print("exact check: all %d orbit equations hold: %s; all %d Gram matrices positive definite (exact LDL^T): %s"
      % (m, eq_ok, len(B), pd_ok))
if eq_ok and pd_ok and len(sys.argv) > 4:
    out = {"d": d, "D": D, "lambda": str(lam),
           "blocks": {"%d,%d" % key: {"index": [list(t) for t in blocks[key]], "B": [[str(x) for x in row] for row in B[key]]} for key in B}}
    json.dump(out, open(sys.argv[4], "w"))
    print("certificate written to", sys.argv[4])
