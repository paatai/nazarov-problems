# Curated by Paata Ivanisvili
"""constructor_A4.md, 5.3 (earlier experiment): the ray equation  int_0^inf (r+r^{1+2 tau})[h(u)-h(r)] dr = -int_0^inf {(s-1) r^{-s}(W(u)-W(1))+(1-rc) r W'(u)/u} dr, u=(r^2-2rc+1)^{1/2},
that is the equation that says that all 2-homogeneous measures are null for the homogeneous form
with W'(r)=r^{-s-k} and Psi(p,u)=p^{-2sigma}h(u/p), h(x)=x^{1-s-k}psi(log x), in R^3 (sigma=s+k/2=2+tau).
Check 1: for k=k_c=4-2s the correction of [A] solves it. Check 2: for k != k_c the Legendre coefficients (degree <=L) of
the defect of the ray equation vanish for the psi found by homogeneous_lp.py with zeros for all l<=L, and not for the correction of [A]."""
import sys
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import eval_legendre
GX, GW = leggauss(12)
def pan(b):
    a = b[:-1][:, None]; c = b[1:][:, None]; return ((a+c)/2+(c-a)/2*GX).ravel(), ((c-a)/2*GW).ravel()
class Ray:
    def __init__(self, s, k, grid):
        self.s, self.k, self.e, self.tau, self.v = s, k, 1-s-k, s+k/2-2, np.asarray(grid); self.dv = self.v[1]-self.v[0]
    def H(self, u):
        lx = np.log(u); m = len(self.v); t = np.clip((lx-self.v[0])/self.dv, 0, m-1-1e-12); j = np.floor(t).astype(int); f = t-j; M = np.zeros((len(u), m)); ar = np.arange(len(u))
        M[ar, j] = 1-f; M[ar, np.minimum(j+1, m-1)] += f; return M*(u**self.e)[:, None]
    def row(self, c, sn=None):
        """A(c).psi = rhs(c) is the ray equation at c"""
        s, e, tau = self.s, self.e, self.tau; sn = np.sqrt(max(1-c*c, 0.)) if sn is None else sn; br = np.concatenate([[0.], np.exp(np.linspace(np.log(1e-14), np.log(1e14), 160))])
        if c > 0:
            d = max(sn, 1e-12); g = d*np.concatenate([[0], np.exp(np.linspace(np.log(1e-3), np.log(2/d+1), 40))]); br = np.concatenate([br, c-g[g < c], c+g])
        ek = np.exp(self.v); q2 = ek**2-1+c*c; rt = np.sqrt(q2[q2 >= 0]); d0 = 1e-14; br = np.concatenate([br, [d0], ek, c+rt, c-rt]); br = np.unique(br[(br >= d0) & (br <= 1e14)]); r, w = pan(br); u = np.hypot(r-c, sn); W = lambda x: x**e/e
        A = ((r+r**(1+2*tau))*w)@(self.H(u)-self.H(r)); A[0] -= d0**(2+e)/(2+e)+d0**(2+2*tau+e)/(2+2*tau+e)      # exact part r<d0 (h(r)=psi_0 r^e)
        rhs = -np.sum(w*((s-1)*r**(-s)*(W(u)-W(1.))+(1-r*c)*r*u**(e-2)))+(1/e)*(1e14)**(1-s)
        return A, rhs
if __name__ == '__main__':
    s = 1.4; k = 4-2*s; g = np.linspace(-8, 8, 41); R = Ray(s, k, g); psic = (1-k/2)/(s+k-1)*np.ones(41)
    print('check 1 (k=k_c): relative defects', ' '.join('%.1e' % ((A@psic-b)/b) for c in (-0.9, -0.3, 0.3, 0.9) for A, b in [R.row(c)]))
    if len(sys.argv) > 1:
        k = float(sys.argv[1]); d = np.load(sys.argv[2]); R = Ray(s, k, d[:, 0]); e0 = np.exp(d[:, 0]); th, wt = pan(np.unique(np.concatenate([np.exp(np.linspace(np.log(1e-7), 0, 40)), np.linspace(1.5, np.pi, 5), np.arcsin(e0[(e0 > 1e-7) & (e0 < 1)])]))); x, w = np.cos(th), wt*np.sin(th); rows = [R.row(np.cos(a), np.sin(a)) for a in th]
        A = np.array([r[0] for r in rows]); b = np.array([r[1] for r in rows]); psican = (1-k/2)/(s+k-1)*np.ones(A.shape[1])
        for name, psi in (('correction of [A]', psican), ('solution', d[:, 1])):
            res = A@psi-b; print('check 2, k=%.2f, %s: Legendre coefficients of the defect:' % (k, name), ' '.join('%d:%.1e' % (l, (2*l+1)/2*np.sum(w*res*eval_legendre(l, x))) for l in (0, 1, 2, 3, 5, 8, 12, 16, 18, 20)))
