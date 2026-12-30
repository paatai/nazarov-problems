# Curated by Paata Ivanisvili
# Hostile audit of Proposition 2.1 at COMPLEX points: |det f_i(x_j)| <= |kappa||Delta(x)|/(0!..(k-1)!) prod_s max_l|x_l-tau_s|.
# Ratio (left)/(right) maximised by hill climbing over the space V and the points; three kinds of spaces: generic, block type, high multiplicity zeros.
import numpy as np, sys, math
from multiprocessing import Pool
from flint import acb_mat, acb_poly, acb, arb, ctx
ctx.prec = 200
def ratio(C, x):   # C: k x (D+1) complex coefficients (rows f_i), x: k complex points
    k, D = C.shape[0], C.shape[1] - 1
    P = [acb_poly([acb(complex(c).real, complex(c).imag) for c in r]) for r in C]; ders = [P]
    for _ in range(k - 1): ders.append([p.derivative() for p in ders[-1]])
    def det(M):  # Leibniz over permutations with polynomials, k <= 4
        from itertools import permutations
        s = acb_poly([0])
        for p in permutations(range(k)):
            sg = 1
            for i in range(k):
                for j in range(i): sg = -sg if p[j] > p[i] else sg
            t = acb_poly([sg])
            for i in range(k): t = t * M[i][p[i]]
            s += t
        return s
    W = det([[ders[i][j] for j in range(k)] for i in range(k)]); co = list(W.coeffs())
    while co and abs(co[-1]) < arb(1e-40) * max(abs(c) for c in co): co.pop()
    d = len(co) - 1; kap = abs(co[-1]); X = [acb(complex(t).real, complex(t).imag) for t in x]
    try: tau = acb_poly(co).roots(tol=1e-25) if d > 0 else []
    except Exception: return None
    lhs = abs(acb_mat([[P[i](X[j]) for j in range(k)] for i in range(k)]).det()); rhs = kap
    for i in range(k):
        for j in range(i): rhs *= abs(X[i] - X[j])
        rhs /= math.factorial(i)
    for t in tau: rhs *= max(abs(u - t) for u in X)
    return float((lhs / rhs).mid())
def job(seed):
    rng = np.random.default_rng(seed); k = int(rng.integers(2, 5)); kind = seed % 3
    cg = lambda *s: rng.normal(size=s) + 1j * rng.normal(size=s)
    D = int(rng.integers(k, 10))
    if kind == 0: C = cg(k, D + 1)
    else:
        cuts = np.sort(rng.choice(np.arange(1, D + 1), k - 1, replace=False)); C = np.zeros((k, D + 1), complex); b = [0, *cuts, D + 1]
        for i in range(k): C[i, b[i]:b[i + 1]] = cg(b[i + 1] - b[i])
        if kind == 2: C = C * 10 ** rng.uniform(-2, 2, C.shape)
    M = C != 0
    x = cg(k) * .7 if rng.random() < .5 else np.exp(2j * np.pi * rng.random(k)); circ = abs(abs(x) - 1).max() < 1e-9
    cur = ratio(C, x)
    if cur is None: return None
    first = cur
    for it in range(120):
        s = rng.choice([.02, .1, .5]); C2 = C * (1 + s * cg(*C.shape) * .5) * M; x2 = x * np.exp(1j * s * rng.normal(size=k)) if circ else x + s * cg(k) * .5
        v = ratio(C2, x2)
        if v is not None and np.isfinite(v) and v > cur: cur, C, x = v, C2, x2
    return cur, first, k, D, kind, circ
if __name__ == "__main__":
    with Pool(8) as P: R = [r for r in P.map(job, range(int(sys.argv[1]))) if r]
    print("runs", len(R), " largest ratio after hill climbing: %.9f   largest random start: %.6f" % (max(r[0] for r in R), max(r[1] for r in R)))
    for k in (2, 3, 4):
        for c in (False, True):
            Q = [r[0] for r in R if r[2] == k and r[5] == c]
            if Q: print("  k=%d, points on T: %s : max %.9f (%d runs)" % (k, c, max(Q), len(Q)))
