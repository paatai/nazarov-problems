# Curated by Paata Ivanisvili
# Test of (3.1)/(3.8) with the exponents s1 = s-kappa_R and s, kappa_R = 2-2e, for positive measures nu = sum w_i N(p_i, tau_i^2)
# in cases where (P) fails: form J = int (K_{s1}*nu).(K_s*nu) dnu against
# h'(nu) = int int int (|x-y|^2+|x-z|^2)^{-(s-kappa_R/2)} dnu^3  (comparable with h(nu), constants between 1 and 2^{s}).
import numpy as np
from scipy.special import gamma
rng = np.random.default_rng(11)
def field_nodes(sig, L=18.0, n=90):
    lam = (sig-1)/2; ca = 1/gamma(lam)
    x, wx = np.polynomial.legendre.leggauss(n); U = L*x; t = np.exp(U)
    return t, 2*ca/(sig-1)*t**(lam+1)*L*wx
def J(d, s1, s2, P, w, tau):
    t, a = field_nodes(s1); u, b = field_nodes(s2); K = len(w); tot = 0.0
    for i in range(K):
        Ti = t/(1+2*t*tau[i]**2); ai = a*(1+2*t*tau[i]**2)**(-d/2-1)
        for j in range(K):
            Uj = u/(1+2*u*tau[j]**2); bj = b*(1+2*u*tau[j]**2)**(-d/2-1)
            for k in range(K):
                g = 1/(2*tau[k]**2)
                A = Ti[:, None]+Uj[None, :]+g
                # centre coordinates at p_k
                pi, pj = P[i]-P[k], P[j]-P[k]
                m = (Ti[:, None]*1.0, Uj[None, :]*1.0)
                pii, pjj, pij = pi @ pi, pj @ pj, pi @ pj
                m2 = (m[0]**2*pii+m[1]**2*pjj+2*m[0]*m[1]*pij)/A**2
                mpi = (m[0]*pii+m[1]*pij)/A; mpj = (m[0]*pij+m[1]*pjj)/A
                ex = -(m[0]*pii+m[1]*pjj)+A*m2
                val = (g/A)**(d/2)*np.exp(ex)*(d/(2*A)+m2-mpi-mpj+pij)
                tot += w[i]*w[j]*w[k]*(ai @ val @ bj)
    return tot
def hprime(d, q, P, w, tau, n=200, L=18.0):
    x, wx = np.polynomial.legendre.leggauss(n); U = L*x; t = np.exp(U); W = L*wx*t**q/gamma(q); K = len(w); tot = 0.0
    for k in range(K):
        g = 1/(2*tau[k]**2)
        for i in range(K):
            a = t/(1+2*t*tau[i]**2); fa = (1+2*t*tau[i]**2)**(-d/2)
            for j in range(K):
                b = t/(1+2*t*tau[j]**2); fb = (1+2*t*tau[j]**2)**(-d/2)
                pi, pj = P[i]-P[k], P[j]-P[k]; A = a+b+g
                ex = -(a*(pi @ pi)+b*(pj @ pj))+((a**2)*(pi @ pi)+(b**2)*(pj @ pj)+2*a*b*(pi @ pj))/A
                tot += w[i]*w[j]*w[k]*np.sum(W*fa*fb*(g/A)**(d/2)*np.exp(ex))
    return tot
for d, s in [(12, 5.5), (12, 7.5), (13, 7.0), (14, 8.0), (15, 8.5), (15, 6.2), (20, 4.5), (20, 5.0), (40, 4.9), (40, 5.0)]:
    e = 0.2 if s != int(s) else 0.2
    kap = 2-2*e; mn = 1e99; mneg = 0
    for trial in range(40):
        K = rng.integers(2, 5)
        kind = trial % 3
        P = rng.normal(size=(K, d))*np.exp(rng.uniform(-1.5, 1.5))
        if kind == 1: P = np.outer(np.arange(K)+rng.uniform(-.2, .2, K), P[0])    # collinear
        if kind == 2: P = P/np.linalg.norm(P, axis=1)[:, None]; P[0] = 0
        w = np.exp(rng.uniform(-3, 3, K)); tau = np.exp(rng.uniform(-2.0, 0.5, K))
        q = J(d, s-kap, s, P, w, tau)/hprime(d, s-kap/2, P, w, tau)
        mn = min(mn, q); mneg += q <= 0
    one = J(d, s-kap, s, np.zeros((1, d)), [1.0], [1.0])/hprime(d, s-kap/2, np.zeros((1, d)), [1.0], [1.0])
    print(d, s, "kappa_R %.2f  min J/h' = %.4f (one cluster %.4f), negative cases %d" % (kap, mn, one, mneg))
