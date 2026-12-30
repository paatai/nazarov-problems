# Curated by Paata Ivanisvili
# Own tests: Corollary 1.3, Theorem 1.1, superharmonicity (Theorem 1.2), Lemma 2.4; n=1, R = polynomial * Gaussian
import numpy as np
from math import factorial, pi, log, sqrt
rng = np.random.default_rng(2)
x, wx = np.polynomial.hermite_e.hermegauss(160); wx = wx/wx.sum()
D = 6; He = np.array([np.polynomial.hermite_e.hermeval(x, np.eye(D)[k])/sqrt(factorial(k)) for k in range(D)])
th = (np.arange(720)+.5)/720*pi-pi/2
def ent(p2): return np.where(p2 > 0, p2*np.log(np.maximum(p2, 1e-300)), 0)
def h(c, t): return (ent(np.abs((c*np.exp(-1j*np.outer(t, np.arange(D)))) @ He)**2)*wx).sum(1)
w1 = w2 = 9
for it in range(3000):
    c = (rng.normal(size=D)+1j*rng.normal(size=D)*rng.choice([0, 1]))*10.**rng.uniform(-3, 0, D); c = c*np.exp(1j*rng.random()); c /= np.linalg.norm(c)
    nu = (np.arange(D)*np.abs(c)**2).sum(); H = h(c, th); h0 = h(c, np.array([0.]))[0]
    om = sum(np.conj(c[k])*c[k+2]*sqrt((k+1)*(k+2)) for k in range(D-2)); K = (2*nu+1-2*om.real)/4
    for r in (-.9, -.5, 0, .5, .9):
        P = (1-r*r)/(1-2*r*np.cos(2*th)+r*r)/720
        w1 = min(w1, (1-r)*nu+(H*P).sum()-h0)                      # Corollary 1.3
        s = (1-r)/(1+r); S = .5*np.log(2*pi*(1+np.tan(th)**2))+nu+.5+(np.exp(-2j*th)*om).real-H
        S0 = .5*log(2*pi)+nu+.5+om.real-h0; a = (S*P).sum()
        w2 = min(w2, S0+log(1+4*s*K)-a)                            # Theorem 1.1
print("smallest reserve: Corollary 1.3 %.2e, Theorem 1.1 %.2e" % (w1, w2))
yg = np.linspace(-14, 14, 561); e, we = np.polynomial.hermite_e.hermegauss(60); we = we/we.sum()
def V(z, Z, c):
    q = Z/(1+z); cc = (1-z)/(1+z); out = 0
    for k in range(len(c)): out = out+c[k]/sqrt(factorial(k))*sum(factorial(k)/factorial(k-2*j)/factorial(j)*q**(k-2*j)*(-cc/2)**j for j in range(k//2+1))
    return (2*pi)**-.25*(1+z)**-.5*np.exp(-Z**2/4/(1+z))*out
def Lam(z, c, K):
    s = z.real; Z = yg[:, None]+1j*sqrt(s)*e[None]; p = np.abs(V(z, Z, c))**2
    return 2*s*K-(ent(p)*we).sum()*(yg[1]-yg[0])
b1 = b2 = b3 = 9
for it in range(40):
    c = (rng.normal(size=4)+1j*rng.normal(size=4)); c /= np.linalg.norm(c); nu = (np.arange(4)*np.abs(c)**2).sum()
    om = sum(np.conj(c[k])*c[k+2]*sqrt((k+1)*(k+2)) for k in range(2)); K = (2*nu+1-2*om.real)/4
    z0 = complex(rng.uniform(.3, 2), rng.uniform(-1, 1)); r = .5*z0.real*rng.random()+.05
    mean = np.mean([Lam(z0+r*np.exp(2j*pi*k/12), c, K) for k in range(12)]); b1 = min(b1, Lam(z0, c, K)-mean)
    s = rng.uniform(.05, 1.5); S0 = -(ent(np.abs(V(0, yg+0j, c))**2)).sum()*(yg[1]-yg[0]); b2 = min(b2, S0+log(1+4*s*K)-Lam(complex(s), c, K))
print("smallest reserve: Lambda(z0)-mean over a circle %.2e (>=0), Lemma 2.4 %.2e (>=0)" % (b1, b2))
v = 1.; g = np.array([1.]); print("Gaussian: Lambda-(S_0+log(1+s)) =", [round(float(Lam(complex(s), g, .25)-(.5*log(2*pi*np.e)+log(1+s))), 10) for s in (.3, 1., 2.)])
