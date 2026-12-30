# Curated by Paata Ivanisvili
"""
Rigorous check (python-flint: exact rationals and ball arithmetic) of the scalar statements used in Section 6.3 of PROOF_n14_n89.md (transport constant B >= 1-.35 e).
Data: c_0 = .33297 and 14 weights (7 decimals, taken exactly): family 1: (b, omega), i = 1;  family 2: (b, omega), i = 2, lambda = 6/5, t = 1/2.
 (a) 1/2-c_0-B_0 >= 0,  1/(j+2)-B_j > 0 for all j >= 1            (B_0 = sum omega lambda^2, B_j = sum over family 2 of omega lambda^2 t^j)
 (b) q_0(x) := x-1-log x + sum omega (H^2-U/2-cost) >= c_0 (x-1)^2 for all x >= 1
 (c) P(d) > 20/7 on [0,1]
usage: python3 check_transport.py        (stops with an error if a statement fails)
"""
from flint import arb, arb_series, fmpq, fmpq_poly, ctx
from math import comb
ctx.prec = 100
D = lambda s: fmpq(int(s.replace('.', '')), 10 ** len(s.split('.')[1]))
C0 = D('0.33297'); LA, TT = fmpq(6, 5), fmpq(1, 2)
F1 = [(D(b), D(w)) for b, w in (('1.10', '0.0070970'), ('1.15', '0.0276661'), ('1.20', '0.0092189'), ('1.25', '0.0151073'), ('1.30', '0.0088128'), ('1.35', '0.0102719'),
                                ('1.40', '0.0063512'), ('1.45', '0.0071013'), ('1.50', '0.0044272'), ('1.55', '0.0044563'), ('1.60', '0.0033289'), ('1.65', '0.0023614'))]
F2 = [(D('1.05'), D('0.0418351')), (D('1.10'), D('0.0004013'))]
f = lambda q: float(q.p) / float(q.q)
B2 = sum((w for b, w in F2), fmpq(0)) * LA ** 2; B0 = B2 + sum((w for b, w in F1), fmpq(0))
# (a): B_j = B2 2^-j and (j+2) 2^-j <= 3/2 for j >= 1, so B_j <= (3/2) B2/(j+2) < 1/(j+2)
a_ok = fmpq(1, 2) - C0 - B0 >= 0 and fmpq(3, 2) * B2 < 1
print('(a) 1/2-c_0-B_0 = %.3e, B_0 = %.7f, B_2-part = %.7f : %s' % (f(fmpq(1, 2) - C0 - B0), f(B0), f(B2), a_ok)); assert a_ok
# (b) 1 <= x <= 21/20: H=U=0, x-1-log x >= e^2/2-e^3/3 (e=x-1), cost <= lambda^2 e^2
near = fmpq(1, 2) - fmpq(1, 60) - B2 - C0; print('(b) near 1: %.5f > 0' % f(near)); assert near > 0
def q(x, one, act1, act2):
    """q_0(x)-c_0(x-1)^2 for x in a segment between two consecutive b's: act1, act2 = weights with b <= x"""
    e = x - one; s = e - x.log() - e * e * arb(C0)
    for b, w in act1: s = s + ((x - b * one) * (x - b * one) - (x * x * x - b ** 3 * one) / (6 * x)) * arb(w)
    for b, w in F2:
        on = (b, w) in act2; H = (x * x - b ** 2 * one) / 2 if on else 0 * one; U = (x ** 5 - b ** 5 * one) / (5 * x) if on else 0 * one
        s = s + (H * H - U / 2 - (H - LA * e) * (H - LA * e) / (one + TT * e)) * arb(w)
    return s
ctx.cap = 2; ONE = arb_series([1], 2)
def positive(lo, hi, act1, act2):
    st = [(lo, hi)]; cnt = 0
    while st:
        a, b = st.pop(); cnt += 1; mid, rad = (a + b) / 2, arb((b - a) / 2).upper(); X = arb(mid) + arb(0, rad)      # contains [a,b]
        v = q(arb_series([X, 1], 2), ONE, act1, act2); vm = q(arb_series([arb(mid), 1], 2), ONE, act1, act2)
        if v[0] > 0 or vm[0] + v[1] * arb(0, rad) > 0: continue
        assert b - a > fmpq(1, 10 ** 9), (f(a), f(b), v[0], vm[0])
        st += [(a, mid), (mid, b)]
    return cnt
kn = sorted({D('1.05')} | {b for b, w in F1 + F2}) + [fmpq(2), fmpq(4), fmpq(10), fmpq(60)]; tot = 0
for a, b in zip(kn, kn[1:]): tot += positive(a, b, [z for z in F1 if z[0] <= a], [z for z in F2 if z[0] <= a])
print('(b) [21/20,60]: positive on all of', tot, 'intervals')
# x >= 60: family 1: (x-b)^2-x^2/6 >= 0; family 2: 0 <= J <= H, W >= x/2 >= 30, so H^2-U/2-J^2/W >= (29/30)(x^2-b^2)^2/4-x^4/10 >= .14 x^4 ; sum omega .14 x^4 >= c_0 x^2
bm, bM = fmpq(11, 10), fmpq(33, 20); X = fmpq(60)
far = (1 - bM / X) ** 2 > fmpq(1, 6) and (X * X - bm ** 2) / 2 > LA * (X - 1) and fmpq(29, 120) * (1 - bm ** 2 / X ** 2) ** 2 - fmpq(1, 10) >= fmpq(14, 100) and sum((w for b, w in F2), fmpq(0)) * fmpq(14, 100) * X * X > C0
print('(b) [60,oo):', far); assert far
# (c)
P = [1 + 6 * C0, fmpq(1, 2) - 3 * C0] + [fmpq(1, j + 2) - B2 / 2 ** j for j in range(1, 12)]
def bern_pos(p, lo, hi, depth=0):
    N = p.degree(); sh = p(fmpq_poly([lo, hi - lo])); c = [sh[i] for i in range(N + 1)]
    if all(sum((c[l] * fmpq(comb(i, l), comb(N, l)) for l in range(i + 1)), fmpq(0)) > 0 for i in range(N + 1)): return True
    if depth > 14: return False
    mi = (lo + hi) / 2; return bern_pos(p, lo, mi, depth + 1) and bern_pos(p, mi, hi, depth + 1)
pc = bern_pos(fmpq_poly(P) - fmpq_poly([fmpq(20, 7)]), fmpq(0), fmpq(1)); print('(c) P(d) > 20/7 on [0,1]:', pc, ', minimum about %.5f' % min(f(fmpq_poly(P)(fmpq(i, 1000))) for i in range(1001))); assert pc
print('ALL OK')
