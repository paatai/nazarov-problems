# Curated by Paata Ivanisvili
"""m = 2, exact (integers and fractions): dF/dt = q(1-q)(1+e_U-e_E) [ |t| - (d-1) log(G_E/G_U) ], t = log s, G_E = (k-1)(1+(k-2)s), G_U = (k-2)+(k^2-3k+3)s
(report, Lemma 2), and q(1-q)(1+e_U-e_E) > 0.  So dF/dt has the sign of  Q(s) = G_U^(d-1) - s G_E^(d-1)  on (0,1).  Q(0) > 0, and the number of
roots of Q in (0,1) is computed with a Sturm chain after division by the exact power of (1-s).
 0 roots: F increases from E1 to 2 E1.   1 simple root r: F increases on (0,r], decreases on [r,1], and F(1) = 2 E1.  In both cases F > E1 on (0,1].
 2 roots: no conclusion from this file (F may have a local minimum); see prop2_arb.py."""
from fractions import Fraction as Fr
def mul(a, b):
    c = [Fr(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): c[i + j] += x * y
    return c
def pw(a, n):
    r = [Fr(1)]
    for _ in range(n): r = mul(r, a)
    return r
def strip(p):
    while p and p[-1] == 0: p = p[:-1]
    return p
def ev(p, x):
    r = Fr(0)
    for c in reversed(p): r = r * x + c
    return r
def div(a, b):
    a = strip(list(a)); q = [Fr(0)] * max(1, len(a) - len(b) + 1)
    while len(a) >= len(b) and a:
        k = a[-1] / b[-1]; s = len(a) - len(b); q[s] = k; a = strip([x - (k * b[i - s] if i >= s else 0) for i, x in enumerate(a)][:-1])
    return q, a
def roots(p, a, b):
    ch = [strip(p), strip([i * x for i, x in enumerate(p)][1:])]
    while len(ch[-1]) > 1:
        r = div(ch[-2], ch[-1])[1]
        if not r: break
        ch.append([-x for x in r])
    V = lambda x: changes([ev(q, x) for q in ch])
    return V(a) - V(b)
def changes(v):
    v = [x for x in v if x != 0]; return sum(1 for x, y in zip(v, v[1:]) if x * y < 0)
for d, k in ((5, 3), (8, 4), (9, 4), (11, 5), (12, 5), (13, 5)):
    GU = [Fr(k - 2), Fr(k * k - 3 * k + 3)]; GE = [Fr(k - 1), Fr((k - 1) * (k - 2))]
    A = pw(GU, d - 1); B = [Fr(0)] + pw(GE, d - 1); n = max(len(A), len(B)); Q = [(A[i] if i < len(A) else 0) - (B[i] if i < len(B) else 0) for i in range(n)]
    mult = 0; P = strip(Q)
    while ev(P, Fr(1)) == 0: P, r = div(P, [Fr(-1), Fr(1)]); assert not r; mult += 1; P = strip(P)
    nr = roots(P, Fr(0), Fr(1)); assert ev(Q, Fr(0)) > 0
    s1 = ev(Q, Fr(999999, 10 ** 6)) > 0                          # sign of dF/dt close to s = 1
    con = 'F increasing on (0,1], so F > E1' if nr == 0 and s1 else 'F increasing, then decreasing to 2 E1, so F > E1' if nr == 1 and not s1 else 'no conclusion here'
    print('(d,k) = (%d,%d): order of the zero of Q at s = 1: %d, roots in (0,1): %d, dF/dt > 0 near s = 1: %s   (d-1, (k-1)^2) = (%d, %d)   ==> %s' % (d, k, mult, nr, s1, d - 1, (k - 1) ** 2, con))
