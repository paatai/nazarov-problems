# Curated by Paata Ivanisvili
# Numerical checks for constructor.md (not used in the proofs): Lemma 8.2(a),(b) and the powers of h in Lemma 1.3(a),(c) (plane wave)
import numpy as np
from scipy.special import lpmv, gammaln
th = np.linspace(0, 2*np.pi, 4096, endpoint=False); w = np.stack([np.cos(th), np.sin(th)])
def gram(vs): V = np.array(vs); return (V @ V.conj().T).real/len(th)
e = lambda h: np.exp(1j*h*w[0])
for h in (1.0, .3, .1):  # for smaller h the rounding error is larger than det8
    v5 = [np.ones_like(th)+0j, 1j*w[0], 1j*w[1], -(w[0]**2-w[1]**2)/2, -w[0]*w[1]]
    q = [e(h), 1j*w[0]*e(h), 1j*w[1]*e(h)]
    d8 = np.linalg.det(gram(v5+q)); d6 = np.linalg.det(gram(v5[:3]+q))
    print('h=%.2f det8/h^16=%.3e det6/h^10=%.3e' % (h, d8/h**16, d6/h**10))
for n in (40, 80, 160):
    t = np.linspace(1e-3, np.pi-1e-3, 6001); s = n*np.sin(t); m = 0
    for k in range(0, n//8+1):
        c = np.exp(gammaln(n-k+1)-gammaln(n+k+1))*lpmv(k, n, np.cos(t))**2
        ok = s >= 2*max(k, 1); m = max(m, (c*s)[ok].max())
    r = n/6; T = 1/6; worst = -99
    for K in (int(2*r), int(3*r)):
        ks = np.arange(K+1, n+1); c = 2*sum(np.exp(gammaln(n-k+1)-gammaln(n+k+1)+2*np.log(abs(lpmv(k, n, np.cos(T)))+1e-300)) for k in ks)
        worst = max(worst, np.log(c+1e-300)-(4*r-2*K))
    print(n, 'max c_k s on {s>=2k}: %.3f' % m, ' log(tail)-(4r-2K): %.1f' % worst)
