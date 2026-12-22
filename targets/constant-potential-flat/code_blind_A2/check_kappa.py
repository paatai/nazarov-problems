"""Lemma 7.4, n=2: kappa(nu)=int_sigma int log|w| k(theta,w) dnu(w) dsigma = (n-1) int (U(theta)-U(0)) dsigma.
k(theta,w)=|theta-w|^{1-n}-|w|^{1-n}+(n-1) theta.(theta-w)/|theta-w|^{n+1}, |theta|=1.
(A) flat plane R^2: inner integral must be 0.
(B) w in a second plane at distance: two orthogonal planes in R^4: inner integral must be gamma_2*1=2 pi.
(C) half-planes: w in a half-plane {q(cos a, sin a), y in R} bounded by the same line as the half-plane of theta (n=2, R^3):
    compare with (n-1)(U(theta)-U(0)) computed from the potential."""
from mpmath import mp, quad, log, sqrt, pi, inf, mpf, cos, sin
mp.dps = 20
# (A) polar coordinates around theta=e1 near the singularity: w=e1+rho(cos f, sin f); the odd part cancels in the p.v. sense
def fA(rho, f):
    q2 = 1+2*rho*cos(f)+rho**2
    q = sqrt(q2)
    return log(q)*(1/rho-1/q-cos(f)/rho**2)*rho       # theta.(theta-w)/|theta-w|^3 = -cos f/rho^2
def inner(rho): return quad(lambda f: fA(rho, f), [0, pi/2, pi])*2
mp.dps = 15
A = quad(inner, [mpf(10)**-6, 0.25, 0.5, 0.75, 1, 1.25, 1.5, 2, 4, 16, 256, 4096, 10**6], maxdegree=5)
print("(A) flat plane, int log|w| k(e1,w) dw =", A, "(expected 0)")
B = 2*pi*quad(lambda q: q*log(q)*((1+q*q)**-0.5-1/q+(1+q*q)**-1.5), [0, 0.5, 1, 2, 8, 64, 1000, 10**5, inf])
print("(B) orthogonal plane: ", B, " expected gamma_2 = 2 pi =", 2*pi)
