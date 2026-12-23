# Curated by Paata Ivanisvili
# Independent test of the black box "good pairs": multipliers of the form with kernel B(x,z) on measures on R^d minus {0}.
# In coordinates t = log|x|, omega = x/|x| the kernel (|x||z|)^n B(x,z) = b(t_x-t_z, <omega,omega'>) is a convolution; its multipliers are
#   lam_l(tau) = int_R cos(tau t) int_{S^{d-1}} b(t,c) P_l(c) dsigma dt,   P_l = Gegenbauer polynomial of degree l with P_l(1)=1.
# Positivity of the form for all finite measures  <=>  lam_l(tau) >= 0 for all l, tau.  For l != 1 lam_l(0) = 0, so the second moment c_l decides for small tau.
import numpy as np, sys
from math import gamma, pi
def gl(a, b, k):
    x, w = np.polynomial.legendre.leggauss(k); return (a+b)/2+(b-a)/2*x, (b-a)/2*w
def graded(a, b, k, lev):       # panels graded towards a
    pts = [a]+[a+(b-a)*2.0**(-j) for j in range(lev, -1, -1)]
    X = [gl(pts[i], pts[i+1], k) for i in range(len(pts)-1)]
    return np.concatenate([x for x, _ in X]), np.concatenate([w for _, w in X])
def BB(t, m1, n):               # t>0, |x|=1, |z|=e^{-t}
    h = np.exp(-t); c = 1-m1; D2 = np.expm1(-t)**2+2*h*m1; D = np.sqrt(D2)
    L = np.where(t > .5, np.log1p(np.where(t > .5, -2*h*c+h*h, 0.)), np.log(D2))
    return h**n*D**(1-n)-h+(n-1)*h**n*(1-h*c)*D**(-n-1)+np.expm1((1-n)/2*L)/h+(n-1)*(h-c)*D**(-n-1)
def moments(n, d, lmax=8):      # c_l = -int_0^infty t^2 b_l(t) dt, so lam_l(tau) = lam_l(0)+c_l tau^2+O(tau^4)
    th, wt = graded(0, pi, 16, 24)
    T = [graded(0, 1, 16, 24)]+[gl(j, j+1, 16) for j in range(1, 25)]
    t = np.concatenate([a for a, _ in T]); w = np.concatenate([b for _, b in T])
    m1 = 2*np.sin(th/2)**2; c = 1-m1; W = wt*np.sin(th)**(d-2)*2*pi**((d-1)/2)/gamma((d-1)/2)
    b = BB(t[:, None], m1[None, :], n); lam = (d-2)/2; P = [np.ones_like(c), c.copy()]
    for l in range(1, lmax): P.append(((2*l+2*lam)*c*P[l]-l*P[l-1])/(l+2*lam))
    return [-(w*t*t)@(b@(W*P[l])) for l in range(lmax+1)]
def good(n, d):
    m = min(n, d-n); return d <= 11 or m <= 3 or (m == 4 and d <= 15) or (m == 5 and d == 12)
print('(1) sign of c_0 (relative to int t^2|b_0|-scale) against the list of good pairs, d<=17, 2<=n<d')
bad = 0
for d in range(3, 18):
    row = []
    for n in range(2, d):
        c0 = moments(n, d, 2)[0]; ok = (c0 > -1e-5) == good(n, d); bad += (not ok)
        row.append('%d:%+.2e%s' % (n, c0, '' if ok else '(!)'))
    print(' d=%2d ' % d, ' '.join(row))
print('   disagreements with the list:', bad)
print('(2) full test for small codimension data: min over 0.25<=tau<=12, l<=14, of lam_l(tau) (absolute numerical error about 1e-5)')
for n, d in [(2,4),(2,5),(3,5),(2,6),(3,6),(4,6),(3,7),(4,7),(4,8),(5,9),(5,10),(5,11),(6,11),(4,15),(5,12),(4,16),(6,12),(5,13)]:
    th, wt = graded(0, pi, 16, 24)
    T = [graded(0, 1, 16, 24)]+[gl(j, j+1, 16) for j in range(1, 25)]
    t = np.concatenate([a for a, _ in T]); w = np.concatenate([b for _, b in T])
    m1 = 2*np.sin(th/2)**2; c = 1-m1; W = wt*np.sin(th)**(d-2)*2*pi**((d-1)/2)/gamma((d-1)/2)
    b = BB(t[:, None], m1[None, :], n); lam = (d-2)/2; P = [np.ones_like(c), c.copy()]
    for l in range(1, 14): P.append(((2*l+2*lam)*c*P[l]-l*P[l-1])/(l+2*lam))
    taus = np.linspace(.25, 12, 236); C = np.cos(np.outer(taus, t))*w*2
    V = np.array([C@(b@(W*P[l])) for l in range(15)]); i = np.unravel_index(V.argmin(), V.shape)
    print('  (n,d)=(%d,%2d) %s  min lam = %+.2e at l=%d, tau=%.2f' % (n, d, 'good    ' if good(n, d) else 'not good', V.min(), i[0], taus[i[1]]))
