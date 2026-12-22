# Curated by Paata Ivanisvili
# Hostile audit of constructor_A.md (N233): the lift of Lemma 3.1 (exact integer arithmetic), the transfer of
# Lemma 3.2 (numerical integrals against the claimed bound), and the transfer from the torus to generic lines (Step 2 of 4.2).
import itertools, math, random
from fractions import Fraction
import numpy as np, sympy as sp
random.seed(11); rng = np.random.default_rng(11)


def int_kernel(R, s):
    """Z-basis (list of rows) of {n in Z^s : R n = 0}, by unimodular column operations on [R; I]."""
    A = [list(map(int, row)) for row in R] + [[int(i == j) for j in range(s)] for i in range(s)]
    r, piv = len(R), 0
    for i in range(r):
        while True:
            nz = [j for j in range(piv, s) if A[i][j] != 0]
            if len(nz) <= 1:
                break
            j0 = min(nz, key=lambda j: abs(A[i][j]))
            for j in nz:
                if j != j0:
                    q = A[i][j] // A[i][j0]
                    for row in A:
                        row[j] -= q * row[j0]
        if nz:
            j = nz[0]
            for row in A:
                row[piv], row[j] = row[j], row[piv]
            piv += 1
    return [[A[r + i][j] for i in range(s)] for j in range(piv, s)]


def rank(rows):
    return sp.Matrix(rows).rank() if rows else 0


def short_relations(S, L):
    s = len(S)
    out = []

    def rec(i, left, cur, val):
        if i == s:
            if val == 0 and any(cur):
                out.append(cur)
            return
        for k in range(-left, left + 1):
            rec(i + 1, left - abs(k), cur + [k], val + k * S[i])

    rec(0, L, [], 0)
    return out


def lift(S, L):
    """returns t, the vectors M_a (columns), theta, and a basis of W_L(S)"""
    s = len(S)
    rel = short_relations(S, L)
    basisW = []
    for k in rel:
        if rank(basisW + [k]) > len(basisW):
            basisW.append(k)
    K = int_kernel(basisW, s) if basisW else [[int(i == j) for j in range(s)] for i in range(s)]
    t = len(K)
    Ma = [tuple(K[i][a] for i in range(t)) for a in range(s)]
    sol = sp.Matrix(K).T.gauss_jordan_solve(sp.Matrix(S))[0]
    theta = [Fraction(int(x.p), int(x.q)) for x in sol]
    assert all(x.denominator == 1 for x in theta)
    return t, Ma, [int(x) for x in theta], basisW


# ---- Lemma 3.1 on random sets with planted relations ----
ok = 0
for trial in range(60):
    s = random.randint(3, 6)
    base = random.sample(range(1, 40), 3)
    S = sorted(set(base + [base[0] + base[1] - base[2] if base[0] + base[1] > base[2] else base[0] + base[1]]
                   + random.sample(range(1, 60), max(0, s - 4))))
    S = [a for a in S if a > 0][:6]
    L = random.randint(3, 6)
    t, Ma, th, W = lift(S, L)
    s = len(S)
    assert t == s - len(W) >= 1
    assert len(set(Ma)) == s and all(any(v) for v in Ma)
    assert all(sum(x * y for x, y in zip(Ma[a], th)) == S[a] for a in range(s))           # (iii)
    for r in range(1, s + 1):                                                                # (ii)
        for Sp in itertools.combinations(range(s), r):
            out = [i for i in range(s) if i not in Sp]
            dimV = len(W) - (rank([[w[i] for i in out] for w in W]) if W and out else 0) if W else 0
            assert rank([list(Ma[a]) for a in Sp]) == r - dimV
    # (iv): short relations are exactly the integer kernel of (M_a) of length <= L
    for k in short_relations(S, L):
        assert all(sum(k[a] * Ma[a][i] for a in range(s)) == 0 for i in range(t))
    ok += 1
print(f'Lemma 3.1: {ok} random sets S with planted relations: rank t, <M_a,theta> = a, the rank formula for all S\', and (iv): correct')


# ---- Lemma 3.2: S = {N, N+1, N+1+r}; the only short homogeneous relation is (r, -(r+1), 1), of length 2r+2 ----
def phi_int_T(c, r, eta, n=20000):
    x = np.arange(n) / n
    v = np.abs(c[0] + c[1] * np.exp(2j * np.pi * x) + c[2] * np.exp(2j * np.pi * (1 + r) * x)) ** 2
    return np.exp(-v / eta ** 2).mean()


def phi_int_torus(c, eta, n=1200):
    x = np.exp(2j * np.pi * np.arange(n) / n)
    v = np.abs(c[0] + c[1] * x[:, None] + c[2] * x[None, :]) ** 2
    return np.exp(-v / eta ** 2).mean()


def bound(L, s, eta):
    tot, l = 0.0, L + 1
    while True:
        term = math.exp(l * math.log(2 * math.sqrt(s) / eta) - 0.5 * math.lgamma(l + 1))
        tot += term
        if term < 1e-300 or (l > 200 and term < 1e-18):
            return tot
        l += 1


print('Lemma 3.2 for S = {N, N+1, N+1+r}, W_L(S) = 0 for L = 2r+1; |int phi(P) - int phi(Q)| against the series bound')
worst = 0
for eta in (0.6, 1.0):
    for r in (1, 2, 3, 5, 8, 12, 20, 40):
        c = rng.normal(size=3) + 1j * rng.normal(size=3)
        c /= np.linalg.norm(c)
        d = abs(phi_int_T(c, r, eta) - phi_int_torus(c, eta))
        b = bound(2 * r + 1, 3, eta)
        assert d <= b + 1e-12
        if d > 1e-14:                      # below this the difference is rounding error of the quadrature
            worst = max(worst, d / b)
        print(f'   eta {eta}, r {r:3d} (L = {2*r+1:3d}): difference {d:.3e}, bound {b:.3e}')
print('   the inequality holds in all cases (differences below 1e-14 are rounding error); largest ratio difference/bound:', f'{worst:.2e}')

# ---- small balls: S inside [1, n] with several relations; P on T against Q on T^t ----
n = 4000
for trial in range(4):
    while True:
        u, v, w = rng.integers(200, n // 3, 3)
        S = sorted({int(u), int(v), int(u + v), int(w), int(2 * w - u), int(w + v)})
        if len(S) == 6 and min(S) > 0 and max(S) <= n:
            break
    t, Ma, th, W = lift(S, 6)
    c = rng.normal(size=6) + 1j * rng.normal(size=6)
    c /= np.linalg.norm(c)
    x = (np.arange(2 ** 21) + 0.5) / 2 ** 21
    P = sum(c[a] * np.exp(2j * np.pi * ((S[a] * x) % 1)) for a in range(6))
    Y = rng.random((400000, t))
    Q = sum(c[a] * np.exp(2j * np.pi * (Y @ np.array(Ma[a]))) for a in range(6))
    row = ', '.join(f'{e}: {np.mean(np.abs(P) <= e):.4f} / {np.mean(np.abs(Q) <= e):.4f}' for e in (0.1, 0.3, 0.6))
    print(f'   S = {S}, t = {t}, dim W_6 = {len(W)}; mu(|P| <= eta) / Haar(|Q| <= eta): {row}')

# ---- Step 2 of 4.2: Q on T^2 and its restriction to a generic line ----
M = [(1, 0), (0, 1), (1, 1), (2, -1), (-1, 3)]
c = np.array([1, -1, 0.7, 0.5j, 0.3]); c = c / np.linalg.norm(c)
Y = rng.random((2 ** 21, 2))
Q = np.abs(sum(ci * np.exp(2j * np.pi * (Y @ np.array(v))) for ci, v in zip(c, M)))
for theta in [(1, 100), (1009, 13), (1, 7)]:
    x = (np.arange(2 ** 21) + 0.5) / 2 ** 21
    a = [v[0] * theta[0] + v[1] * theta[1] for v in M]
    P = np.abs(sum(ci * np.exp(2j * np.pi * ((ai * x) % 1)) for ci, ai in zip(c, a)))
    print(f'   theta = {theta}: mu(|P_theta| < eta) / Haar(|Q| < eta) for eta = 0.2, 0.5, 0.9: ' +
          ', '.join(f'{np.mean(P < e):.4f}/{np.mean(Q < e):.4f}' for e in (0.2, 0.5, 0.9)))
