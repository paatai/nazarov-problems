# Curated by Paata Ivanisvili
"""Numerical example for d = 7 (constructor_A3.md): a function g_0 with changes of sign of W, and bodies in R^7.
Part 1: g is a piecewise polynomial of class C^6, constant on [0,0.1]; on three intervals I_1,I_2,I_3 it solves Var g(St)=1/(1-S^2) with W>0, W<0, W>0.
        Least squares for the three equations  A_{7-2i}(g^2)-(...)=prod(1+theta/r)q, i=0,1,2 (the last one is A_3(g^2)-P(x)=q^3), Gauss-Newton.
Part 2: the bodies K_{eps,w}, w(y)=-(d-1) int_0^y s g'(s) ds; M_K from the volume of the section, maximum over all translates; r=(kappa_6-M_K)/(gamma eps^2)-1.
Part 3: Newton's method for r=0 on the intervals with corrections of w supported near them."""
import numpy as np, sys, time
from numpy.polynomial import chebyshev as C
from math import pi, sqrt, gamma as Gam
from scipy.optimize import brentq
d, m = 7, 2.5
I = [(.32, .45), (.53, .62), (.70, .78)]; sg = [1, -1, 1]
br = [0, .1, .20, .32, .45, .53, .62, .70, .78]; deg = [0, 12, 14, 16, 18, 14, 18, 14]
kind = ['c', 'g', 'g', 'I', 'g', 'I', 'g', 'I']; K = 6
ONE = len(sys.argv) > 1 and sys.argv[1] == 'one'       # second configuration: one interval, W > 0 on all of it (Section 6 of the report)
if ONE: I, sg, br, deg, kind = [(.30, .80)], [1], [0, .05, .10, .18, .30, .42, .55, .68, .80], [0, 12, 12, 12, 14, 14, 14, 14], ['c', 'g', 'g', 'g', 'I', 'I', 'I', 'I']
off = np.cumsum([0]+[n+1 for n in deg]); nu = off[-1]
gl = np.polynomial.legendre.leggauss(48)
q = lambda S: 1/(1-S*S)


def van(z, p):
    a, b = br[p], br[p+1]
    return C.chebvander((2*z-a-b)/(b-a), deg[p])


def nodes(S):                                         # quadrature for A_3, A_5, A_7 at S: nodes z=S sin(phi), matrix of values, weights
    Z, W, M = [], [], []
    for p in range(len(deg)):
        if br[p] >= S: break
        f0, f1 = np.arcsin(br[p]/S), np.arcsin(min(1, br[p+1]/S)); f = (f0+f1)/2+(f1-f0)/2*gl[0]; w = (f1-f0)/2*gl[1]
        z = S*np.sin(f); V = np.zeros((len(z), nu)); V[:, off[p]:off[p+1]] = van(z, p)
        co = np.cos(f); W.append(np.array([2/pi*w, 4/pi*w*co**2, 16/(3*pi)*w*co**4])); M.append(V); Z.append(z)
    return np.concatenate(Z), np.hstack(W), np.vstack(M)


def mu(n):                                            # E t^{2n}, d=7
    return Gam(n+.5)*Gam(3)/(Gam(n+3)*Gam(.5))
q2 = lambda S: sum(S**(2*n)/mu(n) for n in range(150))


def start():                                          # ONE: initial guess from the Volterra equation  W G = 1/2 theta B_7 q + R[G]  (Lemma K), G = A*step near 0
    from positive_kernel_core import FK
    n = 160; h = .8/n; z = (np.arange(n)+.5)*h; G = np.zeros(n); x = (np.arange(4000)+.5)/4000; l = np.log(np.sin(pi/2*x)); w = np.cos(pi/2*x)**4; w /= w.sum()
    A0 = 1/sqrt(np.dot(w, l*l)-np.dot(w, l)**2); Pc = lambda t: 16/(3*pi)*(3*np.arcsin(t)/8+np.sin(2*np.arcsin(t))/4+np.sin(4*np.arcsin(t))/32)
    tq = lambda S: sum(2*k*S**(2*k)/mu(k) for k in range(150)); st = lambda t: np.clip(t, 0, 1)**3*(10-15*np.clip(t, 0, 1)+6*np.clip(t, 0, 1)**2)
    for i in range(n):
        S = z[i]; G[i] = G[i-1] if i else 0
        if S < .12: G[i] = A0*st((S-.05)/.05); continue
        a = z[:i+1]/S*(1-1e-9); F, Kh = FK(7, a[:, None], a[None, :]); rr = F+a[None, :]/a[:, None]*(1-a[:, None]**2)*Kh; wt = np.full(i+1, h/S); wt[-1] /= 2; wP = Pc(a)/a*wt
        for _ in range(60):
            new = (tq(S)/2+(wt*G[:i+1])@rr@(wt*G[:i+1]))/np.dot(wP, G[:i+1])
            if abs(new-G[i]) < 1e-10: break
            G[i] = new
    c = np.cumsum(G/z)*h-G/z*h/2; return lambda t: np.interp(t, z, c), G.min(), A0


def part1():
    col = [];
    for (a, b) in I:
        t = np.cos(pi*(np.arange(40)+.5)/40); col += list((a+b)/2+(b-a)/2*t)
    N = [nodes(S) for S in col]
    J0 = []                                            # matching of derivatives at the junctions, order 0..K
    for p in range(1, len(deg)):
        z = br[p]; l = min(br[p+1]-br[p], br[p]-br[p-1])/2
        for k in range(K+1):
            row = np.zeros(nu)
            for pp, si in ((p-1, 1), (p, -1)):
                h = 2/(br[pp+1]-br[pp]); x = (2*z-br[pp]-br[pp+1])/(br[pp+1]-br[pp])
                for j in range(deg[pp]+1):
                    e = np.zeros(j+1); e[j] = 1; D = C.chebder(e, k) if k else e
                    row[off[pp]+j] = si*C.chebval(x, D)*h**k*l**k/Gam(k+1)
            J0.append(row)
    J0 = np.array(J0)*30
    # initial guess
    c = np.zeros(nu); vals = {}
    for (a, b), s in zip(I, sg): vals[a] = s*sqrt(q2(a)); vals[b] = s*sqrt(q2(b))
    vals.update({br[1]: 0, br[2]: .5*vals[I[0][0]]}); vals.setdefault(br[3], .7*vals[I[0][0]])
    for p in range(1, len(deg)):
        a, b = br[p], br[p+1]; t = np.cos(pi*(np.arange(deg[p]+1)+.5)/(deg[p]+1)); z = (a+b)/2+(b-a)/2*t
        f = np.array([sg[[i[0]-1e-9 <= a < i[1]-1e-9 for i in I].index(True)]*sqrt(q2(x)) for x in z]) if kind[p] == 'I' else vals[a]+(vals[b]-vals[a])*(1-np.cos(pi*(z-a)/(b-a)))/2
        c[off[p]:off[p+1]] = np.linalg.solve(C.chebvander(t, deg[p]), f)
    if ONE:
        f0, Gm, A0 = start(); print("start: min G = %.2e >= 0, A = %.4f" % (Gm, A0))
        for p in range(1, len(deg)):
            a, b = br[p], br[p+1]; t = np.cos(pi*(np.arange(deg[p]+1)+.5)/(deg[p]+1)); c[off[p]:off[p+1]] = np.linalg.solve(C.chebvander(t, deg[p]), f0((a+b)/2+(b-a)/2*t))
    free = np.arange(1, nu)                            # g=0 on [0,0.1]
    for it in range(40):
        F, J = [], []
        for S, (Z, W, V) in zip(col, N):
            g = V@c; L = W@V; x2, x1, x0 = L@c; Gx = (W*(2*g))@V; A = W@(g*g); Q = q(S)
            P = 2*x0*x2+4*x1**2-8*x0*x1+3*x0**2
            F += [(A[2]-x0*x0-Q)/Q, (A[1]-2*x0*x1+x0*x0-(Q+Q*Q)/2)/Q**2, (A[0]-P-Q**3)/Q**3]
            J += [(Gx[2]-2*x0*L[2])/Q, (Gx[1]-2*x1*L[2]-2*x0*L[1]+2*x0*L[2])/Q**2,
                  (Gx[0]-((2*x2-8*x1+6*x0)*L[2]+(8*x1-8*x0)*L[1]+2*x0*L[0]))/Q**3]
        F = np.concatenate([F, J0@c]); J = np.vstack([J, J0])[:, free]
        s = np.linalg.lstsq(J, -F, rcond=1e-13)[0]; st = min(1, 3/np.abs(s).max()); c[free] += st*s
        if np.abs(s).max() < 1e-11: break
    print("Part 1: Gauss-Newton steps %d, last step %.1e, largest residual %.1e" % (it+1, np.abs(s).max(), np.abs(F).max()))
    return c


def panels_w(c):                                      # w(y) = -(d-1) int_0^y s g'(s) ds as Chebyshev series on the panels; beyond 0.78 a smooth continuation
    out, w0 = [], 0.
    for p in range(len(deg)):
        a, b = br[p], br[p+1]; h = (b-a)/2; co = c[off[p]:off[p+1]]
        gp = C.chebder(co)/h if len(co) > 1 else np.zeros(1)
        f = C.chebint(C.chebmul(gp, [(a+b)/2, h]))*h*(-(d-1)); f[0] += w0-C.chebval(-1, f); w0 = C.chebval(1, f); out.append((a, b, f))
    a, b, f = out[-1]; h = (b-a)/2; de = [C.chebval(1, C.chebder(f, k) if k else f)/h**k for k in range(K+1)]; L = .15
    A = np.zeros((2*K+2, 2*K+2)); y = np.zeros(2*K+2)  # Hermite polynomial in t=(y-b)/L with derivatives 1..K equal to 0 at t=1 and value w(b)
    for k in range(K+1):
        A[k, k] = Gam(k+1); y[k] = de[k]*L**k
        for j in range(k, 2*K+2): A[K+1+k, j] = Gam(j+1)/Gam(j-k+1)
    y[K+1] = de[0]; co = np.linalg.solve(A, y); t = np.cos(pi*(np.arange(20)+.5)/20)
    out.append((b, b+L, np.linalg.solve(C.chebvander(t, 19), np.polyval(co[::-1], (t+1)/2)))); out.append((b+L, 1., np.array([C.chebval(1, out[-1][2])])))
    return out


kap = pi**3/6; k5 = 8*pi**2/15; gm = pi**3/2


class Body:
    def __init__(s, eps, wp, extra=None):             # wp panels of w; extra: list of (a,b,cheb) added (supports are unions of fine panels)
        s.e = eps; s.b = []; s.w = []
        cuts = sorted(set([a for a, _, _ in wp]+[1.]+[a for a, _, _ in (extra or [])]+[b for _, b, _ in (extra or [])]))
        for a, b in zip(cuts[:-1], cuts[1:]):
            n = max(1, int(np.ceil((b-a)/.035)))
            for i in range(n): s.b.append(a+(b-a)*i/n)
        s.b = np.array(s.b+[1.]); s.wp = wp; s.ex = extra or []
        t = np.cos(pi*(np.arange(30)+.5)/30); Vi = np.linalg.inv(C.chebvander(t, 29)); s.I = [[], []]; acc = [0., 0.]
        for a, b in zip(s.b[:-1], s.b[1:]):
            z = (a+b)/2+(b-a)/2*t; w, _ = s.W(z)
            for k, si in enumerate((1, -1)):
                f = np.expm1(np.log1p(si*eps*w)/(d-1))/z**2; co = C.chebint(Vi@f)*(b-a)/2; co[0] += acc[k]-C.chebval(-1, co); acc[k] = C.chebval(1, co); s.I[k].append(co)

    def W(s, z):                                      # w and w'
        w = np.zeros_like(z); dw = np.zeros_like(z)
        for L in (s.wp, s.ex):
            for a, b, f in L:
                i = (z >= a) & (z < b) if b < 1 else (z >= a)
                if i.any():
                    x = (2*z[i]-a-b)/(b-a); w[i] += C.chebval(x, f); dw[i] += (C.chebval(x, C.chebder(f))*2/(b-a) if len(f) > 1 else 0)
        return w, dw

    def geo(s, z, k):                                 # at the latitude +z (k=0) or -z (k=1): p, q, X
        si = 1-2*k; w, dw = s.W(z); p = np.exp(np.log1p(si*s.e*w)/(d-1)); dp = si*s.e*dw*p/((d-1)*(1+si*s.e*w))
        j = np.clip(np.searchsorted(s.b, z, side='right')-1, 0, len(s.b)-2); In = np.zeros_like(z)
        for jj in np.unique(j):
            i = j == jj; In[i] = C.chebval((2*z[i]-s.b[jj]-s.b[jj+1])/(s.b[jj+1]-s.b[jj]), s.I[k][jj])
        H = 1-z*In; X = si*(z*H+(1-z*z)*(-In+(1-p)/z)); return p, p-(1-z*z)*dp/z, X
        # (H-p)/z = (1-p)/z - In

    def setS(s, S):                                   # quadrature nodes on both halves for the section with sqrt(1-<u,e>^2)=S; nodes depend on y_+-(tau)
        s.S = S

    def ypm(s, tau, k):
        x = s.S**2
        def N(y):
            p, _, X = s.geo(np.array([y]), k); return (x*(1-y*y)*p**2-(1-x)*(tau-X)**2)[0]
        return brentq(N, s.S*.9, min(1, s.S*1.1), xtol=1e-15, rtol=1e-15)

    def vol(s, tau, grad=False):
        x = s.S**2; tot = 0.; g = 0.; n0, w0 = gl
        for k in (0, 1):
            y1 = s.ypm(tau, k); cut = np.arcsin(np.append(s.b[s.b < y1*(1-1e-9)], y1)/y1)
            f = ((cut[1:]+cut[:-1])/2)[:, None]+((cut[1:]-cut[:-1])/2)[:, None]*n0; wt = ((cut[1:]-cut[:-1])/2)[:, None]*w0
            y = (y1*np.sin(f)).ravel(); wt = (wt*y1*np.cos(f)).ravel(); p, qq, X = s.geo(np.maximum(y, 1e-300), k)
            N = np.maximum(x*(1-y*y)*p**2-(1-x)*(tau-X)**2, 0); tot += np.dot(wt, N**m*qq); g += np.dot(wt, N**(m-1)*(tau-X)*qq)
        return k5*x**((1-d)/2)*tot, g

    def M(s, S):
        s.setS(S); a, b = 0., s.e*.1; fa, fb = s.vol(a)[1], s.vol(b)[1]
        for _ in range(8):
            if fb == fa: break
            c = b-fb*(b-a)/(fb-fa); a, fa, b = b, fb, c; v, fb = s.vol(b)
            if abs(b-a) < 1e-11: break
        s.tau = b; return v

    def r(s, SS): return np.array([(kap-s.M(S))/(gm*s.e**2)-1 for S in SS])


nb, dl = (22 if ONE else 16), .036                                      # corrections: on [S^- -dl, S^+ +dl] polynomials of degree <nb times a C^6 cut-off
st = lambda t: t**7*sum(Gam(7+k)/(Gam(7)*Gam(k+1))*(1-t)**k for k in range(7))      # C^6 step


def basis():                                           # list over the intervals: fine panels (a,b) and arrays of Chebyshev coefficients (20, nb)
    out = []; t = np.cos(pi*(np.arange(28)+.5)/28); Vi = np.linalg.inv(C.chebvander(t, 27))
    for a, b in I:
        L = []
        for u, v, f in ((a-dl, a, lambda z: st((z-a+dl)/dl)), (a, b, lambda z: 1+0*z), (b, b+dl, lambda z: st((b+dl-z)/dl))):
            z = (u+v)/2+(v-u)/2*t; L.append((u, v, Vi@(C.chebvander((2*z-a-b)/(b-a+2*dl), nb-1)*f(z)[:, None])))
        out.append(L)
    return out


def jac(B, SS, bas):                                   # derivative of r with respect to the coefficients, formula (F4) at the largest section
    t = np.cos(pi*(np.arange(30)+.5)/30); Vi = np.linalg.inv(C.chebvander(t, 29)); n = nb*len(bas); IP = [[], []]; acc = np.zeros((2, n)); n0, w0 = gl
    for a, b in zip(B.b[:-1], B.b[1:]):
        z = (a+b)/2+(b-a)/2*t; f = np.zeros((30, n))
        for j, L in enumerate(bas):
            for u, v, co in L:
                if a >= u-1e-12 and b <= v+1e-12: f[:, nb*j:nb*j+nb] = C.chebvander((2*z-u-v)/(v-u), 27)@co
        for k in (0, 1):
            pp = B.geo(z, k)[0]; co = C.chebint(Vi@(f/((d-1)*pp**(d-2)*z**2)[:, None]))*(b-a)/2; co[0] += acc[k]-C.chebval(-1, co); acc[k] = C.chebval(1, co); IP[k].append(co)
    out = []
    for S in SS:
        B.M(S); tau = B.tau; x = S*S; tot = np.zeros(n)
        for k in (0, 1):
            y1 = B.ypm(tau, k); cut = np.arcsin(np.append(B.b[B.b < y1*(1-1e-9)], y1)/y1)
            for c0, c1 in zip(cut[:-1], cut[1:]):
                f = (c0+c1)/2+(c1-c0)/2*n0; y = np.maximum(y1*np.sin(f), 1e-300); wt = (c1-c0)/2*w0*y1*np.cos(f); p, qq, X = B.geo(y, k)
                N = np.maximum(x*(1-y*y)*p**2-(1-x)*(tau-X)**2, 0); jj = min(max(np.searchsorted(B.b, y1*np.sin((c0+c1)/2), side='right')-1, 0), len(B.b)-2)
                E = C.chebvander((2*y-B.b[jj]-B.b[jj+1])/(B.b[jj+1]-B.b[jj]), 30)@IP[k][jj]
                tot += (wt*N**(m-1)*p*qq*y)@E*(-(1-2*k)*B.e)
        out.append(-2*m*k5*x**((3-d)/2)*tot/(gm*B.e**2))
    return np.array(out)


def part3(eps, wp, t0):
    bas = basis(); co = np.zeros(nb*len(I)); T = np.cos(pi*(np.arange(30 if ONE else 16)+.5)/(30 if ONE else 16))
    col = np.concatenate([(a+b)/2+(b-a)/2*T for a, b in I]); mk = lambda co: [(u, v, c0@co[nb*j:nb*j+nb]) for j, L in enumerate(bas) for u, v, c0 in L]
    hist = []
    for it in range(3):
        B = Body(eps, wp, mk(co)); R = B.r(col); hist.append(np.abs(R).max())
        if it == 2: break
        if it == 0: J = jac(B, col, bas); sv = np.linalg.svd(J, compute_uv=False)
        co -= np.linalg.lstsq(J, R, rcond=1e-5)[0]                # small singular values are cut off: they only fit the discretization errors
    rng = np.random.default_rng(3); test = np.concatenate([rng.uniform(a, b, 5) for a, b in I]); Rt = B.r(test)
    dwm = max(np.abs(C.chebval(np.linspace(-1, 1, 60), f)).max() for _, _, f in mk(co))
    y = np.linspace(.001, .999, 6000); qmin = min(B.geo(y, k)[1].min() for k in (0, 1))
    print("Part 3: eps=%g: max|r| in the Newton steps %s; at 15 other S: %.1e; max|w-w_0|=%.2e; singular values of the derivative: largest %.2e, 12th %.3e; min q_H=%.3f; %.0f s" % (eps, " ".join("%.1e" % h for h in hist), np.abs(Rt).max(), dwm, sv[0], sv[11], qmin, time.time()-t0), flush=True)
    # largest section over all translates, and P_K from the area measure (Cauchy's formula)
    for S in (.4, .575, .74):
        v = B.M(S); tau = B.tau; al = [B.vol(tau+s*h)[0] for h in (1e-4, 1e-3, 1e-2, .03) for s in (1, -1)]; a6 = [B.vol(tau+h)[0]**(1/6) for h in (-.03, -.02, -.01, 0, .01, .02, .03)]
        print("        S=%.3f: M_K-other sections: min %.2e; second differences of vol^(1/6): max %.2e; (kappa-M_K)/kappa=%.3e" % (S, v-max(al), max(np.diff(a6, 2)), (kap-v)/kap))
    n0, w0 = gl; th = pi*(n0+1)/2; tw = pi/2*w0; P = []; b = B.b
    for s0 in (0., .3, .6, .8, .95, 1.):
        S0 = sqrt(1-s0*s0); tot = 0.
        for a1, b1 in zip(b[:-1], b[1:]):
            y = (a1+b1)/2+(b1-a1)/2*n0; rr = np.sqrt(1-y*y); f = B.geo(y, 0); h = B.geo(y, 1)
            # int over S^{5}: omega_1=cos(t), |S^4| sin^4 t dt;  |s0 y+S0 rr cos t|: kink, so split at its zero
            for D, si in ((f[0]**5*f[1], 1), (h[0]**5*h[1], -1)):
                A = si*s0*y; Bq = S0*rr; t0_ = np.where(np.abs(A) < Bq, np.arccos(np.clip(-A/np.maximum(Bq, 1e-300), -1, 1)), np.where(A > 0, pi, 0)); inn = np.zeros_like(y)
                for i in range(len(y)):
                    for l0, l1 in ((0, t0_[i]), (t0_[i], pi)):
                        if l1 > l0: tt = (l0+l1)/2+(l1-l0)/2*n0; inn[i] += np.dot((l1-l0)/2*w0, np.abs(A[i]+Bq[i]*np.cos(tt))*np.sin(tt)**4)
                tot += np.dot((b1-a1)/2*w0, D*rr**4*inn)
        P.append(.5*8*pi**2/3*tot)
    print("        P_K/kappa_6-1 for |<u,e>| = 0, .3, .6, .8, .95, 1:", " ".join("%.1e" % (p/kap-1) for p in P), " %.0f s" % (time.time()-t0), flush=True)


if __name__ == '__main__':
    t0 = time.time(); c = part1(); rng = np.random.default_rng(1)
    for (a, b), s in zip(I, sg):
        T = np.sort(rng.uniform(a, b, 12)); e = []; Wm = []
        for S in T:
            Z, W, V = nodes(S); g = V@c; x0 = W[2]@g; e.append(abs((W[2]@(g*g)-x0**2)/q(S)-1)); p = [i for i in range(len(deg)) if br[i] <= S][-1]
            Wm.append(van(np.array([S]), p)[0]@c[off[p]:off[p+1]]-x0)
        print("   I=[%.2f,%.2f]: |Var g(St)(1-S^2)-1| <= %.1e at 12 random S;  W between %.3f and %.3f;  W^2/B_7q >= %.3f" % (a, b, max(e), min(Wm), max(Wm), min(w*w/q2(S) for w, S in zip(Wm, T))))
    wp = panels_w(c)
    ywmax = max(np.abs(C.chebval(np.linspace(-1, 1, 200), f)).max() for _, _, f in wp); print("   max|w| = %.1f" % ywmax, " time %.0f s" % (time.time()-t0))
    SS = np.concatenate([np.linspace(a, b, 7) for a, b in I])
    for eps in ((.004, .002, .001) if ONE else (.002, .001, .0005)):
        B = Body(eps, wp); R = B.r(SS); y = np.linspace(.001, .999, 4000); qmin = min(B.geo(y, k)[1].min() for k in (0, 1)); pmin = min(B.geo(y, k)[0].min() for k in (0, 1))
        print("Part 2: eps=%g: max|r| on the intervals = %s; r/eps^2 in the middle: %s; min p_H=%.3f, min q_H=%.3f;  %.0f s" % (eps, " ".join("%.2e" % np.abs(R[7*i:7*i+7]).max() for i in range(len(I))), " ".join("%.1f" % (R[7*i+3]/eps**2) for i in range(len(I))), pmin, qmin, time.time()-t0), flush=True)
        part3(eps, wp, t0)
