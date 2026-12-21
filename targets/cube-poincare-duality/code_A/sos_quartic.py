# Curated by Paata Ivanisvili
"""Floating-point semidefinite test (evidence only) of the quartic inequalities at q = 4 on {-1,1}^n, real-valued g:

  weak   : E g^4 - |Eg|^4 - E|Tg|^4 >= 0            (would give c_p = T_p = 1 for 4/3 <= p <= 2)
  strong : E g^4 - E(|Eg|^2+|Tg|^2)^2 >= 0           (the strong form of Theorem H of constructor_A.md at q = 4)
  flow   : E g^3 Delta g - E|b|^2 <b, Delta b> >= 0,  b = Tg   (minus 1/4 of the derivative of `weak` along the heat semigroup)

For each form  R - S  the script computes the largest gamma for which  R - gamma*S  is a sum of squares of
translation-invariant quadratic forms  sum k(A,C) g^(A) g^(C) x_A x_C ; S_n-symmetry is used to reduce the problem.
gamma = 1 (up to solver accuracy) means that the inequality has a sum-of-squares certificate in dimension n.
Needs numpy, scipy, cvxpy (with Clarabel).      usage: python3 sos_quartic.py 2,3,4,5,6 weak,strong,flow
"""
import sys
import time
import itertools
import numpy as np
import cvxpy as cp
import scipy.sparse as sp


def pc(a):
    return bin(a).count("1")


def orbits(n):
    """representatives of quadruples (A,B,C,D) with A+B+C+D = 0 (symmetric difference), modulo S_n x S_4"""
    seen, res = set(), []
    types = [(0, 1), (2, 3), (0, 2), (1, 3), (0, 3), (1, 2), (0, 1, 2, 3)]
    for cnt in itertools.product(range(n + 1), repeat=7):
        if sum(cnt) > n:
            continue
        best = None
        for perm in itertools.permutations(range(4)):
            m = {tuple(sorted(perm[i] for i in t)): c for t, c in zip(types, cnt)}
            key = tuple(m[t] for t in types)
            best = key if best is None or key < best else best
        if best in seen:
            continue
        seen.add(best)
        sets, r = [0] * 4, 0
        for t, c in zip(types, best):
            for _ in range(c):
                for i in t:
                    sets[i] |= 1 << r
                r += 1
        res.append(tuple(sets))
    return res


def cw(a, b):
    return pc(a & b) / (pc(a) * pc(b)) if a and b else 0.0


def cs(a, b):
    return 1.0 if a == b == 0 else cw(a, b)


def forms(kind, A, B, C, D):
    """(coefficient of R, coefficient of S), summed over the three pairings of the quadruple"""
    c = cs if kind == "strong" else cw
    prod = c(A, B) * c(C, D) + c(A, C) * c(B, D) + c(A, D) * c(B, C)
    if kind == "flow":
        w = (pc(A) + pc(B) + pc(C) + pc(D)) / 4
        return 3 * w, w * prod
    if kind == "weak" and A == B == C == D == 0:
        return 3.0, 3.0
    return 3.0, prod


def run(n, kind):
    t0, N, Q = time.time(), 1 << n, orbits(n)

    def cls(u, A, C):
        M = (1 << u) - 1

        def f(Z, W):
            return (pc(Z & W & M), pc(Z & ~W & M), pc(W & ~Z & M), pc(Z & W & ~M), pc(Z & ~W & ~M), pc(W & ~Z & ~M))
        return min(g for a in (A, A ^ M) for b in (C, C ^ M) for g in (f(a, b), f(b, a)))

    reps, idx = {}, {}
    for u in range(n + 1):
        R = [A for A in range(N) if u == 0 or not (A >> (u - 1)) & 1]
        reps[u], d = R, {}
        for i, A in enumerate(R):
            for j, C in enumerate(R):
                d.setdefault(cls(u, A, C), []).append((i, j))
        idx[u] = d

    def relabel(U, A):
        order = [r for r in range(n) if (U >> r) & 1] + [r for r in range(n) if not (U >> r) & 1]
        return sum(((A >> r) & 1) << k for k, r in enumerate(order))

    rows = {u: ([], [], []) for u in range(n + 1)}
    v1, v2 = [], []
    for e, (A, B, C, D) in enumerate(Q):
        a, b = forms(kind, A, B, C, D)
        v1.append(a)
        v2.append(b)
        for p, q, r in ((A, B, C), (A, C, B), (A, D, B)):
            U = p ^ q
            u = pc(U)
            lst = idx[u][cls(u, relabel(U, p), relabel(U, r))]
            for i, j in lst:
                rows[u][0].append(e)
                rows[u][1].append(i * len(reps[u]) + j)
                rows[u][2].append(1 / len(lst))
    X = {u: cp.Variable((len(reps[u]),) * 2, PSD=True) for u in range(n + 1)}
    expr = 0
    for u in X:
        S = sp.csr_matrix((rows[u][2], (rows[u][0], rows[u][1])), shape=(len(Q), len(reps[u]) ** 2))
        expr = expr + S @ cp.vec(X[u], order="C")
    gam = cp.Variable()
    prob = cp.Problem(cp.Maximize(gam), [expr == np.array(v1) - gam * np.array(v2)])
    prob.solve(solver=cp.CLARABEL)
    print(f"n={n} {kind:6s} gamma* = {gam.value:.7f} ({prob.status}), {len(Q)} orbits, {time.time()-t0:.1f} s", flush=True)


if __name__ == "__main__":
    ns = [int(s) for s in (sys.argv[1] if len(sys.argv) > 1 else "2,3,4,5").split(",")]
    ks = (sys.argv[2] if len(sys.argv) > 2 else "weak,strong,flow").split(",")
    for n in ns:
        for k in ks:
            run(n, k)
