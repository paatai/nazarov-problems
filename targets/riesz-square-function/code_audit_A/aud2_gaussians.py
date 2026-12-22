# Curated by Paata Ivanisvili
"""Hostile audit A, script 2: the identity and the sign of Q_x on mixtures of anisotropic Gaussians.

mu = sum_i w_i N(m_i, diag(v_i)) in R^d (weights of any sign).  With U(y) = int |y-z|^{1-s} dmu(z)

   Q_x(mu) := iint B_x dmu dmu = 2 int |y-x|^{-s-1} [ U(y)-U(x)-(y-x).grad U(y) ] dmu(y),
   E(mu)   := int |R^s mu|^2 dmu = (s-1)^{-2} int |grad U|^2 dmu.

Both powers are written as Gamma integrals of Gaussians, so that Q_x and E are two-dimensional
integrals of explicit functions (trapezoidal rule in logarithmic variables).  No spectral formula is used.

 (A) Theorem 2(a) for thin Gaussians near one 2-plane and near two transversal 2-planes in R^4, s=2
     and other s:  int Q_x dmu(x) against 2(s-1) E(mu);
 (B) sign of Q_x for random mixtures with weights of both signs, good pairs;
 (C) a positive mixture with Q_x < 0 for the bad pair (12,6), and the same family for good pairs.
"""
import numpy as np
from scipy.special import gammaln
import sys, time

def grid(lo, hi, h):
    a = np.arange(lo, hi+h/2, h)
    return a, np.exp(a), h

def Q0(w, m, v, s, h=0.3, lo=-34., hi=26.):
    """Q_x at x=0 for the mixture (w, m, v): arrays (n,), (n,d), (n,d)"""
    n, d = m.shape
    la, u, _ = grid(lo, hi, h); lb, t, _ = grid(lo, hi, h)
    Uu = u[:, None]; Tt = t[None, :]
    tot = np.zeros((len(u), len(t)))
    for i in range(n):
        J = np.ones(len(u))
        for j in range(d):
            J = J*np.exp(-u*m[i, j]**2/(1+2*u*v[i, j]))/np.sqrt(1+2*u*v[i, j])
        for k in range(n):
            lg = np.zeros((len(u), len(t))); S = np.zeros_like(lg); lg0 = np.zeros(len(t))
            for j in range(d):
                a = Tt/(1+2*Tt*v[k, j]); c = m[k, j]
                P = Uu+a+1/(2*v[i, j]); q = 2*a*c+m[i, j]/v[i, j]
                yb = q/(2*P)
                lg += -0.5*np.log(2*v[i, j]*P) + q*q/(4*P)-a*c*c-m[i, j]**2/(2*v[i, j]) - 0.5*np.log(1+2*Tt*v[k, j])
                S += 2*a*(yb*yb+1/(2*P)-c*yb)
                lg0 += -a[0]*c*c-0.5*np.log(1+2*t*v[k, j])
            tot += w[i]*w[k]*(np.exp(lg)*(1+S)-J[:, None]*np.exp(lg0)[None, :])
    wt = np.exp((s+1)/2*la)[:, None]*np.exp((s-1)/2*lb)[None, :]
    return 2*np.exp(-gammaln((s-1)/2)-gammaln((s+1)/2))*(wt*tot).sum()*h*h

def energy(w, m, v, s, h=0.3, lo=-34., hi=26.):
    """int |R^s mu|^2 dmu"""
    n, d = m.shape
    lb, t, _ = grid(lo, hi, h)
    A = t[:, None]; B = t[None, :]
    tot = np.zeros((len(t), len(t)))
    for i in range(n):
        for k in range(n):
            for l in range(n):
                lg = np.zeros((len(t), len(t))); S = np.zeros_like(lg)
                for j in range(d):
                    a = A/(1+2*A*v[k, j]); b = B/(1+2*B*v[l, j]); c = m[k, j]; e = m[l, j]
                    P = a+b+1/(2*v[i, j]); q = 2*a*c+2*b*e+m[i, j]/v[i, j]; yb = q/(2*P)
                    lg += (-0.5*np.log(2*v[i, j]*P)+q*q/(4*P)-a*c*c-b*e*e-m[i, j]**2/(2*v[i, j])
                           - 0.5*np.log(1+2*A*v[k, j])-0.5*np.log(1+2*B*v[l, j]))
                    S += 4*a*b*(yb*yb+1/(2*P)-(c+e)*yb+c*e)
                tot += w[i]*w[k]*w[l]*np.exp(lg)*S
    wt = np.exp((s-1)/2*lb)[:, None]*np.exp((s-1)/2*lb)[None, :]
    return np.exp(-2*gammaln((s-1)/2))*(wt*tot).sum()*h*h/(s-1)**2

def meanQ2(w, V, s, n1=20, n2=14):
    """int Q_x dmu(x) for centred Gaussians in R^4 with variances (a,a,b,b): Q_x depends only on
    (|x'|,|x''|); graded Gauss-Legendre rule in the two radii."""
    x, g = np.polynomial.legendre.leggauss(8)
    def radial(var, scales):
        """nodes and weights for the law of |x'|, x' ~ N(0, var I_2), graded at the given scales"""
        pts = [0.]+sorted(set(scales))
        R = []; W = []
        for a, b in zip(pts[:-1], pts[1:]):
            r = a+(b-a)*(x+1)/2; ww = (b-a)/2*g*r/var*np.exp(-r*r/(2*var)); R += list(r); W += list(ww)
        return np.array(R), np.array(W)
    tot = 0.; mn = np.inf; m0 = np.zeros((len(w), 4))
    for i in range(len(w)):
        a, b = V[i, 0], V[i, 2]
        small = np.sqrt(V.min()); big = np.sqrt(V.max())
        sc = [small, 3*small, 7*small, 1.5*big, 3.2*big, 7*big]
        r1, w1 = radial(a, [q for q in sc if q <= 7.01*np.sqrt(a)]); r2, w2 = radial(b, [q for q in sc if q <= 7.01*np.sqrt(b)])
        for p, wp in zip(r1, w1):
            for q, wq in zip(r2, w2):
                if wp*wq < 1e-9: continue
                X = np.array([p, 0, q, 0.])
                val = Q0(w, m0-X, V, s, h=0.4); mn = min(mn, val); tot += w[i]*wp*wq*val
    return tot, mn

def radial_pair(d, s, T, h=0.25):
    """form of two centred radial Gaussians with standard deviations 1 and e^T (variance/d per coordinate)
    multiplied by e^{sT}: the kernel beta_G(T) of the convolution form on radial mixtures"""
    lo, hi = -24-2*abs(T), 24+2*abs(T)
    la = np.arange(lo, hi, h); u = np.exp(la)
    vi, vk = 1/d, np.exp(2*T)/d
    a = u/(1+2*u*vk); X = 1+2*u*vi
    de = 2*a[None, :]*vi/X[:, None]
    lgw = (s+1)/2*la[:, None]+(s-1)/2*la[None, :]-d/2*np.log(X)[:, None]-d/2*np.log1p(2*u*vk)[None, :]
    val = np.exp(lgw)*np.expm1(-d/2*np.log1p(de)+np.log1p(d*de/(1+de)))
    return 2*np.exp(-gammaln((s-1)/2)-gammaln((s+1)/2)+s*T)*val.sum()*h*h*1.0

if __name__ == "__main__":
    t0 = time.time()
    print("(A) int Q_x dmu against 2(s-1) int |R^s mu|^2 dmu, d=4")
    for s in (2.0, 1.5, 2.5):
        for name, V in [("one thin 2-plane", [[1, 1, .04, .04]]), ("two transversal thin 2-planes", [[1, 1, .04, .04], [.04, .04, 1, 1]])]:
            V = np.array(V, float); w = np.ones(len(V)); m = np.zeros((len(V), 4))
            L, mn = meanQ2(w, V, s)
            R = 2*(s-1)*energy(w, m, V, s)
            print("  s=%.1f %-30s int Q = %.8f   2(s-1)E = %.8f   rel.diff %.1e   min Q_x at the nodes %.4f   (%.0f s)" % (s, name, L, R, abs(L-R)/R, mn, time.time()-t0), flush=True)
    print("(B) random mixtures with weights of both signs: Q_x divided by the sum of the forms of the single terms")
    rng = np.random.default_rng(7)
    for d, s in [(2, 1.2), (2, 1.8), (3, 1.5), (3, 2.0), (4, 2.0), (5, 2.0), (5, 2.5), (5, 3.0), (6, 3.0), (8, 4.0), (10, 5.0), (11, 5.0), (11, 5.5)]:
        lo = np.inf; hi = 0; neg = 0; N = 100
        for _ in range(N):
            n = rng.integers(1, 5)
            w = rng.normal(size=n); sc = np.exp(rng.uniform(-3, 3, size=n))
            m = rng.normal(size=(n, d))*sc[:, None]*rng.choice([0.3, 1.0, 3.0])/np.sqrt(d); v = (sc[:, None]*np.exp(rng.uniform(-1.5, 1.5, size=(n, d))))**2/d
            w = w*sc**s
            q = Q0(w, m, v, s, h=0.4); q1 = sum(Q0(np.array([abs(w[i])]), m[i:i+1], v[i:i+1], s, h=0.4) for i in range(n))
            lo = min(lo, q/q1); hi = max(hi, q/q1); neg += q <= 0
        print("  d=%2d s=%.1f: %d trials, non-positive values %d, ratio between %.3e and %.3e  (%.0f s)" % (d, s, N, neg, lo, hi, time.time()-t0), flush=True)
    print("(C) positive radial mixtures sum_j s_j^s (1+cos(tau log s_j)) chi_j N(0, s_j^2/d), log s_j = j/2, |j|<=J: Q_0 / norm")
    for d, s, tau in [(12, 6.0, 0.5), (12, 5.5, 0.3), (12, 5.0, 0.3), (11, 5.5, 0.3), (16, 4.0, 0.35), (15, 4.0, 0.3), (30, 3.0, 0.3)]:
        step = 0.5; Js = (30, 60, 120)
        bG = np.array([radial_pair(d, s, k*step) for k in range(-2*Js[-1], 2*Js[-1]+1)]) if False else None
        ks = np.arange(0, 2*Js[-1]+1); bp = np.zeros(len(ks)); bm = np.zeros(len(ks))
        for k in ks:
            if k*step > 25: break
            bp[k] = radial_pair(d, s, k*step); bm[k] = radial_pair(d, s, -k*step)
        res = []
        for J in Js:
            j = np.arange(-J, J+1); chi = np.cos(np.pi*j/(2*J+2))**2; f = chi*(1+np.cos(tau*step*j))
            D = j[:, None]-j[None, :]; Bm = np.where(D >= 0, bp[np.abs(D)], bm[np.abs(D)])
            res.append(f@Bm@f/np.sum(f*f))
        print("  d=%2d s=%.1f tau=%.2f  J=%s : %s   (%.0f s)" % (d, s, tau, Js, "  ".join("% .5e" % r for r in res), time.time()-t0), flush=True)
