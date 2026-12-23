"""Curated by Paata Ivanisvili
Statement 2.1 for bodies in R^3 without rotational symmetry (evidence only).
log rho = a = eps * sum_l sum_j c_lj P_l(<x, w_lj>), l = 4, 6, 8 (P_l Legendre polynomials, random or prescribed w_lj): harmonics of degree l.
h by the fixed point iteration u -> normalize(v/<u,v> + grad a(u)) (the normal at rho(u)u is parallel to u - grad a(u)).
Prediction of second order: D(IK)/D(K) = sum w_l mu_l^2 |a_l|^2 / sum w_l |a_l|^2,  w_l = (3/2)(l(l+1)-6), mu_4 = 3/4, mu_6 = -15/24, mu_8 = 105/192."""
import numpy as np
from numpy.polynomial import legendre as Lg
rng = np.random.default_rng(11)
X, WX = Lg.leggauss(40); PH = (np.arange(80)+0.5)*2*np.pi/80
V = np.array([[np.sqrt(1-x*x)*np.cos(p), np.sqrt(1-x*x)*np.sin(p), x] for x in X for p in PH]); W = np.repeat(WX, 80)/160
T = (np.arange(96)+0.5)*2*np.pi/96
def make(terms, eps):
    pol = {l: Lg.Legendre.basis(l) for l, _, _ in terms}; dpol = {l: p.deriv() for l, p in pol.items()}
    def a(x): return eps*sum(c*pol[l](x@w) for l, c, w in terms)
    def g(x):
        r = np.zeros_like(x)
        for l, c, w in terms: s = x@w; r += eps*c*dpol[l](s)[..., None]*(w-s[..., None]*x)
        return r
    return a, g
def frame(u):
    e = np.where(np.abs(u[:, :1]) < 0.7, np.array([[1.0, 0, 0]]), np.array([[0, 1.0, 0]])); p = np.cross(u, e); p /= np.linalg.norm(p, axis=1)[:, None]
    return p, np.cross(u, p)
def section(a, g):
    def both(u):
        p, q = frame(u); x = np.cos(T)[None, :, None]*p[:, None, :]+np.sin(T)[None, :, None]*q[:, None, :]
        f = np.exp(2*a(x)); gf = 2*f[..., None]*g(x); R = f.mean(1); dR = -(x*np.einsum('ijk,ik->ij', gf, u)[..., None]).mean(1)
        return np.log(R), dR/R[:, None]
    return (lambda u: both(u)[0]), (lambda u: both(u)[1])
def D(a, g):
    u = V.copy()
    for _ in range(60):
        n = V/np.sum(u*V, 1)[:, None]+g(u); n /= np.linalg.norm(n, axis=1)[:, None]; d = np.abs(n-u).max(); u = n
        if d < 1e-13: break
    b = a(u)+np.log(np.sum(u*V, 1)); return -np.log(W@np.exp(3*a(V)))-np.log(W@np.exp(-3*b))
def norms(terms):
    r = {}
    for l in {t[0] for t in terms}: f = sum(c*Lg.Legendre.basis(l)(V@w) for k, c, w in terms if k == l); r[l] = W@(f*f)
    return r
mu = {4: 3/4, 6: -15/24, 8: 105/192}; wl = lambda l: 1.5*(l*(l+1)-6)
E = np.eye(3); cases = {"x^4+y^4+z^4": [(4, 1.0, E[i]) for i in range(3)]}
for k in range(4):
    t = []
    for l in ((4,), (4, 6), (6, 8), (4, 6, 8))[k]:
        for _ in range(4): w = rng.normal(size=3); t.append((l, rng.normal()*4/l, w/np.linalg.norm(w)))
    cases[f"random harmonics of degrees {((4,), (4, 6), (6, 8), (4, 6, 8))[k]}"] = t
for name, t in cases.items():
    N = norms(t); pred = sum(wl(l)*mu[l]**2*v for l, v in N.items())/sum(wl(l)*v for l, v in N.items()); out = []
    for e in (0.01, -0.01, 0.003, -0.003): a, g = make(t, e/np.sqrt(sum(N.values()))/4); out.append(D(*section(a, g))/D(a, g))
    print(f"{name:42s} predicted limit {pred:.5f};  D(IK)/D(K) = " + " ".join(f"{o:.5f}" for o in out), flush=True)
