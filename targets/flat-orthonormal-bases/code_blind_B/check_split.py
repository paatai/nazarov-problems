"""Direct check of Theorem 6(b) for small N, in high precision.

For a multiset Xi the groups are computed as in Section 3 of the report (alpha = eps/2, grid solver of
check_groups.py after scaling the frequencies by alpha).  Then the best constants in
   (1)  sum_i int_J |v_i|^2 <= A int_{J^eps} |v|^2 ,      (2)  int_J |v|^2 <= B sum_i int_{J^eps} |v_i|^2
for J = [0,1] are computed as largest generalized eigenvalues (closed formulas for the Gram matrices).
For comparison:  A1 = the constant in (1) for the finest partition (every point its own group).
"""
import sys
import mpmath as mp
import numpy as np
from check_groups import Obstacle, maximal_set, components

mp.mp.dps = 60


def groups(pts, eps, X=None, n=8000):
    al = eps / 2
    sc = [(p * al, m) for p, m in pts]
    N = sum(m for _, m in pts)
    X = X or (max(abs(p) for p, _ in sc) * 1.15 + 6 * N + 20)
    ob = Obstacle(X, n)
    idx = np.array([int(round((p + X) / ob.dx - 0.5)) for p, _ in sc])
    mult = np.array([m for _, m in sc])
    w, eta, mu, its = ob.solve(idx, mult)
    comp = components(maximal_set(eta, ob.dx))
    lab = [next(j for j, (a, b) in enumerate(comp) if a <= k < b) for k in idx]
    names = {g: i for i, g in enumerate(sorted(set(lab)))}
    return [names[g] for g in lab]


def moment(k, om, a, b):
    """int_a^b x^k e^{i om x} dx"""
    if om == 0:
        return (b ** (k + 1) - a ** (k + 1)) / mp.mpf(k + 1)

    def anti(x):
        s, c = mp.mpc(0), mp.mpf(1)
        for j in range(k + 1):
            s += (-1) ** j * c * x ** (k - j) / (1j * om) ** (j + 1)
            c *= k - j
        return s * mp.exp(1j * om * x)
    return anti(b) - anti(a)


def gram(basis, a, b, lab=None):
    n = len(basis)
    G = mp.matrix(n, n)
    for i, (e, r) in enumerate(basis):
        for j in range(i + 1):
            f, s = basis[j]
            if lab is not None and lab[i] != lab[j]:
                continue
            G[i, j] = moment(r + s, e - f, mp.mpf(a), mp.mpf(b))
            G[j, i] = mp.conj(G[i, j])
    return G


def top(A, B):
    """largest lambda with A v = lambda B v (A >= 0, B > 0)"""
    L = mp.cholesky(B)
    n = A.rows
    Y = mp.matrix(n, n)
    for j in range(n):                                   # L Y = A
        for i in range(n):
            Y[i, j] = (A[i, j] - sum(L[i, k] * Y[k, j] for k in range(i))) / L[i, i]
    Z = mp.matrix(n, n)
    YH = Y.H
    for j in range(n):                                   # L Z = Y^H
        for i in range(n):
            Z[i, j] = (YH[i, j] - sum(L[i, k] * Z[k, j] for k in range(i))) / L[i, i]
    M = np.array([[complex(Z[i, j]) for j in range(n)] for i in range(n)])
    return np.linalg.eigvalsh((M + M.conj().T) / 2)[-1]


def run(name, pts, eps):
    pts = sorted((mp.mpf(p), m) for p, m in pts)
    g = groups([(float(p), m) for p, m in pts], eps)
    basis = [(p, r) for p, m in pts for r in range(m)]
    lab = [g[i] for i, (p, m) in enumerate(pts) for r in range(m)]
    fine = [i for i, (p, m) in enumerate(pts) for r in range(m)]
    a, b, e = mp.mpf(0), mp.mpf(1), mp.mpf(eps)
    A = top(gram(basis, a, b, lab), gram(basis, a - e, b + e))
    B = top(gram(basis, a, b), gram(basis, a - e, b + e, lab))
    A1 = top(gram(basis, a, b, fine), gram(basis, a - e, b + e))
    print(f"{name:52s} N={len(basis):3d} eps={eps:5.3f} groups={max(g) + 1:3d}  A={A:7.4f}  B={B:7.4f}   finest partition: A1={A1:10.3g}",
          flush=True)


if __name__ == "__main__":
    rng = np.random.default_rng(4)
    for eps in (0.25, 1.0):
        s = 0.25 / eps
        run("two points, multiplicity 5, distance 400", [(-200 * s, 5), (200 * s, 5)], eps)
        run("two points, multiplicity 5, distance 250", [(-125 * s, 5), (125 * s, 5)], eps)
        run("two points, multiplicity 5, distance 40", [(-20 * s, 5), (20 * s, 5)], eps)
        run("multiplicities 8 and 1, distance 120", [(0, 8), (120 * s, 1)], eps)
        run("multiplicities 8 and 1,1,1", [(0, 8), (150 * s, 1), (200 * s, 1), (215 * s, 1)], eps)
        run("equally spaced, distance 60", [(60 * s * j, 1) for j in range(-6, 7)], eps)
        run("equally spaced, distance 8", [(8 * s * j, 1) for j in range(-6, 7)], eps)
        for t in range(4):
            k = 6
            P = rng.uniform(-900, 900, k) * s
            m = np.minimum(5, np.ceil(rng.pareto(1.0, k))).astype(int)
            run(f"random clusters ({t}), mult. {list(map(int, m[np.argsort(P)]))}", list(zip(map(float, P), map(int, m))), eps)
