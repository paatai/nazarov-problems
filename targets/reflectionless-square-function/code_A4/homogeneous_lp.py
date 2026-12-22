# Curated by Paata Ivanisvili
"""constructor_A4.md, 5.3 (earlier experiment, finitely many degrees l<=L): homogeneous forms in R^d with W'(r)=r^{-s-k} and
Psi(p,u)=p^{-2sigma}h(u/p), sigma=s+k/2, h(x)=x^{1-s-k}psi(log x), psi piecewise linear on a grid, equal to
psi_can=(1-k/2)/(s+k-1) (the correction of [A]) at the left end. In degree l the form is
int M_l(xi)|rho^(sigma+i xi)|^2 dxi. We ask, for l<=L, that M_l(i(sigma-2))=0 (for all l, or for even l only) up to
"slack" times (1+l^2)^{(s+k-d-3)/2}max((sigma-2)^2,10^-3), and
M_l(xi)>=c(1+l^2+xi^2)^{(s+k-d-3)/2}(xi^2+(sigma-2)^2+odd*(l mod 2)) for real xi, and maximize c.
M_l is computed by graded Gauss-Legendre quadrature with panels aligned with the kinks of psi (checked against the
closed form of [A, Theorem 4(b)] for psi_can, and for d=3 against the ray equation in ray_equation_check.py).
Usage: python3 homogeneous_lp.py s k L [--d 3 --zeros all|even --odd 0 --V 8 --D2max 3 --dv 0.4 --slack 0.01 --save file.npy]"""
import sys, time

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import loggamma, gamma
from scipy.optimize import linprog
import warnings; warnings.filterwarnings('ignore')
GX, GW = leggauss(16)
def panels(brk):
    a = brk[:-1][:, None]; b = brk[1:][:, None]; m = (a+b)/2; h = (b-a)/2
    return (m+h*GX).ravel(), (h*GW).ravel()
class HP:
    def __init__(self, s, kap, L, V=6., dv=0.5, vfar=28., d=3):
        self.d = d; self.sd = 2*np.pi**((d-1)/2)/gamma((d-1)/2); self.om = 2*np.pi**(d/2)/gamma(d/2)     # areas of S^{d-2}, S^{d-1}
        self.s, self.k = s, kap; self.sig = s+kap/2; self.e = 1-s-kap; self.L = L
        self.vg = np.linspace(-V, V, int(round(2*V/dv))+1); self.dv = self.vg[1]-self.vg[0]; self.n = len(self.vg)
        g = np.concatenate([[0.], np.exp(np.linspace(np.log(1e-7), 0, 24))]); far = np.concatenate([np.arange(1.5, 12.1, 0.5), np.linspace(13, vfar, 16)])
        fine = np.arange(0, 3.01, 1.5/(L+2)); ek = np.exp(self.vg); kk = np.concatenate([np.log(ek), np.log(1+ek), np.log(np.maximum(ek-1, 1e-300)), np.log(np.maximum(1-ek, 1e-300))]); kk = kk[(np.abs(kk) < vfar) & (np.abs(kk) > 1e-6)]
        brk = np.concatenate([-far[::-1], -g[::-1], g[1:], far, fine, -fine, kk]); brk = np.unique(brk); brk = brk[np.concatenate([[True], np.diff(brk) > 1e-12])]
        self.v, self.wv = panels(brk); q = np.exp(self.v); nq = len(q)
        A = np.zeros((nq, L+1, self.n)); B = np.zeros((nq, L+1)); A0 = np.zeros((nq, self.n))
        for i, qq in enumerate(q):
            if abs(self.v[i]) > 3:
                ck = (1+qq*qq-ek**2)/(2*qq); tk = np.arccos(ck[(ck > -1) & (ck < 1)]); th, wth = panels(np.unique(np.concatenate([np.linspace(0, np.pi, int(np.ceil((L+2)*np.pi/1.5))+1), tk])))
                c, w = np.cos(th), wth*np.sin(th)**(d-2)*self.sd/(2*np.pi); PL = self.leg(c)
                if qq > 1:
                    lam = 0.5*np.log1p(1/qq**2-2*c/qq); lq = self.v[i]; Mq = self.hat(np.array([lq]))[0]; lr = lq+lam
                    M = self.hat(lr)-Mq; kq = int(np.clip(np.floor((lq-self.vg[0])/self.dv), 0, self.n-2)); inside = (lr > self.vg[kq]) & (lr < self.vg[kq+1]) & (lq > self.vg[0]) & (lq < self.vg[-1])
                    D = np.zeros(self.n); D[kq] = -1/self.dv; D[kq+1] = 1/self.dv; M[inside] = lam[inside][:, None]*D
                    M[(lr <= self.vg[0]) | (lr >= self.vg[-1])] = 0.
                    diff = (self.hat(lr)*np.expm1(self.e*lam)[:, None]+M)*qq**self.e
                    A[i] = 2*np.pi*(PL*w)@diff; A0[i] = 0.                                # l=0 subtraction included
                    r = qq*np.exp(lam)
                else:
                    r2 = 1+qq*qq-2*qq*c; r = np.sqrt(r2); A[i] = 2*np.pi*(PL*w)@(self.hat(np.log(r))*(r**self.e)[:, None])
                    A0[i] = self.om*self.hat(np.array([self.v[i]]))[0]*qq**self.e
                kb = 0.5*((1-qq*c)+qq**(-s)*(qq-c))*r**(-s-kap-1); B[i] = 2*np.pi*(PL*w)@kb
                continue
            a_, b_ = abs(1-qq), 1+qq; W = b_-a_
            br = np.concatenate([[0.], W*np.exp(np.linspace(np.log(1e-9), 0, 30))])
            nang = max(1, int(np.ceil(W*(L+2)/1.5)))
            kr = ek[(ek > a_) & (ek < b_)]-a_; br = np.unique(np.concatenate([br, np.linspace(0, W, nang+1), kr]+([W-W*np.exp(np.linspace(np.log(1e-9), 0, 30))] if self.d % 2 == 0 else [])))
            off, w = panels(br); r = a_+off
            c = np.clip((1+qq*qq-r*r)/(2*qq), -1, 1); PL = self.leg(c); sn2 = np.maximum(off*(r+a_)*(b_-r)*(b_+r), 0)/(4*qq*qq); fac = self.sd/qq*r*w*sn2**((d-3)/2)
            hr = r**self.e; A[i] = (PL*fac)@(self.hat(np.log(r))*hr[:, None]); A0[i] = self.om*self.hat(np.array([self.v[i]]))[0]*qq**self.e
            kb = 0.5*((1-qq*c)+qq**(-s)*(qq-c))*r**(-s-kap-1); B[i] = (PL*fac)@kb
        A[:, 0, :] -= A0; self.A, self.B = A, B
    leg = None
    def hat(self, lx):
        t = np.clip((lx-self.vg[0])/self.dv, 0, self.n-1-1e-12); k = np.floor(t).astype(int); f = t-k
        M = np.zeros((len(lx), self.n)); M[np.arange(len(lx)), k] = 1-f; M[np.arange(len(lx)), np.minimum(k+1, self.n-1)] += f
        return M
    def mult(self, xi):
        ph = np.exp(self.sig*self.v)*np.cos(xi*self.v)*self.wv/(2*np.pi); R = np.tensordot(ph, self.A, axes=(0, 0)); a = self.sig+self.e; T = self.v.min()
        R[0, 0] += -self.om*np.exp(a*T)*(a*np.cos(xi*T)+xi*np.sin(xi*T))/(a*a+xi*xi)/(2*np.pi); return R, ph@self.B
    def mult_plane(self):
        ph = (np.exp(2*self.v)+np.exp((2*self.sig-2)*self.v))*self.wv/(4*np.pi); R = np.tensordot(ph, self.A, axes=(0, 0)); T = self.v.min()
        for a in (2+self.e, 2*self.sig-2+self.e): R[0, 0] += -self.om*np.exp(a*T)/a/(4*np.pi)
        return R, ph@self.B
    def beta(self, l, xi):
        s, k = self.s, self.k; d = self.d; sp = s+k; sg = self.sig; lg = loggamma
        kl = np.exp(lg((l+sg+1j*xi)/2)+lg((l-1+k/2-1j*xi)/2)-lg((l+d-sg-1j*xi)/2)-lg((l+d+1-k/2+1j*xi)/2))
        return (np.pi**(d/2-1)*np.exp(lg((d+1-sp)/2)-lg((sp-1)/2))/(2*(sp-1))*xi*kl.imag).real
def _leg(self, c):
    """zonal harmonics of S^{d-1}, normalized to 1 at c=1"""
    lam = (self.d-2)/2; P = np.zeros((self.L+1, len(c))); P[0] = 1
    if self.L >= 1: P[1] = c
    for l in range(1, self.L): P[l+1] = (2*(l+lam)*c*P[l]-l*P[l-1])/(l+2*lam)
    return P
HP.leg = _leg

def solve(s, k, L, V=8., dv=0.4, D2max=3., xmax=30., step=1, slack=1e-2, d=3, odd=0.):
    H = HP(s, k, L, V=V, dv=dv, d=d); n = H.n; tau = H.sig-2; ls = np.arange(L+1); psic = (1-k/2)/(s+k-1); ex = (s+k-d-1)/2
    xis = np.unique(np.concatenate([np.arange(0, 6.001, 0.06), np.exp(np.arange(np.log(6), np.log(xmax), 0.02))]))
    if abs(tau) < 1e-6: xis = xis[xis > 0.02]
    g = lambda l, xi: (1+l*l+xi*xi)**(ex-1)*(xi*xi+tau*tau+odd*(l % 2))
    A = []; b = []
    for xi in xis:
        R, bb = H.mult(xi); gg = g(ls, xi)
        A.append(np.c_[-R/gg[:, None], np.ones(L+1)]); b.append(bb/gg)
    A = np.vstack(A); b = np.concatenate(b)
    D2 = np.diff(np.eye(n), 2, axis=0); A = np.vstack([A, np.c_[D2, np.zeros(n-2)], np.c_[-D2, np.zeros(n-2)]]); b = np.concatenate([b, D2max*psic*np.ones(2*(n-2))])
    Rp, bp = H.mult_plane(); ev = ls[::step]; gs = (1.+ev*ev)**(ex-1)*max(tau*tau, 1e-3); gs = np.maximum(gs, 1e-3*(1.+ev*ev)**(ex-1)); Aeq = np.c_[Rp[ev]/gs[:, None], np.zeros(len(ev))]; beq = -bp[ev]/gs
    # psi(-V) = psi_can (exact leading local structure)
    A = np.vstack([A, Aeq, -Aeq]); b = np.concatenate([b, beq+slack, -beq+slack]); Aeq = np.r_[1., np.zeros(n)][None]; beq = np.array([psic])
    for meth in ('highs-ds', 'highs-ipm'):
        r = linprog(np.r_[np.zeros(n), -1.], A_ub=A, b_ub=b, A_eq=Aeq, b_eq=beq, bounds=[(None, None)]*n+[(None, 100)], method=meth)
        if r.status == 0: break
    return H, r, (r.x if r.status == 0 else None), psic, tau

if __name__ == '__main__':
    import argparse
    p = argparse.ArgumentParser(); p.add_argument('s', type=float); p.add_argument('k', type=float); p.add_argument('L', type=int); p.add_argument('--zeros', default='all', choices=['all', 'even'])
    p.add_argument('--V', type=float, default=8.); p.add_argument('--D2max', type=float, default=3.); p.add_argument('--dv', type=float, default=0.4); p.add_argument('--slack', type=float, default=1e-2); p.add_argument('--d', type=int, default=3); p.add_argument('--odd', type=float, default=0.); p.add_argument('--save')
    o = p.parse_args(); t0 = time.time(); H, r, x, psic, tau = solve(o.s, o.k, o.L, V=o.V, dv=o.dv, D2max=o.D2max, step=1 if o.zeros == 'all' else 2, slack=o.slack, d=o.d, odd=o.odd)
    chk = max(abs((R[l]@(psic*np.ones(H.n))+b[l])/H.beta(l, xi)-1) for xi in (0.5, 4.0) for R, b in [H.mult(xi)] for l in range(o.L+1))
    print('d=%d s=%.2f k=%.2f k_c=%.2f 3-s=%.2f L=%d zeros for %s l, odd floor %g (slack %g) window e^{+-%g} step %.2f |D2 psi|<=%g psi_can: closed-form check %.0e, c = %s  (%.0fs)'
          % (o.d, o.s, o.k, 4-2*o.s, 3-o.s, o.L, o.zeros, o.odd, o.slack, o.V, o.dv, o.D2max, chk, '%.3f' % x[-1] if x is not None else 'none ('+r.message[:30]+')', time.time()-t0))
    if x is not None:
        print('   psi/psi_can near 1:', ' '.join('%.1f:%.4f' % (v, y/psic) for v, y in zip(H.vg, x[:-1]) if abs(v) <= 1.01))
        if o.save: np.save(o.save, np.c_[H.vg, x[:-1]])
