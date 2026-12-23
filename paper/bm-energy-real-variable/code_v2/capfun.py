# Curated by Paata Ivanisvili
# Audit A of constructor_A.md (N151): the cap Phi of (H6), its rho, and their antiderivatives, on fine tables.
#   Phi(x) = chi(x) log(4/|x|),  (H(Phi*m))' = pi m - rho*m,  rho = -H(g1+g2), g1 = chi' log(4/|.|), g2 = (1-chi)/x.
# rho is computed from an absolutely convergent formula: rho(x) = -(1/pi) pv int (g1+g2)(t)/(x-t) dt.
import numpy as np

def bump(s):
    s = np.asarray(s, float); out = np.zeros_like(s); i = s > 0
    out[i] = np.exp(-1.0/s[i]); return out

def chi(x):
    a = np.abs(np.asarray(x, float)); p = bump(2-a); q = bump(a-1); return p/(p+q)

def dchi(x):
    x = np.asarray(x, float); a = np.abs(x); s = 2-a; t = a-1
    p, q = bump(s), bump(t); dp = np.where(s > 0, p/np.where(s > 0, s, 1)**2, 0.0); dq = np.where(t > 0, q/np.where(t > 0, t, 1)**2, 0.0)
    return np.sign(x)*(-dp*(p+q)-p*(dq-dp))/(p+q)**2      # d/da of p/(p+q), times sign(x)

def Phi(x):
    x = np.asarray(x, float); a = np.maximum(np.abs(x), 1e-300)
    return np.where(a < 2, chi(x)*np.log(4/a), 0.0)

def g(x):
    x = np.asarray(x, float); a = np.maximum(np.abs(x), 1e-300)
    return dchi(x)*np.log(4/a) + np.where(a < 1, 0.0, (1-chi(x))/np.where(a < 1, 1.0, x))

# g is odd; H g(x) = (1/pi) pv int g(t)/(x-t) dt = (1/pi) int_0^inf g(t) [1/(x-t) - 1/(x+t)]... with g(-t) = -g(t):
#   = (1/pi) pv int_0^inf g(t) * 2t/(x^2-t^2) dt.   For t > 2: g = 1/t and int_2^inf 2 dt/(x^2-t^2) = (1/x) log|(2-x)/(2+x)| (x > 0).
_n = 400000
_t = 1 + (np.arange(_n)+.5)/_n            # g = 0 on [0,1)
_g = g(_t); _dt = 1.0/_n

def rho(x):
    x = np.atleast_1d(np.abs(np.asarray(x, float))); out = np.empty_like(x)
    for i, xi in enumerate(x):
        if xi < 1e-9: tail = -1.0
        else: tail = np.log(abs((2-xi)/(2+xi)))/xi if abs(xi-2) > 1e-12 else None
        if 1 < xi < 2 or abs(xi-2) <= 1e-12:
            # subtract the value at xi: pv int_1^2 2t/(x^2-t^2) dt = -log|(4-x^2)/(1-x^2)|
            gx = g(np.array([xi]))[0]; k = 2*_t/(xi*xi-_t*_t)
            near = np.sum((_g-gx)*k)*_dt
            if abs(xi-2) <= 1e-12:      # combine the two logarithms: g(2) = 1/2
                pv = None; tot = near + gx*np.log(abs(1-4.0)) - gx*np.log(4.0) + (-np.log(4.0))/2 ; out[i] = -tot/np.pi; continue
            pv = gx*(-np.log(abs((4-xi*xi)/(1-xi*xi))))
            out[i] = -(near+pv+tail)/np.pi
        else:
            out[i] = -(np.sum(_g*2*_t/(xi*xi-_t*_t))*_dt + tail)/np.pi
    return out

class Table:
    """antiderivatives of Phi and rho (odd functions), by fine tables"""
    def __init__(self, L=4000.0):
        u = np.linspace(0, 1, 4001)**3*2                      # cluster at 0
        mid = (u[1:]+u[:-1])/2; h = np.diff(u)
        # Gauss 3-point on each cell for Phi; the log singularity at 0 is resolved by clustering
        z = np.array([-np.sqrt(.6), 0, np.sqrt(.6)]); w = np.array([5, 8, 5])/18
        val = sum(wi*Phi(mid+zi*h/2) for zi, wi in zip(z, w))*h
        self.u, self.PhiI = u, np.concatenate([[0], np.cumsum(val)])
        v = np.concatenate([np.linspace(0, 4, 1601), 4*(L/4)**np.linspace(0, 1, 1201)[1:]])
        m = (v[1:]+v[:-1])/2; h = np.diff(v)
        val = sum(wi*rho(m+zi*h/2) for zi, wi in zip(z, w))*h
        self.v, self.rhoI = v, np.concatenate([[0], np.cumsum(val)])
        self.massPhi = 2*self.PhiI[-1]
        # tail: rho(x) ~ massPhi/(pi x^2)
        self.tail = self.massPhi/np.pi
    def IPhi(self, x):
        a = np.abs(x); return np.sign(x)*np.interp(a, self.u, self.PhiI)
    def Irho(self, x):
        a = np.abs(x); r = np.interp(a, self.v, self.rhoI)
        r = np.where(a > self.v[-1], self.rhoI[-1]+self.tail*(1/self.v[-1]-1/np.maximum(a, 1e-300)), r)
        return np.sign(x)*r

if __name__ == '__main__':
    T = Table()
    xs = np.array([0, .3, .7, 1.0001, 1.3, 1.7, 1.99, 2.01, 2.5, 3, 5, 10, 30.])
    r = rho(xs)
    print('int Phi =', T.massPhi, ' int rho =', 2*(T.rhoI[-1]+T.tail/T.v[-1]), '(must be pi: H(Phi*m)-> total derivative 0)')
    print('x, rho(x), rho(x)*(1+x^2):'); 
    for a, b in zip(xs, r): print(f'{a:8.4f} {b:10.6f} {b*(1+a*a):10.5f}')
    xx = np.concatenate([np.linspace(0, 6, 601)+1e-4, np.geomspace(6, 1000, 60)]); rr = rho(xx)
    print('C_rho = sup |rho|(1+x^2) =', np.max(np.abs(rr)*(1+xx**2)), '; min rho =', rr.min(), 'at', xx[rr.argmin()])
    # independent check for |x| >= 3: rho(x) = (1/pi) int Phi(t)/(x-t)^2 dt
    t = (np.arange(400000)+.5)/400000*4-2; ph = Phi(t)
    for a in (3., 5., 10.): print('x=%g: rho %.8f, (1/pi) int Phi/(x-t)^2 %.8f' % (a, rho(a)[0], np.sum(ph/(a-t)**2)*(4/400000)/np.pi))
    # FFT check of (3.6) with m = 1_[0,1] on a long period
    Lp, N = 512.0, 2**22; x = (np.arange(N)-N//2)*Lp/N; m0 = ((x >= 0) & (x < 1)).astype(float)
    F = T.IPhi(x)-T.IPhi(x-1)
    k = 2*np.pi*np.fft.fftfreq(N, Lp/N); d = np.real(np.fft.ifft(np.abs(k)*np.fft.fft(F)))     # |D| F = (H F)'
    y = np.pi*m0-(T.Irho(x)-T.Irho(x-1))
    sel = (np.abs(x) < 20) & (np.abs(x) > .01) & (np.abs(x-1) > .01)
    print('FFT check of (3.6): max |difference| =', np.max(np.abs(d-y)[sel]))
