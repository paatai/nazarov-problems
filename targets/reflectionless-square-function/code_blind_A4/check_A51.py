# Curated by Paata Ivanisvili
# Numerical check of Theorem A5.1: int_0^inf K_kappa(r w, w') r dr = Delta(kappa)/2, for unit w != w' (t = w.w').
import numpy as np, warnings
from scipy.integrate import quad
from scipy.special import beta as Beta
warnings.filterwarnings('ignore')

def make(s, kap):
    sig = s + kap/2; tau = sig - 2; e = 1 - s - kap; ze = abs(e)/2; psi0 = (1 - kap/2)/abs(e)
    B = Beta(sig - ze, ze)
    def h(x):
        # y = exp(v), dy = y dv; integrand y^{sig-ze} tanh(tau/2 log(1+y)) (y+x^2)^{-sig}
        f = lambda v: np.exp((sig - ze)*v)*np.tanh(0.5*tau*np.log1p(np.exp(v)))*(np.exp(v) + x*x)**(-sig)
        I = quad(f, -60, 60, limit=400, epsabs=1e-13, epsrel=1e-11)[0]
        return psi0*x**e + tau/(abs(e)*B)*I
    def Psi(p, u): return p**(-2*sig)*h(u/p)
    def kern(r, t):
        R = np.sqrt(r*r - 2*r*t + 1)
        S = 0.5*R**(-s - kap - 1)*(r**(-s)*(r - t) + (1 - r*t))
        N = 0.5*(Psi(r, R) - Psi(r, 1.0) + Psi(1.0, R) - Psi(1.0, r))
        return S + N
    def Delta():
        g = lambda v: np.exp((1 - ze)*v)*(np.exp(tau*np.log1p(np.exp(v))) - np.exp(tau*v))/(1 + np.exp(tau*np.log1p(np.exp(v))))
        I = quad(g, -60, 60, limit=400, epsabs=1e-13)[0]
        return -(tau/((sig - 1)*abs(e)*B))*I
    return kern, Delta, sig, tau

if __name__ == '__main__':
    for s, kap in [(1.2, 1.2), (1.2, 1.6), (1.2, 1.7), (1.3, 1.4), (1.4, 1.0), (1.4, 1.5)]:
        if not (2 - s < kap < 3 - s): continue
        kern, Delta, sig, tau = make(s, kap)
        half = 0.5*Delta()
        out = []
        for t in (-0.9, 0.0, 0.5, 0.9):
            f = lambda v: kern(np.exp(v), t)*np.exp(2*v)
            I = sum(quad(f, a, b, limit=300, epsabs=1e-10)[0] for a, b in ((-25, -1), (-1, 0), (0, 1), (1, 25)))
            out.append(I)
        print('s=%.2f kap=%.2f (kap_c=%.2f, tau=%+.2f): Delta/2 = %+.8f ; integrals t=-.9,0,.5,.9: %s'
              % (s, kap, 2*(2 - s), tau, half, ' '.join('%+.8f' % x for x in out)), flush=True)
