# Curated by Paata Ivanisvili
# Paper audit 2 of paper/reflectionless-all-dimensions: tests of Theorem 1.3 and Lemma 5.2.
# Clusters that are spread out in many orthogonal directions: in the limit d -> infinity a finite measure on G = R x S^{d-1} becomes a finite family (u_i, g_i, m_i),
# |g_i| < 1, and the forms become Q = sum m_i m_j k(u_i-u_j, g_i.g_j), E = sum m_i m_j Phi(u_i-u_j, g_i.g_j), DIAGONAL INCLUDED (t_ii = |g_i|^2 < 1).
# So inf Q/E over m >= 0 has to be >= eta > 0 for kappa = (s+1)/2 (Theorem 1.3(b)), and over all real m for kappa <= 4 (Theorem 1.3(a)).
import numpy as np
from scipy.optimize import minimize, nnls
from scipy.linalg import eigh
from math import gamma
rng = np.random.default_rng(5)
def mats(s, kap, u, g):
    lam, h = (s-1)/2, kap/2; w = u[:, None]-u[None]; t = g @ g.T; D = 2*np.cosh(w)-2*t; D = D/np.exp(np.mean(np.log(np.diag(D))))
    P = D**(-lam); c = (2-2*t[0, 0])/D[0, 0]; return 2*D**(-lam-1)*(np.cosh((h-1)*w)-t*np.cosh(h*w))/c, P
def positive_min(K, P):         # approximate copositive minimum of m.K m / m.P m by projected iterations from several starts
    n = len(K); best = 1e9; d = 1/np.sqrt(np.diag(P)); K = K*np.outer(d, d); P = P*np.outer(d, d)
    for st in range(6):
        m = rng.uniform(0, 1, n)**4+1e-12
        for it in range(400):
            q = m @ K @ m/(m @ P @ m); gr = 2*(K @ m-q*(P @ m)); step = .3/(1+it/60)/max(1e-12, np.abs(gr).max())*m.max(); m = np.maximum(m-step*gr, 0); m /= np.linalg.norm(m)
        best = min(best, m @ K @ m/(m @ P @ m))
    return best
def sample(n, dim, su, sp): 
    u = su*rng.normal(size=n); r = 1-10**rng.uniform(-3, -.05, n); base = rng.normal(size=dim); g = base/np.linalg.norm(base)+sp*rng.normal(size=(n, dim)); g = g/np.linalg.norm(g, axis=1, keepdims=True)*np.sqrt(np.maximum(r, 1e-3))[:, None]; return u, g
print('Curated by Paata Ivanisvili')
for s, kap in ((7, 4), (8, 4.5), (9, 5), (12, 6.5), (15, 8), (23, 12), (31, 16), (60, 30.5)):
    lo, ls = 1e9, 1e9
    for tr in range(80):
        u, g = sample(24, rng.integers(1, 6), rng.choice([.03, .1, .3, 1]), rng.choice([0, .05, .3, 1])); K, P = mats(s, kap, u, g); K = (K+K.T)/2
        lo = min(lo, positive_min(K, P)); D = 1/np.sqrt(np.diag(P)); ls = min(ls, eigh(K*np.outer(D, D), P*np.outer(D, D)+1e-9*np.eye(len(P)), eigvals_only=True)[0])
    print('kappa=(s+1)/2, s=%s: min Q/E over positive weights %.4f, over signed weights %.4f' % (s, lo, ls))
for s, kap in ((6, 4), (12, 4), (40, 4), (5, 3.5), (3, 1.5)):
    ls = 1e9
    for tr in range(200):
        u, g = sample(20, rng.integers(1, 6), rng.choice([.03, .1, .3, 1]), rng.choice([0, .05, .3, 1])); K, P = mats(s, kap, u, g); D = 1/np.sqrt(np.diag(P)); ls = min(ls, eigh((K+K.T)/2*np.outer(D, D), P*np.outer(D, D)+1e-9*np.eye(len(P)), eigvals_only=True)[0])
    print('kappa=%s, s=%s: min Q/E over signed weights %.4f%s' % (kap, s, ls, ', 1-4/(s-1) = %.4f' % (1-4/(s-1)) if kap == 4 else ''))
def two(s, th, u, t0):          # Q/E for two equal clusters at the distances 1 and e^u (Section 10, item (3)), normalised by k(0,t0) = Phi(0,t0)
    lam, h = (s-1)/2, th*(s-1)/2; L = np.log((2*np.cosh(u)-2*t0)/(2-2*t0)); br = .5*(np.exp(-u)-t0)+.5*np.exp(-2*h*u)*(np.exp(u)-t0)
    P1 = np.exp(-lam*L); return (1+2*np.exp(h*u-(lam+1)*L)*br/(2-2*t0))/(1+P1)
for th in (.5, .55, .6, .7): print('kappa=%s(s-1), two equal clusters, min of Q/E:' % th, [(s, float('%.3g' % min(two(s, th, uu, np.exp(-uu)*(1+dt)) for uu in np.linspace(.02, 1, 99) for dt in (3e-4, 1e-3, 3e-3, .01, .03, .06) if np.exp(-uu)*(1+dt) < 1))) for s in (50, 200, 800, 3000, 12000)])
def tensor_heat(s, d, n=25):    # Lemma 5.2 for Gaussian smearing: |z|^{1-s} and |z|^{-s-1} as integrals of Gaussians; the smeared form has to be >= 0
    x = rng.normal(size=(n, d)); m = rng.uniform(.2, 1, n); a = rng.normal(size=(n, d)); v = .02; tot = 0; ab = 0
    z = x[:, None]-x[None]; r2 = (z**2).sum(-1); aa = a @ a.T; az = np.einsum('id,ijd->ij', a, z)*np.einsum('jd,ijd->ij', a, z); lu = np.linspace(-14, 14, 4001)
    for u in np.exp(lu):
        q = u/(1+4*u*v); f = (1+4*u*v)**(-d/2); g = np.exp(-q*r2)*f
        T1 = u**((s-3)/2)/gamma((s-1)/2)*g*aa/(s-1); T2 = u**((s-1)/2)/gamma((s+1)/2)*g*((q/u)**2*az+(1-q/u)/(2*u)*aa)
        tot += (np.outer(m, m)*(T1-T2)).sum()*u; ab += (np.outer(m, m)*np.abs(T1-T2)).sum()*u
    return tot/ab
print('Lemma 5.2, smeared form divided by the sum of the absolute values (has to be >= 0):', ['%.2f' % tensor_heat(s, d) for s, d in ((2, 3), (2.5, 3), (3, 4), (4.2, 5), (6, 8)) for _ in range(2)])
