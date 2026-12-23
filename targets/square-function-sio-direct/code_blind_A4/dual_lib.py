"""Kernels that are sums of monomials  co * (P^a Q^b + P^b Q^a)/2 * R^c,  a+b+c = -kappa  (list of (co,a,b,c)).

Multiplier of P^a Q^b R^c, -d/2 < c < 0, s = d-kappa (Riesz composition formula with a spherical harmonic):
   pi^{d/2}/(2 pi) * Gamma(c+d/2)/Gamma(-c)
     * Gamma((l+kappa+2a+i t)/2) Gamma((l+kappa+2b-i t)/2) / (Gamma((l+s-2a-i t)/2) Gamma((l+s-2b+i t)/2)),
and 0 for c = 0, 1, 2, ...  For a sum of monomials with (A2) the analytic continuations are added.

Claim (5.3): the double Fourier transform B* has the multipliers
   pi^{d-2s} |Gamma((l+s+i t)/2)|^2 / |Gamma((l+kappa+i t)/2)|^2 * b_l(t).
"""
import numpy as np
from scipy.special import loggamma as lg, gamma, rgamma, eval_gegenbauer

def mult(B, d, kap, l, t, dual=False):
    """b_l(t), or the multipliers (5.3) of the dual kernel; complex arrays t"""
    s = d-kap; tot = np.zeros_like(t, dtype=complex); R = 0
    if dual:
        R = lg((l+s+1j*t)/2)+lg((l+s-1j*t)/2)-lg((l+kap+1j*t)/2)-lg((l+kap-1j*t)/2)+(d-2*s)*np.log(np.pi)
    for co, a, b, c in B:
        pre = np.pi**(d/2)/(2*np.pi)*gamma(c+d/2)*rgamma(-c)
        if co == 0 or pre == 0: continue
        for A, Bb in ((a, b), (b, a)):
            e = lg((l+kap+2*A+1j*t)/2)+lg((l+kap+2*Bb-1j*t)/2)-lg((l+s-2*A-1j*t)/2)-lg((l+s-2*Bb+1j*t)/2)
            tot = tot+co/2*pre*np.exp(e+R)
    return tot

def mult_real(B, d, kap, l, tau, rad=0.3, n=24):
    """b_l(tau) for real tau; single monomials may have poles at tau = 0, so take the mean over a small circle"""
    z = rad*np.exp(2j*np.pi*(np.arange(n)+0.5)/n); tau = np.asarray(tau, dtype=float)
    return sum(mult(B, d, kap, l, tau+zz) for zz in z).real/n

def kernel(B, d, kap, P, Q, R, dual=True, sig0=0.5, lmax=600, tol=1e-14):
    """B(P,Q,R) (dual=False) or B*(P,Q,R) (dual=True) from the multipliers: sum over l, integral over a contour in tau"""
    s = d-kap; order = s if dual else kap
    if P > Q: P, Q = Q, P
    r = np.sqrt(P/Q); u = (P+Q-R)/(2*np.sqrt(P*Q)); nu = (d-2)/2; L = -np.log(r)
    area = 2*np.pi**(d/2)/gamma(d/2); ph = 0.5; h = 0.02
    X = np.ceil(np.arccosh(1+42/(L*np.sin(ph)))/h); x = np.arange(-X, X+1)*h
    t = np.sinh(x)*np.cos(ph)+1j*(sig0+(np.cosh(x)-1)*np.sin(ph)); dt = np.cosh(x)*np.cos(ph)+1j*np.sinh(x)*np.sin(ph)
    tot = 0.0; small = 0
    for l in range(lmax):
        v = (mult(B, d, kap, l, t, dual)*np.exp(1j*t*L)*dt).sum().real*h
        term = v*(2*l+d-2)/((d-2)*area)*eval_gegenbauer(l, nu, u)
        tot += term
        small = small+1 if abs(term) < tol*abs(tot) else 0
        if small >= 6: break
    return Q**(-order)*r**(-order)*tot

def ft_const(a, d): return np.pi**(-2*a-d/2)*gamma(a+d/2)*rgamma(-a)     # |y|^{2a} -> const |xi|^{-2a-d}

def star(a, b, c, d, P, Q, R, h=0.05, X=45.):
    """double Fourier transform of P^a Q^b R^c, -d/2 < a,b,c < 0, as the star integral
       const * int |k|^{-2c-d} |k-eta|^{-2a-d} |k-zeta|^{-2b-d} dk  (Schwinger parameters)"""
    al = (c+d/2, a+d/2, b+d/2); Sg = sum(al)
    x = np.arange(-X, X+h/2, h); e = np.exp(x); lx, ly, ex, ey = x[:, None], x[None, :], e[:, None], e[None, :]
    f = np.exp(al[0]*lx+al[1]*ly+(Sg-d)*np.log1p(ex+ey)-(Sg-d/2)*np.log(ex*ey*P+ex*Q+ey*R))
    I = f.sum()*h*h*np.pi**(d/2)*gamma(Sg-d/2)*rgamma(al[0])*rgamma(al[1])*rgamma(al[2])
    return ft_const(a, d)*ft_const(b, d)*ft_const(c, d)*I

def star_kernel(B, d, P, Q, R):
    return sum(co*(star(a, b, c, d, P, Q, R)+star(b, a, c, d, P, Q, R))/2 for co, a, b, c in B if co)

def value(B, P, Q, R): return sum(co*(P**a*Q**b+P**b*Q**a)/2*R**c for co, a, b, c in B)

def perm(B):          # f(P,R,Q)+f(Q,R,P) as a symmetric kernel, for f = B
    return [y for co, a, b, c in B for y in ((co, a, c, b), (co, b, c, a))]

def nullform(a, b, c):   # f(P,Q,R) - (f(P,R,Q)+f(Q,R,P))/2 for f = (P^a Q^b + P^b Q^a)/2 R^c
    f = [(1.0, a, b, c)]
    return f+[(-0.5*co, a, b, c) for co, a, b, c in perm(f)]

def ps_terms(s):
    e1 = -(s+1)/2; base = [(1.0, e1+1, e1, 0.0), (-0.5, e1, e1, 1.0)]
    return base+perm(base)

def p(s, P, Q, R):
    f = lambda A, B, C: (A+B-C)/2*(A*B)**(-(s+1)/2)
    return f(P, Q, R)+f(P, R, Q)+f(Q, R, P)

def c_dual(d, kap):      # the constant c of (0.3)
    s = d-kap
    return np.pi**(d/2-s)*gamma((1+s)/2)/gamma((1+kap)/2)
