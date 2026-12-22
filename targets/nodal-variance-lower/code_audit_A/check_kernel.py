# Curated by Paata Ivanisvili
# Hostile audit A, target nodal-variance-lower: the denominator Theta_n(s) of Theorem 2 and Proposition 5.1.
#  Theta_n(s) = (1/2) int_{-1}^1 (cosh(s^2 P_n)-1-s^4 P_n^2/2) dt
# (a) sup over n>=2 and s>0 of Theta_n(s) n^2/(s^8 e^{s^2} log n) (Theorem 2 claims that it is finite);
# (b) int P_n^4 dt = (3/pi^2) log n/n^2 + O(n^-2), Theta_n(s) = s^8/(16 pi^2) log n/n^2+O_s(n^-2);
# (c) Bernstein's inequality |P_n(cos th)| <= (2/(pi n sin th))^{1/2};
# (d) nodal length: D_L(s) from the Kac-Rice formula, D_L^2/Theta against (1/32) log n, and the constants of D_L;
# (e) removal of the chaos of order 2: Theta against Theta + s^4/(2(2n+1)) and against e^{s^2}-1.
import numpy as np
from scipy.special import hyp1f1, eval_legendre
from math import pi, sqrt, log

def P_dP(n, th):
    """P_n(cos th) and d/dth P_n(cos th) by the three-term recurrence"""
    x = np.cos(th); p0 = np.ones_like(x); p1 = x.copy()
    if n == 0: return p0, 0*x
    for k in range(2, n+1): p0, p1 = p1, ((2*k-1)*x*p1-(k-1)*p0)/k
    s = np.sin(th)
    return p1, n*(x*p1-p0)/np.where(s == 0, 1, s)

def grid(n):
    """Gauss-Legendre panels in theta on (0,pi/2), about 24 nodes per wavelength"""
    m = max(8, n); e = np.linspace(0, pi/2, m+1); x, w = np.polynomial.legendre.leggauss(24)
    h = (e[1]-e[0])/2; th = ((e[:-1]+e[1:])/2)[:, None]+h*x[None, :]
    return th.ravel(), (h*w[None, :]*np.ones((m, 1))).ravel()

def psi(y):                                    # cosh y-1-y^2/2, stable for small y
    y = np.abs(y); small = y < .3
    ser = y**4/24*(1+y**2/30*(1+y**2/56*(1+y**2/90*(1+y**2/132))))
    return np.where(small, ser, np.cosh(y)-1-y*y/2)

data = {}
for n in list(range(2, 13))+[20, 50, 100, 200, 500, 1000, 2000, 4000]:
    th, w = grid(n); p, dp = P_dP(n, th); data[n] = (th, w, p, dp)

ss = np.concatenate([np.linspace(.02, 3, 60), np.linspace(3.1, 12, 90)])
sup = 0
for n, (th, w, p, dp) in data.items():
    for s in ss:
        # int over (0,pi/2) of sin equals half of the full integral, and P_n^2, cosh are even in t; so Theta = int_0^{pi/2} psi sin
        T = (w*np.sin(th)*psi(s*s*p)).sum()
        r = T*n*n/(s**8*np.exp(s*s)*log(n))
        if r > sup: sup, arg = r, (n, s)
print('(a) sup Theta n^2/(s^8 e^{s^2} log n) = %.4f at (n,s) =' % sup, arg)
print('(b) n, n^2 int P_n^4 - (3/pi^2) log n ; for s=1: 16 pi^2 n^2 Theta/s^8 - log n')
for n in (20, 50, 100, 200, 500, 1000, 2000, 4000):
    th, w, p, dp = data[n]; I4 = 2*(w*np.sin(th)*p**4).sum(); T = (w*np.sin(th)*psi(p)).sum()
    print('   %5d  %.4f   %.4f' % (n, n*n*I4-3/pi**2*log(n), 16*pi**2*n*n*T-log(n)))
mb = max(np.max(np.abs(p)*np.sqrt(pi*n*np.sin(th)/2)) for n, (th, w, p, dp) in data.items())
print('(c) max |P_n| (pi n sin/2)^{1/2} = %.6f (< 1)' % mb)
print('(d) nodal length, s=1: n, D_L, D_L^2/Theta, difference quotient in log n (1/32=%.5f)' % (1/32))
prev = None
def DL(n, s):
    th, w, p, dp = data[n]; nu2 = n*(n+1)
    a = (s*p)**2; b = 2*(s*dp)**2/nu2
    m = hyp1f1(-.5, 1., -b/2)                    # m(r)/sqrt(pi/2), r^2=b
    dens = sqrt(nu2)/(2*sqrt(2))*(np.exp(-a/2)*m-1)
    return 2*2*pi*(w*np.sin(th)*dens).sum()       # both hemispheres
for n in (50, 200, 1000, 4000):
    th, w, p, dp = data[n]; s = 1.
    D = DL(n, s); T = (w*np.sin(th)*psi(s*s*p)).sum(); q = D*D/T
    sl = '' if prev is None else '%.4f' % ((q-prev[1])/(log(n)-log(prev[0]))); prev = (n, q)
    print('   %5d  %.6f  %.4f  %s ; D_L n/(s^4 log n) = %.5f (limit -1/(16 sqrt2 pi) = %.5f)' % (n, D, q, sl, D*n/log(n), -1/(16*sqrt(2)*pi)))
# second differences remove the O(1) terms: D_L n = A log n + B
a1 = (DL(4000, 1.)*4000-DL(1000, 1.)*1000)/log(4)
print('   slope of n D_L in log n between 1000 and 4000: %.5f' % a1)
print('(e) s=1: n, e^{s^2}-1, group average with order 2: s^4/(2(2n+1))+Theta, Theta')
for n in (20, 200, 2000):
    th, w, p, dp = data[n]; T = (w*np.sin(th)*psi(p)).sum(); I2 = (w*np.sin(th)*p**2).sum()
    print('   %5d  %.3f  %.3e  %.3e ; int<w,gw>^2 dg=%.4e, 1/(2n+1)=%.4e' % (n, np.e-1, I2/2+T, T, I2, 1/(2*n+1)))
