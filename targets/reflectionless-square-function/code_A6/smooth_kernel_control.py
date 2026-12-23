# Curated by Paata Ivanisvili
# NOTE_integrated_positivity.md, control (c): for W(r)=-exp(-r^2) (smooth at 0) the integral of R^s rho.(K_W*rho) rho is negative for a small blob inside a shell (shell = many blobs on a sphere)
import numpy as np
from corr import mix
s = 1.45; As, Cs = mix(s, s, 110, -22, 54)
def T(m, h, X, A2, C2):
    h2 = h*h; N = len(m); al = As[None, :]/(1+2*As[None, :]*h2[:, None]); ca = Cs[None, :]*(1+2*As[None, :]*h2[:, None])**(-2.5)*m[:, None]
    be = A2[None, :]/(1+2*A2[None, :]*h2[:, None]); cb = C2[None, :]*(1+2*A2[None, :]*h2[:, None])**(-2.5)*m[:, None]; tot = 0
    for i in range(N):
        D = X[i]-X; g = D@D.T; v = 1/(2*h2[i])
        for k in range(N):
            B = be[k]; 
            for q in range(len(B)):
                S = v+al+B[q]; b2 = al**2*np.diag(g)[:, None]+B[q]**2*g[k, k]+2*al*B[q]*g[:, k][:, None]
                E = np.exp(-(v*al*np.diag(g)[:, None]+v*B[q]*g[k, k]+al*B[q]*(np.diag(g)+g[k, k]-2*g[:, k])[:, None])/S)*(v/S)**1.5
                tj = -(al*np.diag(g)[:, None]+B[q]*g[:, k][:, None])/S; tk = -(al*g[:, k][:, None]+B[q]*g[k, k])/S; t2 = b2/S**2+1.5/S
                tot += m[i]*cb[k, q]*np.sum(ca*E*(t2+tj+tk+g[:, k][:, None]))
    return tot
P = np.array([v for v in np.vstack([np.eye(3), -np.eye(3)])])*2.2
cube = np.array([[a, b, c] for a in (1, -1) for b in (1, -1) for c in (1, -1)])/np.sqrt(3)*2.2; Sh = np.vstack([P, cube]); n = len(Sh)
for h0, m0 in ((1e-6, 0.008), (1e-8, 0.008), (1e-9, 0.008), (1e-10, 0.008)):
    m = np.concatenate([[m0], np.full(n, 1./n)]); h = np.concatenate([[h0], np.full(n, 0.5)]); X = np.vstack([[0, 0, 0], Sh])
    print('Gaussian W: blob radius %.0e, blob mass %.3f, shell mass 1: T = %.5f;  shell alone %.5f' % (h0, m0, T(m, h, X, np.array([1.]), np.array([2.])), T(m[1:], h[1:], X[1:], np.array([1.]), np.array([2.]))), flush=True)
