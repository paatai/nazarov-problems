# Curated by Paata Ivanisvili
# Test (not a proof) of the separation step (2c), (2d) of Section 2.5.
# S = K u F, K = [-1/2,1/2], F = 1/2+[p,p+f];  T = K' (or K' u F').  G in PW_{tT} = extremal function for |G(y)|, y = centre of F,
# with int_{R\S}|G|^2 = 1;  h = G 1_F.  Prediction: h^(t xi) = O(1) for xi outside J_a (and away from F'), a(1+a) = 1/(16p(1+p)),
# and log|h^(t xi)|/(pi t) <= f u_{J_a}(xi)+small inside J_a.
import sys, numpy as np
from mpmath import mp, mpf, mpc, matrix, exp, pi, sin, log, sqrt, lu_solve
t = mpf(sys.argv[1]); mp.dps = int(1.6*float(t))+45
# leak eigenvalues are of size e^{-pi t}: digits and nodes must grow with t
t = mpf(sys.argv[1]); p = mpf(sys.argv[2]); f = mpf(sys.argv[3]); extra = len(sys.argv) > 4
S = [(mpf(-1)/2, mpf(1)/2), (mpf(1)/2+p, mpf(1)/2+p+f)]
T = [(mpf(-1)/2, mpf(1)/2, int(3.1*float(t))+50)]
if extra: T.append((mpf(sys.argv[4]), mpf(sys.argv[5]), 40))
def gl(n):
    x0, _ = np.polynomial.legendre.leggauss(n); X, W = [], []
    for x in x0:
        x = mpf(float(x))
        for _ in range(6):
            a, b = mpf(1), x
            for k in range(2, n+1): a, b = b, ((2*k-1)*x*b-(k-1)*a)/k
            d = n*(x*b-a)/(x*x-1); x -= b/d
        X.append(x); W.append(2/((1-x*x)*d*d))
    return X, W
xi, w = [], []
for a, b, n in T:
    X, W = gl(n); xi += [(a+b)/2+(b-a)/2*x for x in X]; w += [(b-a)/2*q for q in W]
def osc(I, z):  # int_I e^{2 pi i t x z}dx
    a, b = I; m, L = (a+b)/2, b-a
    return L*exp(2j*pi*t*m*z) if z == 0 else exp(2j*pi*t*m*z)*sin(pi*t*L*z)/(pi*t*z)
n = len(xi); A = matrix(n, n)
for i in range(n):
    for j in range(i, n):
        v = -t*sqrt(w[i]*w[j])*sum(osc(I, xi[j]-xi[i]) for I in S); A[i, j] = v; A[j, i] = v.conjugate() if i != j else v
    A[i, i] += 1
y = mpf(1)/2+p+f/2
rhs = matrix([sqrt(t*w[j])*exp(-2j*pi*t*y*xi[j]) for j in range(n)]); c = lu_solve(A, rhs)
Kyy = sum(c[j]*rhs[j].conjugate() for j in range(n)).real
hh = lambda z: abs(sqrt(t)*sum(sqrt(w[j])*c[j]*osc(S[1], xi[j]-z) for j in range(n)))/sqrt(Kyy)*sqrt(t)
s = 1/(16*p*(1+p)); a = (-1+sqrt(1+4*s))/2; R = mpf(1)/2+a
print('t=%s p=%s f=%s T=%s n=%d;  J_a: a=%.4f;  content at y: log K/(2 pi t) = %.5f, (f/2)|J_a| = %.5f' % (float(t), float(p), float(f), 'K\' u F\'' if extra else 'K\'', n, a, log(Kyy)/(2*pi*t), f*R))
for z in [0, .3, .45, .5, .53, .56, .6, .65, .7, .8, .9, 1.0, 1.2, 1.5]:
    z = mpf(z); u = f*sqrt(max(R*R-z*z, mpf(0)))
    print('  xi=%.2f  log|h^|/(pi t) = %8.5f   f u_Ja = %.5f' % (z, log(hh(z))/(pi*t), u))
