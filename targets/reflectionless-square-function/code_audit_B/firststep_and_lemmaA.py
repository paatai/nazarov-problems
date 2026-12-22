# Curated by Paata Ivanisvili
# Hostile audit B: (I) estimate (4.3): |J_kappa(nu_eps)-J^0| <= C eps^{-kappa} int Phi(r) omega_kappa(r/eps) dr/r, for eps over five decades and multi-scale measures in R^3
# (nu = sums of Gaussians of width w, mollifier = Gaussian of width eps, so everything is explicit); (II) the algebra of Lemma A (7B.1): identity, signs, and q_t(0) <= iint k_t dT dT.
import numpy as np
from scipy.special import hyp1f1, gamma, ndtr
from scipy.interpolate import CubicSpline
rng = np.random.default_rng(8); hx, hw = np.polynomial.hermite_e.hermegauss(5); hw = hw/hw.sum()
Uq = np.array([[a, b, c] for a in hx for b in hx for c in hx]); Wq = np.array([a*b*c for a in hw for b in hw for c in hw]); G = np.linspace(0, np.log(1+1e13), 200001)
class Pot:                                                                            # K_s * Gaussian(W)
    def __init__(o, s): o.s, o.p = s, s-1; x = np.expm1(G); o.t = CubicSpline(G, np.where(x < 600, hyp1f1(o.p/2+1, 2.5, -np.minimum(x, 600)), gamma(2.5)/gamma(1.5-o.p/2)*np.maximum(x, 1)**(-o.p/2-1)*(1+(o.p/2+1)*(o.p/2-.5)/np.maximum(x, 1))))
    def __call__(o, X, P, m, W):
        out = np.zeros_like(X); C = (2*W*W)**(-o.p/2)*gamma((3-o.p)/2)/gamma(1.5)/(3*W*W)
        for k in range(0, len(X), 4000): V = X[k:k+4000, None]-P[None]; out[k:k+4000] = np.einsum('ij,ijc->ic', C*o.t(np.log1p((V**2).sum(-1)/(2*W*W)))*m[None], V)
        return out
def ballmass(X, P, m, w, r):
    D = np.maximum(np.sqrt(((X[:, None]-P[None])**2).sum(-1)), 1e-12); a, b = (r-D)/w, (r+D)/w; ph = lambda t: np.exp(-t*t/2)/np.sqrt(2*np.pi); return (np.maximum(ndtr(a)-ndtr(-b)-w/D*(ph(a)-ph(b)), 0)*m[None]).sum(1)
def test(name, P, m, w, s, ka):
    k1, sp = Pot(s), Pot(s+ka); lam = (2-1.75)/8; ak = 1+ka/2-2*lam; X = (P[:, None]+w*Uq[None]).reshape(-1, 3); WX = (m[:, None]*Wq[None]).ravel(); Rs = k1(X, P, m, w)
    rr = np.geomspace(1e-3*w, 1e5, 130); dl = np.log(rr[1]/rr[0]); th = np.array([ballmass(X, P, m, w, r)/r**s for r in rr]); Phi = (th**2*WX[None]).sum(1); out = []
    for e in np.geomspace(3e-2*w, 3e3, 11):
        We = np.sqrt(w*w+e*e); Y = (P[:, None]+We*Uq[None]).reshape(-1, 3); J = (WX*(k1(Y, P, m, We)*sp(Y, P, m, We)).sum(1)).sum(); J0 = (WX*(Rs*sp(X, P, m, np.sqrt(w*w+2*e*e))).sum(1)).sum()
        t = rr/e; om = np.where(t <= 1, t, t**(-ak)); out.append((J-J0)/(e**(-ka)*(Phi*om).sum()*dl))
    print(f"  {name:22s} s={s} kappa={ka}: (J(nu_eps)-J0)/bound for eps/w from 0.03 to 3e3/w: max |.| = {np.abs(out).max():.3f}; values {np.round(out, 3)}", flush=True)
def cantor(levels, ratio): 
    p = np.zeros((1, 3)); L = 1.0
    for _ in range(levels): p = np.concatenate([p+L*np.array(v) for v in ([0, 0, 0], [1, 0, 0], [.4, .9, 0], [.3, .3, .8])]); L *= ratio
    return p
a = np.arange(12)*1.0; sheet = np.array([[x, y, 0] for x in a for y in a]); C4 = cantor(4, .12)
print("(I) estimate (4.3)")
for s, ka in [(1.2, 1.3), (1.2, .05), (1.32, 1.34), (1.6, .7)]:
    test("sheet 12x12", sheet, np.ones(144)/144, .6, s, ka); test("Cantor set, 4 levels", C4, np.ones(256)/256, .12**3*.4, s, ka); test("random masses", rng.normal(size=(150, 3))*np.exp(rng.uniform(-4, 1, (150, 1))), rng.random(150)**3, .02, s, ka)
print("(II) Lemma A")
chi = lambda v2, t: np.exp(-v2/(4*t))/(4*np.pi*t); w1 = w2 = 0; mx = -9e9
for _ in range(400):
    n = 40; P = rng.normal(size=(n, 3))*np.exp(rng.uniform(-1, 1)); m = rng.random(n)**2; t = np.exp(rng.uniform(-3, 2)); D2 = ((P[:, None]-P[None])**2).sum(-1); K1, K2 = chi(D2, t), chi(D2, 2*t); X1, X2 = K1@m, K2@m
    q = np.array([m@(K1[i][:, None]*(K1-K2[i][None, :]))@m for i in range(n)]); lhs = m@X1**2-m@X2**2; w1 = max(w1, abs(lhs-(2*m@q-m@(X1-X2)**2))/abs(lhs))
    O = np.linalg.qr(rng.normal(size=(3, 3)))[0]; Y = P@O; c = np.exp(rng.uniform(-3, 2)); yy, y3 = Y[:, 0]**2+Y[:, 1]**2, Y[:, 2]**2; i0 = m@(chi(yy+y3, t)[:, None]*(chi(D2, t)-chi(yy+y3, 2*t)[None]))@m   # centre 0, L = {y3=0}
    A = c*(m*chi(yy+y3, t)*(np.exp(-y3/(4*t))-1)).sum(); B = c*(m*np.exp(-yy/(8*t))/(8*np.pi*t)*(np.exp(-y3/(4*t))-np.exp(-y3/(8*t)))).sum(); mx = max(mx, A, B); TT = i0-A-B; w2 = max(w2, (i0-TT)/abs(TT))
print(f"  P(t)-P(2t) = 2 int q_t - int (X_t-X_2t)^2: rel. error {w1:.1e}; both linear terms <= 0: max {mx:.1e}; q_t(0) <= iint k_t dT dT: max of (q-kTT)/|kTT| = {w2:.1e}")
h = .02; g = np.arange(-9, 9, h); gx, gy = np.meshgrid(g, g); y = np.array([.4, -.7, .9]); z = np.array([-.5, .3, 1.1]); t = .8                                                   # the two plane integrals by quadrature
f1 = (chi((y**2).sum(), t)*(chi((gx-y[0])**2+(gy-y[1])**2+y[2]**2, t)-chi(gx**2+gy**2, 2*t))).sum()*h*h; e1 = chi((y**2).sum(), t)*(np.exp(-y[2]**2/(4*t))-1)
f2 = (chi(gx**2+gy**2, t)*(chi((gx-z[0])**2+(gy-z[1])**2+z[2]**2, t)-chi((z**2).sum(), 2*t))).sum()*h*h; e2 = np.exp(-(z[0]**2+z[1]**2)/(8*t))/(8*np.pi*t)*(np.exp(-z[2]**2/(4*t))-np.exp(-z[2]**2/(8*t)))
print(f"  plane integrals of k_t, quadrature against the formulas: {abs(f1-e1):.1e}, {abs(f2-e2):.1e}")
