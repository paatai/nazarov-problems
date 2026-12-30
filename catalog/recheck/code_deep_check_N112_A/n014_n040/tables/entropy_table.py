# Curated by Paata Ivanisvili
"""
Rigorous check (arb) of the table l. 1826-1831 of main.tex:  1-<e^D> > n(n-1)(c_+ - 1),
  D = w1 (b0/sqrt(xi) - k_xi(T^2)) + w2 (1-n T^2),  T=|u.e| with density (1-T^2)^((n-3)/2)/a_{n-2} on [0,1], a_j=int_0^{pi/2} cos^j.
k_xi(T^2) is nonincreasing in T for xi>=1/(n-3); so on [T_i,T_{i+1}]:  D <= w1(b0/sqrt(xi)-k(T_{i+1}^2)) + w2(1-n T_i^2),
and the probability of the piece is <= length * density(T_i).
usage: python3 entropy_table.py
"""
from flint import arb, fmpq, ctx
ctx.prec = 80
Q = lambda s: arb(fmpq(*(int(z) for z in s.split('/')))) if '/' in s else arb(s)


def a(j): return arb.pi().sqrt() * arb(fmpq(j + 1, 2)).gamma() / arb(fmpq(j + 2, 2)).gamma() / 2


def bound(n, b0, xi, w1, w2, N):
    """upper bound of <e^D>"""
    A = a(n - 2); kc = A / a(n - 3) / (1 - xi) ** fmpq(n - 3, 2); e1, e2 = fmpq(n - 4, 2), fmpq(n - 3, 2)
    s = arb(0); h = fmpq(1, N); c0 = w1 * b0 / xi.sqrt() + w2
    for i in range(N):
        T0, T1 = h * i, h * (i + 1); y0, y1 = T0 * T0, T1 * T1
        z = 1 - xi - arb(y1)
        k = kc * z ** e1 / arb(1 - y1) ** e2 if z > 0 else arb(0)
        D = c0 - w1 * k - w2 * n * arb(y0)
        s += arb(h) * arb(1 - y0) ** e2 / A * D.exp()
    return s


rows = [((19, 20), '1.0002', '.72', '.68', '2', '1', 3000)] + [(tuple(range(21, 26)), '1.00001', '.82', '.85', '.25', '.12', 6000),
        (tuple(range(21, 26)), '1.00004', '.78', '.80', '.55', '.24', 6000), (tuple(range(21, 26)), '1.0001', '.73', '.71', '1.6', '.68', 6000)]
allok = True
for ns, cp, b0, xi, w1, w2, N in rows:
    for n in ns:
        assert Q(xi) * (n - 3) >= 1
        S = bound(n, Q(b0), Q(xi), Q(w1), Q(w2), N); lhs = 1 - S; rhs = n * (n - 1) * (Q(cp) - 1); ok = bool(lhs > rhs); allok &= ok
        print('n=%d c+=%s b0=%s xi=%s w=(%s,%s): 1-<e^D> >= %.6f  > n(n-1)(c+-1) = %.6f : %s' % (n, cp, b0, xi, w1, w2, float(lhs.lower()), float(rhs.mid()), ok), flush=True)
print('TABLE l.1826-1831:', 'all verified' if allok else 'FAILS')
