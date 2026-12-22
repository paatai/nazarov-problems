# Curated by Paata Ivanisvili
"""Lemma 3.1(b) for complex functions on a ray, all -2 < k < n/2 (evidence only).
a(r) = sum c_j exp(-pi al_j r^2), |a| <= 1; for k <= 0 the sum of the c_j is 1, so that r^(k-1)|a-G| is integrable.
All terms except the powers |a|^(x+1) are in closed form; the powers are integrated on logarithmic grids.
Printed: min over the samples of (J[a]-J[G]-L(a))/|J[G]|, where L is the linear term of (3.2); it must be >= 0.
Also (3.3) in closed form: J[G] = pi^kappa Gamma(k/2+1) / (|S| Gamma(n/2+1))."""
import numpy as np
from math import gamma, pi, log
rng = np.random.default_rng(7)
S = lambda n: 2*pi**(n/2)/gamma(n/2)
gx, gw = np.polynomial.legendre.leggauss(200)
def quad01(f, sing):                       # int_0^1 s^(sing-1) f(s) ds, s = t^(1/sing)
    t = (gx+1)/2
    return np.sum(gw/2*f(t**(1/sing)))/sing
v = np.linspace(-34, 3.0, 3701); r = np.exp(v); dv = v[1]-v[0]
y = np.linspace(0, 62, 1241); x = np.exp(y); dy = y[1]-y[0]
sw = np.ones(len(y)); sw[1:-1:2] = 4; sw[2:-1:2] = 2; sw *= dy/3
def J(c, al, n, k):
    ka = (n-k)/2; ck = pi**ka/gamma(ka)
    B = sum((c[i]*np.conj(c[j])).real*quad01(lambda s: (al[i]+al[j]*s)**(-n/2), ka) for i in range(len(c)) for j in range(len(c)))/S(n)
    s0 = c.sum()
    if abs(s0-1) < 1e-12:                  # stable logarithm near r = 0
        z = sum(cj*np.expm1(-pi*a*r*r) for cj, a in zip(c, al)); L = 0.5*np.log1p(np.maximum(2*z.real+abs(z)**2, -1+1e-300))
    else:
        L = np.log(np.maximum(abs(sum(cj*np.exp(-pi*a*r*r) for cj, a in zip(c, al))), 1e-300))
    if L.max() > 1e-12: return None
    M = np.array([np.sum(np.exp(n*v+(xx+1)*L))*dv for xx in x])
    w = (x**(ka-1)-x**(k/2-1))/(x+1)
    f = w*M*x
    e = -k/2-1                             # tail f ~ x^e (only if |a(0)| = 1)
    tail = f[-1]/(-e) if abs(abs(s0)-1) < 1e-9 else 0.0
    return ck*B+ck*(np.sum(sw*f)+tail)
def lin(c, al, k):
    if k == 0: return -0.5*float((c.real*np.log(al)).sum())
    return 0.5*pi**(-k/2)*gamma(k/2)*float((c*(al**(-k/2))).real.sum()-1)
for n, k in ((2, .7), (3, 1.2), (5, 2), (7, 3.3), (2, 0), (3, 0), (2, -.5), (3, -.9), (4, -1.3)):
    JG = J(np.array([1+0j]), np.array([1.]), n, k)
    exact = pi**((n-k)/2)*gamma(k/2+1)/(S(n)*gamma(n/2+1))
    lo, cnt = 9e9, 0
    for _ in range(400):
        m = rng.integers(1, 5); al = np.exp(rng.normal(0, 1.0, m))
        c = rng.normal(size=m)+1j*rng.normal(size=m)*rng.integers(0, 2)
        if k <= 0:
            c = c-(c.sum()-1)/m
        else:
            c = c*rng.uniform(.2, 1)/abs(c).sum()
        val = J(c, al, n, k)
        if val is None: continue
        cnt += 1; lo = min(lo, (val-JG-lin(c, al, k))/JG)
    print("n=%d k=%.1f  J[G]/closed form = %.8f   admissible samples %d   min deficit / J[G] = %.3e" % (n, k, JG/exact, cnt, lo))
