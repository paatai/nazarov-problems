# Curated by Paata Ivanisvili
# Rigorous UPPER bounds for levels of unions of N <= 3 intervals in ball arithmetic (python-flint). Method: P~ = monic polynomial with floating point coefficients (exact.py), u~' = +-P~/sqrt|Pi|,
# rho_i = int_{block i} u~'. By the maximum principle |u-V| <= sum|rho_i| with V = u~ up to the constants sum rho_i, so level_j <= 2|int_{end}^{z} u~'| + 4 sum|rho_i|, z = the zero of P~ in block j.
# All integrals: composite 24-point Gauss-Legendre in s (t = g sinh^2 s, or t = s^2 at an outer end), error by the Bernstein ellipse with parameter 2.2: (64/15) M 2.2^-46/(1-2.2^-2) (half length).
import math, numpy as np
from flint import arb, ctx
from exact import level
ctx.prec = 90
GL = [arb.legendre_p_root(24, k, weight=True) for k in range(24)]; GL = [((x+1)/2, w/2) for x, w in GL]
RHO = arb(22)/10; CE = arb(64)/15*RHO**(-46)/(1-RHO**(-2)); EX, EY = arb('0.3273'), arb('0.8728'); assert (RHO+1/RHO)/2-1 < EX and (RHO-1/RHO)/2 < EY
CT = arb('0.48')          # < cos(2*0.53), and 0.6*EY < 0.53
def up(x): return x.mid()+x.rad() if isinstance(x, arb) else arb(x)
class Union:
    def __init__(s, L, g, al):
        s.N = len(L); s.L = [arb(x) for x in L]; s.g = [arb(x) for x in g]; s.al = [arb(float(a)) for a in al]
    def data(s, j, left):         # near constants A (factor t+A), far constants D (factor L_j-t+D), polynomial coefficients of P~ in t
        N, L, g = s.N, s.L, s.g; near = []; far = [L[j]]; lin = [None]*N; sg = 1 if left else -1; lin[j] = (-sg*L[j]/2, sg)
        side1 = range(j-1, -1, -1) if left else range(j+1, N); side2 = range(j+1, N) if left else range(j-1, -1, -1); gap = None; d = arb(0)
        for n, i in enumerate(side1):
            gg = g[i] if left else g[i-1]; d = d+gg
            if n == 0: gap = gg
            else: near.append(d)
            lin[i] = (sg*(d+L[i]/2), sg); d = d+L[i]; near.append(d)
        d = L[j]
        for i in side2: gg = g[i-1] if left else g[i]; d = d+gg; far.append(d); lin[i] = (-sg*(d+L[i]/2), sg); d = d+L[i]; far.append(d)
        def mul(p, q): r = [arb(0)]*(len(p)+1); r = [((p[k]*q[0]) if k < len(p) else 0)+((p[k-1]*q[1]) if k > 0 else 0) for k in range(len(p)+1)]; return r
        P = [arb(0)]*(N+1)
        for k in range(-1, N):
            r = [arb(1)]
            for i in range(N):
                if i != k: r = mul(r, lin[i])
            f = arb(1) if k < 0 else s.al[k]
            for q in range(len(r)): P[q] = P[q]+f*r[q]
        return gap, near, far, P
    def poly(s, dat, t): v = arb(0); [v := v*t+c for c in dat[3][::-1]]; return v
    def integral(s, dat, T):      # ball for int_0^T P~(t)/sqrt|Pi| dt, 0 < T <= about L_j/2
        gap, near, far, P = dat; T = arb(T); inner = gap is not None; S = (T/gap).sqrt().asinh() if inner else T.sqrt(); K = 2 if not inner else int(math.ceil(float(up(S))/1.19))+1; H = S/K; eta = H/2; tot = arb(0); err = arb(0); PR = P[::-1]; aP = [abs(c) for c in PR]
        for p in range(K):
            sm = arb(0)
            for x, w in GL:
                y = H*(p+x)
                if inner: y = y.sinh()
                t = y*y*gap if inner else y*y; v = PR[0]
                for c in PR[1:]: v = v*t+c
                R = far[0]-t
                for D in far[1:]: R = R*(D-t)
                for A in near: R = R*(t+A)
                sm += w*v/R.sqrt()
            tot += sm
            hi = H*(p+1)+EX*eta; lo = H*p-EX*eta
            if inner: th = gap*hi.cosh()**2; tr = gap*hi.sinh()**2; tl = gap*lo.sinh()**2 if p > 0 else arb(0)
            else: tr = hi*hi; th = tr+(EY*eta)**2; tl = arb(0)
            M = arb(0)
            for c in aP: M = M*th+c
            R = arb(1)
            for D in far: q = D-tr; assert q > 0; R = R*q
            for A in near: R = R*(CT*(tl+A))
            err += M/R.sqrt()
        assert eta*EY < arb('0.53') or not inner; tot = 2*tot*H; err = 2*err*eta*CE; return tot+arb(0, up(err))
def upper(L, g, j, sol, kappa=None):
    """rigorous upper bound (arb) of 2 max u on block j (on its part within kappa of the left end); sol = (al, z, inleft) floating point"""
    al, z, inleft = sol; U = Union(L, g, al); dl = [U.data(i, True) for i in range(U.N)]; dr = [U.data(i, False) for i in range(U.N)]; eps = arb(0)
    for i in range(U.N):
        assert U.poly(dl[i], arb(0))*U.poly(dr[i], arb(0)) < 0          # P~ changes sign on every block: exactly one zero in each
        eps += abs(U.integral(dl[i], U.L[i]/2)+U.integral(dr[i], U.L[i]/2))
    z = float(z); d = dl[j] if inleft else dr[j]
    if kappa is not None and arb(kappa) < U.L[j]/2 and (not inleft or kappa < z*.999):
        assert U.poly(dl[j], arb(kappa))*U.poly(dl[j], arb(0)) > 0; return up(2*abs(U.integral(dl[j], arb(kappa)))+4*eps)
    de = 1e-9*z; s1, s2 = U.poly(d, arb(z-de)), U.poly(d, arb(z+de)); assert s1*s2 < 0; tb = arb(z, de); R = arb(1)
    for D in d[2]: R = R*(D-tb)
    for A in d[1]: R = R*(tb+A)
    R = R*tb*(tb+d[0]) if d[0] is not None else R*tb; return up(2*abs(U.integral(d, arb(z)))+2*arb(de)*abs(U.poly(d, tb))/R.sqrt()+4*eps)
if __name__ == '__main__':
    import time
    for L, g, j, k in [([.9, .1], [1e-3], 0, None), ([1., 1e-3], [.02], 1, None), ([1., .01], [1e-40], 1, 1e-39), ([1., .03, .02], [1e-3, .01], 1, None), ([.05, .85, .1], [1e-20, .03], 1, None), ([1., .19, .006], [1.7e-4, 1.1e-6], 1, None)]:
        lev, al, z, il = level([[x] for x in L], [[x] for x in g], j, full=True); v = level([[x] for x in L], [[x] for x in g], j, kappa=k)[0]; t = time.time(); b = upper(L, g, j, (al[0], z[0], il[0]), k); print(L, g, j, k, 'float %.13f' % v, 'rigorous upper bound', b.str(16, radius=False), 'difference %.1e' % (float(b)-v), 'time %.4f' % (time.time()-t))
