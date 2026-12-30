# Curated by Paata Ivanisvili
# Numerical check of Lemma 5(c): P(g)-A(g,s_*)-V_f(g)/2 = O(eps^3) for complex g, and of the asymptotics in Lemma 2.
import numpy as np
from numpy.fft import fft, ifft
def poly(z):    # f/eps: degree 3 odd + degree 2 even + degree 5 odd, as homogeneous polynomials on z.z=1
    x, y, w = z
    return x*y*w+0.3*(x*x-w*w)+0.4*x*y+0.2*(5*w**3-3*w)+0.1*((x+1j*y)**5+(x-1j*y)**5).real if np.isrealobj(z) else x*y*w+0.3*(x*x-w*w)+0.4*x*y+0.2*(5*w**3-3*w)+0.1*((x+1j*y)**5+(x-1j*y)**5)
def at(t):
    c, s = np.cosh(t), np.sinh(t)
    return np.array([[c, 0, 1j*s], [0, 1, 0], [-1j*s, 0, c]])
def rot(rng):
    Q, _ = np.linalg.qr(rng.normal(size=(3, 3))); return Q*np.sign(np.linalg.det(Q))
n = 256; al = 2*np.pi*np.arange(n)/n; fr = np.fft.fftfreq(n, 1/n)
def dalpha(h): return ifft(1j*fr*fft(h))
def H(g, lam, eps):
    x = np.array([np.cos(al)+0j, np.sin(al)+0j, lam*np.ones(n)]); r = np.sqrt(1+lam**2+0j)
    return r*(1+eps*poly((g @ x)/r))
def dl(F, lam, h=1e-3): return (8*(F(lam+h)-F(lam-h))-(F(lam+2*h)-F(lam-2*h)))/(12*h)
def section(g, s, eps):
    lam = np.zeros(n, complex)+s
    for it in range(60):
        F = lambda l: H(g, l, eps)
        d1 = dl(F, lam); d2 = (F(lam+1e-3)+F(lam-1e-3)-2*F(lam))/1e-6
        lam = lam-(d1-s)/d2
    h = H(g, lam, eps)-lam*s; return 0.5*np.mean(h**2-dalpha(h)**2)*2*np.pi
rng = np.random.default_rng(3)
for t in (0.0, 0.7, 1.3):
    g = rot(rng) @ at(t) @ rot(rng); prev = None
    for eps in (4e-3/np.exp(3*t), 2e-3/np.exp(3*t), 1e-3/np.exp(3*t)):
        h0 = H(g, np.zeros(n)+0j, eps); P = 0.5*np.mean(h0**2-dalpha(h0)**2)*2*np.pi
        F = dl(lambda l: H(g, l, eps), np.zeros(n)+0j); V = 2*np.pi*(np.mean(F**2)-np.mean(F)**2)
        s = np.mean(F); d = 1e-3
        for it in range(8):
            Am, A0, Ap = section(g, s-d, eps), section(g, s, eps), section(g, s+d, eps)
            s = s-((Ap-Am)/(2*d))/((Ap+Am-2*A0)/d**2)
        A = section(g, s, eps); e = P-A-V/2
        print("t=%.1f eps=%.2e |P-A-V/2|/eps^3=%.4g  |V|/eps^2=%.4g" % (t, eps, abs(e)/eps**3, abs(V)/eps**2))
# asymptotics: phi = sin(lam z_3): V(a_t)/(2 sqrt(pi) N^{3/2} M^2) -> 1
for X in (5., 20., 80.):
    lam = 1.7; t = np.arcsinh(X/lam); F = lam*np.cosh(t)*np.cosh(X*np.cos(al)); V = 2*np.pi*(np.mean(F**2)-np.mean(F)**2)
    M = np.sinh(X); N = lam*np.cosh(t)/np.tanh(X); print("X=%g ratio %.4f" % (X, V/(2*np.sqrt(np.pi)*N**1.5*M*M)))
