# Curated by Paata Ivanisvili
"""Independent checks for the second audit of `constant-projections-maximal-sections` (own code, evidence only)."""
import numpy as np
from math import gamma, lgamma, pi, sqrt, exp
from scipy.integrate import quad, dblquad
from scipy.special import eval_gegenbauer, roots_jacobi, betaln
import sympy as sp
rng = np.random.default_rng(1)

# 1. Lemma 4.2: moments of the kernel for d>=4 from the definition (F, d_beta U by quadrature) and the identity for a non-polynomial G
def rho(t, d):
    c = 2*exp(lgamma((d-1)/2)-lgamma((d-2)/2))/sqrt(pi); return c*np.maximum(1-t*t, 0)**((d-4)/2)
def mu(a, d): return exp(betaln((a+1)/2, (d-2)/2)-betaln(.5, (d-2)/2))
n = 220; x, w = np.polynomial.legendre.leggauss(n); x = (x+1)/2; w = w/2
psi = (np.arange(400)+.5)/400*pi
print("1. d, largest error of the moment formula (4.3), a=1..6, b=0..6; error of the marginal")
for d in (4, 5, 6, 7, 10):
    A, B = np.meshgrid(x, x, indexing='ij'); c = np.sqrt((1-A*A)*(1-B*B))
    F = np.mean([rho(A*B+c*np.cos(p), d) for p in psi], 0)
    ps2 = (np.arange(400)+.5)/400*pi/2
    dU = np.sqrt((1-A*A)/(1-B*B))*np.mean([(rho(A*B-c*np.cos(p), d)-rho(A*B+c*np.cos(p), d))*np.cos(p) for p in ps2], 0)/2
    K = F+B/A*dU; err = 0
    for a in range(1, 7):
        for b in range(0, 7):
            err = max(err, abs(w@(x[:, None]**a*x[None, :]**b*K)@w-(mu(a, d)*mu(b, d)/mu(a+b, d)-mu(a, d))/a))
    P = np.array([quad(lambda t: rho(t, d), 0, y)[0] for y in x[::20]])
    print("   %2d  %.1e  %.1e   min K %.3f" % (d, err, np.max(np.abs((K@w)[::20]-P/x[::20])), K.min()))

# 2. Proposition 7.2: c_m = int Lambda Q_j / (cosine multiplier * l_m(Q_j)) must not depend on the even j
s = sp.symbols('s')
def lm(poly, m):
    p = sp.Poly(poly, s)
    if m == 1:
        c0 = p.eval(0); return float(c0-sp.integrate(sp.cancel((p.as_expr()-c0)/s**2), (s, 0, 1)))
    f = sp.series((1-s**2)**sp.Rational(m-1, 2), s, 0, m+2).removeO(); q = sp.expand(f*p.as_expr())
    return float(q.coeff(s, m)/sp.expand(f).coeff(s, m))
def cosmult(k, n):                                   # Funk-Hecke for |t| on S^n, normalized by the value for k=0
    lam = (n-1)/2; f = lambda t: 2*t*eval_gegenbauer(k, lam, t)/eval_gegenbauer(k, lam, 1.)*(1-t*t)**(n/2-1)
    return quad(f, 0, 1, limit=400)[0]
print("2. m: ratios for j=0,2,4,6 (equal numbers expected)")
for m in (1, 2, 4, 8):
    n_ = 3*m+1; out = []
    for j in (0, 2, 4, 6):
        Q = sp.gegenbauer(j, sp.Rational(m, 2), s); Q = sp.expand(Q/Q.subs(s, 1)); Qf = sp.lambdify(s, Q)
        th = lambda t: sqrt(2)*np.cos(t-pi/6)
        num = quad(lambda t: th(t)*Qf(np.cos(3*t))*np.sin(3*t)**m*3, 0, pi/3, limit=400)[0]
        out.append(num/(cosmult(3*j, n_)*lm(Q, m)))
    print("   %d  %s" % (m, " ".join("%.8f" % v for v in out)))

# 3. Proposition 7.5: largest eigenvalue of the quadratic form, odd j <= 61, against Theta_m
print("3. m: largest eigenvalue, Theta_m")
from fractions import Fraction as Fr
from math import factorial
def dP0(k, M):                                       # |derivative at 0| of the Legendre polynomial of degree k on S^(M+1), with sign
    l = (k-1)//2; lam = M/2
    v = lgamma(lam+1+l)-lgamma(lam+1)-lgamma(l+1)+lgamma(k+1)+lgamma(M)-lgamma(M+k); return (-1)**l*M*exp(v)
for m, Th in ((1, .78), (2, .47), (4, .41), (8, .38)):
    n_ = 3*m+1; J = list(range(1, 62, 2)); beta = np.array([dP0(3*j, 3*m) for j in J])
    N = np.array([(2*j+m)*exp(lgamma(j+m)-lgamma(j+1)-lgamma(m+1)) for j in J]); e = np.array([9*j*(j+m) for j in J])/(n_*N)
    if m == 1:
        X, W = np.polynomial.legendre.leggauss(200); X = (X+1)/2; W = W/2
        Q = np.array([eval_gegenbauer(j, .5, X) for j in J]); G = (Q*W*(1+X**-2))@Q.T
    else:
        q = np.zeros((len(J), m+1))
        for r, j in enumerate(J):
            q[r, 1] = dP0(j, m)
            for i in range(1, m-1, 2): q[r, i+2] = -(j-i)*(j+i+m)/((i+1)*(i+2))*q[r, i]
        f = [float(sp.binomial(sp.Rational(m-1, 2), i)*(-1)**i) for i in range(m//2+1)]; g = f[m//2]
        G = np.diag(1/N)
        for i in range(m//2+1):                      # l_m(w) = sum_i f_i w_(m-2i)/g ; w = psi^2
            deg = m-2*i
            for a in range(1, deg, 2): G = G-f[i]/g*np.outer(q[:, a], q[:, deg-a])
    D = beta/np.sqrt(e); S = D[:, None]*(G+G.T)/2*D[None, :]
    print("   %d  %.4f  %.2f" % (m, np.linalg.eigvalsh(S)[-1], Th))
