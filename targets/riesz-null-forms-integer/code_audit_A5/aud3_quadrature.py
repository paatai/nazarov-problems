"""Formula-free test of Section 2: multipliers of I_1 B_0 in dimension d by quadrature of the kernel itself.
With r=tan(p), r'=tan(q):  P'Q' does not depend on t, so the t-integral is a shift, and
 b_l = |S^{d-2}| int (1-c^2)^{(d-3)/2} P_l(c) int int (cos p cos q)^{13} cos(tau log(cos q/cos p)) bh(tau, 2(c cos p cos q+sin p sin q)) dp dq dc,
 bh(tau,C) = int B_0(e^t,e^-t,2cosh t-C) cos(tau t) dt  (trapezoidal rule).  No Gamma function is used for the kernel side."""
import json, os, numpy as np, mpmath as mp
from fractions import Fraction as Fr
from math import factorial, lgamma, log, pi, exp
from flint import fmpq, fmpq_mpoly_ctx, Ordering
data = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'code_A5', 'form15.json'))); H, K = 8, 3
beta = {tuple(map(int, k.split(','))): Fr(v) for k, v in data['beta'].items()}
ctx = fmpq_mpoly_ctx.get(('y', 'C'), Ordering.lex); y, C = ctx.gens(); rho = 1-C*y+y**2
# L at P=1/y, Q=y, R=rho/y:  L = sum beta (y^{v-u}-y^{u-v}) (rho/y)^{1-u-v};  times y^{11} rho^{10}: polynomial
N = 0*y
for (u, v), b in beta.items():
    m = u+v; q = fmpq(b.numerator, b.denominator)
    # exponent of y: (v-u)+(m-1) = 2v-1 and (u-v)+(m-1) = 2u-1 ; shift by 7 (v>=-3)
    N = N+q*(y**(2*v-1+7)-y**(2*u-1+7))*rho**(11-m)
# L = N/(y^7 rho^10); N must be divisible by y^7
G, rem = divmod(N, y**7); assert rem == 0          # L = G(y,C)/rho^10 is regular at y=0
M = -(G.derivative(0)*rho-10*G*(2*y-C))             # B_0 = d/dt L = -y dL/dy = y M/rho^11
terms = [(int(a), int(b), float(c)) for (a, b), c in M.terms()]
dy, dC = max(t[0] for t in terms), max(t[1] for t in terms); A = np.zeros((dy+1, dC+1))
for a, b, c in terms: A[a, b] = c
from numpy.polynomial.chebyshev import Chebyshev
from numpy.polynomial import polynomial as Po
h = 0.05; tg = np.arange(0, 45+h/2, h); yg = np.exp(-tg); w = np.full(len(tg), h*2.0); w[0] = h
def bh(tau, Cv):
    Cv = np.asarray(Cv); out = np.zeros(Cv.shape); cc = Po.polyval(yg, A, tensor=True)     # rows: powers of C, columns: y
    for i, (yy, tt) in enumerate(zip(yg, tg)):
        out += w[i]*np.cos(tau*tt)*yy*np.polyval(cc[::-1, i], Cv)/(1-Cv*yy+yy*yy)**11
    return out
def geg(l, d, c):
    a, b = np.ones_like(c), c
    if l == 0: return a
    for n in range(1, l): a, b = b, ((2*n+d-2)*c*b-n*a)/(n+d-2)
    return b
gl, gw = np.polynomial.legendre.leggauss(80)
def sph(n): return float(2*mp.pi**(mp.mpf(n)/2)/mp.gamma(mp.mpf(n)/2)) if n < 350 else 1.0    # |S^{n-1}|; for n >= 350 only ratios are used
cheb = {}
def bhfit(tau):
    if tau not in cheb:
        cheb[tau] = Chebyshev.interpolate(lambda z: bh(tau, z), 60, domain=[-1.75, 1.75])
    return cheb[tau]
def quad(d, l, tau, order15=False):
    cmax = min(0.86, 9/np.sqrt(d)); c = cmax*gl; wc = cmax*gw*(1-c*c)**((d-3)/2)*geg(l, d, c)*sph(d-1); f = bhfit(tau)
    if order15: return (wc*f(2*c)).sum()
    p = 0.5*pi*gl; wp = 0.5*pi*gw*np.cos(p)**13; cp, sp = np.cos(p), np.sin(p); tot = 0.
    ph = np.cos(tau*np.log(np.cos(p)[None, :]/np.cos(p)[:, None]))
    for ci, wi in zip(c, wc):
        z = 2*(ci*np.outer(cp, cp)+np.outer(sp, sp)); mask = np.abs(z) < 1.75
        tot += wi*(np.outer(wp, wp)*ph*np.where(mask, f(np.clip(z, -1.75, 1.75)), 0)).sum()
    return tot
# ---- formulas (2.6) of [A], (2.1), (2.2)
mp.mp.dps = 30
def Pi_at(x, e):
    s = mp.mpf(0)
    for (u, v), b in beta.items():
        if u+v < 2: continue
        z = mp.mpc(1)
        for j in range(v, u): z *= mp.mpc(x+j, mp.sqrt(e))
        r = mp.im(z)/mp.sqrt(e)
        for j in range(-K, v): r *= (x+j)**2+e
        s += mp.mpf(b.numerator)/b.denominator*factorial(H-2)/factorial(u+v-2)*r
    return s
cache = {}
def Tf(x, e):
    if (x, e) not in cache:
        D = mp.mpf(1)
        for r in range(-K, H): D *= (x+r)**2+e
        cache[(x, e)] = Pi_at(x, e)/D
    return cache[(x, e)]
def F(n, e, I=400):
    s = mp.mpf(0); w = mp.mpf(1); x = mp.mpf(n-1)/2
    for i in range(I): s += w*Tf(x+i, e); w *= (mp.mpf(1)/2+i)/(i+1)
    return s
def series(d, l, tau, order15=False, KK=120):
    eta = mp.mpf(tau)/2; e = eta**2; s = 15 if order15 else 14; tot = mp.mpf(0)
    for k in range(KK):
        n = l+2*k
        if order15: mu = tau*eta*abs(mp.gamma(mp.mpc((n-1)/2.-K, eta)))**2*Pi_at(mp.mpf(n-1)/2, e)/mp.factorial(H-2)
        else: mu = mp.pi*tau*eta/mp.factorial(H-2)*abs(mp.gamma(mp.mpc((s+n)/2., eta)))**2*F(n, e)
        tot += 2*mp.pi**(mp.mpf(d)/2)/(mp.factorial(k)*mp.gamma(l+k+mp.mpf(d)/2))*mu
    return tot
if __name__ == '__main__':
    print('  d   l   tau   quadrature I_1B_0      (2.1)-(2.2)        rel.diff |  quadrature B_0 (order 15)   (2.8)')
    for d, l, tau in ((40, 0, 1.), (40, 1, 1.), (40, 2, 3.), (64, 0, 1.), (64, 1, 2.), (64, 2, 1.), (64, 3, 6.), (120, 0, 1.), (120, 1, 1.), (120, 2, 2.), (120, 4, 4.), (120, 5, 1.), (240, 0, 2.), (240, 3, 1.), (240, 4, 1.), (240, 6, 3.)):
        q, z = quad(d, l, tau), series(d, l, tau, KK=60 if d < 100 else 40); q15, z15 = quad(d, l, tau, True), series(d, l, tau, True, KK=60)
        print('%3d %3d %5.1f   % .10e  % .10e  %.1e | % .8e  % .8e' % (d, l, tau, q, float(z), abs(q/float(z)-1), q15, float(z15)))
