# Curated by Paata Ivanisvili
# The quadratic form Q[m] of (4.17) computed from the kernel only (no extension, no vector fields): bilinear matrix for bumps centred on the axis.
import numpy as np, sys
from scipy.interpolate import CubicSpline
from mat import T
SP, L = 2.59, .11
gx, gw = np.polynomial.legendre.leggauss(60)
def pot(x):                                     # radial potential of the density (1-r^2)^2 on the unit ball, and its derivative by the spline
    f = lambda r: (1-r*r)**2*r*((x+r)**(3-SP)-abs(x-r)**(3-SP)); br = [0, min(x, 1), 1] if x < 1 else [0, 1]; tot = 0
    for lo, hi in zip(br[:-1], br[1:]):         # substitution that removes the singularity |x-r|^0.41 at an end point
        u = (gx+1)/2; w = gw/2
        if x < 1.5 and hi == min(x, 1): r = hi-(hi-lo)*u**4; J = (hi-lo)*4*u**3
        else: r = lo+(hi-lo)*u**4; J = (hi-lo)*4*u**3
        tot += (w*J*f(r)).sum()
    return 2*np.pi/((SP-1)*(3-SP)*x)*tot
xs = np.r_[np.linspace(1e-3, 3, 1500), np.exp(np.linspace(np.log(3.002), np.log(1e7), 1500))]; F = CubicSpline(np.log(xs), np.log([pot(x) for x in xs]))
def u_du(d, R): lx = np.log(np.maximum(d/R, 1e-3)); v = np.exp(F(lx))*R**(4-SP); return v, v*F(lx, 1)/np.maximum(d, 1e-3*R)
def Hf(s, r, R):
    d = s-1.4; g = (1+R*R)/2
    return sum((c0+c1*(s-1.3665)/.0335)*1e-9*r**((l0+l1*d)/1000)*R**((j0+j1*d)/1000)*g**((g0+g1*d)/2000) for q, l0, l1, j0, j1, g0, g1, k, c0, c1 in T['H'])
def form(s, Zc, Rc, noH=False):
    n0 = 1-(SP-s)/2; h1f = lambda r, R: n0*r**(-s-1)+(0 if noH else Hf(s, r, R)); n = len(Zc); q = np.zeros((n, n))
    t, w = np.polynomial.legendre.leggauss(48); rr = (t+1)/2; wr = w/2
    for i in range(n):
        r, mu = np.meshgrid(rr*Rc[i], t, indexing='ij'); wt = 2*np.pi*np.outer(wr*Rc[i], w)*r*r*(1-(r/Rc[i])**2)**2
        y1 = Zc[i]+r*mu; y2 = r*np.sqrt(1-mu*mu); a = np.hypot(y1-1, y2); b = np.hypot(y1, y2); h1 = h1f(a, b); h0 = b**(L-s-1)*h1f(a/b, 1/b)
        for j in range(n):
            d = np.hypot(y1-Zc[j], y2); u, du = u_du(d, Rc[j]); dd = np.maximum(d, 1e-12); Kg = a**(-s-1)*((y1-1)*(y1-Zc[j])+y2*y2)/dd*du
            q[i, j] = (wt*(-Kg+h1*u-h0*u_du(np.array(abs(1-Zc[j])), Rc[j])[0])).sum()
    return q
def basis():
    Zc, Rc = [], []
    for k in range(9):                          # near x, on both sides
        for sg in (1, -1):
            e = .6*2.**-k; Zc.append(1+sg*e); Rc.append(.45*e)
    for k in range(9):                          # near 0
        for sg in (1, -1): e = .4*2.**-k; Zc.append(sg*e); Rc.append(.45*e)
    for k in range(9):                          # far away
        for sg in (1, -1): e = 1.9*2.**k; Zc.append(sg*e); Rc.append(.4*e if k else .35*e)
    for z, R in ((.5, .2), (.5, .4), (-1, .8), (1.5, .4), (2.5, .9), (-.5, .3), (3, 1.9), (-3, 2.9), (.75, .2), (1.3, .25)): Zc.append(z); Rc.append(R)
    return np.array(Zc), np.array(Rc)
if __name__ == '__main__':
    print('check of the potential: total mass / far field %.8f' % (np.exp(F(np.log(1e6)))*(SP-1)*1e6**(SP-1)/(4*np.pi*(1/3-2/5+1/7))))
    Zc, Rc = basis()
    for s in (1.333, 1.3665, 1.4):
        q = form(s, Zc, Rc); S = (q+q.T)/2; d = np.sqrt(np.diag(S)); X = S/d[:, None]/d; ev = np.linalg.eigvalsh(X)
        uc = np.array([u_du(np.array(abs(1-z)), R)[0] for z, R in zip(Zc, Rc)]).ravel(); lam = 1/((uc/d) @ np.linalg.solve(X, uc/d))
        print('s=%.4f: %d bumps, all diagonal entries > 0: %s, smallest eigenvalues (normalized) %s, inf Q[m]/u(e_1)^2 on the span: %.4g' % (s, len(Zc), bool((np.diag(S) > 0).all()), np.round(ev[:4], 7), lam), flush=True)
    q = form(1.4, Zc, Rc, True); S = (q+q.T)/2; dg = np.diag(S); print('control, H = 0, s = 1.4: negative diagonal entries %d' % (dg <= 0).sum(), 'smallest eigenvalue', np.linalg.eigvalsh(S/np.sqrt(abs(dg))[:, None]/np.sqrt(abs(dg)))[0])
