# Curated by Paata Ivanisvili
# N104 paper H, audit 2. Proposition 1.4: from which N on is (1.2) false for caps in Gamma_eps x R^m, N=n+m?
# Tubes around the chord e_1+u e_2, |u|<a: density psi(u)=(1+u^2)^(d/2)(1+beta u/(N-1))^(N-1), Q(s)=int_{-a}^s psi.
# (1.2) for caps of all these tubes is equivalent to log-concavity of Q; test: sup over beta, s of Q psi'/psi^2 - 1 > 0.
import numpy as np
from mpmath import mp, mpf, quad, exp, log, log1p
TOL = 1e-6    # above the quadrature error of the trapezoidal rule, see the control line
def excess(d, eps, N, a):
    u = np.linspace(-a, a, 6001); du = u[1]-u[0]; best = -9.
    for b in np.geomspace(.2/a, min(60., .999*(N-1))/a, 160):      # rho>0 on |u|<=a needs beta a < N-1
        f = d/2*np.log1p(u*u)+(N-1)*np.log1p(b*u/(N-1)); g = np.exp(f-f[-1])
        Q = np.concatenate([[0], np.cumsum((g[1:]+g[:-1])/2)])*du; fp = d*u/(1+u*u)+b/(1+b*u/(N-1))
        best = max(best, (Q[600:]*fp[600:]/g[600:]).max()-1)
    return best
print("control: d=0 (log-concave), largest excess over N=3,30,3000:", max(excess(0., .1, N, .1) for N in (3, 30, 3000)))
print("   d     eps     N* (first N with a violation)   N* eps^2    c_d        C_d log^2(1/eps)")
for d in (.5, 1., 2., 5.):
    for eps in (.2, .1, .05):
        a = np.tan(eps)*.999; lo, hi = 2, 4
        while excess(d, eps, hi, a) <= TOL and hi < 10**9: hi *= 2
        lo = hi//2
        while hi-lo > max(1, lo//100):
            m = (lo+hi)//2
            if excess(d, eps, m, a) > TOL: hi = m
            else: lo = m
        print(f"{d:5.1f} {eps:6.2f}  {hi:12d} {'':20s} {hi*eps**2:8.2f}   {(250*(1+d))**-2:.1e}   {(1+256/d)*np.log(1/eps)**2:10.1f}")
# the choice of the paper: beta=8 lam/eps, a=eps/2, N=ceil(C_d eps^-2 lam^2); value beta Q(0)-1 with 40 digits, and the failure of (viol) for some eta<T
mp.dps = 40
print("   d     eps          N        beta*Q(0)-1      a violated triple: log Q(z)-delta log Q(eta)-(1-delta) log Q(T), delta=1/2")
for d in (.5, 2., 5.):
    for eps in (.1, .02, .004):
        lam = log(1/mpf(eps)); N = int(mp.ceil((1+256/mpf(d))*lam**2/mpf(eps)**2)); b = 8*lam/eps; a = mpf(eps)/2
        psi = lambda u: exp(mpf(d)/2*log1p(u*u)+(N-1)*log1p(b*u/(N-1)))
        Q = lambda s: quad(psi, [-a+(s+a)*mpf(k)/12 for k in range(13)])
        q0 = Q(mpf(0)); h = a/50; v = log(q0)-(log(Q(-h))+log(Q(h)))/2
        print(f"{d:5.1f} {eps:7.3f} {N:10d}   {mp.nstr(b*q0-1, 6):>14}   {mp.nstr(v, 6):>14}  violated: {v < 0}")
