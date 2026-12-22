# Hostile audit A, test 1. The weight u of Section 3.5 (exponent q <= 2), built from the text (own program).
# For q=2: norm of H on L^2(u), restricted to piecewise constant functions (singular value of a matrix; Hf is integrated with 3 Gauss nodes per cell, H1_[a,b] is exact),
# norms of the averages beta_r (B_2(u) = sup over the scales r), and for n=2 the norms of the Riesz transforms R_1, R_2 on L^2(u(x_1)) through the Fourier transform
# in x_2: kernels (l/pi)K_1(l|t|)sgn t and (l/pi)K_0(l|t|). For q<2: nonlinear power iteration (a lower bound). Also [u]_{A_q} over all intervals with endpoints
# at cell boundaries and the exact lower bound for ||A_S||. Usage: python3 -u example_2b.py
import numpy as np
from scipy.special import k0, iti0k0
G, WG = np.polynomial.legendre.leggauss(3)
def build(N, q, ratio=1.7):
    eta = N**-.5/16; kap = N**(1.5*q-1); b = 2-q; bet = b/(q-1); lev = [np.array([0.])]
    for k in range(N): lev.append(np.sort(np.concatenate([lev[-1]+c*16.**-k for c in (.25, .75)])))
    leaf = lev[N]; lN = 16.**-N; Hg = lambda x: 8.**N*np.sum(np.log(np.abs((x-leaf)/(x-leaf-lN)))); C = []; zer = []
    for k in range(N):
        l = 16.**-k
        for a in lev[k]:
            lo, hi = a+5*l/16+.02*l, a+.75*l-.02*l; assert Hg(lo) > 0 > Hg(hi)
            for _ in range(48): m = (lo+hi)/2; lo, hi = (m, hi) if Hg(m) > 0 else (lo, m)
            z = (lo+hi)/2; zer.append(min(z-a-5*l/16, a+.75*l-z)/l); s0 = 8.**k/N; sig = lambda c: s0*max(abs(c-z)/l, eta/2)**bet
            sJ = ((kap/eta)*8.**(k*(1-q)))**(-1/(q-1)); e = np.linspace(-1, 1, 4)*eta*l/2+z; C += [(e[i], e[i+1], sJ, 1) for i in range(3)]
            def graded(x0, x1):   # cells from x0 (near z) to x1, geometric with respect to the distance from z
                s = np.sign(x1-x0); x = x0; out = []
                while s*(x1-x) > 1e-14*l:
                    y = z+(x-z)*ratio
                    if s*(x1-y) < .25*abs(y-x): y = x1
                    out.append((min(x, y), max(x, y), sig((x+y)/2), 0)); x = y
                return out
            C += graded(z-eta*l/2, a+5*l/16)+graded(z+eta*l/2, a+.75*l)
            for (x0, x1) in ((a, a+l/4), (a+13*l/16, a+l)): e = np.linspace(x0, x1, 5); C += [(e[i], e[i+1], sig((e[i]+e[i+1])/2), 0) for i in range(4)]
    for a in leaf: e = np.linspace(a, a+lN, 4); C += [(e[i], e[i+1], 8.**N, 0) for i in range(3)]
    x, st = 0., .06
    while x < 300: C += [(-x-st, -x, 1/N, 0), (1+x, 1+x+st, 1/N, 0)]; x += st; st *= 1.35
    C = np.array(sorted(C)); return C, lev, kap, min(zer)
def mats(C, kern):
    a, b = C[:, 0], C[:, 1]; h = b-a; t = ((a+b)/2)[:, None]+h[:, None]/2*G[None]; return kern(t.ravel()[:, None]-a[None], t.ravel()[:, None]-b[None]), (h[:, None]/2*WG[None]).ravel()
def norm2(K, wt, u, h):
    A = np.sqrt(wt*np.repeat(u, 3))[:, None]*K/np.sqrt(h*u)[None]; v = np.random.default_rng(0).normal(size=A.shape[1]); s = 0
    for _ in range(80): v = A.T@(A@v); s = np.linalg.norm(v); v /= s
    return np.sqrt(s)
def normq(K, wt, u, h, q, starts):
    best = 0; ut = np.repeat(u, 3)
    for f in starts:
        f = f/np.sum(np.abs(f)**q*u*h)**(1/q)
        for _ in range(70):
            g = K@f; r = np.sum(np.abs(g)**q*ut*wt)**(1/q); best = max(best, r); y = K.T@(np.sign(g)*np.abs(g)**(q-1)*ut*wt)/(u*h); f = np.sign(y)*np.abs(y)**(1/(q-1)); f /= np.sum(np.abs(f)**q*u*h)**(1/q)
    return best
def report(N, q):
    C, lev, kap, mz = build(N, q); a, b, s = C[:, 0], C[:, 1], C[:, 2]; h = b-a; u = s**(1-q); E = np.r_[a, b[-1]]; U = np.r_[0, np.cumsum(u*h)]; Sg = np.r_[0, np.cumsum(s*h)]
    Aq = max(np.max((U[i+1:]-U[i])*(Sg[i+1:]-Sg[i])**(q-1)/(E[i+1:]-E[i])**q) for i in range(len(a)))
    AS = np.zeros(len(a)); inn = (a >= 0) & (b <= 1+1e-15)
    for k in range(N):
        for p in lev[k]: i0, i1 = np.searchsorted(E, [p-1e-9*16.**-k, p+16.**-k*(1-1e-9)]); AS[i0:i1] += (Sg[i1]-Sg[i0])*16.**k
    lowS = (np.sum(AS**q*u*h)/np.sum((s*h)[inn]))**(1/q)
    lg = lambda x, y: np.log(np.abs(x/y)); K, wt = mats(C, lg)
    if q == 2:
        nH = norm2(K, wt, u, h); out = f'||H||/N={nH/N:6.3f}'
        nb = max(norm2(*mats(C, lambda x, y, r=r: (np.minimum(x, r)-np.maximum(y, -r)).clip(0)/r), u, h) for r in 2.**-np.arange(-2, 4*N+3, 2)); out += f'  sup_r||beta_r||/N={nb/N:6.3f}'
        if N <= 5:
            ki = lambda x: np.sign(x)*np.where(np.abs(x) < 45, iti0k0(np.minimum(np.abs(x), 45.))[1], np.pi/2); r1 = r2 = 0
            for l in 4.**np.arange(-1, 2*N+2):
                r1 = max(r1, norm2(*mats(C, lambda x, y: (k0(np.minimum(l*np.abs(y), 600))-k0(np.minimum(l*np.abs(x), 600)))/np.pi), u, h)); r2 = max(r2, norm2(*mats(C, lambda x, y: (ki(l*x)-ki(l*y))/np.pi), u, h))
            out += f'  n=2: pi||R_1||/N={np.pi*r1/N:6.3f} pi||R_2||/N={np.pi*r2/N:6.3f}'
    else:
        rg = np.random.default_rng(1); st = [np.ones(len(a))*s, s*inn, rg.normal(size=len(a))*s, rg.normal(size=len(a))*s]
        sgn = np.zeros(len(a))   # the function of Remark 3.6: sum of signs along the tree
        for k in range(N):
            for i, p in enumerate(lev[k+1]): i0, i1 = np.searchsorted(E, [p-1e-9*16.**-(k+1), p+16.**-(k+1)*(1-1e-9)]); sgn[i0:i1] += (-1)**i
        st.append(sgn*s*(s > 8.**N*.99)); nH = normq(K, wt, u, h, q, st); out = f'||H||/N>={nH/N:6.3f}'
    print(f'q={q} N={N} cells={len(a)} min dist(zero, child)/|I|={mz:.3f}  [u]/kappa={Aq/kap:6.2f}  {out}  ||A_S||/N^1.5>={lowS/N**1.5:.3f}', flush=True)
if __name__ == '__main__':
    for N in (1, 2, 3, 4, 5, 6, 7): report(N, 2)
    for q in (1.5, 1.2):
        for N in (1, 2, 3, 4, 5, 6): report(N, q)
