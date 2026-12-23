# Curated by Paata Ivanisvili
"""constructor_A5.md, Section 3.2: Mellin multipliers M_l(xi) of the form with the explicit correction h_kappa, dimension d.
h_kappa(x)-psi_0 x^e = int V(y)(y+x^2)^{-sig} dy has the Mellin-Barnes form (1/2 pi i) int Gam(z)Gam(sig-z)/Gam(sig) V~(z) x^{-2z} dz
with V~(z)=int_0^inf V(y) y^{z-sig-1} dy ... ; the power x^a contributes C_a/(4 pi)[G_l^a(sig+i xi)+G_l^a(sig-i xi)] to M_l, with
C_a=pi^{d/2}Gam((d+a)/2)/Gam(-a/2), G_l^a(t)=Gam((l+t)/2)Gam((l-a-t)/2)/(Gam((l+d-t)/2)Gam((l+d+a+t)/2)), and the correction of [A]
together with the first bracket contributes beta_l(xi) of [A, Theorem 4(b)].
Usage: python3 multipliers.py d [d ...]   (table over s and k; also the check M_l(i(sig-2))=0 for l>=1 and M_0(i(sig-2))=Delta|S|/(4 pi))"""
import sys
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import loggamma, gamma, beta as Beta
from scipy.integrate import quad
lg = lambda z: loggamma(np.asarray(z, complex))
class Mult:
    def __init__(self, s, k, l, nz=400, tmax=8., dl=0.02):
        self.s, self.k = s, k; self.sig = s+k/2; self.tau = self.sig-2; self.e = 1-s-k; self.ze = -self.e/2; self.psi0 = (1-k/2)/(s+k-1)
        B = Beta(self.sig-self.ze, self.ze); lo = 0.5+max(self.tau, 0) if l == 1 else max(self.tau, 0)
        z0 = (lo+self.ze)/2 if l == 1 else self.ze-min(0.45, 0.6*(self.ze-lo))          # contour (l=1 needs Re z>1/2+tau_+)
        wm = np.arcsinh(tmax/dl); x, w = leggauss(nz); t = dl*np.sinh(wm*x); z = z0+1j*t; self.wz = 1j*dl*np.cosh(wm*x)*wm*w
        v = np.arange(-60, 40/(self.ze-z0), 0.01); f = np.tanh(0.5*self.tau*np.logaddexp(0, v))
        Vm = np.array([np.sum(np.exp((zz-self.ze)*v)*f) for zz in z])*0.01*self.tau/(abs(self.e)*B)      # int V(y) y^{z-sig-1} dy
        # int V (y+x^2)^{-sig} dy = (1/2 pi i) int Gam(z)Gam(sig-z)/Gam(sig) (int V y^{z-sig-1} dy) x^{-2z} dz
        self.z, self.g = z, np.exp(lg(z)+lg(self.sig-z)-lg(self.sig))*Vm/(2j*np.pi)
    def G(self, l, t, a, d): return np.exp(lg((l+t)/2)+lg((l-a-t)/2)-lg((l+d-t)/2)-lg((l+d+a+t)/2))
    def beta(self, l, xi, d):
        k, sg, sp = self.k, self.sig, self.s+self.k; xi = np.asarray(xi, complex)
        kl = lambda x: np.exp(lg((l+sg+1j*x)/2)+lg((l-1+k/2-1j*x)/2)-lg((l+d-sg-1j*x)/2)-lg((l+d+1-k/2+1j*x)/2))
        c = np.pi**(d/2-1)*np.exp(lg((d+1-sp)/2)-lg((sp-1)/2)).real/(2*(sp-1)); return c*xi*(kl(xi)-kl(-xi))/2j
    def M(self, l, xi, d):
        xi = np.atleast_1d(np.asarray(xi, complex)); a = -2*self.z[None, :]; Ca = np.pi**(d/2)*np.exp(lg((d+a)/2)-lg(-a/2))
        t = self.sig+1j*xi[:, None]; return self.beta(l, xi, d)+np.sum(self.wz*self.g*Ca*(self.G(l, t, a, d)+self.G(l, 2*self.sig-t, a, d)), axis=1)/(4*np.pi)
def Delta(s, k):
    sig = s+k/2; tau = sig-2; e = 1-s-k; ze = -e/2; f = lambda y: y**(-ze)*((1+y)**tau-y**tau)/(1+(1+y)**tau)
    I = quad(f, 0, 1, limit=400, epsabs=1e-13)[0]+quad(lambda x: f(1/x)/x/x, 0, 1, limit=400, epsabs=1e-13)[0]; return -tau/((sig-1)*abs(e)*Beta(sig-ze, ze))*I
if __name__ == '__main__':
    xi = np.concatenate([np.arange(0, 3, 0.05), np.exp(np.arange(np.log(3), np.log(300), 0.1))])
    for d in [int(x) for x in sys.argv[1:]]:
        S = 2*np.pi**(d/2)/gamma(d/2); neg = 0; cases = 0; rmin = 1e9
        for s in (1.05, 1.2, 1.35, 1.4, 1.45, 1.49):
            kc = 4-2*s
            for k in (2-s+0.03, 0.5*(2-s+kc), kc-0.05, kc+0.05, 0.5*(kc+3-s), 3-s-0.03):
                if k > 3-s-1e-9: continue                                                # endpoint for s=1.05
                A1, A2 = Mult(s, k, 1), Mult(s, k, 2); it = 1j*A2.tau; cases += 1; r = 1e9
                zero = max(abs(A.M(l, it, d)[0]/A.beta(l, it, d)[()] if A.beta(l, it, d)[()] != 0 else A.M(l, it, d)[0]) for l, A in ((1, A1), (2, A2), (6, A2)))
                for l in (1, 2, 3, 4, 5, 8, 15, 40):
                    A = A1 if l == 1 else A2; q = A.M(l, xi, d).real/((1+l*l+xi*xi)**((s+k-d-3)/2)*(xi*xi+A.tau**2)); r = min(r, q.min()); neg += (q <= 0).sum()
                m0 = A2.M(0, [it, 0., 1.], d).real; rmin = min(rmin, r)
                print('d=%d s=%.2f k=%.3f k_c=%.2f: |M_l/beta_l|(i tau), l=1,2,6 <= %.0e  M_0(i tau)/(Delta|S|/4pi)=%.6f  M_0(0)=%.3e  min over l=1..40, xi of M_l/size: %.3f' % (d, s, k, kc, zero, m0[0]/(Delta(s, k)*S/(4*np.pi)), m0[1], r), flush=True)
        print('== d=%d: %d parameter pairs, %d non-positive values of M_l (l>=1), smallest ratio %.3f' % (d, cases, neg, rmin), flush=True)
