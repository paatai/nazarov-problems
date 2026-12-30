# Curated by Paata Ivanisvili
# Exact test of (4.1), (4.4), (4.5), (5.5) and of the linear condition; all exponents are affine in s, so the end points are enough.
import os; CERT = os.environ.get('CERT', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'code', 'cert_S_1333_1400.txt'))
from fractions import Fraction as Q
T = {'H': [], 'A': [], 'B': [], 'C': []}
for l in open(CERT).read().split('\n')[3:]:
    w = l.split()
    if len(w) == 11: T[w[0]].append([int(v) for v in w[1:]])
sp, L, m = Q(259, 100), Q(11, 100), Q(154, 100)
def expo(t, s):
    q, l0, l1, j0, j1, g0, g1, k, c0, c1 = t; d = s-Q(7, 5); la = (l0+l1*d)/1000; mu = (j0+j1*d)/1000; nu = (g0+g1*d)/2000
    return la+q+k, mu+1-q, la+mu+2*nu+2*k+1          # exponent of rho at x, of |p| at 0, of |p| at infinity, for f X
for s in (Q(1333, 1000), Q(7, 5), Q(1401, 1000), Q(1405, 1000)):
    j0, jd, A, kap = s-Q(86, 100), s+1-L-m, s+sp+2*L, sp-s; n0 = 1-kap/2
    c41 = 2 < sp < 4-s and L > 0 and 3*s < A < 2+2*s; c45 = j0 >= 0 and jd >= 0 and j0 < 1 and jd < sp and max(j0, jd) < L+sp-s and L+sp > s+1
    # H: exponents (x, 0, infinity) without the vector factor
    hx = min(expo(t, s)[0] for t in T['H'])-T['H'][0][0]; h0 = min(expo(t, s)[1] for t in T['H'])-(1-T['H'][0][0]); hi = max(expo(t, s)[2] for t in T['H'])-1
    # H - H_0 at x: one power better if the exponents of |p| in H and H_0 have the same value on |p| = 1 (automatic), so exponent hx + 1
    c44 = hx >= -s-1 and h0 >= -j0 and hi <= -m and hx+1 >= -s
    marg = {}
    for F, a, b in (('A', 2, -2), ('B', 1, -1), ('C', 0, 0)):
        e = [expo(t, s) for t in T[F]]; marg[F] = (min(x[0] for x in e)+a+sp, min(x[1] for x in e)+sp, -sp-(max(x[2] for x in e)+b))
    c55 = all(v > 0 for M in marg.values() for v in M)
    lin = [sum((Q(t[8])+Q(t[9])*(s-Q(13665, 10000))/Q(335, 10000))*Q(1, 10**9) for t in T['B'] if t[0] == 0 and t[1] == -2400 and t[7] == 0)-n0*L/2]
    print('s=%s: (4.1) %s (4.5) %s (4.4) %s (5.5) %s; margins in (5.5):' % (float(s), c41, c45, c44, c55), {k: tuple(float(x) for x in v) for k, v in marg.items()}, 'linear condition:', lin[0])
print('exponents of rho in F_b with X = p, k = 0:', sorted({t[1] for t in T['B'] if t[0] == 0 and t[7] == 0}), ' k values:', {F: sorted({t[7] for t in T[F]}) for F in T}, ' l1, j1, g1:', {(t[2], t[4], t[6]) for F in T for t in T[F]})
print('H exponents', [(t[1], t[3]) for t in T['H']])
