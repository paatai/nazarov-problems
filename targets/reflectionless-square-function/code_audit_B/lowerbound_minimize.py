# Curated by Paata Ivanisvili
# Hostile audit B: numerical attack on the lower bound H_kappa(0+) <= C J_kappa(rho) (Theorem 4 + Proposition 5.4, eps -> 0) in R^3.
# rho = sum m_i Gaussians (width w) on a grid; J_kappa = int R^s rho . R^{s'} rho d rho and H_kappa(0+) = int int theta^2 r^{-kappa} dr/r d rho are trilinear in m.
# The ratio J/H is minimized over m >= 0 (own gradient descent in log m).  Expected: bounded below for kappa < kappa_c = 2(2-s), decreasing like kappa_c-kappa, with planar minimizers near kappa_c.
import numpy as np
from scipy.special import hyp1f1, gamma, ndtr
from scipy.optimize import minimize
rng = np.random.default_rng(5); w = 0.55
g1 = np.arange(5)-2.0; P = np.array([[x, y, z] for x in g1 for y in g1 for z in (-1.0, 0.0, 1.0)]); n = len(P)
hx, hw = np.polynomial.hermite_e.hermegauss(5); hw = hw/hw.sum(); Uq = np.array([[a, b, c] for a in hx for b in hx for c in hx])*w; Wq = np.array([a*b*c for a in hw for b in hw for c in hw])
X = P[:, None]+Uq[None]                                                             # quadrature points of the i-th Gaussian
def Kw(v, s):                                                                        # K_s * Gaussian(w), as a vector field: grad of (1-s)^{-1}|.|^{1-s} * G
    p = s-1; r2 = (v**2).sum(-1); C = (2*w*w)**(-p/2)*gamma((3-p)/2)/gamma(1.5); return (C/(3*w*w)*hyp1f1(p/2+1, 2.5, -r2/(2*w*w)))[..., None]*v
def ballprob(D, r):                                                                  # P(|P_j + w g - x| < r), D = |x-P_j|
    D = np.maximum(D, 1e-9); a, b = (r-D)/w, (r+D)/w; ph = lambda t: np.exp(-t*t/2)/np.sqrt(2*np.pi); return ndtr(a)-ndtr(-b)-w/D*(ph(a)-ph(b))
V = X[:, :, None]-P[None, None]; Dq = np.sqrt((V**2).sum(-1)); rr = np.geomspace(.02, 400, 150); dl = np.log(rr[1]/rr[0]); B = np.stack([np.maximum(ballprob(Dq, r), 0) for r in rr], -1)   # i,q,j,r
def tensors(s, ka):
    A, Bk = Kw(V, s), Kw(V, s+ka); J = np.einsum('q,iqjc,iqkc->ijk', Wq, A, Bk, optimize=True)
    H = np.zeros((n, n, n)); wt = rr**(-2*s-ka)*dl
    for i in range(n): M = (B[i]*np.sqrt(Wq)[:, None, None]).transpose(1, 0, 2).reshape(n, -1); H[i] = (M*np.tile(wt, len(Wq))[None])@M.T
    return J, H
def attack(s, ka, starts):
    J, H = tensors(s, ka)
    def f(u):
        m = np.exp(u-u.max()); Jm, Hm = np.einsum('ijk,j,k->i', J, m, m), np.einsum('ijk,j,k->i', H, m, m); a, b = m@Jm, m@Hm
        gJ = Jm+np.einsum('ijk,i,k->j', J, m, m)+np.einsum('ijk,i,j->k', J, m, m); gH = Hm+np.einsum('ijk,i,k->j', H, m, m)+np.einsum('ijk,i,j->k', H, m, m)
        q = a/b; return np.log(max(q, 1e-300)) if q > 0 else 50*q-700, (gJ/a-gH/b)*m
    best = None
    for u0 in starts:
        r = minimize(f, u0, jac=True, method='L-BFGS-B', bounds=[(-14, 3)]*n, options=dict(maxiter=400))
        if best is None or r.fun < best.fun: best = r
    m = np.exp(best.x-best.x.max()); m /= m.sum(); c = m@P; ev = np.linalg.eigvalsh((P-c).T@((P-c)*m[:, None])+0); return np.exp(best.fun), ev, np.exp(f(np.zeros(n))[0])
sheet = np.where(np.abs(P[:, 2]) < .1, 0., -9.); line = np.where((np.abs(P[:, 2]) < .1)&(np.abs(P[:, 1]) < .1), 0., -9.)
starts = [np.zeros(n), sheet, line]+[rng.normal(size=n)*1.5 for _ in range(3)]
for s in (1.2, 1.3, 1.6):
    kc = 2*(2-s)
    for ka in [.02, .3*kc, .6*kc, .85*kc, .95*kc]:
        q, ev, q0 = attack(s, ka, starts); print(f"s={s} kappa={ka:.3f} (kappa_c={kc:.1f}): min J/H = {q:.4f}  uniform cloud {q0:.4f}  variances of the minimizer {np.round(ev, 3)}", flush=True)
