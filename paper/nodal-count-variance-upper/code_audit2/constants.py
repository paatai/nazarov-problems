# Curated by Paata Ivanisvili
# Audit 2.  Checks of constants and limits used in Sections 5-7 (evidence only).
# usage: python3 constants.py
import numpy as np
from scipy.special import jv, gammaln, lpmv, eval_jacobi
from scipy.integrate import quad
print("(1) unit disc: iint |x-y|^-1 = 16 pi/3, and Var int_{B_R}(g^2-1) = 2 iint J_0^2 against 4 I R^3 = (32/3) R^3")
lens = lambda r, R: 2*R*R*np.arccos(np.minimum(r/(2*R), 1))-r/2*np.sqrt(np.maximum(4*R*R-r*r, 0))
print("    iint = %.6f, 16 pi/3 = %.6f" % (quad(lambda r: 2*np.pi*lens(r, 1), 0, 2)[0], 16*np.pi/3))
for R in (25, 50, 100, 200, 400):
    r = (np.arange(400000)+.5)*2*R/400000; v = 2*np.sum(jv(0, r)**2*2*np.pi*r*lens(r, R))*2*R/400000; print("    R = %3d : ratio %.4f, (Var - 32/3 R^3)/(R^2 log R) = %+.3f" % (R, v/(32/3*R**3), (v-32/3*R**3)/(R*R*np.log(R))))
print("(2) M_A(r) <= C R^(3/2) r^(-5/2) for the disc and for a 4:1 rectangle: max over r in [.01,2] of M_A(r) r^(5/2)/R^(3/2)")
for R in (20, 80, 320):
    r = np.linspace(.01, 2, 4000); disc = (2*np.pi*R*jv(1, r*R)/r)**2; th = 2*np.pi*(np.arange(4000)+.5)/4000; best = 0
    for q in r[::40]:
        a, b = q*np.cos(th), q*np.sin(th); best = max(best, np.mean((2*R*np.sinc(a*R/np.pi)*2*(R/4)*np.sinc(b*R/4/np.pi))**2)*q**2.5/R**1.5)
    print("    R = %3d : disc %.2f  rectangle %.2f" % (R, np.max(disc*r**2.5)/R**1.5, best))
print("(3) Lemma 6.1: sum_k ||E_k^(n) - E_k||_{C^0(B(0,r))}, r = 6, times n^(1/4) and times n")
def lam(n, k, rr):
    th = rr/np.sqrt(n*(n+1)); return np.exp(.5*(gammaln(n-k+1)-gammaln(n+k+1)))*(-1.)**k*lpmv(k, n, np.cos(th))
for n in (20, 80, 320, 1280):
    rr = np.linspace(0, 6, 400); s = sum((1 if k == 0 else 2)*np.abs(lam(n, k, rr)-jv(k, rr)).max() for k in range(0, min(n, 30)+1)); print("    n = %4d : %.4f %.3f" % (n, s*n**.25, s*n))
print("(4) Lemma 6.4(b) for a test functional with k-dependence: F(u) = exp(-(u(0)^2+2|grad u(0)|^2)/2)")
# nu(T) = E F(g + T cos(y_1+phi)); a_0 = u(0), a_1 = u_x - i u_y.  b_q from the definition, by Gauss-Hermite quadrature.
x, wx = np.polynomial.hermite_e.hermegauss(60); wx = wx/np.sqrt(2*np.pi); X, Y, Z = np.meshgrid(x, x, x, indexing='ij'); W = wx[:, None, None]*wx[None, :, None]*wx[None, None, :]
F = lambda u, p, q: np.exp(-.5*(u*u+2*p*p+2*q*q))                       # (u, u_x, u_y) = (X, Y/2^.5, Z/2^.5)
nu = lambda T: np.mean([np.sum(W*F(X+T*np.cos(f), Y/2**.5-T*np.sin(f), Z/2**.5)) for f in 2*np.pi*np.arange(32)/32])
# direct expansion: coefficient of T^q = mean over phi of (1/q!) E F :Y^q:, Y = w_0 a_0 + sum_{+-1} w_k conj(a_k) = cos(phi) u - 2 sin(phi) u_x
from numpy.polynomial import hermite_e as H
import math, itertools
def bq(q):
    """b_q = sum_k A_k i^(k_1+..+k_{q/2}-...), k_i in {-1,0,1}, A_k = E F :conj a_k1 ... conj a_kq:"""
    tot = 0; h = q//2; sq = 2**-.5
    # generating function: sum over k of prod (i^{eps k} conj a_k) = (a_0 + i^eps conj a_1 + i^-eps conj a_{-1}) = u + i^eps (conj a_1 + a_1)... evaluated below with conj a_{-1} = -a_1
    # factor for eps = +1: L+ = a_0 + i conj(a_1) + (-i)(-a_1) = u + i (conj a_1 + a_1) = u + 2 i u_x ; for eps = -1: L- = u - 2 i u_x
    # :L+^h L-^h: with E L+^2 = 1 - 2 = -1, E L-^2 = -1, E L+ L- = 1 + 2 = 3 (E u^2 = 1, E u_x^2 = 1/2)
    Lp, Lm = X+2j*Y*sq, X-2j*Y*sq
    for a in range(0, h//2+1):
        for b in range(0, h//2+1):
            for c in range(0, min(h-2*a, h-2*b)+1):
                co = (math.factorial(h)/(math.factorial(a)*2**a*math.factorial(h-2*a)))*(math.factorial(h)/(math.factorial(b)*2**b*math.factorial(h-2*b)))
                co *= math.comb(h-2*a, c)*math.comb(h-2*b, c)*math.factorial(c)*(-1)**(a+b+c)*(-1.)**a*(-1.)**b*3.**c
                tot += co*np.sum(W*F(X, Y*sq, Z*sq)*Lp**(h-2*a-c)*Lm**(h-2*b-c))
    return tot.real
T = np.linspace(-.6, .6, 25); c = np.polynomial.polynomial.polyfit(T, [nu(t) for t in T], 12)
for q in (0, 2, 4, 6): print("    q = %d : Taylor coefficient %.8f, b_q/(2^q((q/2)!)^2) = %.8f" % (q, c[q], bq(q)/(2**q*math.factorial(q//2)**2)))
print("(5) Lemma 6.2(b): correlation of the transversal derivatives, 2 lambda_1(s)/(nb sin(s/nb)) -> 2 J_1(s)/s : ", " ".join("n=%d: %.1e" % (n, np.abs(2*lam(n, 1, np.linspace(1, 12, 200))/(np.sqrt(n*(n+1))*np.sin(np.linspace(1, 12, 200)/np.sqrt(n*(n+1))))-2*jv(1, np.linspace(1, 12, 200))/np.linspace(1, 12, 200)).max()) for n in (20, 80, 320)))
