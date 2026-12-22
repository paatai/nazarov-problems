# Curated by Paata Ivanisvili
# Second check of Theorem A5.1 with a wider range r in [e^-50, e^50] and a stable evaluation of
# r^{-2 sigma}(h(R/r) - h(1/r)) (difference of the integrals computed inside one integral, with expm1/log1p).
import numpy as np, warnings
from scipy.integrate import quad
from scipy.special import beta as Beta
warnings.filterwarnings('ignore')

def make(s, kap):
    sig = s + kap/2; tau = sig - 2; e = 1 - s - kap; ze = abs(e)/2; psi0 = (1 - kap/2)/abs(e)
    B = Beta(sig - ze, ze); c = tau/(abs(e)*B)
    def tanhlog(v): return np.tanh(0.5*tau*np.log1p(np.exp(v)))
    def h(x):
        f = lambda v: np.exp((sig - ze)*v)*tanhlog(v)*(np.exp(v) + x*x)**(-sig)
        return psi0*x**e + c*quad(f, -80, 80, limit=500, epsabs=0, epsrel=1e-12)[0]
    def hdiff_scaled(r, t):
        # r^{-2 sig} (h(x1) - h(x2)), x2 = 1/r, x1 = R/r, x1^2 = x2^2 (1 + delta), delta = r^2 - 2 r t
        delta = r*r - 2*r*t
        lx2 = -np.log(r)
        p1 = psi0*np.exp(e*lx2 - 2*sig*np.log(r))*np.expm1(0.5*e*np.log1p(delta))
        def f(v):
            y = np.exp(v)
            # (y + x1^2)^{-sig} - (y + x2^2)^{-sig} = (y+x2^2)^{-sig} expm1(-sig log1p(x2^2 delta/(y+x2^2)))
            ly = np.logaddexp(v, 2*lx2)
            frac = np.exp(2*lx2 - ly)*delta
            return np.exp((sig - ze)*v - sig*ly - 2*sig*np.log(r))*tanhlog(v)*np.expm1(-sig*np.log1p(frac))
        return p1 + c*quad(f, -80, 120, limit=600, epsabs=0, epsrel=1e-11)[0]
    def kern_r(v, t):
        r = np.exp(v); R = np.sqrt(r*r - 2*r*t + 1)
        S = 0.5*R**(-s - kap - 1)*(r**(-s)*(r - t) + (1 - r*t))
        N = 0.5*(hdiff_scaled(r, t) + h(R) - h(r))
        return (S + N)*r*r
    def Delta():
        g = lambda v: np.exp((1 - ze)*v)*(np.exp(tau*np.log1p(np.exp(v))) - np.exp(tau*v))/(1 + np.exp(tau*np.log1p(np.exp(v))))
        return -(tau/((sig - 1)*abs(e)*B))*quad(g, -80, 80, limit=500, epsabs=0, epsrel=1e-12)[0]
    return kern_r, Delta, tau

if __name__ == '__main__':
    for s, kap in [(1.2, 1.3), (1.3, 1.2), (1.4, 1.2), (1.4, 1.35), (1.25, 1.35)]:
        kern_r, Delta, tau = make(s, kap)
        half = 0.5*Delta(); out = []
        for t in (-0.8, 0.3, 0.8):
            I = sum(quad(lambda v: kern_r(v, t), a, b, limit=200, epsabs=1e-11, epsrel=1e-9)[0]
                    for a, b in ((-50, -2), (-2, 0), (0, 2), (2, 50)))
            out.append(I)
        print('s=%.2f kap=%.2f tau=%+.3f s+kap=%.2f: Delta/2 = %+.9f ; integrals (t=-.8,.3,.8): %s'
              % (s, kap, tau, s + kap, half, ' '.join('%+.9f' % x for x in out)), flush=True)
