# Closed-form checks of constants printed in the paper (no Monte Carlo).
import math
import numpy as np
from mpmath import mp, mpf, gamma, pi, quad, exp, log, inf, factorial, rf, binomial, psi, loggamma
mp.dps = 30
kap = lambda d: pi**(mpf(d)/2)/gamma(1+mpf(d)/2)
lam = lambda n, z: pi**(mpf(n)/2-z)*gamma(mpf(z)/2)/gamma((n-mpf(z))/2)

print("(a) k kappa_k lambda_n(k) = (n-k) kappa_{n-k}; C_{n,k}; lambda_n(k) lambda_n(n-k) = 1")
err = 0
for n in range(2, 13):
    for k in range(1, n):
        err = max(err, abs(k*kap(k)*lam(n, k)/((n-k)*kap(n-k))-1), abs(lam(n, k)*lam(n, n-k)-1))
        r = (kap(n-k)/kap(k))**(mpf(1)/k)              # radius of I_k B_2^n
        err = max(err, abs((kap(n)*r**n)**k/(kap(n)**(2*k-n)*kap(n-k)**n*kap(k)**(-n)*kap(n)**(n-k))-1))
print("   max relative error", mp.nstr(err, 3))

print("(b) formulas of Remark 1.1(i) on the unit ball: k=2 and k=3")
for n in (4, 5, 6, 7):
    A = lambda t: kap(n-1)*(1-t*t)**(mpf(n-1)/2) if t < 1 else mpf(0)
    I2 = quad(lambda t: (A(0)-A(t))/t**2, [0, 0.5, 1]) + A(0)     # tail int_1^infty A(0)/t^2 = A(0)
    lhs2 = I2/pi**2; rhs2 = kap(n-2)/kap(2)
    lhs3 = -3/(8*pi**2)*(-(n-1)*kap(n-1)); rhs3 = kap(n-3)/kap(3)
    print("   n=%d  k=2: %s %s   k=3: %s %s" % (n, mp.nstr(lhs2, 12), mp.nstr(rhs2, 12), mp.nstr(lhs3, 12), mp.nstr(rhs3, 12)))

print("(c) the constant 1.12 for (n,k)=(5,2) from (5.5) and Lemma 2.6")
def interp(n, k):
    x = mpf(n)/k; m = 2*int(mp.floor(x/2)); s0 = mpf(n)/m; s1 = mpf(n)/(m+2); t = (s0-k)/(s0-s1)
    return lam(n, s0)**(1-t)*lam(n, s1)**t/lam(n, k), m, s0, s1, t
L, m, s0, s1, t = interp(5, 2)
print("   m, s0, s1, t =", m, s0, s1, mp.nstr(t, 6), " Lambda <=", mp.nstr(L, 8), " volume ratio <=", mp.nstr(L**(mpf(5)/2), 8))
L, *_ = interp(8, 3); print("   (8,3): volume ratio <=", mp.nstr(L**(mpf(8)/3), 8))

print("(d) Lemma 5.1 and Lemma 5.2: worst values over 1 <= k < n/2")
def loglam(n, z): return (n/2-z)*math.log(math.pi)+math.lgamma(z/2)-math.lgamma((n-z)/2)
def logkap(n): return n/2*math.log(math.pi)-math.lgamma(n/2+1)
for n in (3, 5, 10, 31, 100, 1001, 10000):
    w1 = 0; w2 = -9; w3 = 0
    for k in range(1, (n-1)//2+1):
        x = n/k; mm = 2*int(math.floor(x/2+1e-12)); a = n/mm; b = n/(mm+2); tt = (a-k)/(a-b)
        l1 = (1-tt)*loglam(n, a)+tt*loglam(n, b)-loglam(n, k)
        w1 = max(w1, l1/(3*k**3/n**2))
        y = k/n; aa = n/2*(y*math.log(y)-(1-y)*math.log(1-y))
        l2 = math.log(8*n)+(1-2*y)*logkap(n)+aa-loglam(n, k)
        w2 = max(w2, l2/math.log(n)); w3 = max(w3, min(l1, l2)/k/((math.log(n)/n)**(2/3)))
    print("   n=%6d  max log(interp)/(3k^3/n^2) = %.4f   max log(8n...)/log n = %.3f   max min(.,.)/k/(log n/n)^(2/3) = %.4f" % (n, w1, w2, w3))

print("(e) Lemma 5.2: 4 e^{1/8} sqrt 2 =", 4*math.exp(1/8)*math.sqrt(2), "<= 8")
print("(f) multipliers of T_k from Gaussian integrals: mu_j = lambda_n(k) (-1)^j (k/2)_j/((n-k)/2)_j against the printed formula")
e = 0
for n in (3, 4, 5, 8):
    for k in (mpf(1)/2, 1, 2, mpf(5)/2):
        if k < n:
            for j in range(0, 7):
                p = (-1)**j*pi**(mpf(n)/2-k)*gamma(j+mpf(k)/2)/gamma(j+(n-mpf(k))/2)
                e = max(e, abs(p/(lam(n, k)*(-1)**j*rf(mpf(k)/2, j)/rf((n-mpf(k))/2, j))-1))
print("   max relative error", mp.nstr(e, 3))
