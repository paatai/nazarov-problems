# Curated by Paata Ivanisvili
# sanity tests of Lemmas 3.1, 3.2, 4.1, 4.3 and of the constants on two isotropic bodies (cube, cross-polytope) in R^5 and R^6, Monte Carlo
import numpy as np, math
from math import gamma, pi, sqrt
rng = np.random.default_rng(1)
def sph(N, n): g = rng.standard_normal((N, n)); return g/np.linalg.norm(g, axis=1)[:, None]
for n in (5, 6):
    kap = lambda k: pi**(k/2)/gamma(k/2+1); phn = kap(n-1)/kap(n)/sqrt(n+2); Yn = 1/sqrt(12)/phn; Mn = n/sqrt(2*(n+1)*(n+2))/phn
    ep = lambda p: gamma((p+1)/2)*gamma(n/2)/sqrt(pi)/gamma((n+p)/2)
    xs = (np.arange(20000)+.5)/20000
    def Ib(p, b): k = np.minimum(1, (1-xs)/(1-b)) if b < 1 else np.ones_like(xs); return (xs**p*k**(n-1)).mean()
    def Cp(p, b): return (n+p)/(n*ep(p)*(n+2)**(p/2))*Ib(p, b)/Ib(0, b)*(Ib(0, b)/Ib(2, b))**(p/2)
    Ph = lambda b: sqrt(Ib(2, b)/Ib(0, b))/(2*Ib(0, b))
    W = sph(1500000, n)
    for name in ('cube', 'cross'):
        rho0 = (lambda w: 1/np.abs(w).max(1)) if name == 'cube' else (lambda w: 1/np.abs(w).sum(1)); h0 = (lambda w: np.abs(w).sum(1)) if name == 'cube' else (lambda w: np.abs(w).max(1))
        r = rho0(W); sc = (r**(n-1)).mean()**(-1/(n-1)); r = r*sc; N = (r**n).mean(); lam = (r**(n+2)).mean()/N; q = sqrt(lam/(n+2)); s = sqrt(lam)/N
        U = np.vstack([sph(6, n), np.eye(n)[:1], np.ones((1, n))/sqrt(n)]); out = []
        for u in U:
            G = rng.standard_normal((400000, n)); G -= (G@u)[:, None]*u; G /= np.linalg.norm(G, axis=1)[:, None]; a = ((rho0(G)*sc)**(n-1)).mean(); h = h0(u[None])[0]*sc
            th = np.linspace(0, 1, 400); I = lambda j, t: (xs**j*(1-t*xs)**(n-1)).mean(); best = sqrt(3)
            for t in th:
                i0, i2 = I(0, t), I(2, t)
                if sqrt(i2/i0)/(2*i0) <= phn*s*a: best = max(best, sqrt(i0/i2))
            out.append((round(s*a, 3), round(h/q, 3), round(best, 3), h/q >= best-1e-2))
        r_, R_ = sqrt(3*lam/(n+2)), sqrt((n+1)*lam/2)
        bs = np.linspace(0, 1, 201); chk = []
        for p in (3, 4, 8, 12):
            C = np.array([Cp(p, b) for b in bs]); P = np.array([Ph(b)/phn for b in bs])
            v = min(max(C-l*P)+l*s for l in np.linspace(0, 60, 601)); chk.append((p, round((r**(n+p)).mean()/lam**(p/2)/N, 4), round(v, 4), round(C[0], 4)))
        C = np.array([Cp(1, b) for b in bs]); v1 = max(min(C+l*P)-l*s for l in np.linspace(0, 6, 301))
        print('n=%d %s: N %.4f lam %.4f s %.4f; rho in [%.3f,%.3f] inside [%.3f,%.3f]; Y %.3f M %.3f; (s a, h/q, chi_*):' % (n, name, N, lam, s, r.min(), r.max(), r_, R_, Yn, Mn), out)
        print('    moments (p, E rho^{n+p}/(lam^{p/2} N), bound (b), bound (a)):', chk, ' p=1:', round((r**(n+1)).mean()/sqrt(lam)/N, 5), '>=', round(v1, 5), '>=', round(C[0], 5))
