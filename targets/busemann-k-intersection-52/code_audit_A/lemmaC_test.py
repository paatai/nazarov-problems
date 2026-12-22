# Curated by Paata Ivanisvili
"""Hostile test of Lemma C on a ray, with functions a(r) = sum c_j exp(-pi lam_j r^2), lam_j complex, Re lam_j > 0, and with oscillating functions.
Checked: J[G] = (k/n) A[G];  (4) J[a] >= J[G] + Re A[a] - A[G];  (3) J[a] >= J[G] (|A[a]|/A[G])^(n/k);  Re B(a,a) >= 0;
the first variation of J at G in directions h = zeta r^2 exp(-pi mu r^2), for which |G + eps h| <= 1 (if |G + eps h| > 1 on a set of positive measure, then J = +oo:
the last lines show this for h = G);  and the signs of w and beta for k > n/2."""
import numpy as np
from scipy.special import gamma
rng = np.random.default_rng(5); np.seterr(over='ignore', invalid='ignore')
xs, wx = np.polynomial.legendre.leggauss(160)

def setup(n, k):
    kap = (n-k)/2; om = 2*np.pi**(n/2)/gamma(n/2); c = np.pi**kap/gamma(kap); return kap, om, c
# grids: s in (0,1): s = y**4;   x in (1,oo): x = 1+z/(1-z), z in (0,1);   r = tan-type grid
y = (xs+1)/2; wy = wx/2; S = y**4; wS = 4*y**3*wy
z = (xs+1)/2; X = 1+(z/(1-z))**2; wX = 2*z/(1-z)**3*wx/2
R = (z/(1-z))**1.5*1.2; wR = 1.2*1.5*(z/(1-z))**.5/(1-z)**2*wx/2

def J(n, k, a):       # a: function on arrays; returns J, B, A
    kap, om, c = setup(n, k); ar = a(R)
    B = sum(ws*s**(kap-1)*(wR*R**(n-1)*ar*np.conj(a(np.sqrt(s)*R))).sum() for s, ws in zip(S, wS))
    w = (X**(kap-1)-X**(k/2-1))/(X+1); mod = np.abs(ar)
    T = sum(wx_*w_*(wR*R**(n-1)*mod**(x+1)).sum() for x, wx_, w_ in zip(X, wX, w))
    return c*B.real+c*T, B, (wR*R**(k-1)*ar).sum()
G = lambda r: np.exp(-np.pi*r*r)+0j

def rnd():
    m = rng.integers(1, 5); lam = np.exp(rng.normal(size=m))*np.exp(1j*rng.uniform(-1.2, 1.2, m)); co = (rng.normal(size=m)+1j*rng.normal(size=m))
    t = rng.integers(3)
    if t == 0: return lambda r: sum(ci*np.exp(-np.pi*l*r*r) for ci, l in zip(co, lam))
    if t == 1: return lambda r: G(r)+.15*sum(ci*np.exp(-np.pi*l*r*r) for ci, l in zip(co, lam))
    f = rng.uniform(.3, 4); return lambda r: co[0]*np.exp(-np.pi*lam[0]*r*r)*np.cos(f*r+co[0].real)*(1+.5*np.sin(f*r))

for n, k in ((5, 2), (7, 3), (3, 1), (9, 4), (3, 1.4), (12, 1), (2, .6)):
    kap, om, c = setup(n, k); JG, BG, AG = J(n, k, G); exact = .5*np.pi**(-k/2)*gamma(k/2)
    m4 = m3 = mb = np.inf; fd = 0; fin = 0
    for j in range(600):
        a = rnd()
        if j % 3: a0, M = a, np.abs(a(np.r_[0, R])).max()*rng.uniform(1, 1.3); a = lambda r: a0(r)/M
        Ja, Ba, Aa = J(n, k, a); mb = min(mb, Ba.real/(wR*R**(n-1)*np.abs(a(R))**2).sum())
        if np.isfinite(Ja) and Ja < 1e3*abs(JG): fin += 1; m4 = min(m4, (Ja-(JG+Aa.real-AG.real))/abs(JG)); m3 = min(m3, Ja/(JG*(abs(Aa)/AG.real)**(n/k)))
    for _ in range(20):
        mu = np.exp(rng.normal()*.4)*np.exp(1j*rng.uniform(-1, 1)); ph = np.exp(1j*rng.uniform(0, 6)); h = lambda r: ph*r*r*np.exp(-np.pi*mu*r*r); e = 1e-4
        assert max(np.abs(G(R)+e*h(R)).max(), np.abs(G(R)-e*h(R)).max()) <= 1
        d = (J(n, k, lambda r: G(r)+e*h(r))[0]-J(n, k, lambda r: G(r)-e*h(r))[0])/2/e; ex = (wR*R**(k-1)*h(R)).sum().real; fd = max(fd, abs(d-ex)/(wR*R**(k-1)*np.abs(h(R))).sum())
    print('n=%d k=%-4g J[G]/((k/n)A[G]) = %.8f, A[G] error %.1e | %d functions with J < 1000 J[G]: min of ((4) left - right)/J[G] %.2e, min quotient in (3) %.6f | min Re B(a,a)/|a|^2 %.1e | relative error of the first variation %.1e' % (n, k, (JG/(k/n*AG)).real, abs(AG-exact), fin, m4, m3, mb, fd), flush=True)
for n, k in ((5, 2), (3, 1)):
    print('n=%d k=%g: J[(1+eps)G]/J[G] for eps = -.01, 0, .01 with the x-integral cut at 10^2, 10^3, 10^4:' % (n, k), end=' ')
    kap, om, c = setup(n, k); BG = J(n, k, G)[1].real
    for e in (-.01, 0, .01):
        out = []
        for cut in (1e2, 1e3, 1e4):
            t = np.linspace(0, np.log(cut), 4001); x = np.exp(t); w = (x**(kap-1)-x**(k/2-1))/(x+1); f = w*(1+e)**(x+1)*(x+1)**(-n/2)/om*x; out.append(c*BG*(1+e)**2+c*((f[1:]+f[:-1])/2*np.diff(t)).sum())
        print('(%s)' % ', '.join('%.4g' % (o/(J(n, k, G)[0])) for o in out), end=' ')
    print()
# k > n/2: both terms change their character; the inequality (3) must fail
for n, k in ((5, 3), (3, 1.8)):
    kap, om, c = setup(n, k); print('n=%d k=%g: weight w at x=3: %.3f (negative), beta = %.3f (negative)' % (n, k, (3**(kap-1)-3**(k/2-1))/4, (n-2*k)/4))
