# Curated by Paata Ivanisvili
"""The representation behind Theorem 2, tested as a whole: Delta_{mn} = alpha + int Im N(s)/(pi (s-m)(s-n)) ds over R, alpha>=0, with Delta computed from its
definition by Laguerre polynomials and Im N(s) from the second solution. Gauss-Legendre on unit panels between the integers, tail s<-L by extrapolation in L."""
import numpy as np
from flint import arb, acb, ctx, fmpq
from exact_theorem1 import coef, Q, fl
ctx.prec = 700


def LU(x, t):
    w = acb(1-x); return acb(-t).hypgeom_1f1(w, acb(1)), (w.gamma()*acb(-t).hypgeom_u(w, acb(1))).conjugate()


def ImN(x, a):
    x = arb(x); a = arb(a); L, A = LU(x, a); L1, B = LU(x+1, a); return float((x*B/A-x-a+L/A-(x-x*A/B+L1/B)).imag.mid())


g, w = np.polynomial.legendre.leggauss(14)
for a in (Q(1, 2), Q(3)):
    E = coef(a, 6, 1); l = [E[0]]
    for m in range(1, 7): l.append(l[-1]+E[m])
    H = lambda m, n: sum((E[m-q]*E[n-q] for q in range(min(m, n)+1)), Q(0))/(l[m]*l[n]); D = np.array([[fl(H(m-1, n-1)-H(m, n)) for n in (1, 2, 3, 4)] for m in (1, 2, 3, 4)])
    S = np.zeros((4, 4)); R = {}; af = arb(a)
    for k in list(range(25, -1, -1))+list(range(-1, -1601, -1)):          # panels (k,k+1), from the right to the left
        x = k+(g+1)/2; f = np.array([ImN(float(t), af) for t in x])*w/2/np.pi; mats = np.array([[1/((t-m)*(t-n)) for n in (1, 2, 3, 4)] for t in x for m in (1, 2, 3, 4)]).reshape(len(x), 4, 4); S = S+np.tensordot(f, mats, 1)
        if -k in (400, 1600): R[-k] = S.copy()
    ext = R[1600]+(R[1600]-R[400])/7                   # tail ~ L^{-3/2}: (1600/400)^{3/2}=8
    print("a=%s: max|Delta-integral| = %.1e without tail, %.1e with extrapolated tail; Delta between %.4f and %.4f; so alpha=0 numerically" % (a, np.abs(D-R[1600]).max(), np.abs(D-ext).max(), D.min(), D.max()), flush=True)
