# Curated by Paata Ivanisvili
# End-to-end check of Theorem 4 (a)+(b), d=3, rho=(1-|y|^2)_+ :
#   LHS = int R^s rho . R^{s'} rho d rho   (1-D quadrature with explicit radial potentials)
#   RHS = int_x rho(x) sum_l int beta_l(xi) |M_l(xi;x)|^2 dxi dx
import numpy as np
from scipy.integrate import quad
from scipy.special import loggamma, gamma, eval_legendre

d = 3
def u(r, s):
    rho_t = lambda t: (1-t*t)*t
    f0 = lambda t: rho_t(t)*((r+t)**(3-s)-abs(r-t)**(3-s))
    I = quad(f0, 0, r, epsabs=1e-13, epsrel=1e-12, limit=200)[0]+quad(f0, r, 1, epsabs=1e-13, epsrel=1e-12, limit=200)[0]
    # I'(r) = (3-s) int rho t [(r+t)^{2-s} - sgn(r-t)|r-t|^{2-s}] dt ; singular part by weight
    f1 = lambda t: rho_t(t)*(r+t)**(2-s)
    A = quad(f1, 0, 1, epsabs=1e-13, epsrel=1e-12, limit=200)[0]
    B1 = quad(rho_t, 0, r, weight='alg', wvar=(0, 2-s), epsabs=1e-13, epsrel=1e-12)[0]   # (r-t)^{2-s}
    B2 = quad(rho_t, r, 1, weight='alg', wvar=(2-s, 0), epsabs=1e-13, epsrel=1e-12)[0]   # (t-r)^{2-s}
    Ip = (3-s)*(A-B1+B2)
    W1 = (2*np.pi/(3-s))*(-I/r**2+Ip/r)
    return W1/(1-s)

def LHS(s, sp):
    f = lambda r: u(r, s)*u(r, sp)*(1-r*r)*4*np.pi*r*r
    return quad(f, 1e-6, 1-1e-9, epsabs=1e-9, epsrel=1e-8, limit=100)[0]

def beta(l, xi, s, kap):
    sig = s+kap/2; sp = s+kap
    I = 1j
    logk = loggamma((l+sig+I*xi)/2)+loggamma((l-1+kap/2-I*xi)/2)-loggamma((l+d-sig-I*xi)/2)-loggamma((l+d+1-kap/2+I*xi)/2)
    k = np.exp(logk)
    c = np.pi**(d/2-1)*gamma((d+1-sp)/2)/(2*(sp-1)*gamma((sp-1)/2))
    return c*xi*k.imag

xc, wc = np.polynomial.legendre.leggauss(400)
def Q(a, s, kap, L, xi, wxi):
    sig = s+kap/2
    R = -a*xc+np.sqrt(1-a*a+a*a*xc*xc)
    z = 3-sig-1j*xi[:, None]
    lR = np.log(R)[None, :]
    inner = (1-a*a)*np.exp(z*lR)/z-2*a*xc[None, :]*np.exp((z+1)*lR)/(z+1)-np.exp((z+2)*lR)/(z+2)
    out = []
    for l in range(L+1):
        Y = np.sqrt((2*l+1)/(4*np.pi))*eval_legendre(l, xc)
        M = 2*np.pi*(inner*(Y*wc)[None, :]).sum(axis=1)
        out.append(2*np.sum(wxi*beta(l, xi, s, kap)*abs(M)**2))
    return np.array(out)

def RHS(s, kap, L, X):
    # xi in (0,X): Gauss-Legendre on dyadic pieces; beta even
    pieces = [0, 0.5, 1, 2, 4, 8, 16, 32, 64, 128, 256, 512]
    pieces = [p for p in pieces if p <= X]
    x0, w0 = np.polynomial.legendre.leggauss(40)
    xi = np.concatenate([(b-a)/2*x0+(a+b)/2 for a, b in zip(pieces[:-1], pieces[1:])])
    wx = np.concatenate([(b-a)/2*w0 for a, b in zip(pieces[:-1], pieces[1:])])
    xa, wa = np.polynomial.legendre.leggauss(24)
    aa = (xa+1)/2; wa = wa/2
    tot = np.zeros(L+1); mn = 1e9
    for a, w in zip(aa, wa):
        q = Q(a, s, kap, L, xi, wx)
        mn = min(mn, q.min())
        tot += w*4*np.pi*a*a*(1-a*a)*q
    return tot, mn

for (s, kap) in [(1.2, 1.3), (1.3, 0.5), (1.5, 1.2), (1.25, 1.4)]:
    L_ = LHS(s, s+kap)
    for (L, X) in [(20, 64), (40, 128)]:
        t, mn = RHS(s, kap, L, X)
        print('s=%.2f kappa=%.2f  LHS=%.8f  RHS(L=%d,X=%d)=%.8f  ratio=%.7f  min Q_l=%.2e' % (s, kap, L_, L, X, t.sum(), t.sum()/L_, mn))
