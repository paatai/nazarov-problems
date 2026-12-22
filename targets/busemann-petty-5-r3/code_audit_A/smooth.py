# Curated by Paata Ivanisvili
# Audit of constructor_A.md, Section 3: tests on two smooth bodies in isotropic position, gauges (|A1 x|^3+|A2 x|^3)^(1/3) and N4 (floating point).
import numpy as np
from scipy.optimize import minimize
gl, gw = np.polynomial.legendre.leggauss(40); ph = (np.arange(80) + .5)*2*np.pi/80
S = np.array([[np.sqrt(1 - z*z)*np.cos(p), np.sqrt(1 - z*z)*np.sin(p), z] for z in gl for p in ph]); SW = np.repeat(gw/2, 80)/80
B1 = np.diag([1., 1.15, .8]); R = np.linalg.qr(np.random.default_rng(3).normal(size=(3, 3)))[0]; B2 = np.diag([.85, 1., 1.35])@R
def make(T):
    A = [(B@T).T@(B@T) for B in (B1, B2)]
    def N(X): return sum(np.einsum('...i,ij,...j', X, a, X)**1.5 for a in A)**(1/3)
    def G(X):
        q = [np.einsum('...i,ij,...j', X, a, X) for a in A]; n = sum(v**1.5 for v in q)**(1/3)
        return sum((v**.5)[..., None]*(X@a) for v, a in zip(q, A))/(n**2)[..., None]
    return N, G
T = np.eye(3)
for _ in range(30):
    N, G = make(T); r = 1/N(S); M = np.einsum('i,ij,ik->jk', SW*r**5, S, S); M /= np.trace(M)/3; w, U = np.linalg.eigh(M); T = T@U@np.diag(w**.5)@U.T
def test(name, N, G):
    print('---', name)
    rho = 1/N(S); xi = G(S); h = 1/np.linalg.norm(xi, axis=1); cosa = h/rho; t2 = 1/cosa**2 - 1            # at x = rho w: normal xi/|xi|, h = 1/|xi|
    lhs = np.sum(SW*4*rho**4*t2)
    def hess(x, e=1e-5): return np.array([(G(x + e*d) - G(x - e*d))/(2*e) for d in np.eye(3)])
    def curv(x):
        g = G(x); H = hess(x); K = np.zeros((4, 4)); K[:3, :3] = H; K[:3, 3] = g; K[3, :3] = g; return -np.linalg.det(K)/np.dot(g, g)**2
    tot = cone = 0.; cx = 0.
    for u, sw in zip(S, SW):                                      # normals: x(u) by Newton for grad N(x) parallel to u, N(x) = 1
        x = u/N(u)
        for _ in range(60):
            g = G(x); lam = 1/np.dot(x, u); F = np.r_[g - lam*u, N(x) - 1]
            J = np.zeros((3, 3)); J = hess(x) + lam**2*np.outer(u, u); x = x - np.linalg.lstsq(np.vstack([J, g]), F, rcond=None)[0]
            if np.abs(F).max() < 1e-12: break
        hu = np.dot(x, u); f = 1/curv(x); ta = np.dot(x, x)/hu**2 - 1; tot += sw*4*np.linalg.norm(x)*hu*ta*f; cone += sw*f*hu; cx += sw*4*ta/hu**2
    print('3.3: E_w 4 rho^4 t^2 = %.8f, E_u 4|x| h t^2 f = %.8f' % (lhs, tot), ' volume check: %.8f %.8f' % (np.sum(SW*rho**3), cone))
    Y = rho**2; V = np.sum(SW*Y*Y) - np.sum(SW*Y)**2; ks = range(2, 21, 2); nk = []
    C = np.clip(S@S.T, -1, 1); Pm, P = np.ones_like(C), C.copy(); e = {}
    for k in range(2, 21):
        Pm, P = P, ((2*k - 1)*C*P - (k - 1)*Pm)/k
        if k % 2 == 0: e[k] = (2*k + 1)*(SW*Y)@P@(SW*Y)
    lam = {2: -.5}
    for k in range(4, 21, 2): lam[k] = -lam[k - 2]*(k - 1)/k
    gY = sum(k*(k + 1)*e[k] for k in e); gX = sum(k*(k + 1)*lam[k]**2*e[k] for k in e); mix = sum(k*(k + 1)*lam[k]*e[k] for k in e)
    om = rho.max()/rho.min(); eta = (om**3 - 1)/(om**3 + 1)
    print('3.1: ratio %.4f, |Y_2|^2 = %.3e <= eta^2 V = %.3e ; Var from harmonics/direct %.6f ; |grad Y|^2 harmonics/direct %.6f' % (om, e[2], eta**2*V, sum(e.values())/V, gY/lhs))
    print('3.2: |grad X|^2 = %.3e <= (1/16)E<X,Y> + (15/128)|grad Y|^2 + (63/64)|Y_2|^2 = %.3e' % (gX, mix/16 + 15/128*gY + 63/64*e[2]))
test('two ellipsoids, exponent 3', *make(T))
def N4(X): return (np.sum(X**4, axis=-1) + .5*np.sum(X*X, axis=-1)**2)**.25
def G4(X): return (X**3 + .5*np.sum(X*X, axis=-1)[..., None]*X)/(N4(X)**3)[..., None]
test('N^4 = x1^4+x2^4+x3^4+|x|^4/2 (isotropic by symmetry)', N4, G4)
from fractions import Fraction as Fr
for o in (Fr(1285, 1000), Fr(13, 10)):
    q = ((o**3 - 1)/(o**3 + 1))**2; th = Fr(15, 128) + Fr(63, 64)*q/(20 - 14*q); print('Theorem A with ratio %.3f: 4*omega*theta*(3/2) = %.5f < 1: %s' % (o, 6*o*th, 6*o*th < 1))
# C^2|K^o| <= pi^2|K| (D1) against Busemann's inequality C^3|K^o| <= (3 pi^2/4)|K|^2 for solutions, g = C/|K| >= 3/4
print('D1: bound for C^2|K^o|/|K| from Busemann = pi^2 * (3/4)/g :', ['%.4f pi^2' % (.75/g) for g in (.75, .78, .809)])
