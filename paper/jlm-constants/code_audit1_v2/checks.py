# Independent numerical checks for the audit of version 2 (evidence only).
import numpy as np
from scipy.special import ive, gammaln, zeta
from scipy.integrate import quad
from scipy.optimize import brentq
rng = np.random.default_rng(20261222)
c1 = zeta(1.5)/(4*np.sqrt(np.pi)); c2 = 3*zeta(2.5)/(64*np.sqrt(np.pi))
psi = lambda x: x*np.log(x)-x+1 if x > 0 else 1.0

def var_exact(r, J=400000):
    x = 2*np.arange(1, J+1)*r*r
    s = np.sum(ive(0, x)-ive(1, x))
    tail = (2*r*r)**-1.5/np.sqrt(2*np.pi)/2*2/np.sqrt(J+0.5)   # integral of (2 pi x)^(-1/2)/(2x)
    return 2*r**4*(s+tail)

def counts(r, n):
    K = int(r*r+12*r+60); k = np.arange(K)
    M = 1 << int(np.ceil(np.log2(64*(r*r+4*r+10))))
    w = np.exp(k*np.log(r)-0.5*gammaln(k+1)-r*r/2)
    out = []
    for _ in range(n//500):
        z = (rng.standard_normal((500, K))+1j*rng.standard_normal((500, K)))/np.sqrt(2)*w
        f = np.fft.ifft(z, n=M, axis=1)
        d = np.angle(np.roll(f, -1, axis=1)/f)
        out.append(np.rint(d.sum(axis=1)/(2*np.pi)))
    return np.concatenate(out)

print("1. Proposition 5.1: Var n(r): formula (5.1), c1 r + c2/r, simulation (standard error)")
for r in (0.5, 1.0, 2.0, 4.0):
    n = counts(r, 40000); v = n.var(); se = np.sqrt(((n-n.mean())**4).mean()-v*v)/np.sqrt(len(n))
    print(f"   r={r}: {var_exact(r):.5f}  {c1*r+c2/r:.5f}  {v:.4f} ({se:.4f});  mean n(r)-r^2 = {n.mean()-r*r:+.4f}")

print("1b. Formula of Kiro and Nishry (arXiv:1911.13051, (2.1)) for G(z) = e^z against (5.1)")
def KN(r):
    def g(th):
        x = 4*r*r*np.sin(th/2)**2
        return r*r*x/np.expm1(x) if x > 1e-14 else r*r
    return quad(g, 0, np.pi, limit=400, epsabs=1e-13)[0]/np.pi
for r in (0.5, 1.0, 2.0, 3.0):
    print(f"   r={r}: {KN(r):.11f} {var_exact(r, 2000000):.11f}")

def Z(p):
    y = psi(p)
    lo = 0.0 if y >= 1 else brentq(lambda x: psi(x)-y, 1e-300, 1.0) if p > 1 else p
    hi = p if p > 1 else np.e if p == 0 else brentq(lambda x: psi(x)-y, 1.0, 4.0)
    return quad(lambda x: y-psi(x), lo, hi, limit=400, epsabs=1e-15)[0]
def Z_GN(p):
    F = lambda x: 0.25*x*x*(2*np.log(x)-1) if x > 0 else 0.0
    if p == 0: q = np.e
    elif p >= np.e: q = 0.0
    else:
        g = lambda x: x*(np.log(x)-1)-p*(np.log(p)-1)
        q = brentq(g, 1.0, np.e) if p < 1 else brentq(g, 1e-300, 1.0)
    return abs(F(q)-F(p))
print("2. Z_p: definition (1.5), formula of Ghosh and Nishry, (2/3)|p-1|^3; Z_0 = e^2/4 =", np.e**2/4)
for p in (0.0, 0.5, 0.99, 1.01, 1.5, 2.0, 3.0):
    print(f"   p={p}: {Z(p):.10f} {Z_GN(p):.10f} {2/3*abs(p-1)**3:.10f}")

def lam(r, K):
    k = np.arange(K); return k, 2*k*np.log(r)-gammaln(k+1)-r*r
def section6(r, t, sgn, B=1.0):
    a = t/r; K = int(12*r*r+8*t+200); k, ll = lam(r, K)
    mu = r*r+sgn*t; Q = r*r*psi(mu/(r*r)); main = r**4*Z(mu/(r*r)); s = Q/2-2*np.log(a)
    ps = np.array([psi(x) for x in k/(r*r)])*r*r
    W = np.where(ps <= 2*s)[0]; M = len(W)
    up = -2*M*s+M+M*np.log(1+2*s)-np.sum(np.log(M)+ll[W]) if s >= 1 else 0.0   # Lemma 6.1; trivial bound if s < 1
    m = int(np.ceil(mu+B*r/a)) if sgn > 0 else int(np.floor(mu-B*r/a))
    side = (k < m) if sgn > 0 else (k > m)
    KK = side & (ll > ll[m]-6*np.log(a)); ls = ll[m]-6*np.log(a)-ll[KK]; s2 = np.exp(np.maximum(ls, -30))
    small = ls < -15                                                   # sigma^2 tiny: use the first term of the expansion
    cost = -np.sum(np.where(small, ls, np.log(-np.expm1(-s2))))        # -log P(E)
    lv = np.where(side, 0.0, -np.inf); lv[KK] = np.where(small, ls-np.log(2), np.log(np.maximum(1-s2*np.exp(-s2)/(-np.expm1(-s2)), 1e-300)))
    H = (k >= m) if sgn > 0 else (k <= m)
    eps = []
    for u in (r, r*(1-sgn/t)):
        lw = ll-ll[m]+2*(k-m)*np.log(u/r); eps.append(np.sum(np.exp(lw+lv))/np.sum(np.exp(lw[H])))
    return (up+main)/(t*np.log(a)), (cost-main)/(t*np.log(a)), max(eps)*a**4, KK.sum()/t, main/(t*np.log(a))
print("3. Theorem 1.4: (Lemma 6.1 + r^4 Z)/(t log a), (-log P(E) - r^4 Z)/(t log a), a^4 max eps(u), |K|/t, r^4 Z/(t log a)")
for r in (12, 40, 120, 400):
    for a in (3, 6, 12, 40, 120):
        for sgn in (1, -1):
            t = a*r
            if t <= 2*r*r and (sgn > 0 or t <= 0.75*r*r):
                x = section6(r, t, sgn); print(f"   r={r:4d} a={a:4d} {'+' if sgn>0 else '-'}: "+"  ".join(f"{y:9.3f}" for y in x))

print("4. J_G(delta): value, / (2 sqrt(pi) delta^2), (J_G - (2/3) delta^3)/(delta log delta)")
for d in (0.01, 0.05, 0.2, 1.0, 2.0, 4.0, 8.0, 16.0):
    G = lambda y: (y-d)*np.exp(-y*y/2); ym = (d+np.sqrt(d*d+4))/2; lmax = 1/G(ym)
    y = np.concatenate([np.linspace(-9-d, ym, 400001), np.linspace(ym, d+9, 400001)[1:]]); Gy = G(y)
    def Mf(e):
        l = lmax*(1-np.exp(e)); return np.trapezoid(Gy/(1-l*Gy), y)
    e = brentq(Mf, -18, -1e-9)
    l = lmax*(1-np.exp(e)); s = 1/(1-l*Gy); JG = np.trapezoid(s-1-np.log(s), y)
    last = (JG-2/3*d**3)/(d*np.log(d)) if d > 1.5 else float('nan')
    print(f"   delta={d}: {JG:.5f}  {JG/(2*np.sqrt(np.pi)*d*d):.5f}  {last:.4f}")
