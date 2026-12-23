"""Section 3 of constructor_A.md, checked from the definitions.
t_kl=<E_l^y,E_k^x> is computed by expanding the rotated functions E_l^y in the basis E_k^x (least squares on a grid),
then compared with the recurrences (3.3), the initial values, the size bound of Lemma 3.2 and the operator norm of Corollary 3.3."""
import numpy as np
from scipy.special import gammaln, jv
def lam(n, th):                                   # lambda_k(theta), k=-n..n, stable recursion in the degree
    s, c = np.sin(th), np.cos(th); out = np.zeros((2*n+1, len(th)))
    for k in range(0, n+1):
        pk = np.exp(0.5*gammaln(2*k+1)-k*np.log(2)-gammaln(k+1)+k*np.log(np.maximum(s, 1e-300)))   # ((0)!/(2k)!)^.5 s^k P_k^(k)
        a = pk; b = np.sqrt(2*k+1)*c*pk if n > k else None
        for l in range(k+2, n+1):
            a, b = b, ((2*l-1)*c*b-np.sqrt((l-1)**2-k*k)*a)/np.sqrt(l*l-k*k)
        v = pk if n == k else b
        out[n+k] = v; out[n-k] = (-1)**k*v
    return out
rng = np.random.default_rng(1)
for n in (40, 120):
    N = 6*n; z = rng.uniform(-1, 1, N*3); ph = rng.uniform(0, 2*np.pi, N*3); th = np.arccos(z)
    k = np.arange(-n, n+1); nu = np.sqrt(n*(n+1))
    E = lam(n, th)*np.exp(1j*np.outer(k, ph))
    assert np.abs((np.abs(E)**2).sum(0)-1).max() < 1e-9
    P = np.stack([np.sin(th)*np.cos(ph), np.sin(th)*np.sin(ph), np.cos(th)])
    al = np.sqrt((n+k)*(n-k+1.0)); alp = np.sqrt((n-k)*(n+k+1.0))
    worst = 0; mx = 0; op = 0; init = 0
    for T in list(rng.uniform(0.15, np.pi-0.15, 6)):
        # y at angle T from the pole in direction phi=0; parallel transport of e: frame (e', e'^perp, y)
        e1 = np.array([np.cos(T), 0, -np.sin(T)]); e2 = np.array([0, 1, 0]); y = np.array([np.sin(T), 0, np.cos(T)])
        Q = np.stack([e1, e2, y])@P; thy = np.arccos(np.clip(Q[2], -1, 1)); phy = np.arctan2(Q[1], Q[0])
        Ey = lam(n, thy)*np.exp(1j*np.outer(k, phy))
        t = np.linalg.lstsq(E.T, Ey.T, rcond=None)[0]          # column l: coefficients of E_l^y, t[k,l]
        assert np.abs(t.imag).max() < 1e-7; t = t.real
        up = np.vstack([t[1:], np.zeros((1, 2*n+1))]); dn = np.vstack([np.zeros((1, 2*n+1)), t[:-1]])
        r1 = 0.5*(alp[:, None]*up+al[:, None]*dn)-((k[:, None]*np.cos(T)-k[None, :])/np.sin(T))*t
        upl = np.hstack([t[:, 1:], np.zeros((2*n+1, 1))]); dnl = np.hstack([np.zeros((2*n+1, 1)), t[:, :-1]])
        r2 = 0.5*(alp[None, :]*upl+al[None, :]*dnl)-((k[:, None]-k[None, :]*np.cos(T))/np.sin(T))*t
        worst = max(worst, np.abs(r1).max()/n, np.abs(r2).max()/n)
        L0 = lam(n, np.array([T])); l0, l1 = L0[n, 0], L0[n+1, 0]; D = nu*np.sin(T)
        init = max(init, abs(t[n, n]-l0), abs(t[n+1, n]-l1), abs(t[n, n+1]+l1), abs(t[n+1, n+1]-(l0+(1-np.cos(T))/(nu*np.sin(T))*l1)))
        for K in range(1, n//2):
            sub = t[n-K:n+K+1, n-K:n+K+1]
            if K*K <= D: mx = max(mx, np.abs(sub).max()*np.sqrt(D))
            op = max(op, np.linalg.norm(sub, 2)/min(1, K/np.sqrt(D)))
    print("n=%3d  residual of (3.3): %.1e   initial values: %.1e   max|t_kl|sqrt(D) (K^2<=D): %.3f   max ||t||/min(1,K/sqrt D): %.3f" % (n, worst, init, mx, op))
e = 0; op = 0
for D in np.geomspace(3, 3000, 60):
    for m in range(0, int(np.sqrt(D))+1):
        e = max(e, abs(jv(m, D)**2-(1+(-1)**m*np.sin(2*D))/(np.pi*D))*D*D/(1+m*m))
    for K in (1, 3, 10, 30):
        kk = np.arange(-K, K+1); op = max(op, np.linalg.norm(jv(kk[:, None]-kk[None, :], D), 2)/min(1, K/np.sqrt(D)))
print("plane: max |error in (3.2)| D^2/(1+m^2) for m^2<=D: %.3f    max ||t||/min(1,K/sqrt D): %.3f" % (e, op))
