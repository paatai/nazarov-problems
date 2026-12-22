# Curated by Paata Ivanisvili
# Search for POSITIVE kernels with zero channel sum modulo pair functions (homogeneous of degree -1), i.e. for matrices
# C >= 0 (j = 0, functions f_r(I)) and D >= 0 (j = 1, antisymmetric functions E_r(I)) with
#   sum_{channels} [ sum C_rs f_r(I) f_s(J) + sum D_rs E_r(I) E_s(J) sigma ]  =  sum_{pairs} h(pair),
# sigma = k13 - p p'/L (centered), I = (n1, n2; L), L = cross edges, p = (L+n1-n2)/2.
# Objective: maximize the coefficient of f_a(I) f_a(J), f_a = L^{1/2} (1/n1 + 1/n2).
# usage: python3 zero_psd.py [seed]
import sys
import itertools
import numpy as np
import cvxpy as cp

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
PAIRS = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
CH = [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]


def base(n1, n2, L):
    a1, a2 = 1 / n1, 1 / n2
    return dict(one=1.0, a=a1 + a2, s=n1 + n2, pi=a1 * a2, b=(n1 - n2) ** 2 * a1 * a2)


DEG = dict(one=0, a=-1, s=1, pi=-2, b=0)
# j=0 functions: monomials in a, s, pi, b (degree d) times L^{-1/2-d}
MON0 = [("one",), ("a",), ("b",), ("pi",), ("s",), ("b", "b"), ("a", "b"), ("s", "s"), ("pi", "s"), ("a", "a"), ("b", "s")]
# j=1 functions: (a1-a2) * monomial * L^{-d}
MON1 = [("one",), ("b",), ("a",), ("s",), ("a", "b"), ("s", "s"), ("a", "a"), ("b", "b")]


def monval(mon, f):
    v = 1.0
    d = 0
    for m in mon:
        v *= f[m]
        d += DEG[m]
    return v, d


def funcs(n1, n2, L):
    f = base(n1, n2, L)
    F0 = []
    for mon in MON0:
        v, d = monval(mon, f)
        F0.append(v * L ** (-0.5 - d))
    e = 1 / n1 - 1 / n2
    F1 = []
    for mon in MON1:
        v, d = monval(mon, f)
        F1.append(e * v * L ** (-d))
    return np.array(F0), np.array(F1)


def pairfun(n1, n2, k):
    L = n1 + n2 - 2 * k
    f = base(n1, n2, L)
    out = []
    for mon in itertools.chain.from_iterable(itertools.combinations_with_replacement(["a", "s", "pi", "b"], r) for r in range(0, 4)):
        v, d = monval(mon, f)
        for q in range(0, 3):
            r = -1 - d - q
            if -4 <= r <= 4:
                out.append(v * L ** r * k ** q)
    return out


n0, n1 = len(MON0), len(MON1)
idx0 = [(r, s) for r in range(n0) for s in range(r, n0)]
idx1 = [(r, s) for r in range(n1) for s in range(r, n1)]
rowsK, rowsH = [], []
for _ in range(1400):
    k = rng.exponential(1.0, 6) * (rng.random(6) < 0.92) + 1e-2
    M = np.zeros((4, 4))
    for (i, j), v in zip(PAIRS, k):
        M[i, j] = M[j, i] = v
    n = M.sum(1)
    if n.max() > 12 * n.min():
        continue
    rk = np.zeros(len(idx0) + len(idx1))
    for (i, j), (p, q) in CH:
        L = n[i] + n[j] - 2 * M[i, j]
        f0, f1 = funcs(n[i], n[j], L)
        g0, g1 = funcs(n[p], n[q], L)
        P1 = (L + n[i] - n[j]) / 2
        P2 = (L + n[p] - n[q]) / 2
        sig = M[i, p] - P1 * P2 / L
        for t, (r, s) in enumerate(idx0):
            rk[t] += f0[r] * g0[s] + (f0[s] * g0[r] if r != s else 0)
        for t, (r, s) in enumerate(idx1):
            rk[len(idx0) + t] += (f1[r] * g1[s] + (f1[s] * g1[r] if r != s else 0)) * sig
    rowsK.append(rk)
    rowsH.append(np.sum([pairfun(n[i], n[j], M[i, j]) for i, j in PAIRS], axis=0))
A, Hm = np.array(rowsK), np.array(rowsH)
rs = np.linalg.norm(np.hstack([A, Hm]), axis=1)
A, Hm = A / rs[:, None], Hm / rs[:, None]
Hc = Hm / (np.linalg.norm(Hm, axis=0) + 1e-300)
U, sv, _ = np.linalg.svd(Hc, full_matrices=False)
Uq = U[:, sv > 1e-9 * sv[0]]
R = A - Uq @ (Uq.T @ A)
colA = np.linalg.norm(A, axis=0)
# reduce to independent equations
U2, s2, V2 = np.linalg.svd(R / colA, full_matrices=False)
print("kernel coefficients %d, pair functions %d (rank %d); singular values of reduced system: max %.2e, around cut: %s"
      % (A.shape[1], Hm.shape[1], Uq.shape[1], s2[0], np.array2string(s2[max(0, (s2 > 1e-8 * s2[0]).sum() - 3):(s2 > 1e-8 * s2[0]).sum() + 3], precision=1)))
E = V2[s2 > 1e-8 * s2[0]] / colA
C = cp.Variable((n0, n0), PSD=True)
Dm = cp.Variable((n1, n1), PSD=True)
vec = cp.hstack([C[r, s] for r, s in idx0] + [Dm[r, s] for r, s in idx1])
sc0 = np.array([np.sqrt(np.mean([funcs(*_x)[0][r] ** 2 for _x in [(1, 1.5, 1), (2, 1.2, 1.5)]])) for r in range(n0)])
prob = cp.Problem(cp.Maximize(C[1, 1]), [E @ vec == 0, cp.trace(C) + cp.trace(Dm) <= 1])
prob.solve(solver=cp.CLARABEL)
print("max coefficient of L a(I) a(J) in a positive zero-sum kernel (trace <= 1): %.6e  (%s)" % (prob.value, prob.status))
if prob.value and prob.value > 1e-7:
    np.set_printoptions(precision=4, suppress=True, linewidth=170)
    print("C (functions %s):" % MON0)
    print(C.value / C.value[1, 1])
    print("D (functions %s):" % MON1)
    print(Dm.value / C.value[1, 1])
