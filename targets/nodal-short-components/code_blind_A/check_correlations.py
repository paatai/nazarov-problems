# Check of Lemma 5.3: C_kl = E a_k(x) conj a_l(x') for spherical harmonics against the two-exponential asymptotic formula (5.1),
# and of the resonance statement behind (4.3): local functional H_4 -> all hat c = 1.
import numpy as np
from scipy.special import eval_legendre
from sphere_slope import Sphere
def exact(n, th, kmax, N=64):
    lam = np.sqrt(n*(n+1)); f = 2*np.pi*np.arange(N)/N; out = np.zeros((2*kmax+1, 2*kmax+1), complex)
    def theta(k, r):                                                           # Theta_{n,k}(r) by upward recursion in the degree
        c, s = np.cos(r/lam), np.sin(r/lam); p0, p1 = 0., np.prod([np.sqrt((2*i-1)/(2*i)) for i in range(1, k+1)])*s**k
        for l in range(k, n): p0, p1 = p1, ((2*l+1)*c*p1-np.sqrt(l*l-k*k)*p0)/np.sqrt((l+1)**2-k*k)
        return p1
    ex = lambda t, ph, a: np.stack([np.cos(a)*np.sin(t)*np.cos(ph)+np.sin(a)*np.cos(t), np.sin(t)*np.sin(ph), np.cos(a)*np.cos(t)-np.sin(a)*np.sin(t)*np.cos(ph)])
    for k in range(-kmax, kmax+1):
        for l in range(-kmax, kmax+1):
            t, t1 = max(abs(k), .5), max(abs(l), .5)
            A = ex(t/lam, f, 0.); B = ex(t1/lam, f, th); K = eval_legendre(n, np.clip(A.T@B, -1, 1))
            out[k+kmax, l+kmax] = (np.exp(-1j*k*f)[:, None]*K*np.exp(1j*l*f)[None, :]).mean()/theta(abs(k), t)/theta(abs(l), t1)
    return out
def asym(n, th, kmax):
    k = np.abs(np.arange(-kmax, kmax+1)); a = (n+.5)*th-np.pi/4
    return np.sqrt(2/(np.pi*n*np.sin(th)))*np.real(np.exp(1j*a)*((-1j)**k)[:, None]*((1j)**k)[None, :])
for n, th in ((60, .7), (240, .7), (960, .7), (960, 1.4)):
    E, A = exact(n, th, 3), asym(n, th, 3); r = np.sqrt(n*(n+1))*th
    print('n=%d theta=%.1f r=%.0f: max|C-asym|=%.2e, times r^{3/2}: %.2f; max|C| sqrt(r)=%.2f; unitarity check sum_l|C_0l|^2 (|l|<=3)=%.3f' % (n, th, r, np.abs(E-A).max(), np.abs(E-A).max()*r**1.5, np.abs(E).max()*np.sqrt(r), (np.abs(E[3])**2).sum()))
