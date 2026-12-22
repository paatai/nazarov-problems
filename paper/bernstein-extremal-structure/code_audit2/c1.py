# The constant c_1 = (1/pi) int_R rho for p = 1, computed in three ways.
import mpmath as mp
from families import setup
from limit import Lim, rich
setup(90)
o = Lim('1', ms=(9, 12, 15, 18, 22, 26, 31))
L = o.L
def simpson(X, N):
    S = mp.sqrt(X); t0 = t2 = mp.mpf(0)
    for k in range(N+1):
        s = S*k/N; x = s*s; rho = mp.pi if k == 0 else mp.pi - o.psi(x)[1]
        w = 1 if k in (0, N) else 4 if k % 2 else 2
        t0 += w*rho*2*s; t2 += w*rho*2*s*x*x
    return t0*S/N/3, t2*S/N/3
for X, N in ((6, 120), (6, 240), (8, 240), (10, 300)):
    X = mp.mpf(X); b0, b2 = simpson(X, N); c1 = mp.mpf('2.72'); c3 = mp.mpf(2)
    for _ in range(30):
        rho = lambda x: mp.asin(x/(L*mp.sinh(x + c1/x + c3/x**3)))
        c1 = 2/mp.pi*(b0 + mp.quad(rho, [X, X+8, X+50])); c3 = 2/mp.pi*(b2 + mp.quad(lambda x: x*x*rho(x), [X, X+8, X+50]))
    u, v, e = o.psi(X)
    print('quadrature X=%s N=%d: c_1=%s c_3=%s | u(X)-X-c1/X-c3/X^3 = %s (err of psi %s)' % (mp.nstr(X, 3), N, mp.nstr(c1, 10), mp.nstr(c3, 8), mp.nstr(u-X-c1/X-c3/X**3, 3), mp.nstr(e, 2)))
# second way: y*q(y) = c_1 - c_3/y^2 + ... at the alternation points y = x_k, extrapolated in 1/x_k^2
pts = []
for k in range(2, 9):
    x, er = o.y(k); pts.append((x, x*(x-(k-1)*mp.pi), er))
def neville(P):
    hs = [1/x**2 for x, _, _ in P]; tot = mp.mpf(0)
    for i in range(len(P)):
        w = mp.mpf(1)
        for j in range(len(P)):
            if j != i: w *= hs[j]/(hs[j]-hs[i])
        tot += w*P[i][1]
    return tot
for a in range(0, 4): print('alternation points k=%d..8: c_1 = %s' % (a+2, mp.nstr(neville(pts[a:]), 9)))
