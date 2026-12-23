# Exact checks of the finite blocks of Sections 4 and 5 and of the identities of Section 4.
from fractions import Fraction as Fr
import sympy as sp, numpy as np, mpmath as mp

# ---- four-point block, exact, computed from definition (2.1) ----
D = [-7, -1, 1, 7]
sig = {7: 1, -7: 1, 1: -1, -1: -1}
B = {a: Fr((a + 5) * sig[a]) for a in D}
G = {a: Fr((a - 5) * sig[a]) for a in D}
De = {a: Fr(5, 3) * a - Fr(a * a, 2) for a in D}
kap = {(a, b): B[a] * (G[b] - G[a]) + De[b] - De[a] for a in D for b in D}
M = {(a, b): (kap[a, b] / (a - b) if a != b else Fr(0)) for a in D for b in D}
print("3M, rows a, columns b:", [[str(3 * M[a, b]) for b in D] for a in D])
print("sums over b:", [str(sum(M[a, b] for b in D)) for a in D], " sums over a:", [str(sum(M[a, b] for a in D)) for b in D])
K = sp.Matrix(4, 4, lambda i, j: sp.Rational(kap[D[i], D[j]].numerator, kap[D[i], D[j]].denominator))
print("rank kappa_* =", K.rank())
for a in D:
    for b in D:
        if a != b:
            assert M[a, b] == sig[a] * sig[b] * (b - 5) + Fr(a + b, 2) - Fr(5, 3)
x = sp.symbols('x', real=True)
e = lambda s: sum(sp.Rational(M[a, b].numerator, M[a, b].denominator) * sp.exp(sp.I * s * x * (a - b)) for a in D for b in D) / 16
S = (sp.cos(7 * x) - sp.cos(x)) / 2
lhs = sp.expand((e(-1) - e(1)).rewrite(sp.cos))
rhs = -sp.I * sp.diff(S ** 2, x)
print("identity (c):", [sp.N((lhs - rhs).subs(x, v), 30, chop=True) for v in (sp.Rational(1, 3), sp.Rational(7, 5), 2)])
print("S(pi/6), S(pi/3), S^2/rho:", S.subs(x, sp.pi / 6), S.subs(x, sp.pi / 3), sp.simplify(S.subs(x, sp.pi / 6) ** 2 / (sp.pi / 6)))
Mn = np.array([[float(M[a, b]) for a in D] for b in D]) / 4
print("||M_*|| =", np.linalg.norm(Mn, 2))

# ---- blocks of Section 5 from definition (2.1) ----
mp.mp.dps = 40
def block(n):
    pts = [-mp.cot(mp.pi * (k - mp.mpf(1) / 2) / n) for k in range(1, n + 1)]
    v = [(b + 1j) / (b - 1j) for b in pts]
    B1 = [a * mp.conj(w) for a, w in zip(pts, v)]; G1 = v
    B2 = [-mp.conj(w) for w in v]; G2 = [a * w for a, w in zip(pts, v)]
    Dl = [-a / (n - 1) for a in pts]
    kap = [[B1[i] * (G1[j] - G1[i]) + B2[i] * (G2[j] - G2[i]) + Dl[j] - Dl[i] for j in range(n)] for i in range(n)]
    M = [[(kap[i][j] / (pts[i] - pts[j]) if i != j else mp.mpf(0)) for j in range(n)] for i in range(n)]
    return pts, v, kap, M
for n in (2, 3, 4, 7, 12, 30):
    pts, v, kap, M = block(n)
    err = max([abs(M[i][j] - (mp.conj(v[i]) * v[j] + mp.mpf(1) / (n - 1))) for i in range(n) for j in range(n) if i != j])
    rs = max(abs(sum(M[i][j] for j in range(n))) for i in range(n)); cs = max(abs(sum(M[i][j] for i in range(n))) for j in range(n))
    A = np.array([[complex(M[i][j]) for i in range(n)] for j in range(n)]) / n
    Kn = np.array([[complex(kap[i][j]) for j in range(n)] for i in range(n)])
    s = np.linalg.svd(Kn, compute_uv=False)
    F = lambda x: sum(v[j] * mp.e ** (-1j * x * pts[j]) for j in range(n)) / n
    ex = lambda x: sum(M[i][j] * mp.e ** (1j * x * (pts[i] - pts[j])) for i in range(n) for j in range(n)) / n ** 2
    dev = max(abs(ex(t) - abs(F(t)) ** 2) for t in (0, 0.3, -0.7, 2.2, -5))
    print(n, "formula err", mp.nstr(err, 3), "row/col sums", mp.nstr(rs, 3), mp.nstr(cs, 3), "norm", np.linalg.norm(A, 2), 1 - 1 / (n - 1),
          "sing.vals kappa", s[:5].round(4), "|e-|F|^2|", mp.nstr(dev, 4), "<=", 1 / (n - 1))
