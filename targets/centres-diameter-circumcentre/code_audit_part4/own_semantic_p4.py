# Curated by Paata Ivanisvili
# N121 audit of Part 4: direct exact evaluation of Lemma 21 from the Gram matrices at rational points of the half ball (no coefficient tables):
# d.x + lam*[ S + sum_k (div(x3 psi_k (x-q_k)))/x3 ] - lam*R_0 = -(lam*r(x)) must have absolute value <= B(d)-lam*R_0 (the l1 norm used in own_verify_p4.py), and S, psi_k >= 0.
import own_verify_p4 as V, own_soundness_p4_lib as L, random, math
from fractions import Fraction as Fr
class Du:
    __slots__ = ('a', 'b')
    def __init__(s, a, b=0): s.a = a; s.b = b
    def __add__(s, o): o = o if isinstance(o, Du) else Du(o); return Du(s.a+o.a, s.b+o.b)
    __radd__ = __add__
    def __mul__(s, o): o = o if isinstance(o, Du) else Du(o); return Du(s.a*o.a, s.a*o.b+s.b*o.a)
    __rmul__ = __mul__
    def __sub__(s, o): return s+(-1)*o
    def __rsub__(s, o): return o+(-1)*s
def val(v, p, n, x):
    """value at x of sigma1+(1-|x|^2)sigma2+x3 sigma3+x3(1-|x|^2)sigma4, Gram matrices = rows of lower triangles from position p"""
    ball = 1-(x[0]*x[0]+x[1]*x[1]+x[2]*x[2]); tot = 0; sig = []
    for loc, k in ((1, n), (ball, n-1), (x[2], n-1), (x[2]*ball, n-2)):
        ms = []
        for a, b, c in V.mons(k):
            m = 1
            for t, e in zip(x, (a, b, c)):
                for _ in range(e): m = m*t
            ms.append(m)
        q = 0
        for i in range(len(ms)):
            for j in range(i+1): q = q+(1 if i == j else 2)*Fr(*float(v[p]).as_integer_ratio())*(ms[i]*ms[j]); p += 1
        tot = tot+q*loc; sig.append(q)
    return tot, p, sig
random.seed(5); n_ok = 0; mx = 0; mn = 9
for fn in ('streams/s1.bin', 'streams/s5.bin'):
    for h, ce in L.read_cells(fn, 6):
        n = int(h[4]); st = V.ST[n]; Q = [Fr(*q.as_integer_ratio()) for q in h[5:11]]
        for d, v in random.sample(ce, 4):
            B = V.check_cert(st, v, h[5:11], d); lam = Fr(*math.sqrt(sum(t*t for t in d)).as_integer_ratio()); D = [Fr(*t.as_integer_ratio()) for t in d]; r = []
            for x in ([Fr(0), Fr(0), Fr(0)], None, None):
                if x is None:
                    x = [Fr(random.randint(-55, 55), 100), Fr(random.randint(-55, 55), 100), Fr(random.randint(1, 60), 100)]
                R, p, s0 = val(v, 0, n, x); mn = min(mn, float(R))
                for k in range(3):
                    y = [x[0]-Q[2*k], x[1]-Q[2*k+1], x[2]]; ps, p2, _ = val(v, p, n, [Du(a, b) for a, b in zip(x, y)]); p = p2; mn = min(mn, float(ps.a)); R += 4*ps.a+ps.b      # psi and its derivative in the direction x-q_k
                r.append(lam*R+sum(a*b for a, b in zip(D, x)))
            for t in r[1:]:
                e = abs(t-r[0]); assert r[0]+e <= B, 'mismatch'; mx = max(mx, float(e)); n_ok += 1
print('points tested %d: |M-<nu,x>-S-sum(...)| <= %.1e and inside the bound rho_0; smallest value of S, psi_k at the points: %.2e' % (n_ok, mx, mn))
