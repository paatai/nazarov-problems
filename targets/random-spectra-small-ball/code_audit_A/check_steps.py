# Curated by Paata Ivanisvili
# Hostile audit of constructor_A.md (N233): exact and numerical tests of the steps that carry the proofs.
import itertools, math, random
from fractions import Fraction
import numpy as np, sympy as sp
random.seed(5); rng = np.random.default_rng(5)

def rank(vs):
    return 0 if not len(vs) else sp.Matrix([list(map(int, v)) for v in vs]).rank()

def short_relations(S, L):
    """all kappa in Z^S, ||kappa||_1<=L, sum kappa_a a = 0 (up to sign)"""
    out = []
    def rec(i, left, cur, val):
        if i == len(S):
            if val == 0 and any(cur): out.append(tuple(cur))
            return
        for k in range(-left, left + 1):
            rec(i + 1, left - abs(k), cur + [k], val + k * S[i])
    rec(0, L, [], 0)
    return [k for k in out if next(x for x in k if x) > 0]

# ---------- Lemma 1.1 (heights), Lemma 3.1 (lift), R(X_j) <= 1 ----------
def lemma11(S, L, Sp):
    rel = short_relations(S, L); D = rank(rel); s = len(S)
    if D == 0: return 0, 0
    # basis from the generating set
    R = []
    for k in rel:
        if rank(R + [k]) > len(R): R.append(k)
        if len(R) == D: break
    outside = [i for i in range(s) if S[i] not in Sp]
    B = sp.Matrix([[R[i][a] for i in range(D)] for a in outside]) if outside else sp.zeros(0, D)
    rho = B.rank() if outside else 0
    if rho == D: return 0, 0
    if rho:
        cols = list(B.rref()[1]); rows = list(B.T.rref()[1])
        BIJ = B.extract(rows, cols)
    basis = []
    for j in range(D):
        if rho and j in cols: continue
        y = [0] * D
        if rho:
            y[j] = BIJ.det()
            for t, i in enumerate(cols):
                C = BIJ.copy(); C[:, t] = B.extract(rows, [j]); y[i] = -C.det()
        else: y[j] = 1
        basis.append([sum(y[i] * R[i][a] for i in range(D)) for a in range(s)])
    H = s * L ** s
    assert all(all(v[a] == 0 for a in outside) for v in basis)
    assert max(abs(x) for v in basis for x in v) <= H
    assert rank(basis) == len(basis) == D - rho
    return len(basis), max(abs(x) for v in basis for x in v)

cnt = 0; hmax = 0
for _ in range(150):
    s = random.randint(3, 6); L = random.randint(3, 4)
    S = sorted(random.sample(range(1, 16), s)); Sp = set(random.sample(S, random.randint(2, s)))
    d, h = lemma11(S, L, Sp); cnt += d > 0; hmax = max(hmax, h)
print('Lemma 1.1: 150 random (S, S\', L);', cnt, 'with V != 0; largest entry of the basis', hmax, '(all <= s L^s)')

# ---------- Theorem 4(c): h <= 1/(2 beta - 1) for the exact hereditary rank constant beta ----------
def hered_beta(M):
    b = Fraction(1)
    for r in range(1, len(M) + 1):
        for Y in itertools.combinations(M, r): b = min(b, Fraction(rank(Y), r))
    return b
def Rmult(M):
    c = {}
    for v in M:
        for w in M:
            if v != w:
                r = tuple(a - b for a, b in zip(v, w)); c[r] = c.get(r, 0) + 1
    return max(c.values())
bad = tested = tight = 0
for _ in range(700):
    t = random.randint(2, 4); s = random.randint(2, 6)
    M = set()
    while len(M) < s:
        v = tuple(random.randint(-1, 1) for _ in range(t))
        if any(v): M.add(v)
    M = sorted(M); b = hered_beta(M)
    if b > Fraction(1, 2):
        tested += 1; h = Rmult(M)
        bad += h > 1 / (2 * b - 1); tight += h == 1 / (2 * b - 1)
print(f'Theorem 4(c): {tested} random M with beta > 1/2; violations of R <= 1/(2 beta - 1): {bad}; equality: {tight}')
# long paths and unions of paths: u_i, u_i - w, ..., u_i - e w
for q, e in [(1, 1), (1, 2), (2, 1), (3, 1), (2, 2)]:
    d = q + 1; M = []
    for i in range(q):
        for j in range(e + 1):
            v = [0] * d; v[i] = 1; v[q] = -j; M.append(tuple(v))
    b = hered_beta(M); print(f'   {q} paths with {e} edges: beta = {b}, R = {Rmult(M)}, bound', 1 / (2 * b - 1) if b > Fraction(1, 2) else 'none (beta <= 1/2)')
