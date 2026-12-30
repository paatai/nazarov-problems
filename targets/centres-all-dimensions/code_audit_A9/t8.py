# Curated by Paata Ivanisvili
# A9, Theorem 8: numerical tests (own program).  (1) s and M of the planar bodies K_alpha, maximum of |s|/M; (2) the derivative in (b): F(K_tau)/tau in R^3;
# (3) the perturbation in Step 3 of (a) for the half-disc in R^3; (4) lower bounds for A_3 and bar A_3 by a Fourier family for the boundary of the cap;
# (5) upper bound for A_d from the symmetrisation in Lemma 3.1 with z=0.
import numpy as np
from math import pi, sqrt, sin, cos
from scipy.optimize import minimize, minimize_scalar
q = lambda a: (cos(a) + a/2*sin(a))/(2 + pi - 2*a + 4*sin(a/2)); r = minimize_scalar(lambda a: -q(a), bounds=(0, 1), method='bounded', options=dict(xatol=1e-12)); a0 = r.x; kap = -r.fun; L2 = 4*kap/pi; lam = L2*sqrt(pi/2)
print('(1) alpha_0 = %.6f, kappa = %.6f, bar A_2 = 4 kappa/pi = %.5f, lambda = %.5f' % (a0, kap, L2, lam))
# directions of S^2 : e = z-axis, p = x-axis, f = y-axis ; Gauss-Legendre in z on both halves, trapezoidal rule in phi
gx, gw = np.polynomial.legendre.leggauss(160); z = np.r_[(gx - 1)/2, (gx + 1)/2]; w = np.r_[gw, gw]/4; Nf = 640; f = (np.arange(Nf) + .5)/Nf*2*pi
Z, F = np.meshgrid(z, f, indexing='ij'); U = np.stack([np.sqrt(1 - Z**2)*np.cos(F), np.sqrt(1 - Z**2)*np.sin(F), Z], -1).reshape(-1, 3); W = np.repeat(w, Nf)/Nf      # probability weights
def sM(h): return 3*(W*h*U[:, 2]).sum(), 2*(W*h).sum()       # s.e = 3 int h u_e dsigma ; M = mean width = 2 int h dsigma
def hset(P): return (U @ P.T).max(1)
rho = np.hypot(U[:, 0], U[:, 2]); ang = np.abs(np.arctan2(U[:, 0], U[:, 2]))
def harc(T, tau=0.): return cos(tau)*rho*np.cos(np.maximum(0, ang - T)) + sin(tau)*U[:, 1]      # support function of {cos tau x + sin tau f : x in the arc |angle| <= T}
T = pi/2 - a0; h0 = np.maximum(abs(U[:, 0]), harc(T)); s, M = sM(h0); print('    planar optimal body in R^3: s/M = %.6f' % (s/M))
Tp = (T + pi/2)/2; lim = 1/sqrt(2*pi)*(2*sin(Tp)*sqrt(pi/2) - 2*Tp*lam)/(2*pi)
for tau in (.2, .1, .05, .02):
    h = np.maximum(h0, harc(T, tau)); s1, M1 = sM(h); FF = s1 - L2*M1     # F(K)=E h_K(G)(G_e-lambda) = s.e - bar A_2 M
    print('(2) tau=%.2f: |s|/M = %.5f, F(K_tau)/tau = %.5f (limit of the text %.5f)' % (tau, s1/M1, FF/tau, lim))
H = np.maximum(abs(U[:, 0]), harc(pi/2)); s0 = sM(H)[0]
for tau in (.2, .1, .05):
    h = np.maximum(H, harc(.4, tau)); print('(3) half-disc (s=%.6f), cap |angle|<=.4 lifted by tau=%.2f: s = %.6f, R = 1' % (s0, tau, sM(h)[0]))
def grid(m, k):
    global U, W
    gx, gw = np.polynomial.legendre.leggauss(m); z = np.r_[(gx - 1)/2, (gx + 1)/2]; w = np.r_[gw, gw]/4; f = (np.arange(k) + .5)/k*2*pi; Z, F = np.meshgrid(z, f, indexing='ij')
    U = np.stack([np.sqrt(1 - Z**2)*np.cos(F), np.sqrt(1 - Z**2)*np.sin(F), Z], -1).reshape(-1, 3); W = np.repeat(w, k)/k
grid(40, 96)
ps = (np.arange(192) + .5)/192*2*pi; th = np.arccos(np.clip(U[:, 2], -1, 1)); fi = np.arctan2(U[:, 1], U[:, 0])
def TT(c, x): return pi/2/(1 + np.exp(-sum(ck*np.cos(2*k*x) for k, ck in enumerate(c))))
def body(c): t = TT(c, ps); B = np.c_[np.sin(t)*np.cos(ps), np.sin(t)*np.sin(ps), np.cos(t)]; return np.where(th <= TT(c, fi), 1, np.maximum(hset(B), abs(U[:, 0])))
for nm, ob in (('A_3', lambda c: -sM(body(c))[0]), ('bar A_3', lambda c: -np.divide(*sM(body(c))))):
    best = (9, None)
    for c0 in ([1., .7, .2, 0, 0], [-.2, .7, .2, .1, 0]):
        r = minimize(ob, c0, method='Nelder-Mead', options=dict(maxiter=160, xatol=1e-3, fatol=1e-7)); best = min(best, (r.fun, tuple(r.x)))
    c = best[1]; grid(100, 240); th = np.arccos(np.clip(U[:, 2], -1, 1)); fi = np.arctan2(U[:, 1], U[:, 0]); best = (ob(c), c); grid(40, 96); th = np.arccos(np.clip(U[:, 2], -1, 1)); fi = np.arctan2(U[:, 1], U[:, 0]); print('(4) %s >= %.5f (floating point); angle of the cap: %.3f towards p, %.3f towards f' % (nm, -best[0], TT(c, 0.), TT(c, pi/2)), flush=True)
from scipy.integrate import quad
for d in (2, 3, 4, 5, 10, 50):
    cd = 1/quad(lambda x: sin(x)**(d - 2), 0, pi)[0]; g = lambda a: cd*(quad(lambda x: cos(x)*sin(x)**(d - 2), 0, a)[0] + cos(a)*quad(lambda x: sin(x)**(d - 2), a, a + pi/2)[0]); r = minimize_scalar(lambda a: -g(a), bounds=(0, pi/2), method='bounded'); 
    from math import lgamma, exp
    sg = .5 + .5*exp(2*lgamma(d/2) - lgamma((d - 1)/2) - lgamma((d + 1)/2)); print('(5) d=%d: max_alpha s(conv(C_alpha,0)).e = %.5f at alpha=%.3f; sigma_d = %.5f' % (d, -r.fun, r.x, sg))
