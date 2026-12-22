"""Statement C: smoothing kernel (Poisson) and Lemma 1; Statement C': the two families of scales for mu_lambda."""
import numpy as np
from itertools import product
a, b = 1.1, 1.3
def Psi(t):
    t = np.asarray(t, float); out = np.zeros_like(t); m = (np.abs(t) > a) & (np.abs(t) < b); u = (np.abs(t[m])-a)/(b-a)
    out[m] = np.sign(t[m])*np.exp(4-1/(u*(1-u))); return out
tt = np.linspace(a, b, 4001); dt = tt[1]-tt[0]
h = lambda s: 2/np.pi*(Psi(tt)[None, :]*np.sin(np.outer(s, tt))).sum(1)*dt
c = 2/np.pi*(Psi(tt)/tt).sum()*dt
for M in (7., 31.3):
    n = np.arange(1, int(900*M)+1); hn = h(n/M)/M
    t = np.array([.5/M, 1.15/M, 1.2/M, 1.27/M, 2/M, 3.0]); t = np.r_[t, -t]
    err = max(abs((hn*np.sin(n*x)).sum()-Psi([x*M])[0]) for x in t)
    print('M=%5.1f  max |(1/M) sum h(n/M) sin(nt) - Psi(Mt)| = %.1e ;  (1/M) sum h(n/M) = %.6f,  c = %.6f' % (M, err, hn.sum(), c))
for lam in (0.2, 0.3, 0.33):
    L = 13; pts = np.sort(np.array([sum(w*lam**(i+1) for i, w in enumerate(om)) for om in product((0, 1), repeat=L)])); mass = 2.0**-L
    cnt = lambda x, r: mass*(np.searchsorted(pts, x+r, 'left')-np.searchsorted(pts, x-r, 'right'))
    for n in (2, 4, 6):
        ell, g = lam**(n+1)/(1-lam), lam**n*(1-2*lam)/(1-lam); K = 0.5*(1+(1-2*lam)/lam)
        r1, r2 = g, 0.5*(ell+g/K)
        A1 = np.mean(cnt(pts, 2*r1*(1-1e-12)) > 1.25*cnt(pts, r1*(1-1e-12))); A2 = np.mean(cnt(pts, K*r2) > (1+1e-9)*cnt(pts, r2))
        print('lambda=%.2f n=%d: share of x with mu(B(x,2r))>1.25 mu(B(x,r)) at r=g_n: %.3f ;  with mu(B(x,Kr))>mu(B(x,r)), K=%.3f, at r in (l_n, g_n/K): %.3f' % (lam, n, A1, K, A2))
