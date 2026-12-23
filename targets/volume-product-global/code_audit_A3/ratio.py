# Curated by Paata Ivanisvili
"""Theorem 4 of constructor_A3.md on explicit bodies of revolution K in R^n (linear position irrelevant: D(M) and delta(K,M) are linearly invariant).
K is given by its radial function rho(alpha), alpha = angle to the axis (piecewise smooth bodies allowed: edges carry no surface measure).  G = mean of rho^{n-1} over great subspheres (normalized), h_M = 1/G.
V1(K,M) = (1/n) int_{bd K} h_M(nu) = const int h_M(theta(alpha)) r^{n-2} ds;  rho_M(alpha) = min over theta of h_M(theta)/cos(theta-alpha).  D = -log(E rho_M^n E h_M^{-n}), delta = n log V1 - (n-1) log|K| - log|M|.
Test of the error: ellipsoids (D = delta = 0).  Part 1: h_K = 1 + e P_k against second order theory; Part 2: bodies far from the ball."""
import os
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1'); os.environ.setdefault('OMP_NUM_THREADS', '1')
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.special import gammaln
from numpy.polynomial.legendre import leggauss
def composite(breaks, m=40, deg=12):                                       # Gauss nodes on [0, pi/2], graded to nothing, broken at the edges of K
    x, w = leggauss(deg); X, W = [], []
    for a, b in zip(breaks[:-1], breaks[1:]):
        g = np.linspace(a, b, m+1); h = (g[1:]-g[:-1])/2; X.append((g[:-1, None]+h[:, None]*(x+1)).ravel()); W.append((h[:, None]*w).ravel())
    return np.concatenate(X), np.concatenate(W)
class Test:
    def __init__(s, n): s.n = n; x, w = composite([0, .3, .8, np.pi/2], 60); u = (n-3)*np.log(np.cos(x)); s.t = np.sin(x); s.w = w*np.exp(u); s.Zw = s.w.sum(); s.w /= s.Zw; s.split = True; e = np.concatenate([[0], 2.0**-np.arange(16, 3.9, -1), np.arange(2, 33)/32]); q, z = leggauss(10); hh = np.diff(e)/2; s.graded = ((e[:-1, None]+hh[:, None]*(q+1)).ravel(), (hh[:, None]*z).ravel()); s.sph = lambda a: np.exp((n-2)*np.log(np.maximum(np.sin(a), 1e-300)))
    def run(s, lrho, dlrho, breaks=(), N=1601):
        n = s.n; br = [0.0]+sorted(breaks)+[np.pi/2]; a, wa = composite(br, 80); L = lrho(a); c = L.max(); sp = wa*s.sph(a); Z = (np.pi**.5/2)*np.exp(gammaln((n-1)/2)-gammaln(n/2))   # int_0^{pi/2} sin^{n-2}
        volK = (sp*np.exp(n*(L-c))).sum()/Z; th = np.linspace(0, np.pi/2, N); A = np.empty(N)
        if breaks and s.split:                                                                          # section integral split at the kink of rho, nodes graded towards it
            y, v = s.graded; ck = np.cos(breaks[0])
            for i in range(N):
                xk = np.arcsin(min(1.0, ck/max(np.sin(th[i]), 1e-300))); x = np.concatenate([xk*(1-y), xk+(np.pi/2-xk)*y]); w = np.concatenate([xk*v, (np.pi/2-xk)*v])*np.exp((n-3)*np.log(np.maximum(np.cos(x), 1e-300))); A[i] = (np.exp((n-1)*(lrho(np.arccos(np.clip(np.sin(th[i])*np.sin(x), 0, 1)))-c))*w).sum()/s.Zw
        else:
            for i in range(0, N, 200): A[i:i+200] = (np.exp((n-1)*(lrho(np.arccos(np.clip(np.outer(np.sin(th[i:i+200]), s.t), 0, 1)))-c))*s.w).sum(1)
        A /= A[N//2]; S = CubicSpline(th, np.log(A)); sig = lambda q: s.sph(q)                    # log A is even at 0 and pi/2
        lh = lambda q: -S(q); g, wg = composite([0, np.pi/2], 200); mean = lambda F: (wg*sig(g)*F).sum()/Z
        H = lh(th); lM = np.empty(len(g)); st = th[1]                                                    # rho_M(alpha) = min over theta of h_M(theta)/cos(theta-alpha): valid also if M has faces, edges or vertices
        for i in range(0, len(g), 300):
            q = g[i:i+300]; F = H[None]-np.log(np.maximum(np.cos(th[None]-q[:, None]), 1e-12)); j = np.clip(F.argmin(1), 1, N-2); k = np.arange(len(q)); f0, f1, f2 = F[k, j-1], F[k, j], F[k, j+1]; t = np.clip((f0-f2)/(2*np.maximum(f0-2*f1+f2, 1e-300)), -1, 1)
            for _ in range(3):                                                                            # Newton steps on the spline
                x = np.clip(th[j]+t*st, 0, np.pi/2); g1 = -S(x, 1)+np.tan(x-q); g2 = np.maximum(-S(x, 2)+1/np.cos(x-q)**2, 1e-6); t = np.clip(t-g1/g2/st, -1, 1)
            x = np.clip(th[j]+t*st, 0, np.pi/2); lM[i:i+300] = np.minimum(F.min(1), lh(x)-np.log(np.cos(x-q)))
        ok = True; volM = mean(np.exp(n*lM)); D = -np.log(volM*mean(np.exp(-n*lh(g))))
        ga = np.exp(S(g)); s.S = mean((S(g, 1)*ga)**2)/mean(ga)**2                                      # S = E|grad G|^2 (meaningful if r has no part of degree 2)
        rho, d = np.exp(L-c), dlrho(a); r, dr, dy = rho*np.sin(a), rho*(d*np.sin(a)+np.cos(a)), rho*(d*np.cos(a)-np.sin(a)); tn = np.arctan2(-dy, dr); V1 = (wa*np.exp(lh(tn))*np.exp((n-2)*np.log(np.maximum(r, 1e-300)))*np.hypot(dr, dy)).sum()/Z
        return D, n*np.log(V1/n), volK, volM, ok
def deficits(T, *b, **k):
    D, lv, vK, vM, ok = T.run(*b, **k); n = T.n; return D, lv-(n-1)*np.log(vK)-np.log(vM)+T.c0, ok
def calibrate(n):                                                                                      # additive constant of log V1: delta(B, multiple of B) = 0
    T = Test(n); T.c0 = 0.0; D, d, ok = deficits(T, lambda a: 0*a, lambda a: 0*a); T.c0 = -d; return T
def lq(q):
    e = 1e-300; return (lambda a: -np.logaddexp(q*np.log(np.maximum(np.sin(a), e)), q*np.log(np.maximum(np.cos(a), e)))/q), (lambda a: -(np.sin(a)**(q-1)*np.cos(a)-np.cos(a)**(q-1)*np.sin(a))/(np.sin(a)**q+np.cos(a)**q))
def ell(b): return (lambda a: -.5*np.log(np.sin(a)**2+b*np.cos(a)**2)), (lambda a: -(1-b)*np.sin(a)*np.cos(a)/(np.sin(a)**2+b*np.cos(a)**2))
def slab(c): a0 = np.arccos(c); return (lambda a: np.where(a < a0, np.log(c)-np.log(np.maximum(np.cos(a), 1e-300)), 0)), (lambda a: np.where(a < a0, np.tan(a), 0)), [a0]           # ball cut by |x_n| <= c
def tube(c): a0 = np.arcsin(c); return (lambda a: np.where(a > a0, np.log(c)-np.log(np.maximum(np.sin(a), 1e-300)), 0)), (lambda a: np.where(a > a0, -1/np.tan(np.maximum(a, 1e-300)), 0)), [a0]  # ball cut by |x'| <= c
def spike(L): b = np.arccos(1/L); p = np.pi/2-b; return (lambda a: np.where(a < b, -np.log(np.cos(b-a)), 0)), (lambda a: np.where(a < b, -np.tan(b-a), 0)), [b]                        # convex hull of the ball and +-L e_n
def P(k, n, x):
    p, c, dp, dc, ep, ec = np.ones_like(x), x.copy(), np.zeros_like(x), np.ones_like(x), np.zeros_like(x), np.zeros_like(x)
    for j in range(1, k): a, b = (2*j+n-2)/(j+n-2), j/(j+n-2); p, c, dp, dc, ep, ec = c, a*x*c-b*p, dc, a*(c+x*dc)-b*dp, ec, a*(2*dc+x*ec)-b*ep
    return c, dc
def pert(n, k, e):
    th = np.linspace(0, np.pi/2, 4001); c, dc = P(k, n, np.cos(th)); h = 1+e*c; dh = -e*dc*np.sin(th); X, Y = h*np.sin(th)+dh*np.cos(th), h*np.cos(th)-dh*np.sin(th); X[0] = 0; Y[-1] = 0; al = np.arctan2(X, Y); S = CubicSpline(al, np.log(np.hypot(X, Y)), bc_type='clamped'); return S, (lambda a: S(a, 1))
def lam(k, n):
    r = (-1)**(k//2)
    for i in range(1, k, 2): r *= i
    for i in range(n-1, n+k-2, 2): r /= i
    return r
if __name__ == "__main__":
    Ts = {n: calibrate(n) for n in (3, 4, 5, 8, 12, 20, 40, 80, 160)}
    print("Error test, ellipsoids with axes ratio^2 = 3: ", " ".join("n=%d: D %.1e delta %.1e;" % ((n,)+deficits(T, *ell(3.0))[:2]) for n, T in Ts.items()))
    print("Part 1: h_K = 1 + e P_k, D/delta and its prediction")
    for n, T in Ts.items():
        s = ""
        for k in (4, 6):
            e = .6/(k*(k+n-2)); D, d, ok = deficits(T, *pert(n, k, e)); E = k*(k+n-2); L = lam(k, n); s += " | k=%d: D %.2e delta %.2e ratio %.6f (%.6f)" % (k, D, d, D/d, (E/2-n)*(n-1)**2*L*L/(.5*(E-n+1)*(1+(n-1)*L)**2))
        D, d, ok = deficits(T, *pert(n, 4, .6/(4*(n+2)))); print("n=%3d%s | 6/((n+3)(n+4)) = %.6f | k=4: n^3 S/delta = %.3f (%.3f)" % (n, s, 6/(n+3)/(n+4), n**3*T.S/d, 24*n*n*(n+2)/((n+3)*(n+4)**2)), flush=True)
    print("Part 2: n^2 D/delta (and delta) for bodies far from the ball")
    B = [("l_1 (double cone)", lq(1.0)), ("l_1.2", lq(1.2)), ("l_1.6", lq(1.6)), ("l_3", lq(3.0)), ("l_6", lq(6.0)), ("l_30", lq(30.0)), ("ball, |x_n|<=.5", slab(.5)), ("ball, |x_n|<=.1", slab(.1)), ("ball, |x'|<=.9", tube(.9)), ("ball, |x'|<=.5", tube(.5)), ("ball+spike 1.5", spike(1.5)), ("ball+spike 4", spike(4.0)), ("ball+spike 30", spike(30.0))]
    print("Quadrature test for the thin slab |x_n|<=.1 (kink of rho): n^2 D/delta without / with splitting of the section integral at the kink, and with splitting for grids N = 801, 1601, 3201")
    for n in (20, 40, 80, 160):
        T = Ts[n]; T.split = False; D0, d0, _ = deficits(T, *slab(.1)); T.split = True; r = [n*n*D/d for N in (801, 1601, 3201) for D, d, _ in [deficits(T, *slab(.1), N=N)]]; print("n=%3d: %.2f / %s" % (n, n*n*D0/d0, " ".join("%.4f" % x for x in r)), flush=True)
    B += [("ball+spike %.2f sqrt n" % c, c) for c in (.5, 1, 2, 4)]
    for nm, b in B: print("%-18s" % nm, " ".join("n=%d: %.2f (%.1e)" % (n, n*n*D/d, d) if d > 1e-7 and D > 1e-11 else "n=%d: [D %.0e, delta %.0e]" % (n, D, d) for n, T in Ts.items() for D, d, ok in [deficits(T, *(b if isinstance(b, tuple) else spike(max(1.05, b*n**.5))))]), flush=True)
