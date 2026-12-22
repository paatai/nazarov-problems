"""The key estimate (5.4) of the report: mu = S_N - 2S(N,B) + S_B satisfies  sum (1+k)^{-5/2} |mu_k|^2 <= C |grad h_N|^2.
For polytopes mu is explicit: atoms (faces), densities -l_e on the arcs dual to the edges, and the area measure (degree 0 only).
|mu_k|^2 = (2k+1)/(4 pi) int int P_k(u.v) dmu dmu.   Also the multipliers of the kernel |x-z|^{-3/4} of Lemma 5.1.  Evidence only."""
import numpy as np
from scipy.spatial import ConvexHull
from scipy.special import gammaln, eval_legendre
rng = np.random.default_rng(5)

def norms(P, K=80, q=8, scale_test=True):
    P = np.concatenate([P, -P]); H = ConvexHull(P); n = H.equations[:, :3]; F = H.simplices
    a = .5*np.linalg.norm(np.cross(P[F[:, 1]]-P[F[:, 0]], P[F[:, 2]]-P[F[:, 0]]), axis=1); e = {}
    for i, t in enumerate(F):
        for s in ((0, 1), (1, 2), (0, 2)): e.setdefault(tuple(sorted((t[s[0]], t[s[1]]))), []).append(i)
    E = np.array(list(e)); f = np.array(list(e.values())); l = np.linalg.norm(P[E[:, 0]]-P[E[:, 1]], axis=1); n1, n2 = n[f[:, 0]], n[f[:, 1]]
    th = np.arctan2(np.linalg.norm(np.cross(n1, n2), axis=1), np.sum(n1*n2, 1)); ok = th > 1e-9; n1, n2, l, th = n1[ok], n2[ok], l[ok], th[ok]
    s = 8*np.pi/np.sum(l*th)                                   # scaling: int h dsigma = (1/2) sum l_e theta_e = 4 pi
    l, a = l*s, a*s**2; V = P[np.unique(F)]*s
    m = 60000; k = np.arange(m)+.5; z = 1-2*k/m; ph = np.pi*(1+5**.5)*k; U = np.stack([np.sqrt(1-z*z)*np.cos(ph), np.sqrt(1-z*z)*np.sin(ph), z], 1)
    g2 = 0.0; eta = 0.0
    for u in np.array_split(U, 60): d = u@V.T; h = d.max(1); g2 += np.sum(np.sum(V[d.argmax(1)]**2, 1)-h**2); eta = max(eta, np.max(np.abs(h-1)))
    grad = np.sqrt(4*np.pi*g2/m)
    y, w = np.polynomial.legendre.leggauss(q); X = [n]; W = [a]
    for yy, ww in zip(y, w):
        t = th*(1+yy)/2; X.append((np.sin(th-t)[:, None]*n1+np.sin(t)[:, None]*n2)/np.sin(th)[:, None]); W.append(-l*th*ww/2)
    X = np.concatenate(X); W = np.concatenate(W); S = np.zeros(K+1); B = 1500
    for i in range(0, len(X), B):
        T = X[i:i+B]@X.T; p0 = np.ones_like(T); p1 = T.copy(); wi = W[i:i+B]
        for k in range(K+1):
            pk = p0 if k == 0 else p1
            S[k] += wi@(pk@W)
            if k >= 1: p0, p1 = p1, ((2*k+1)*T*p1-k*p0)/(k+1)
    k = np.arange(K+1); mu2 = np.maximum((2*k+1)/(4*np.pi)*S, 0); mu2[0] = (np.sum(W)+4*np.pi)**2/(4*np.pi)
    lam = np.array([2*np.pi if j == 0 else (-4*np.pi*eval_legendre(j, 0)/((j-1)*(j+2)) if j % 2 == 0 else 0) for j in k]); G2 = (lam/(2*np.pi))**2*mu2
    return eta, grad, np.sqrt(np.sum((1+k)**-2.5*mu2))/grad, np.sqrt(np.sum((1+k)**2.5*G2))/grad, np.sqrt(np.sum(k*(k+1)*G2))/grad, np.sqrt(np.sum(((1+k)**-2.5*mu2)[K//2:]))/grad

a = 3/8; k = np.arange(0, 21); y, w = np.polynomial.legendre.leggauss(4000); s = 1+y     # s = chord in (0,2), sigma{|x-z|<s} = pi s^2
num = np.array([np.sum(w*s**(-.75)*2*np.pi*s*eval_legendre(j, 1-s**2/2)) for j in k]); ex = 2*np.pi*2**(1-2*a)*np.exp(gammaln(1-a)-gammaln(a)+gammaln(k+a)-gammaln(k+2-a))
print('multipliers of |x-z|^{-3/4}: largest relative error of the formula %.1e;  gamma_k (1+k)^{5/4} between %.3f and %.3f for k <= 2000' % (np.max(np.abs(num/ex-1)), *(lambda r: (r.min(), r.max()))(2*np.pi*2**(1-2*a)*np.exp(gammaln(1-a)-gammaln(a)+gammaln(np.arange(2001)+a)-gammaln(np.arange(2001)+2-a))*(1+np.arange(2001))**1.25)))
R = lambda M: (lambda x: x/np.linalg.norm(x, axis=1)[:, None])(rng.normal(size=(M, 3)))
print('degrees <= 80.   N                 eta   |grad h|   |mu|_{H^-5/4}/|grad h|   |G|_{H^5/4}/|grad h|   |grad G|/|grad h|   part of the 2nd column from degrees >= 40')
def show(name, P): print('%-28s %8.4f %9.4f %14.4f %24.4f %20.4f %20.4f' % ((name,)+norms(P)), flush=True)
for M in (10, 20, 40, 80, 160, 320): show('random points, M=%d' % M, R(M))
for et in (.1, .03, .01): P = R(160); P[:6] *= 1+et; show('M=160, 6 peaks of height %.2f' % et, P)
for et in (.1, .03, .01): show('M=160, radii 1-%.2f*u' % et, R(160)*(1-et*rng.random(160))[:, None])
