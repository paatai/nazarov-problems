"""Curated by Paata Ivanisvili
Numerical test (no proof) of the vector form of the reflection inequality behind (T8): K(w) = Gram matrix of the
functionals F -> F_j(w) (F_j = part with frequencies in tT_j) for the norm of L^2(R minus S).
Claim: K(y) <= e^{o(t)} K(2c-y) for admissible mirrors c. Printed: log of the largest generalized eigenvalue / (2 pi t)."""
import numpy as np, time
from flint import arb, acb, acb_mat, ctx
from step2_rates import A, nodes
from separation_exact import ker
import mpmath as mpm
ctx.dps = 120
pi = arb.pi()
def build(S, T, t, dens=60):
    X, W, J = [], [], []
    for j, iv in enumerate(T):
        x, w = nodes([iv], dens*t/16.0)
        X += x; W += w; J += [j]*len(x)
    n = len(X); sw = [w.sqrt()*arb(t).sqrt() for w in W]
    M = acb_mat(n, n)
    for i in range(n):
        for j in range(i, n):
            v = acb(0); d = arb(0) if i == j else (X[j]-X[i])*t
            for iv in S: v += ker(iv, d)
            v = v*sw[i]*sw[j]
            if i == j: M[i, i] = 1-v
            else: M[i, j] = -v; M[j, i] = -v.conjugate()
    return X, J, sw, M.mid().inv(nonstop=True).mid()
def gram(B, N, t, w):
    X, J, sw, inv = B; n = len(X)
    L = acb_mat(n, N)
    for i in range(n):
        a = 2*pi*X[i]*t*w
        L[i, J[i]] = acb(a.cos(), a.sin())*sw[i]
    G = (L.conjugate().transpose()*inv*L).mid()
    mpm.mp.dps = 100
    return mpm.matrix(N, N), [[mpm.mpc(G[i, j].real.mid().str(90, radius=False), G[i, j].imag.mid().str(90, radius=False)) for j in range(N)] for i in range(N)]
def lam(B, N, t, y, z):
    _, a = gram(B, N, t, y); _, b = gram(B, N, t, z)
    Aa = mpm.matrix(a); Bb = mpm.matrix(b)
    C = mpm.cholesky((Bb+Bb.H)/2); Ci = C**-1
    M = Ci*((Aa+Aa.H)/2)*Ci.H
    return float(mpm.log(max(mpm.eighe((M+M.H)/2, eigvals_only=True)))/(2*mpm.pi*t))
if __name__ == '__main__':
    S = A((-0.5, 0.5), (0.6, 0.75))
    for T in [A((-.5, -.1), (.1, .7)), A((-.6, -.3), (-.2, .1), (.3, .7))]:
        N = len(T)
        for t in [10, 20, 30]:
            t0 = time.time(); B = build(S, T, t)
            out = []
            for y, c in [(.8, .4), (1.2, .25), (-.7, -.35), (.7, .35), (.55, .275), (1.7, .5), (-1.2, -.5)]:
                yy = arb(str(y)); zz = 2*arb(str(c))-yy
                out.append('%.2f->%.2f: %.4f' % (y, 2*c-y, lam(B, N, t, yy, zz)))
            # control: an inadmissible step in the wrong direction
            out.append('control 0->0.8: %.4f' % lam(B, N, t, arb(0), arb('0.8')))
            print('N', N, 't', t, ' | '.join(out), '%.0fs' % (time.time()-t0), flush=True)
