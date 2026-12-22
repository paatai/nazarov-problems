# Curated by Paata Ivanisvili
"""Exact linear algebra for dimension-free certificates of E f^3 (L - lam) f >= 0 on V_[d,D](R^m), all m.

f = sum_j F_j, F_j = I_j(f_j), f_j symmetric j-tensor on R^m, I_j(f_j) = sum over multi-indices of f_j * (Hermite polynomials).
Product formula: E F_{j1} F_{j2} F_{j3} F_{j4} = sum over multigraphs N on {1,2,3,4} without loops, deg(v) = j_v, of  prod j_v! / prod n_ab! * <N>,
<N> = full contraction of the four tensors along the edges.  A graph is stored as (n12, n13, n14, n23, n24, n34).

Covariants: T_a = f_i (x)_r f_j (r contracted indices), a = (i, j, r), d <= i <= j <= D; A = i - r <= B = j - r free indices, K = A + B.
<T_a, T_b>_t = contraction in which t of the A indices of T_a meet A' indices of T_b.  With the GL_2 decomposition q = 0, ..., min(A, A'):
   A'! B'! C(A,t) C(B,A'-t) <T_a,T_b>_t = sum_q (A'-q)! (B'-q)! rho_q(t) G_q(a,b),                                     (*)
   rho_q(t) = sum_h (-1)^h C(q,h) C(A-q, t-q+h) C(B-q, A'-t-h),
and for every q the matrix (G_q(a,b))_{a,b} is a Gram matrix (proved in the report)."""
from fractions import Fraction as Fr
from math import factorial as fac, comb
from itertools import permutations

def C(n, k): return comb(n, k) if 0 <= k <= n else 0
PERM = list(permutations(range(4)))
IDX = {}
for _k, _p in enumerate([(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]): IDX[_p] = _k; IDX[_p[::-1]] = _k
PAIRS = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
_cache = {}
def canon(N):
    if N not in _cache:
        _cache[N] = min(tuple(N[IDX[(p[a], p[b])]] for a, b in PAIRS) for p in PERM)
    return _cache[N]
def degs(N): return (N[0] + N[1] + N[2], N[0] + N[3] + N[4], N[1] + N[3] + N[5], N[2] + N[4] + N[5])

def quartic(d, D):
    """class -> (coefficient in E f^3 L f, coefficient in E f^4)"""
    W = {}
    rng = range(D + 1)
    for n12 in rng:
        for n13 in range(D + 1 - n12):
            for n14 in range(max(0, d - n12 - n13), D + 1 - n12 - n13):
                for n23 in range(D + 1 - max(n12, n13)):
                    for n24 in range(max(0, d - n12 - n23), D + 1 - max(n12 + n23, n14)):
                        for n34 in range(max(0, d - n13 - n23, d - n14 - n24), D + 1 - max(n13 + n23, n14 + n24)):
                            N = (n12, n13, n14, n23, n24, n34); g = degs(N)
                            c = Fr(1)
                            for x in g: c *= fac(x)
                            for x in N: c /= fac(x)
                            w = W.setdefault(canon(N), [Fr(0), Fr(0)]); w[0] += c * Fr(sum(N), 2); w[1] += c
    return W

def solve(Mat, rhs):                      # exact Gauss, square; Mat list of rows, rhs list of rows
    n = len(Mat); M = [list(Mat[i]) + list(rhs[i]) for i in range(n)]
    for c in range(n):
        p = next(i for i in range(c, n) if M[i][c] != 0); M[c], M[p] = M[p], M[c]
        iv = 1 / M[c][c]; M[c] = [x * iv for x in M[c]]
        for i in range(n):
            if i != c and M[i][c] != 0:
                f = M[i][c]; M[i] = [x - f * y for x, y in zip(M[i], M[c])]
    return [r[n:] for r in M]

def rho(q, t, A, B, Ap): return sum((-1) ** h * C(q, h) * C(A - q, t - q + h) * C(B - q, Ap - t - h) for h in range(q + 1))

def expand(a, b):
    """list over q of dict graph(labelled) -> coefficient, so that G_q(a,b) = sum coefficient * <graph>"""
    (i, j, r), (k, l, s) = a, b
    A, B, Ap, Bp = i - r, j - r, k - s, l - s
    assert A + B == Ap + Bp and A <= B and Ap <= Bp
    n = min(A, Ap) + 1
    M = [[Fr(fac(Ap - q) * fac(Bp - q) * rho(q, t, A, B, Ap)) for q in range(n)] for t in range(n)]
    R = [[Fr(fac(Ap) * fac(Bp) * C(A, t) * C(B, Ap - t)) if u == t else Fr(0) for u in range(n)] for t in range(n)]
    S = solve(M, R)                       # G_q = sum_t S[q][t] <T_a,T_b>_t
    out = []
    for q in range(n):
        D_ = {}
        for t in range(n):
            if S[q][t] != 0:
                N = (r, t, A - t, Ap - t, B - Ap + t, s); D_[N] = D_.get(N, Fr(0)) + S[q][t]
        out.append(D_)
    return out

def blocks(d, D):
    """list of (K, q, [a, ...]);  for i = j only even q occur"""
    L = []
    for K in range(2 * D + 1):
        al = [(i, j, (i + j - K) // 2) for i in range(d, D + 1) for j in range(i, D + 1) if (i + j - K) % 2 == 0 and 0 <= (i + j - K) // 2 <= i]
        for q in range(K // 2 + 1):
            bl = [a for a in al if a[0] - a[2] >= q and not (a[0] == a[1] and q % 2)]
            if bl: L.append((K, q, bl))
    return L
