# Curated by Paata Ivanisvili
"""constructor_A5.md, Theorem A5.1: check of the explicit correction.
(1) I(c)=2 int_0^inf K(r w,e) r dr computed directly from the kernel (first bracket with W'(u)=u^{-s-k}, Psi(p,u)=p^{-2sigma}h(u/p)),
    with the closed form h of the theorem, against the constant Delta(k), for several angles c=w.e;
(2) the same for the correction of [A] (h=psi_can x^{1-s-k}): I(c) is not constant for k != k_c.
Usage: python3 check_explicit.py"""
import numpy as np
from scipy.integrate import quad
from scipy.special import beta as Beta
from numpy.polynomial.legendre import leggauss
GX, GW = leggauss(20)
def pan(b):
    a = b[:-1][:, None]; c = b[1:][:, None]; return ((a+c)/2+(c-a)/2*GX).ravel(), ((c-a)/2*GW).ravel()
class H:
    def __init__(self, s, k):
        self.s, self.k = s, k; self.sig = s+k/2; self.tau = self.sig-2; self.e = 1-s-k; self.ze = -self.e/2; self.psic = (1-k/2)/(s+k-1)
        self.B = Beta(self.sig-self.ze, self.ze); v = np.linspace(-60, 60, 1201); self.lv, self.wv = pan(v); y = np.exp(self.lv)
        # V(y) dy = V(y) y dv
        self.Vy = self.tau/(abs(self.e)*self.B)*np.exp((self.sig-self.ze)*self.lv)*np.tanh(0.5*self.tau*np.log1p(y))*self.wv; self.y = y
    def h1(self, x):
        return np.array([np.sum(self.Vy*(self.y+t*t)**(-self.sig)) for t in np.atleast_1d(x)])
    def dh1(self, x, u):
        """h1(u)-h1(x) without cancellation: int V [(y+u^2)^-sig-(y+x^2)^-sig] dy"""
        x, u = np.atleast_1d(x), np.atleast_1d(u); out = np.zeros(len(x))
        for i in range(len(x)):
            r = (u[i]**2-x[i]**2)/(self.y+x[i]**2); out[i] = np.sum(self.Vy*(self.y+x[i]**2)**(-self.sig)*np.expm1(-self.sig*np.log1p(r)))
        return out
    def delta(self):
        t, ze = self.tau, self.ze; f = lambda y: y**(-ze)*((1+y)**t-y**t)/(1+(1+y)**t)
        I = quad(f, 0, 1, limit=400, epsabs=1e-13)[0]+quad(lambda x: f(1/x)/x/x, 0, 1, limit=400, epsabs=1e-13)[0]
        return -t/((self.sig-1)*abs(self.e)*self.B)*I
    def I(self, c, canonical=False):
        s, e, tau = self.s, self.e, self.tau; sn = np.sqrt(1-c*c); R = 1e10
        g = sn*np.concatenate([[0], np.exp(np.linspace(np.log(1e-3), np.log(4/sn+1), 30))]); br = np.concatenate([np.exp(np.linspace(np.log(1e-12), np.log(R), 160)), c-g, c+g])
        br = np.unique(br[(br >= 1e-12) & (br <= R)]); r, w = pan(br); u = np.hypot(r-c, sn); ue = u**e
        W = lambda x: x**e/e; A = (s-1)*np.sum(w*r**(-s)*(W(u)-W(1.)))-(1/e)*R**(1-s)      # exact tail r>R of the first bracket
        A += np.sum(w*(1-r*c)*r*u**(e-2))
        # u^e-r^e and h1(u)-h1(r) without cancellation for large r
        due = r**e*np.expm1(e*np.log(u/r)); d1 = self.dh1(r, u) if not canonical else 0.
        wt = r+r**(1+2*tau); tot = A+np.sum(w*wt*(self.psic*due+d1))
        # exact tails on (0,1e-12): h(u)-h(r) ~ (psic+h1(0)..) - psic r^e
        psi_inf = self.psic+(0 if canonical else abs(self.tau)/abs(self.e))      # h(x)~psi_inf x^e at infinity
        tot += -c*(1+e*psi_inf)*R**(1+e)/(-1-e)                                   # leading tail r>R
        d0 = 1e-12; tot += -self.psic*(d0**(2+e)/(2+e)+d0**(2+2*tau+e)/(2+2*tau+e)); return tot
if __name__ == '__main__':
    for s, k in ((1.4, 1.5), (1.4, 1.1), (1.45, 1.52), (1.2, 1.7), (1.4, 0.9)):
        S = H(s, k); D = S.delta(); cs = (-0.99, -0.5, 0.0, 0.5, 0.9, 0.99)
        print('s=%.2f k=%.2f k_c=%.2f tau=%.3f  Delta=%.8f  I(c):' % (s, k, 4-2*s, S.tau, D), ' '.join('%.8f' % S.I(c) for c in cs), '| correction of [A]:', ' '.join('%.4f' % S.I(c, True) for c in cs), flush=True)
