# Curated by Paata Ivanisvili
# Tests of the finite system of Section 5 (exact discrete Gaussians, three fluxes) and of Theorem 2.  No proof uses them.
# usage: python3 finite_system.py
import numpy as np
from scipy.optimize import brentq, fsolve, linprog
from scipy.linalg import null_space
rng = np.random.default_rng(3)

class Sys:
    def __init__(s, de, rm, um, Tm, nodes_per_unit, Nmax):
        s.de = de; s.eps = 1/nodes_per_unit
        s.X = (np.arange(-Nmax*nodes_per_unit, Nmax*nodes_per_unit)+.5)*s.eps
        s.j = rm*um; s.P = rm*(um**2+Tm); s.E = rm*um*(um**2+(3+de)*Tm); s.a = s.P/s.j; s.Th = s.a**2/2
        s.us = (3+de)*s.a/(2*(2+de)); s.up = 2*s.us-um; s.rp = s.j/s.up; s.Tp = s.up*(s.a-s.up); s.m = (rm, um, Tm)
    def p(s, w, T):
        e = -(s.X-w)**2/(2*T); e = np.exp(e-e.max()); return e/(e.sum()*s.eps)
    def w(s, u, T):
        f = lambda w: (s.X*s.p(w, T)).sum()*s.eps-u
        return brentq(f, -1, s.a+2, xtol=1e-13)
    def g(s, u, T): return s.p(s.w(u, T), T)
    def V(s, u, T): return ((s.X-u)**2*s.g(u, T)).sum()*s.eps
    def mom(s, F, G):
        r = F.sum()*s.eps; u = s.j/r; e = (((s.X-u)**2*F+G).sum()*s.eps)/r
        h = lambda T: s.V(u, T)+s.de*T-e
        T = brentq(h, 1e-4*s.eps**2, s.Th, xtol=1e-13)
        return r, u, T, e
    def rest(s, guess):
        def f(z):
            r, u, T = z; g = s.g(u, T)
            return [r*u-s.j, r*(s.X**2*g).sum()*s.eps-s.P, r*(s.X*(s.X**2+s.de*T)*g).sum()*s.eps-s.E]
        z = fsolve(f, guess, xtol=1e-13); return z, np.abs(f(z)).max()

print("A. rest points of the discrete system (Lemma 7.1); de = 2")
for Mach in (1.2, 3., 8.):
    um = Mach*np.sqrt(5/3)
    for npu, Nm in ((2, 30), (4, 40)):
        S = Sys(2., 1., um, 1., npu, Nm)
        zm, em = S.rest(S.m); zp, ep = S.rest((S.rp, S.up, S.Tp))
        # scan: number of solutions of the energy equation along the curve given by the first two fluxes
        us = np.linspace(.02*S.a, .999*S.a, 1200); vals = []
        for u in us:
            r = S.j/u; vv = S.P/r-u*u                      # required longitudinal variance
            lo, hi = S.V(u, 1e-3*S.eps**2), S.V(u, S.Th)
            if not lo < vv < hi: vals.append(np.nan); continue
            T = brentq(lambda T: S.V(u, T)-vv, 1e-3*S.eps**2, S.Th); g = S.g(u, T)
            vals.append(r*(S.X*(S.X**2+S.de*T)*g).sum()*S.eps-S.E)
        v = np.array(vals); ok = ~np.isnan(v); ch = int((np.sign(v[ok][1:]) != np.sign(v[ok][:-1])).sum())
        print(f" Mach {Mach}: eps={S.eps}, (rho,u,T)-: {zm.round(5)} err {em:.1e}, +: {zp.round(5)} exact ({S.rp:.5f},{S.up:.5f},{S.Tp:.5f}), sign changes of the energy defect on the curve: {ch}, points without T: {(~ok).sum()}")

print("B. polytope K_N: random points, T[F,G] in (0,Theta) (Lemma 5.3), D >= 0, entropy inequality (4.5), smallest margin")
S = Sys(2., 1., 3*np.sqrt(5/3), 1., 2, 20); n = len(S.X); worst = [9, 9, 9, 0]
A = np.r_[[np.r_[S.X, 0*S.X]*S.eps], [np.r_[S.X**2, 0*S.X]*S.eps], [np.r_[S.X**3, S.X]*S.eps]]; b = np.array([S.j, S.P, S.E])
# variables: F, G with 0<=G<=de*Th*F
Aub = np.c_[-S.de*S.Th*np.eye(n), np.eye(n)]; pts = []
for t in range(400):
    c = rng.normal(size=2*n)*np.exp(rng.normal(size=2*n)*2)
    c[:n] = np.abs(c[:n]) if t % 2 else c[:n]
    r = linprog(c, A_ub=Aub, b_ub=np.zeros(n), A_eq=A, b_eq=b, bounds=[(0, None)]*(2*n), method='highs')
    if r.status == 0: pts.append(r.x)
pts = np.array(pts); print(" vertices found:", len(pts))
def Dfun(F, G):
    r, u, T, e = S.mom(F, G); M = r*S.g(u, T); de = S.de
    dF = lambda F, G: (1+de/2)*(np.log(F)+1)-de/2*np.log(G); dG = lambda F, G: -de*F/(2*G)
    D = (((dF(M, de*T*M)-dF(F, G))*(M-F)+(dG(M, de*T*M)-dG(F, G))*(de*T*M-G)).sum())*S.eps
    lam = G/(de*T*F); R = ((F*np.log(F/M)-F+M+de/2*F*(lam-1-np.log(lam))).sum())*S.eps
    return r, u, T, D, R
Tmin, Tmax = 9e9, 0
for x in pts:
    r, u, T, e = S.mom(x[:n], x[n:]); Tmin = min(Tmin, T); Tmax = max(Tmax, T)
print(f" at the vertices: min T = {Tmin:.3e}, max T/Theta = {Tmax/S.Th:.4f} (must be < 1), Theta = {S.Th:.3f}")
bad = 0; mn = 9e9
for _ in range(400):
    k = rng.integers(1, 6); la = rng.dirichlet(np.ones(len(pts))*.02); x = la@pts
    F, G = x[:n]+1e-12, x[n:]+1e-13
    r, u, T, D, R = Dfun(F, G); mn = min(mn, D-R, R); bad += (D < R-1e-8*max(1, D)) or (R < -1e-8)
print(f" random interior points: violations of D >= relative entropy >= 0: {bad}, smallest of (D-R, R): {mn:.3e}")

print("C. hyperbolicity and count of dimensions at the rest points")
def jac(S, z):
    r, u, T = z; F = r*S.g(u, T); G = S.de*T*F; n = len(S.X)
    def rhs(y):
        F, G = y[:n], y[n:]; r = F.sum()*S.eps; u = (S.X*F).sum()*S.eps/r; e = (((S.X-u)**2*F+G).sum()*S.eps)/r
        T = brentq(lambda T: S.V(u, T)+S.de*T-e, 1e-4*S.eps**2, 1.2*S.Th, xtol=1e-14); M = r*S.g(u, T)
        return np.r_[(M-F)/S.X, (S.de*T*M-G)/S.X]
    y0 = np.r_[F, G]; J = np.zeros((2*n, 2*n))
    for i in range(2*n):
        h = 1e-6*max(1e-3, abs(y0[i])); e = np.zeros(2*n); e[i] = h; J[:, i] = (rhs(y0+e)-rhs(y0-e))/(2*h)
    return J
S = Sys(2., 1., 3*np.sqrt(5/3), 1., 1, 14); n = len(S.X)
A = np.r_[[np.r_[S.X, 0*S.X]*S.eps], [np.r_[S.X**2, 0*S.X]*S.eps], [np.r_[S.X**3, S.X]*S.eps]]; B = null_space(A)
for nm, g0 in (('-', S.m), ('+', (S.rp, S.up, S.Tp))):
    z, er = S.rest(g0); L = B.T@jac(S, z)@B; ev = np.linalg.eigvals(L)
    print(f" M{nm}: dim Lambda = {B.shape[1]}, unstable {(ev.real>1e-7).sum()}, stable {(ev.real<-1e-7).sum()}, min |Re| = {np.abs(ev.real).min():.3e}, max |Im| = {np.abs(ev.imag).max():.1e}")
