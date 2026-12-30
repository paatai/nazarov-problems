# Curated by Paata Ivanisvili
# (i) the conditional density of (X v Y, Y v Z) given X used in Section 4.5 integrates to 1;
# (ii) near a (rotated) cube, product bumps of width eps: I_1/eps grows like log(1/eps), E|log r|/eps stays bounded.
# usage: python3 test_near_cube_information.py [samples, default 1000000] [smallest eps index 1..5, default 3]
import sys
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.interpolate import RectBivariateSpline
from sph import Sph
n = int(sys.argv[1]) if len(sys.argv) > 1 else 1000000
last = int(sys.argv[2]) if len(sys.argv) > 2 else 3
lg = lambda x: np.log(np.maximum(x, 1e-300)); rng = np.random.default_rng(0)
q, _ = np.linalg.qr(np.array([[1., .4, .3], [.2, 1., -.5], [-.3, .6, 1.]]))

def dens(eps, c0=0.):
    def fun(x):
        y = np.tensordot(q.T, x, 1); f = c0*np.ones(x.shape[1:])
        for i in range(3):
            a, b = [j for j in range(3) if j != i]; m = y[i]**2+1e-9
            f = f+np.exp(-np.minimum((y[a]**2+y[b]**2)/m/(2*eps**2), 600))*(np.abs(y[i]) > .05)/np.maximum(np.abs(y[i]), .05)**4
        return f
    return fun

def setup(fun, L):
    S = Sph(L, Nt=int(1.8*L), Np=2*int(1.7*L)); f = fun(S.vec); s = S.av(f); f = f/s
    F = lambda x: fun(np.moveaxis(x, -1, 0).reshape(3, -1)[:, :, None])[:, 0].reshape(x.shape[:-1])/s
    k = np.pi*S.val(S.C(f)); g = np.pi**2*S.det(S.C(f)); h = np.pi*S.val(S.C(g)); return S, F, f, k, g, h

def interp(S, F):
    th = S.th[::-1]; p = 8; hf = S.Np//2
    ext = lambda G: np.concatenate([G[:, -p:], G, G[:, :p]], 1)
    top = np.roll(F[::-1], hf, axis=1)[:p][::-1]; bot = np.roll(F[::-1], hf, axis=1)[-p:][::-1]
    G = np.concatenate([ext(top), ext(F[::-1]), ext(bot)], 0); tt = np.concatenate([-th[:p][::-1], th, 2*np.pi-th[-p:][::-1]])
    ph = np.concatenate([S.ph[-p:]-2*np.pi, S.ph, S.ph[:p]+2*np.pi]); sp = RectBivariateSpline(tt, ph, G)
    return lambda v: sp.ev(np.arccos(np.clip(v[..., 2], -1, 1)), np.arctan2(v[..., 1], v[..., 0]) % (2*np.pi))

S, F, f, k, g, h = setup(dens(.45, .05), 50); ik, ih = interp(S, k), interp(S, h)

def gam(c, Y, m):
    """gamma(c;Y): integral of f(y)|Y x y|^2 over the great circle orthogonal to c"""
    t = 2*np.pi*np.arange(m)/m; u = np.cross(c, Y)
    y = np.cos(t)[:, None]*Y[..., None, :]+np.sin(t)[:, None]*u[..., None, :]
    return (F(y)*np.sin(t)**2).sum(-1)*2*np.pi/m

for _ in range(2):
    X = rng.normal(size=3); X /= np.linalg.norm(X); a = np.array([1., 0, 0]) if abs(X[0]) < .8 else np.array([0, 1., 0])
    e1 = np.cross(X, a); e1 /= np.linalg.norm(e1); e2 = np.cross(X, e1); nc = 48; tc = 2*np.pi*(np.arange(nc)+.5)/nc
    C = np.cos(tc)[:, None]*e1+np.sin(tc)[:, None]*e2; hX = ih(X[None])[0]
    m1 = (ik(C)*gam(C, np.broadcast_to(X, C.shape), 400)).sum()*2*np.pi/nc/(2*hX); xg, wg = leggauss(40); tot = 0
    for sgn in (1, -1):
        c = (xg+1)/2; pa = 2*np.pi*np.arange(80)/80
        A = sgn*c[:, None, None]*X+np.sqrt(1-c**2)[:, None, None]*(np.cos(pa)[:, None]*e1+np.sin(pa)[:, None]*e2)
        wA = np.repeat(wg[:, None]/2, 80, 1)*2*np.pi/80
        for ic in range(nc):
            w = np.cross(A, C[ic]); s = np.linalg.norm(w, axis=-1); Y = w/s[..., None]; XY = np.linalg.norm(np.cross(X, Y), axis=-1)
            tot += np.sum(wA*.5*F(Y)*np.abs(A @ X)*gam(A, Y, 100)*XY/s)*2*np.pi/nc
    print('X fixed: mass of p(c|X) = %.5f ; mass of p(c,a|X) = %.5f' % (m1, tot/(2*hX)), flush=True)

for eps, L in ((.35, 60), (.25, 60), (.18, 90), (.13, 120), (.1, 150))[:last]:
    S, F, f, k, g, h = setup(dens(eps), L); Z = S.av(f*h); t1 = S.av(f*h/Z*lg(f*h))-S.av(g*k/Z*lg(g*k)); V = []; W = 1.
    for r in range(3):
        i = rng.integers(0, 3, size=n); xi = rng.normal(size=(n, 2))*eps; y = np.zeros((n, 3)); o = np.array([[1, 2], [0, 2], [0, 1]])[i]
        y[np.arange(n), i] = 1; y[np.arange(n), o[:, 0]] = xi[:, 0]; y[np.arange(n), o[:, 1]] = xi[:, 1]
        nn = np.linalg.norm(y, axis=1); V.append(y/nn[:, None]); W = W*nn
    D = np.abs(np.einsum('ij,ij->i', V[0], np.cross(V[1], V[2]))); W = W*D
    lr = lg(D)-sum(lg(np.linalg.norm(np.cross(a, b), axis=1)) for a, b in ((V[0], V[1]), (V[1], V[2]), (V[2], V[0])))
    El = np.sum(W*lr)/W.sum(); Ea = np.sum(W*np.abs(lr))/W.sum(); I1 = t1-El
    print('eps %.2f  I1/eps %.3f  I1/(eps log(1/eps)) %.3f  E log r %.4f  E|log r|/eps %.3f' % (eps, I1/eps, I1/eps/np.log(1/eps), El, Ea/eps), flush=True)
