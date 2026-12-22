# Curated by Paata Ivanisvili
# Small numerical checks for paper audit 1 (evidence only; no proof depends on them).
import math
import numpy as np
from scipy.integrate import quad
from scipy.special import digamma, gamma, eval_gegenbauer
from mpmath import mp, mpf, gamma as mgamma, mpc

rng = np.random.default_rng(3)

# ---------------------------------------------------------------- 1. the list (1.6)
def good(s, d):
    return digamma(s/2)+digamma((d-s)/2) <= digamma(1.5)+digamma((d+1)/2)+1e-13

def listed(n, d):
    m = min(n, d-n)
    return d <= 11 or m <= 3 or (m == 4 and d <= 15) or (m == 5 and d == 12)

D = 400
print("1. (1.3) <=> (1.4) for 2<=n<d<=%d:" % D, all(good(n, d) == listed(n, d) for d in range(3, D+1) for n in range(2, d)))
new = [(n, d) for d in range(4, D+1) for n in range(3, d) if not listed(n, d) and listed(n-1, d-1)]
print("   pairs of (1.6) with n != 4:", [p for p in new if p[0] != 4],
      "; n = 4: d from", min(p[1] for p in new if p[0] == 4), "to", max(p[1] for p in new if p[0] == 4),
      "without gap:", [p[1] for p in new if p[0] == 4] == list(range(16, D+1)))

# ---------------------------------------------------------------- 2. formula (8.3) against direct quadrature of the kernel (1.8)
def kern(t, u, s, al, be):
    y, z = math.exp(t/2), math.exp(-t/2)
    r = math.sqrt(max((y-z)**2+2*(1-u), 1e-300))
    Kyz = u                                   # K(y).K(z) = y.z/(|y||z|)^{s+1}, |y||z| = 1
    dif = (y*y-u)/(y*r)**(s+1)-(u-z*z)/(z*r)**(s+1)
    Phi = lambda a: -a**(1-s)/(s-1)
    return al*dif+(al+be)*Kyz+be*((Phi(r)-Phi(z))/y**(s+1)+(Phi(r)-Phi(y))/z**(s+1))

def kl(t, l, s, d, al, be):
    lam = (d-2)/2
    area = 2*math.pi**((d-1)/2)/gamma((d-1)/2)
    f = lambda th: kern(t, math.cos(th), s, al, be)*eval_gegenbauer(l, lam, math.cos(th))/eval_gegenbauer(l, lam, 1.0)*math.sin(th)**(d-2)
    pts = sorted({min(abs(t), 3.0), min(5*abs(t), 3.0), min(25*abs(t), 3.0)})
    return area*quad(f, 0, math.pi, points=pts, limit=400, epsabs=1e-11, epsrel=1e-10)[0]

def b_direct(tau, l, s, d, al, be):
    f = lambda t: kl(t, l, s, d, al, be)*math.cos(tau*t)
    v = 0.0
    for a, b in [(1e-7, 1e-3), (1e-3, 0.05), (0.05, 1), (1, 6), (6, 40)]:
        v += quad(f, a, b, limit=200, epsabs=1e-9, epsrel=1e-8)[0]
    return v/math.pi

mp.dps = 30
def b_formula(tau, l, s, d, al, be):
    z = mpc(0, tau); s = mpf(s)
    kap = mgamma((l+s+z)/2)*mgamma((l-1-z)/2)/(mgamma((l+d-s-z)/2)*mgamma((l+d+1+z)/2))
    c = mp.pi**(mpf(d)/2)*mgamma((d+1-s)/2)/mgamma((s-1)/2)
    return float(-c/(mp.pi*(s-1))*((al+be+mpc(0, al*tau))*kap).real)

print("2. (8.3) against quadrature")
for s, d in [(2.0, 5), (3.5, 7), (6.0, 12)]:
    for l in [0, 2, 3]:
        for tau, al, be in [(0.0, 1.0, 0.7), (0.8, 1.3, -1.3), (1.7, -0.4, 1.1)]:
            x, y = b_direct(tau, l, s, d, al, be), b_formula(tau, l, s, d, al, be)
            print("   s=%.1f d=%d l=%d tau=%.1f al=%.1f be=%.1f: %.8g %.8g  diff %.1e" % (s, d, l, tau, al, be, x, y, abs(x-y)))
print("   b_0(tau) for a=-b=1, (6,12) (not good) and (5,12) (good), tau=0.1,0.3,1:",
      [["%.3e" % b_formula(t, 0, s, 12, 1.0, -1.0) for t in (0.1, 0.3, 1.0)] for s in (6.0, 5.0)])

# ---------------------------------------------------------------- 3. traces (3.1), (3.2) by finite differences
def hess(f, X, h=1e-3):
    N = len(X); E = np.eye(N)*h; H = np.zeros((N, N))
    for i in range(N):
        for j in range(N):
            H[i, j] = (f(X+E[i]+E[j])-f(X+E[i]-E[j])-f(X-E[i]+E[j])+f(X-E[i]-E[j]))/(4*h*h)
    return H
err = 0
for n, d in [(2, 4), (3, 6), (4, 7)]:
    Q, _ = np.linalg.qr(rng.normal(size=(d, d))); T = Q[:, :n]
    x = rng.normal(size=d); s = 0.9; X = np.append(x, s)
    H = np.zeros((d+1, n+1)); H[:d, :n] = T; H[d, n] = 1
    phi = lambda Y: Y[-1]*np.dot(Y, Y)**(-(n+1)/2)
    Phi = lambda Y: -np.dot(Y, Y)**((1-n)/2)/(n-1)
    perp = np.dot(x, x)-np.sum((T.T@x)**2); R = math.sqrt(np.dot(X, X))
    a = np.trace(H.T@hess(phi, X)@H); b = -(n+1)*(n+3)*s*perp/R**(n+5)
    c = np.trace(H.T@hess(Phi, X)@H); e = (n+1)*perp/R**(n+3)
    err = max(err, abs(a/b-1), abs(c/e-1))
print("3. relative error of (2.5) and (3.2) by finite differences: %.1e" % err)

# ---------------------------------------------------------------- 4. monotonicity formula (2.10) for the half-plane {x1>=0, x3=0} in R^3, n=2
# dV = area, delta V(Z) = -int_{x1=0} Z.e1, so d beta = -e1 dx2; centre y=(a,0,c)
def check_mono(a, c, r1, r2):
    A = lambda r: 0.0 if r <= abs(c) else area_half(math.sqrt(r*r-c*c), a)
    def area_half(q, a):                      # area of {|x-(a,0)|<q, x1>0}
        if a >= q: return math.pi*q*q
        if a <= -q: return 0.0
        return q*q*math.acos(-a/q)+a*math.sqrt(q*q-a*a)
    left = A(r2)/r2**2-A(r1)/r1**2
    # first term: |(x-y)^perp|^2 = c^2
    def ang(q):
        if q <= abs(a): return 2*math.pi if a > 0 else 0.0
        return 2*math.acos(max(-1, min(1, -a/q)))
    lo = math.sqrt(max(r1*r1-c*c, 0)); hi = math.sqrt(max(r2*r2-c*c, 0))
    t1 = quad(lambda q: c*c*ang(q)*q/(q*q+c*c)**2, lo, hi, points=[abs(a)] if lo < abs(a) < hi else None, limit=300)[0]
    # second term: (x-y).d beta = (0-a)(-1) dx2 = a dx2 on {x1=0, |x-y|<r}
    ln = lambda r: 2*math.sqrt(max(r*r-a*a-c*c, 0.0))
    p = math.hypot(a, c)
    t2 = quad(lambda r: r**-3*a*ln(r), r1, r2, points=[p] if r1 < p < r2 else None, limit=300)[0]
    return left-(t1-t2)
print("4. (2.10) on a half-plane, largest defect:", "%.1e" % max(abs(check_mono(a, c, 0.3, 2.0)) for a in (-0.7, 0.4, 1.1) for c in (0.0, 0.5, 0.9)))
