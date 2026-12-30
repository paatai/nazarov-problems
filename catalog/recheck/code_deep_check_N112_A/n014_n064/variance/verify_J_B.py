# Curated by Paata Ivanisvili
"""Second, independently written check of cert_J.json (VARIANCE.md, 2.3-2.4), reader B.  python3 verify_J_B.py [file]
Every form P_i is evaluated as a quadratic form in its parameters: the matrix entry (r,s) comes from the polarisation of P_i, computed with exact polynomials in x,y (dict {(i,j): Fraction}).
Then the difference  B-x^2y^2-[a(xy-1)+b(x-y)+de(1-x)+sum tr(Q_iP_i)+squares]  is formed and must be the zero polynomial; positivity of Q_i by leading principal minors (Bareiss elimination)."""
import json, sys
from fractions import Fraction as F
J = json.load(open(sys.argv[1] if len(sys.argv) > 1 else 'cert_J.json')); B, a, b, de = (F(J[k]) for k in ('B', 'a', 'b', 'de')); Q = [[[F(z) for z in r] for r in M] for M in J['Q']]
def add(*ps):
    o = {}
    for c, p in ps:
        for k, v in p.items(): o[k] = o.get(k, F(0))+c*v
    return {k: v for k, v in o.items() if v}
def mul(p, q):
    o = {}
    for (i, j), v in p.items():
        for (k, l), w in q.items(): o[i+k, j+l] = o.get((i+k, j+l), F(0))+v*w
    return o
one, x, y = {(0, 0): F(1)}, {(1, 0): F(1)}, {(0, 1): F(1)}; mono = lambda i, j, c=1: {(i, j): F(c)}; xmy = add((1, x), (-1, y)); xy1 = add((1, mono(1, 1)), (-1, one))
def G2(p, x_): return add((p[0]*p[0]/3, mono(2, 0)), (p[0]*p[1]/2, mono(3, 0)), (p[1]*p[1]/5, mono(4, 0)))
def P1(t):
    p1, p2, q, k0, k1 = t; H = add((p1, x), (p2/2, mono(2, 0))); f = add((1, H), (q, y)); X = add((1, f), (-k0, xy1), (-k1, xmy)); return add((1, G2(t, x)), (2*q, mul(H, xmy)), (q*q, mul(y, xmy)), (-2, mul(f, f)), (2, mul(X, X)))
def P2(t):
    v0, v1, k0, k1 = t; Ph = add((v0*v0, y), (v0*v1, mono(0, 2)), (v1*v1/3, mono(0, 3))); Ps = add((v0, y), (v1/2, mono(0, 2))); X = add((1, Ps), (-k0, xy1), (-k1, xmy)); return add((1, mul(Ph, xmy)), (-2, mul(Ps, Ps)), (2, mul(X, X)))
def P3(t):
    p1, p2, q, k0 = t; H = add((p1, x), (p2/2, mono(2, 0))); f = add((1, H), (q, y), (-k0, one)); W = add((p1+q, one), (p2/2, x), (-k0, y)); return add((1, G2(t, x)), (2*q, mul(H, xmy)), (q*q, mul(y, xmy)), (-2, mul(f, f)), (2, mul(x, mul(W, W))))
def trace(P, M):
    n = len(M); e = lambda *ix: [F(sum(i == k for k in ix)) for i in range(n)]; D = [P(e(i)) for i in range(n)]; o = {}
    for i in range(n):
        o = add((1, o), (M[i][i], D[i]))
        for j in range(i+1, n): o = add((1, o), (M[i][j], add((1, P(e(i, j))), (-1, D[i]), (-1, D[j]))))        # 2 P(i,j) = P(e_i+e_j)-P(e_i)-P(e_j)
    return o
def sq(v, M, w): return add(*[(M[i][j], mul(w, mul(v[i], v[j]))) for i in range(len(v)) for j in range(len(v))])
def posdef(M):
    A = [r[:] for r in M]; n = len(A); prev = F(1)
    for k in range(n):
        if A[k][k] <= 0: return False
        for i in range(k+1, n):
            for j in range(k+1, n): A[i][j] = (A[i][j]*A[k][k]-A[i][k]*A[k][j])/prev
        prev = A[k][k]
    return True
m6 = [one, x, y, mono(2, 0), mono(1, 1), mono(0, 2)]; m3 = [one, x, y]
assert [len(M) for M in Q] == [5, 4, 4, 6, 3, 3, 3] and all(M[i][j] == M[j][i] for M in Q for i in range(len(M)) for j in range(len(M))) and all(posdef(M) for M in Q) and Q[0][0][1] >= 0 and Q[2][0][1] >= 0 and de >= 0
rest = add((B, one), (-1, mono(2, 2)), (-a, xy1), (-b, xmy), (-de, add((1, one), (-1, x))), (-1, trace(P1, Q[0])), (-1, trace(P2, Q[1])), (-1, trace(P3, Q[2])), (-1, sq(m6, Q[3], one)), (-1, sq(m3, Q[4], x)), (-1, sq(m3, Q[5], y)), (-1, sq(m3, Q[6], mono(1, 1))))
assert not rest, rest; print('identity and positivity exact: E|T\'-Id|^2 <= %s n, Var|X|^2 <= %s n, |cum4|^2 <= %s n' % (B-1, 4*B, 72*(B-1)), float(4*B), float(72*(B-1)))
