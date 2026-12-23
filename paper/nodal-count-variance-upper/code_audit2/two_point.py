# Curated by Paata Ivanisvili
# Audit 2.  Independent numerical checks of Section 2 (two-point formulas, block norms, isotropic correlation lemma).
# usage: python3 two_point.py
import numpy as np
from scipy.special import lpmv, gammaln, jv
rng = np.random.default_rng(1)
def lam(n, k, th):
    """lambda_k of the paper: ((n-k)!/(n+k)!)^(1/2) sin^k P_n^(k)(cos), no Condon-Shortley sign"""
    s = 1.0
    if k < 0: k, s = -k, (-1.0)**k
    if k > n: return 0.0*th
    return s*np.exp(.5*(gammaln(n-k+1)-gammaln(n+k+1)))*(-1.0)**k*lpmv(k, n, np.cos(th))
def E(n, k, X, x, u):                                    # E_k^{x,u} on unit vectors X (rows)
    w = np.cross(x, u); c = np.clip(X@x, -1, 1); return lam(n, k, np.arccos(c))*np.exp(1j*k*np.arctan2(X@w, X@u))
def T(n, th):
    """matrix t_jk = <E_k^y, E_j^x> computed by quadrature on the sphere (no recurrences used)"""
    N = 2*n+2; z, wz = np.polynomial.legendre.leggauss(N); ph = 2*np.pi*np.arange(2*N)/(2*N)
    Z, P = np.meshgrid(z, ph, indexing='ij'); W = np.repeat(wz[:, None], 2*N, 1)*2*np.pi/(2*N); s = np.sqrt(1-Z**2)
    X = np.stack([(s*np.cos(P)).ravel(), (s*np.sin(P)).ravel(), Z.ravel()], 1); W = W.ravel()
    a = rng.normal(size=3); x = a/np.linalg.norm(a); b = rng.normal(size=3); u = b-(b@x)*x; u /= np.linalg.norm(u)
    y = np.cos(th)*x+np.sin(th)*u; v = -np.sin(th)*x+np.cos(th)*u; ks = range(-n, n+1)
    A = np.array([E(n, k, X, x, u) for k in ks]); B = np.array([E(n, k, X, y, v) for k in ks])
    return (2*n+1)/(4*np.pi)*(np.conj(A)*W)@B.T          # inner product of H: (2n+1)/(4 pi) times L^2 of the unit sphere
for n in (3, 8, 15):
    nb = np.sqrt(n*(n+1)); al = lambda k: np.sqrt(max((n+k)*(n-k+1), 0)); worst = 0
    for th in (.3, 1.1, 2.0, 2.9):
        t = T(n, th); D = nb*np.sin(th); g = lambda j, k: t[j+n, k+n] if abs(j) <= n and abs(k) <= n else 0
        l0, l1 = lam(n, 0, th), lam(n, 1, th)
        e = [np.abs(t.imag).max(), np.abs(t@t.conj().T-np.eye(2*n+1)).max(), abs(g(0, 0)-l0), abs(g(1, 0)-l1), abs(g(0, 1)+l1), abs(g(1, 1)-l0-(1-np.cos(th))/D*l1)]
        for j in range(-n, n+1):
            for k in range(-n, n+1):
                e.append(abs(al(j+1)*g(j+1, k)+al(j)*g(j-1, k)-2*(j*np.cos(th)-k)/np.sin(th)*g(j, k)))
                e.append(abs(al(k+1)*g(j, k+1)+al(k)*g(j, k-1)-2*(j-k*np.cos(th))/np.sin(th)*g(j, k)))
        worst = max(worst, max(e))
    print("n = %2d: largest error in (2.4), (2.5), reality, unitarity: %.1e" % (n, worst))

def block(n, th, K):
    """block |j|,|k| <= K from (2.5) and (2.4); n = 0 means the plane with D = th"""
    if n == 0: return np.array([[jv(j-k, th) for k in range(-K, K+1)] for j in range(-K, K+1)])
    J = K+2; nb = np.sqrt(n*(n+1)); al = lambda k: np.sqrt((n+k)*(n-k+1)); c, s = np.cos(th), np.sin(th); t = {}
    l0, l1 = lam(n, 0, th), lam(n, 1, th); t[0, 0], t[1, 0], t[0, 1], t[1, 1] = l0, l1, -l1, l0+(1-c)/(nb*s)*l1
    for k in (0, 1):
        for j in range(1, K): t[j+1, k] = (2*(j*c-k)/s*t[j, k]-al(j)*t[j-1, k])/al(j+1)
        for j in range(0, -K, -1): t[j-1, k] = (2*(j*c-k)/s*t[j, k]-al(j+1)*t[j+1, k])/al(j)
    for j in range(-K, K+1):
        for k in range(1, K): t[j, k+1] = (2*(j-k*c)/s*t[j, k]-al(k)*t[j, k-1])/al(k+1)
        for k in range(0, -K, -1): t[j, k-1] = (2*(j-k*c)/s*t[j, k]-al(k+1)*t[j, k+1])/al(k)
    return np.array([[t[j, k] for k in range(-K, K+1)] for j in range(-K, K+1)])
print("Lemma 2.2(b),(c): max |t_jk| D^(1/2) for D >= 16K, max |t_jk - varpi| D^(3/2)/K^2 for D >= 16K^2; (2.8): max tau D/K, max kappa^2 D/K^2")
for n, K in ((400, 2), (400, 5), (2000, 5), (2000, 10), (0, 5), (0, 10), (0, 20)):
    m = [0, 0, 0, 0]; nb = np.sqrt(n*(n+1)) if n else None
    Ds = np.exp(np.linspace(np.log(16*K), np.log((.99*nb) if n else 1e5), 60))
    for D in Ds:
        for th in ((np.arcsin(D/nb), np.pi-np.arcsin(D/nb)) if n else (D,)):
            t = block(n, th, K); a = np.arange(-K, K+1); m[0] = max(m[0], np.abs(t).max()*D**.5)
            m[2] = max(m[2], max((t**2).sum(0).max(), (t**2).sum(1).max())*D/K); m[3] = max(m[3], np.linalg.norm(t, 2)**2*D/K**2)
            if D >= 16*K*K:
                l0, l1 = (lam(n, 0, th), lam(n, 1, th)) if n else (jv(0, D), jv(1, D)); om = l0-1j*l1
                va = np.array([[(.5*(om*1j**(j-k)+np.conj(om)*(-1j)**(j-k))).real for k in a] for j in a]); m[1] = max(m[1], np.abs(t-va).max()*D**1.5/K**2)
    print("  n = %4s K = %2d : %.2f  %.2f  %.2f  %.2f" % (n if n else "oo", K, *m))
print("formula (2.6): max over D >= 1 (both hemispheres) of D |omega (pi D/2)^(1/2) - exp(-i Phi)|")
for n in (5, 20, 100, 1000):
    nb = np.sqrt(n*(n+1)); th = np.linspace(np.arcsin(1/nb), np.pi-np.arcsin(1/nb), 20001); D = nb*np.sin(th); om = lam(n, 0, th)-1j*lam(n, 1, th)
    print("  n = %4d : %.3f" % (n, np.max(D*np.abs(om*np.sqrt(np.pi*D/2)-np.exp(-1j*((n+.5)*th-np.pi/4))))))
D = np.linspace(1, 500, 100001); print("  n =   oo : %.3f" % np.max(D*np.abs((jv(0, D)-1j*jv(1, D))*np.sqrt(np.pi*D/2)-np.exp(-1j*(D-np.pi/4)))))
