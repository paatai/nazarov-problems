# Curated by Paata Ivanisvili
"""Lemmas 6, 7, 8 of constructor_A2.md on explicit origin-symmetric bodies of revolution in R^n (axis e_n, angle theta from the axis, sigma ~ sin^{n-2}).
A body K with prescribed even density f of S_K (w.r.t. Lebesgue measure on S) is explicit: r^{n-1} = (n-1) int_0^theta f sin^{n-2} cos, y = int_theta^{pi/2} f sin^{n-1}/r^{n-2}, h = r sin + y cos.
Lemma 6 is tested with f = G^{n+1}, G = 1/h_M, for arbitrary M (dual norms of l_p type, so K does not solve Problem 8 in general); Lemma 8 for arbitrary f >= 1-eps."""
import os
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1'); os.environ.setdefault('OMP_NUM_THREADS', '1')
import numpy as np
from scipy.special import gammaln
class Rev:
    def __init__(s, n, N=40001):
        s.n = n; s.th = np.linspace(0, np.pi/2, N); s.sn, s.cs = np.sin(s.th), np.cos(s.th); s.ls = np.log(np.maximum(s.sn, 1e-300)); w = np.exp((n-2)*s.ls); w[0] = 0 if n > 2 else 1
        c = np.ones(N); c[1:-1:2] = 4; c[2:-1:2] = 2; s.w = w*c; s.w /= s.w.sum()                     # Simpson weights of sigma on [0, pi/2]
    def E(s, f): return (s.w*f).sum()
    def body(s, f):                                                                                   # K from the density f: h, and rho as a function of theta
        n, th = s.n, s.th; g = f*np.exp((n-2)*s.ls)*s.cs; g[0] = 0 if n > 2 else f[0]; I = np.concatenate([[0], np.cumsum((g[1:]+g[:-1])/2*np.diff(th))]); lr = np.full(len(th), -np.inf); lr[1:] = np.log((n-1)*np.maximum(I[1:], 1e-300))/(n-1)
        ratio = np.where(th > 0, np.exp(np.maximum(s.ls-np.where(np.isfinite(lr), lr, 0), -700)), 0); k = max(3, int(np.searchsorted(I, 1e-280))+2); ratio[:k] = f[:k]**(-1/(n-1))   # sin/r near the pole: r ~ f^{1/(n-1)} sin
        r = np.where(np.arange(len(th)) < k, f**(1/(n-1))*s.sn, np.exp(np.where(np.isfinite(lr), lr, 0))); R1 = f*ratio**(n-2); q = s.sn*R1; J = np.concatenate([[0], np.cumsum((q[1:]+q[:-1])/2*np.diff(th))]); y = J[-1]-J
        h = r*s.sn+y*s.cs; al = np.arctan2(r, y); rho = np.interp(th, al, np.hypot(r, y)); return h, rho
def lp(R, p, a):                                                                                       # M with h_M = (sin^p + a cos^p)^{1/p}; rho_M from the dual norm
    q = p/(p-1); return (R.sn**p+a*R.cs**p)**(1/p), (R.sn**q+a**(-q/p)*R.cs**q)**(-1/q)
kap = lambda n: np.exp(n/2*np.log(np.pi)-gammaln(n/2+1))
if __name__ == "__main__":
    rng = np.random.default_rng(1); print("Lemma 6: n, M=(p,a): D_K, n log E_mu e^w, log E_mu e^{-nw}, sum, D_M, check of V1 = |K| e^{-gbar}/E_mu e^w against V1^n >= |K|^{n-1}|M|"); worst = 9
    for n in (3, 4, 6, 10, 30, 100, 300):
        R = Rev(n)
        for p, a in [(2.0, 1.0), (2.0, 1.7), (3.0, 1.0), (1.3, 1.0), (1.05, 2.0), (6.0, .5), (20.0, 3.0)]:
            hM, rM = lp(R, p, a); G = 1/hM; g = np.log(G); gb = R.E(g); f = G**(n+1); f = f/f.max(); h, rho = R.body(f); mu = G**n/R.E(G**n); w = np.log(h*G)-gb; c = R.E(mu*w); w = w-c; h = h*np.exp(-c); rho = rho*np.exp(-c)
            DK = -np.log(R.E(rho**n)*R.E(h**-float(n))); DM = -np.log(R.E(rM**n)*R.E(G**n)); a1 = n*np.log(R.E(mu*np.exp(w))); a2 = np.log(R.E(mu*np.exp(-n*w))); vol = abs(R.E(h*f*np.exp(-c*(n-1)))/R.E(rho**n)-1); worst = min(worst, DM-DK-a1-a2, DK+1e-6, a1, a2)
            d1 = R.E(abs(h**-float(n)-1)); lhs = R.E(abs(rho**n-1)); rhs = 2/(1-d1)-np.exp(-DK)/(1+d1)-1 if d1 < 1 else np.inf
            print("n=%3d p=%5.2f a=%.1f | D_K %.5f  %.5f  %.5f  sum %.5f <= D_M %.5f | volume formula error %.0e | Lemma 7(iii): |K-B| %.4f <= %.4f" % (n, p, a, DK, a1, a2, DK+a1+a2, DM, vol, lhs, rhs))
    print("smallest margin in Lemma 6 and of its non-negative terms: %.1e" % worst)
    print("Lemma 8: f >= 1-eps, even, otherwise arbitrary (bumps at the poles, at the equator, oscillating); max h, and the inequality h(u)-(1-eps) <= R n/(n+1) max(EQ,0) + (kappa_{n-1}/(kappa_n R)) h(u) for all u, R >= 1"); m = 9
    for n in (3, 4, 10, 30, 100):
        R = Rev(n); q = kap(n-1)/kap(n)
        for name, b in (("pole", lambda x: np.exp(-(x/.2)**2)), ("equator", lambda x: np.exp(-((x-np.pi/2)*n**.5)**2)), ("osc", lambda x: (1+np.cos(12*x))/2), ("minus pole", lambda x: 1-np.exp(-(x/.3)**2))):
            for e in (.3, .03, .001):
                f = 1-e+2*e*b(R.th); h, rho = R.body(f); EQ = R.E(h)-(1-e); marg = min((T*n/(n+1)*max(EQ, 0)+q*h/T-h+(1-e)).min() for T in (1, 2, 4, 8, 16, 64, 256, 1024)); m = min(m, marg)
                if e < .1: print("n=%3d %-10s eps=%.3f max h-1 = %+.5f  (eps sqrt n)^(1/2) = %.4f  EQ = %.5f <= 4 eps %s | margin %.1e" % (n, name, e, h.max()-1, (e*n**.5)**.5, EQ, EQ <= 4*e, marg))
    print("smallest margin in Lemma 8: %.1e" % m)
