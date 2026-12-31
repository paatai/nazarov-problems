"""Curated by Paata Ivanisvili
Independent numerical test (no proof) of (2.4), (2.5): the exact supremum of |h_R^(t xi)| over all F in PW_{tT}
with int_{R minus S}|F|^2 <= 1, h_R = F 1_{F_R}. With phi = F^ in L^2(tT):
 sup^2 = L^* (I-P)^{-1} L, P = time and frequency limiting operator, L_eta = int_{F_R} e(x t(eta-xi))dx.
Printed: log sup/(pi t) for t1, t2 and the slope in t, compared with f u_{J_a}(xi), a(1+a) = 1/(16p(1+p))."""
import sys, time
import numpy as np
from flint import arb, acb, acb_mat, ctx
from step2_rates import gl, nodes, A
ctx.dps = 140
pi = arb.pi()

def ker(iv, d):
    """int_iv e(x d) dx"""
    a, b = iv
    l = b-a; c = (a+b)/2
    x = pi*d*l
    s = l if d == 0 else x.sin()/(pi*d)
    ang = 2*pi*c*d
    return acb(s*ang.cos(), s*ang.sin())

def setup(S, T, t, dens):
    X, W = nodes(T, dens*t/16.0)
    n = len(X)
    sw = [w.sqrt()*arb(t).sqrt() for w in W]
    M = acb_mat(n, n)
    for i in range(n):
        for j in range(i, n):
            v = acb(0)
            d = arb(0) if i == j else (X[j]-X[i])*t
            for iv in S: v += ker(iv, d)
            v = v*sw[i]*sw[j]
            if i == j: M[i, i] = 1-v
            else: M[i, j] = -v; M[j, i] = -v.conjugate()
    return X, sw, M.mid().inv(nonstop=True).mid()

def sup(X, sw, inv, FR, t, xi):
    n = len(X)
    L = acb_mat(n, 1, [ker(FR, (xi-X[i])*t)*sw[i] for i in range(n)])
    z = inv*L
    q = sum((L[i, 0].conjugate()*z[i, 0] for i in range(n)), acb(0))
    return float((q.real.log()/2).mid())

if __name__ == '__main__':
    K = (-0.5, 0.5)
    for (F, T) in [((0.75, 0.85), A(K)), ((0.75, 0.95), A(K)), ((0.75, 0.85), A(K, (0.9, 1.0))), ((0.75, 0.85), A(K, (-0.8, -0.7), (0.9, 0.95)))]:
        S = A(K, F); FR = S[1]
        f = F[1]-F[0]; p = F[0]-.5
        a = (-1+np.sqrt(1+4/(16*p*(1+p))))/2
        t1, t2 = 20, 40
        t0 = time.time()
        o1 = setup(S, T, t1, 60); o2 = setup(S, T, t2, 60)
        print('F', F, 'T', [(float(x), float(y)) for x, y in T], 'a = %.4f, |J_a|/2 = %.4f, price (a(1+a))^.5 = %.4f' % (a, .5+a, (a*(1+a))**.5))
        for xi in [0.0, .3, .5, .52, .56, .6, .65, .7, .75, .8, .85, 1.1, 1.5]:
            x = arb(str(xi))
            l1 = sup(*o1, FR, t1, x); l2 = sup(*o2, FR, t2, x)
            uJ = np.sqrt(max((.5+a)**2-xi**2, 0))
            print('  xi %.2f  heights/f: t1 %.3f t2 %.3f slope %.3f   u_Ja %.3f' % (xi, l1/np.pi/t1/f, l2/np.pi/t2/f, (l2-l1)/np.pi/(t2-t1)/f, uJ), flush=True)
        print('   %.0fs' % (time.time()-t0), flush=True)
