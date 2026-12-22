# Curated by Paata Ivanisvili
# Hostile audit A, Theorem 1 (reduction from k-planes in R^d to hyperplanes in R^(k+1)).
# K in R^d: body of revolution about R e, e = e_1.  For a k-plane H (random, or in special position) the numbers
#   max_x vol_k(K cap (H+x)),  x in H^perp (d-k free parameters),   and   vol_k(K|H)
# are computed directly in R^d: radial function of the section in H+x by root finding, support function restricted to H.
# They are compared with the values of the body of revolution in R^(k+1) with the same meridian, computed from the
# one-dimensional formulas (sections: slices of the body in R^(k+1); no use of formula (1.1) of the report).
# Last part: a pair of the type of Nazarov-Ryabogin-Zvavitch with d' = 4, placed in R^5 and R^6: equal M_3, unequal M_2.
import numpy as np
from numpy.polynomial import chebyshev as Ch, polynomial as Po
from scipy.optimize import minimize, minimize_scalar, brentq
from scipy.special import gamma
rng = np.random.default_rng(20261222)

class Rev:                                    # radius^2 of the slice as a function of the axial coordinate, on [lo,hi]
    def __init__(s, r2, lo, hi, h=None): s.r2, s.lo, s.hi, s.h = r2, lo, hi, h

def from_support(Hc):                         # meridian from h_K(v) = H(<v,e>), H polynomial
    H = np.array(Hc, float); H1 = Po.polyder(H); H2 = Po.polyder(H1)
    p = lambda y: Po.polyval(y, H) - y*Po.polyval(y, H1)
    q = lambda y: p(y) + (1-y*y)*Po.polyval(y, H2)
    X = lambda y: y*Po.polyval(y, H) + (1-y*y)*Po.polyval(y, H1)
    yy = np.linspace(-1, 1, 2001); assert p(yy).min() > 0 and q(yy).min() > 0
    lo, hi = X(-1.), X(1.)
    t = np.cos(np.pi*(np.arange(161)+.5)/161); XX = .5*(lo+hi)+.5*(hi-lo)*t
    y = np.array([brentq(lambda z: X(z)-x, -1, 1, xtol=1e-15) for x in XX])
    c = Ch.chebfit(t, (1-y*y)*p(y)**2, 90)
    return Rev(lambda x: Ch.chebval((2*x-lo-hi)/(hi-lo), c), lo, hi, lambda y: Po.polyval(y, H))

def radial(K, x0, W):                         # distances from x0 (inside K) to the boundary of K in the directions W (rows)
    def F(t):
        P = x0[None, :] + t[:, None]*W; a = np.clip(P[:, 0], K.lo, K.hi)
        out = np.sum(P[:, 1:]**2, 1) - K.r2(a)
        return np.where((P[:, 0] <= K.lo) | (P[:, 0] >= K.hi), np.maximum(out, 1e-3), out)
    lo = np.zeros(len(W)); hi = np.full(len(W), 4.)
    for _ in range(52):
        mid = .5*(lo+hi); s = F(mid) < 0; lo = np.where(s, mid, lo); hi = np.where(s, hi, mid)
    return .5*(lo+hi)

def sphere_rule(k):                           # quadrature on S^(k-1), k = 2, 3, 4
    if k == 2:
        a = 2*np.pi*np.arange(160)/160; return np.c_[np.cos(a), np.sin(a)], np.full(160, 2*np.pi/160)
    V, w = sphere_rule(k-1); g, wg = np.polynomial.legendre.leggauss(28 if k == 3 else 18)
    if k == 3: V, w = sphere_rule(2); V, w = V[::4], w[::4]*4
    th = np.pi*(g+1)/2; wt = wg*np.pi/2*np.sin(th)**(k-2)
    return np.concatenate([np.c_[np.full(len(V), np.cos(t)), np.sin(t)*V] for t in th]), np.concatenate([w*c for c in wt])

def section(K, B, x, k, rule):                # vol_k(K cap (H+x)), H spanned by the rows of B; 0 if x is not inside K
    if not (K.lo < x[0] < K.hi) or np.sum(x[1:]**2) >= K.r2(x[0]): return 0.
    V, w = rule; return np.sum(w*radial(K, x, V@B)**k)/k

def Mk_direct(K, B, k, rule):
    d = B.shape[1]; Q = np.linalg.svd(B)[2][k:]            # orthonormal basis of H^perp
    f = lambda c: -section(K, B, c@Q, k, rule)
    best = min((minimize(f, c0, method='Nelder-Mead', options=dict(xatol=1e-8, fatol=1e-13, maxiter=6000, maxfev=6000))
                for c0 in (np.zeros(d-k), .1*rng.normal(size=d-k))), key=lambda r: r.fun)
    return -best.fun

def Mk_low(K, s, k):                          # hyperplane section function of the body in R^(k+1), <u,e> = s
    kap = np.pi**((k-1)/2)/gamma((k+1)/2); g, w = np.polynomial.legendre.leggauss(200)
    x = 1-s*s
    if x < 1e-14: X = np.linspace(K.lo, K.hi, 4001); i = K.r2(X).argmax(); r = minimize_scalar(lambda z: -K.r2(z), bounds=(X[max(i-2,0)], X[min(i+2,4000)]), method='bounded', options=dict(xatol=1e-13)); return np.pi**(k/2)/gamma(k/2+1)*(-r.fun)**(k/2)
    def V(t):
        f = lambda X: K.r2(X) - (t-s*X)**2/x
        XX = np.linspace(K.lo, K.hi, 801); v = f(XX); j = v.argmax()
        if v[j] <= 0: return 0.
        a = K.lo if v[0] > 0 else brentq(f, XX[0], XX[j], xtol=1e-15); b = K.hi if v[-1] > 0 else brentq(f, XX[j], XX[-1], xtol=1e-15)
        ph = np.pi/2*g; X = .5*(a+b)+.5*(b-a)*np.sin(ph)
        return kap/np.sqrt(x)*np.sum(w*np.pi/2*.5*(b-a)*np.cos(ph)*np.maximum(f(X), 0)**((k-1)/2))
    r = minimize_scalar(lambda t: -V(t), bounds=(-.6, .6), method='bounded', options=dict(xatol=1e-10)); return -r.fun

def Pk_direct(K, B, k):                       # vol_k(K|H) from the support function restricted to H (k = 2, 3)
    if k == 2:
        n = 256; a = 2*np.pi*np.arange(n)/n; h = K.h((np.c_[np.cos(a), np.sin(a)]@B)[:, 0])
        c = np.fft.fft(h)/n; m = np.fft.fftfreq(n, 1/n); return np.pi*np.sum((1-m**2)*abs(c)**2)
    # k = 3: mixed-volume formula V = (1/3) int h * (h11 h22 - h12^2), via the profile of K_F: only e|H matters
    s1 = np.linalg.norm(B[:, 0]); g, w = np.polynomial.legendre.leggauss(80)     # h(v) = H(s1*z), z = <v,e'>
    c = Po.polyfit(np.linspace(-1, 1, 60), K.h(s1*np.linspace(-1, 1, 60)), 14); c1 = Po.polyder(c); c2 = Po.polyder(c1)
    p = Po.polyval(g, c)-g*Po.polyval(g, c1); q = p+(1-g*g)*Po.polyval(g, c2)
    return 2*np.pi/3*np.sum(w*Po.polyval(g, c)*p*q)

def Pk_low(K, s, k):                          # Cauchy's formula in R^(k+1), <u,e> = s; surface area density p^(k-1) q
    yy = np.linspace(-1, 1, 60); c = Po.polyfit(yy, K.h(yy), 14); c1 = Po.polyder(c); c2 = Po.polyder(c1)
    p = lambda y: Po.polyval(y, c)-y*Po.polyval(y, c1); q = lambda y: p(y)+(1-y*y)*Po.polyval(y, c2)
    g, w = np.polynomial.legendre.leggauss(300); th = np.pi/2*(g+1); wt = w*np.pi/2      # v = cos th e + sin th omega
    om = 2*np.pi**((k-1)/2)/gamma((k-1)/2); tot = 0.
    a = np.sqrt(1-s*s)
    for t, W in zip(th, wt):                  # integral over omega in S^(k-1), z = <omega,omega0>
        A, Bz = s*np.cos(t), a*np.sin(t)
        cut = [-1, 1] if Bz == 0 or abs(A/Bz) >= 1 else [-1, -A/Bz, 1]
        I = 0.
        for l, r in zip(cut[:-1], cut[1:]):
            ps = np.arcsin(l) + (np.arcsin(r)-np.arcsin(l))*(g+1)/2; ww = w*(np.arcsin(r)-np.arcsin(l))/2
            I += np.sum(ww*np.abs(A+Bz*np.sin(ps))*np.cos(ps)**(k-2))
        y = np.cos(t); tot += W*np.sin(t)**(k-1)*om*I*p(y)**(k-1)*q(y)
    return tot/2

if __name__ == '__main__':
    print('Curated by Paata Ivanisvili\n')
    K = from_support([1, .05, .10, .12, -.04, -.10])
    print('(1) one asymmetric body of revolution, k-planes H in R^d;  s = |projection of e onto H^perp|')
    for d, k, nr in ((4, 2, 3), (5, 2, 2), (5, 3, 2), (6, 4, 1)):
        rule = sphere_rule(k); cases = [np.linalg.qr(rng.normal(size=(d, k)))[0].T for _ in range(nr)]
        I = np.eye(d); cases += [I[:k], I[1:k+1]]                              # H contains e;  H orthogonal to e
        for j, B in enumerate(cases):
            s = np.sqrt(max(0., 1-np.sum(B[:, 0]**2))); a, b = Mk_direct(K, B, k, rule), Mk_low(K, s, k)
            line = '  d=%d k=%d %-9s s=%.4f  M_k direct %.9f  low-dim %.9f  diff %.1e' % (d, k, 'random' if j < nr else ('e in H' if j == nr else 'H perp e'), s, a, b, a-b)
            if k <= 3: pa, pb = Pk_direct(K, B, k), Pk_low(K, s, k); line += '   P_k direct %.9f low-dim %.9f diff %.1e' % (pa, pb, pa-pb)
            print(line, flush=True)
    print('(2) pair of the type of [NRZ13] (equimeasurable profiles, d\' = 4) in R^5: M_3 must agree, M_2 and M_4 need not')
    bump = lambda x, c, r: np.where(abs(x-c) < r, np.exp(-1/np.maximum(1-((x-c)/r)**2, 1e-300)), 0.)
    def prof(sg):
        eps = .002; f = lambda x: np.sqrt(np.maximum(1-x*x, 0)) + eps*(sg*(bump(x, .5, .12)-bump(x, -.5, .12)) + 2*bump(x, .82, .1)); return Rev(lambda x: f(x)**2, -1., 1.)
    K1, K2 = prof(1), prof(-1); rule = sphere_rule(3); rule2 = sphere_rule(2)
    B0 = rng.normal(size=(5, 3))
    for t in (0., .5, 1., 1.6, 3.):
        B = np.linalg.qr(B0 + t*np.outer(np.eye(5)[0], [1, -.5, .3]))[0].T; s = np.sqrt(max(0., 1-np.sum(B[:, 0]**2)))
        print('  d=5 s=%.4f  M_3: direct difference K1-K2 %.1e, low-dim %.1e;   M_2 (k=2, same s) low-dim difference %.2e;  M_4 low-dim difference %.2e' %
              (s, Mk_direct(K1, B, 3, rule)-Mk_direct(K2, B, 3, rule), Mk_low(K1, s, 3)-Mk_low(K2, s, 3), Mk_low(K1, s, 2)-Mk_low(K2, s, 2), Mk_low(K1, s, 4)-Mk_low(K2, s, 4)), flush=True)
