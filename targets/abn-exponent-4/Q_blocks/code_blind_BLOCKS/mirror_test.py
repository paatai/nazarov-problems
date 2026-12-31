# Curated by Paata Ivanisvili
# Numerical test of the mirror principle (Corollary 3) and of Theorem Q with l = 0, S = (-1/2,1/2), s = 0:
# K(y) = N x N matrix of the form p_y(v)^2 = sup{|sum v_j F_j(y)|^2 : F in PW_{t Sigma}, int_{R\S}|F|^2 <= 1}.  High precision (python-flint).
import numpy as np, sys
from flint import arb, acb, acb_mat, ctx
import os; sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','E_two_intervals','code_blind_E2'))
from expo import gl
ctx.dps = 80; GL = {}
def setup(Sig, t):
    m = 60+int(4*t*(max(b for a, b in Sig)-min(a for a, b in Sig)))
    if m not in GL: GL[m] = gl(m)
    X, W = GL[m]; pts = [(x/2, w/2) for x, w in zip(X, W)]; pi = arb.pi(); comp = []; par = []
    for c, (a, b) in enumerate(Sig):
        L = arb(t)*(arb(b)-arb(a)); C = arb(t)*(arb(a)+arb(b))/2
        for k in range(30+int(3.2*float(L.mid()))): comp.append(c); par.append((k, L, C))
    def row(k, L, C, x):
        z = pi*L*abs(x); j = (pi/(2*z)).sqrt()*z.bessel_j(arb(k)+arb(.5)) if float(z.mid()) > 1e-30 else arb(1 if k == 0 else 0)
        if float(x.mid()) < 0 and k % 2: j = -j
        return (acb(0, 1)**k*acb(0, 2*pi*C*x).exp()*j*((2*k+1)*L).sqrt()).mid()
    F = acb_mat([[(row(k, L, C, x)*w.sqrt()).mid() for x, w in pts] for k, L, C in par]); Q = (F*F.conjugate().transpose()).mid(); M = len(par)
    A = (acb_mat([[1 if i == j else 0 for j in range(M)] for i in range(M)])-Q).mid(); return A, comp, par, row
def Kmat(S, y):
    A, comp, par, row = S; N = max(comp)+1; M = len(par); f = [row(k, L, C, arb(y)) for k, L, C in par]
    B = acb_mat([[f[i].conjugate() if comp[i] == c else 0 for c in range(N)] for i in range(M)])   # Gram: <f_a,f_b> = A_ab
    Z = A.transpose().solve(B.conjugate().conjugate(), algorithm='approx').mid()
    return [[sum((f[i]*Z[i, c] for i in range(M) if comp[i] == r), acb(0)).mid() for c in range(N)] for r in range(N)]
def gen(K1, K2):          # largest generalised eigenvalue of K1 with respect to K2 (2 x 2, positive definite)
    a = acb_mat(K2).inv()*acb_mat(K1); tr = (a[0, 0]+a[1, 1]).real; de = (a[0, 0]*a[1, 1]-a[0, 1]*a[1, 0]).real
    return (tr/2+(tr*tr/4-de).sqrt()) if float((tr*tr/4-de).mid()) > 0 else tr/2
if __name__ == '__main__':
    for q, k in [(.5, .3), (.2, .1), (.35, 1.)]:
        Sig = [(0., 1-q), (1-q+k, 1+k)]; print('Sigma: q =', q, ' gap', k)
        for t in [4, 8, 12, 16]:
            S = setup(Sig, t); xs = [0., .15, .3, .45, .6, 1., 2.]; K = [Kmat(S, x) for x in xs]
            r = [float((gen(K[i+1], K[i])).log().mid())/(2*np.pi*t) for i in range(len(xs)-1)]
            e = [float((K[i][0][0]+K[i][0][1]+K[i][1][0]+K[i][1][1]).real.log().mid())/(2*np.pi*t) for i in range(4)]
            print('  t=%2d  log(max gen. eigenvalue of K(x\') w.r.t. K(x))/(2 pi t), x<x\' neighbours of' % t, xs, ':', np.round(r, 4), ' log K(x)[1]/(2 pi t) at 0,.15,.3,.45:', np.round(e, 4), flush=True)
