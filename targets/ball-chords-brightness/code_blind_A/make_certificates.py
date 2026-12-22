# Search for the certificates (floating point, not part of the proof; the proof is the verification by verify.cpp).
# usage: make_certificates.py kind c_top c_bottom output verifier
import sys, subprocess, numpy as np
from scipy.optimize import linprog, brentq, minimize_scalar
LAM = {1: (1., 1.5, 2., 3., 4., 6., 9.), 2: (.5, .75, 1., 1.5, 2., 3., 5.)}
def cmin(M): return ((1+M)**(4/3)+(1-M)**(4/3))**3/8
def psi(m):
    um = np.sqrt(1-m); best = 0; v = (np.arange(200)+.5)/200
    for u1 in 1-(1-um)*np.exp(-.06*np.arange(1, 120)):
        T = np.arctanh(u1); ch2 = np.cosh(T*v)**2; l = .5*np.sqrt(1-u1*u1)*np.exp(-.1*np.arange(121))[:, None]; y = np.minimum(4*l*l*ch2, 1); S = (y/(1+np.sqrt(1-y))/ch2).mean(1)*T; best = max(best, (l[:, 0]*(1-(1-m)/u1**2)-S).max())
    return best
def Mbar(kind, c):
    if kind == 1:
        a = brentq(lambda x: cmin(x)-c, 0, 1) if c < 1.999 else 1; b = 1-2*(1-(c/4)**(1/3))**1.5
    else:
        b = 1-(2**.5-c**.5)**2; a = brentq(lambda x: psi(x)-(c-1), 1e-7, .99) if psi(.99) > c-1 else 1
    return min(a, b)*(1+(1e-3 if kind == 1 else 5e-3))
def geo(kind, p, g):
    R, r = 1+p, 1-p; Q2, q2 = R*R+g*g, r*r+g*g
    if kind == 1: rr = 1+2*g*g/(R*r); return R, r, Q2, q2, rr, R*R/np.sqrt(Q2), r*r/np.sqrt(q2), Q2*Q2/(4*rr), q2*q2/(4*rr)
    rr = 1+3*g*g/(R*r); return R, r, Q2, q2, rr, R**3/Q2, r**3/q2, Q2*Q2/(4*R*rr), q2*q2/(4*r*rr)
def Xlam(kind, c, M, lam):
    S = 2*c-2*lam; lo, hi = np.array([-M, 0.]), np.array([M, min(1/(1-M), 4*(c-1)**(.5 if kind == 1 else .25)+.3*(c > 1.05))]); best = -np.inf
    for it in range(7):
        n = 81 if it == 0 else 25; p = np.linspace(lo[0], hi[0], n)[:, None]; g = np.linspace(lo[1], hi[1], n)[None, :]; R, r, Q2, q2, rr, hp, hm, A, B = geo(kind, p, g)
        T = 2*c-lam*(2-hp-hm); a, b = np.cbrt(A), np.cbrt(B); ok = ((a+b)**3 <= T)&(hp >= 1-M)&(hm >= 1-M); t0 = a/(a+b); t1 = np.ones_like(t0)
        for k in range(50): t = (t0+t1)/2; good = A/t**2+B/(1-t)**2 <= T; t0 = np.where(good, t, t0); t1 = np.where(good, t1, t)
        v = np.where(ok, S-A/t0**2+lam*hp, -np.inf); i = np.unravel_index(v.argmax(), v.shape); best = max(best, v[i]); w = (hi-lo)*(.12 if it == 0 else .2); cen = np.array([p[i[0], 0], g[0, i[1]]])
        lo, hi = np.maximum(cen-w, [-M, 0]), np.minimum(cen+w, [M, 1/(1-M)])
    return best
def V(s, n=4000): u = (np.arange(n)+.5)/n; y = 2*s*s*(1-u)/(1+u); return 2*np.pi*(y/(1+np.sqrt(1-y))).mean()
def rows(kind, c, M, lam, X, N, ng, sub):
    nd = M*np.arange(N+1)/N; out = []; Ff = lambda h: np.minimum(2*c, (np.array(lam)[:, None]*h.ravel()+np.array(X)[:, None]).min(0)).reshape(h.shape)
    def data(p, g):
        R, r, Q2, q2, rr, hp, hm, _, _ = geo(kind, p, g); Fm, Fp = Ff(hm), Ff(hp); q = np.sqrt(q2); Q = np.sqrt(Q2); Fm, Fp = np.maximum(Fm, 1e-9), np.maximum(Fp, 1e-9)
        if kind == 1: Am, Ap, a = q2*q2/Fm, Q2*Q2/Fp, r*r*q2/Fm
        else: Am, Ap, a = q2*q2/(r*Fm), Q2*Q2/(R*Fp), q2*r/Fm
        b = 4*rr+Am-Ap; disc = b*b-16*rr*Am; ok = (disc >= 0)&(b > 0)&(hm >= 1-M); z = np.sqrt(np.maximum(disc, 0)); s1, s2 = (b-z)/(4*rr), (b+z)/(4*rr); s = np.clip(np.sqrt(a), s1, s2)
        br = (2 if kind == 1 else 1)*(r-(a/np.maximum(s, 1e-12)+s)/2)/q; e2 = R/(Q+R)+r/(q+r) if kind == 1 else 1/(Q+R)+1/(q+r); return ok, br, e2, 1/q
    for k in range(N):
        for j, p in enumerate(np.linspace(nd[k], nd[k+1], sub)):
            p = max(p, 1e-6*M); gg = np.concatenate([[0], np.geomspace(1e-3, 1, 200)])/(1-M); ok = data(np.full(201, p), gg)[0]
            if not ok.any(): continue
            i = np.nonzero(ok)[0].max(); a, b = gg[i], gg[min(i+1, 200)]
            for _ in range(30): m = (a+b)/2; a, b = (m, b) if data(np.array([p]), np.array([m]))[0][0] else (a, m)
            g = a*np.linspace(0, 1, ng); ok, br, e2, iq = data(np.full(ng, p), g)
            for x in zip(g[ok], br[ok], e2[ok], iq[ok]): out.append((k, p)+x)
    return nd, np.array(out)
def multipliers(kind, c, M, lam, X, N=12, ng=25, sub=4, eta=.02, svals=None):
    eps = np.sqrt(c-1); nd, R = rows(kind, c, M, lam, X, N, ng, sub); k = R[:, 0].astype(int); p, g, br, e2, iq = R[:, 1:].T; h = M/N; n = len(k); la = (p-nd[k])/h; i = np.arange(n)
    S = np.zeros((n, N+1)); D = np.zeros((n, N+1)); S[i, k] = 1-la; S[i, k+1] = la; D[i, k] = -1/h; D[i, k+1] = 1/h; S, D = S[:, 1:], D[:, 1:]; gr = g*(1 if kind == 1 else 2)
    e = (2*p*p if kind == 1 else 0)+g*g*e2; e = e*(1+eta)+eta*eps*p*.5+eta*g*g*.3; w = 1/(eps*p+g*g); best = None
    base = lambda s: np.hstack([e[:, None]/eps**2, (-(g*g*iq)[:, None]*D+br[:, None]*S)/eps, -2*s*S])
    def lp(s):
        A0 = base(s); A = [A0*w[:, None]]; b = [np.zeros(n)]
        def cut(pp, sel):
            q = np.sqrt(1+2*pp*pp); d = 2*pp/q; A.append(((A0+np.hstack([np.zeros((n, 1+N)), (d*gr)[:, None]*D]))*w[:, None])[sel]); b.append(((d*pp-(q-1))*w)[sel])
        for z in np.geomspace(.05, 3, 9): cut(z*gr/gr.max(), slice(None))
        cost = np.zeros(1+2*N); cost[0] = -1; bd = [(0, 1e5)]*(1+N)+[(-60, 60)]*N
        for it in range(40):
            res = linprog(cost, A_ub=np.vstack(A), b_ub=np.concatenate(b), bounds=bd, method='highs')
            if res.status != 0: return None
            x = res.x; pp = (D@x[1+N:])*gr; viol = (A0@x+np.sqrt(1+2*pp*pp)-1)*w
            if viol.max() < 1e-4*max(1, x[0]*eta): break
            cut(pp, viol > -1e-3*max(1, x[0]))
        else: return None
        return V(s)/(x[0]/eps**2*4*np.pi*(c-1)), s, x[0]/eps**2*(1-1e-3), np.concatenate([[0], x[1:1+N]])/eps, np.concatenate([[0], x[1+N:]])
    for s in (svals or (.1, .2, .35, .5, .6, .66, .7)):
        r = lp(s)
        if r and (best is None or r[0] < best[0]): best = r
    return best
def certificate(kind, c2, margin=.01, N=12, **kw):
    M = Mbar(kind, c2); eps = np.sqrt(c2-1); lam = LAM[kind]; X = [Xlam(kind, c2, M, l)+margin*min(eps, .5)*(1+.15*l) for l in lam]; return M, lam, X, multipliers(kind, c2, M, lam, X, N, **kw)
if __name__ == "__main__":        # every line is tested with the verifier (path in argv[5]) before it is accepted; otherwise finer grids and more slack
    kind, c, bot, prog = int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), sys.argv[5]; out = open(sys.argv[4], 'w'); s0 = None
    TRY = (dict(eta=.02), dict(eta=.03, sub=6, ng=40), dict(eta=.05, sub=8, ng=60)) if kind == 1 else (dict(eta=.15), dict(eta=.25, sub=6, ng=40), dict(eta=.4, sub=8, ng=60))
    while c > bot:
        for kw in TRY:
            M, lam, X, b = certificate(kind, c, .01 if kind == 1 else .02, svals=s0, **kw)
            if b is None and s0: s0 = None; M, lam, X, b = certificate(kind, c, .01 if kind == 1 else .02, **kw)
            if b is None or b[0] > .985: ok = False; continue
            c1 = 1+(c-1)*b[0]*1.003; line = " ".join(["%d" % kind]+["%.17g" % z for z in (c1, c, M, b[1], b[2])]+["%d %d" % (len(lam), len(b[3])-1)]+["%.17g" % z for z in list(lam)+list(X)+list(b[3])+list(b[4])])+"\n"
            open(sys.argv[4]+".tmp", 'w').write(line); ok = subprocess.run([prog, sys.argv[4]+".tmp"], capture_output=True).returncode == 0
            print("%d c-1=%.6g M=%.4f ratio %.4f s=%.2f %s" % (kind, c-1, M, b[0], b[1], "verified" if ok else "not verified "+str(kw)), flush=True)
            if ok: break
        if not ok: print("failed at", c); break
        out.write(line); out.flush(); c = c1; s0 = tuple(z for z in (.05, .1, .2, .35, .5, .6, .66, .7) if .4 < z/b[1] < 2.1)
    print("end")
