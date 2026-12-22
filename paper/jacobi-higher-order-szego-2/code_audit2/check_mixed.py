"""Curated by Paata Ivanisvili
Paper audit 2, the new step in Lemma 6.2 (evidence only): for alpha = sum of frozen waves at zeros of multiplicity 4 with resonances, the component of grad H_A(Gamma(alpha)) at the
frequencies 0 and pi has no terms of degree 2 and 3 in the amplitude t. Printed: derivative of the mean of H_A(Gamma(alpha) + rho r) at rho = 0, r = 1 and r = (-1)^j, divided by t^4 (complex step derivative, exact up to rounding).
Also (7.1) against (1.7), and Corollary 1.1 against Theorem 2(iii).
"""
import numpy as np
from numpy.polynomial import polynomial as Po
from check_line import Phi_c, B
rng = np.random.default_rng(8)
def gamma_per(a):
    n = len(a); x = np.zeros(n)
    for m in range(n//2): i = 2*m; x[2*m] = 2*(np.sqrt((1-a[i-3])*(1-a[i-2]**2)*(1+a[i-1]))-1); x[2*m+1] = (1-a[i-1])*a[i]-(1+a[i-1])*a[i-2]
    return x
def mean_H(x, A):
    P, cA = Phi_c(A); L = len(P)+2; N = len(x)//2; R = int(np.ceil(L/N))+1; y = np.tile(x, 2*R+1); n = len(y)//2; p, q = 1+y[0::2]/2, y[1::2]; J = np.diag(q)+np.diag(p[1:], 1)+np.diag(p[1:], -1); J0 = np.diag(np.ones(n-1), 1)+np.diag(np.ones(n-1), -1); S = 0*J; X, X0 = np.eye(n), np.eye(n)
    for c in P: S = S+c*(X-X0); X, X0 = X@J, X0@J0
    return np.diag(S)[R*N:(R+1)*N].sum()-cA*np.log(p[:N]).sum()
N = 24; j = np.arange(N)
for name, ks, mult in (("om1 + 2 om2 = pi", [2, 5], [2, 2]), ("3 om = pi", [4], [2]), ("om1 + om2 = pi", [5, 7], [2, 2]), ("om1 + om2 = pi and 3 om1 = pi", [4, 8], [2, 2]), ("same frequencies, multiplicities 2 (degree 4 occurs)", [2, 5], [1, 1])):
    A = np.array([1.]); ph = np.exp(2j*np.pi*rng.random(len(ks)))
    for k, m in zip(ks, mult): A = Po.polymul(A, Po.polypow([-2*np.cos(2*np.pi*k/N), 1], 2*m))
    out = []
    for t in (.1, .05, .025, .0125):
        a = sum(t*np.real(p*np.exp(2j*np.pi*k*j/N)) for k, p in zip(ks, ph)); x = gamma_per(a); h = 1e-30; out.append([np.imag(mean_H(x+1j*h*r, A))/h/t**4 for r in (np.ones(N), (-1.)**j)])
    print("%-50s derivative/t^4 for t = .1, .05, .025, .0125: r = 1: %s | r = (-1)^j: %s" % (name, " ".join("%10.3f" % o[0] for o in out), " ".join("%10.3f" % o[1] for o in out)))
th = 1.234; c = np.cos(th); x = rng.normal(size=40); P = lambda s: s*(np.roll(x, -1)-np.exp(-1j*s*th)*x)/(2j*np.sin(th)); b = B([P(1), P(-1)], [th, -th]); jj = np.arange(40); f = ((1+c)**2+(-1.)**jj*(1-c)**2)/(8*(1-c*c)**2)*(np.roll(x, -1)-c*x)**2; pn, qn = x[0::2]/2, x[1::2]
y = np.zeros(40); y[0::2] = 2*pn+(1+c*c)/(4*(1-c*c)**2)*(qn-2*c*pn)**2; y[1::2] = qn+c/(2*(1-c*c)**2)*(2*np.roll(pn, -1)-c*qn)**2
print("(7.1): |B(x) + formula| = %.1e ; Corollary 1.1: |x - B(x) - y| = %.1e" % (np.abs(b+f).max(), np.abs(x-b-y).max()))
