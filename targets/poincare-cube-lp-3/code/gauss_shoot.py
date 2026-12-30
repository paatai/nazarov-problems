# Curated by Paata Ivanisvili
# Odd extremal of the one-dimensional Gaussian problem  min int|phi'|^p dgamma / int|phi|^p dgamma  (phi odd).
# Euler-Lagrange equation, with u = |phi'|^{p-2} phi' and q = p/(p-1):
#     phi' = |u|^{q-2} u,    u' = x u - lam |phi|^{p-2} phi,    phi(0) = 0, u(0) = 1.
# For lam below the eigenvalue u blows up like exp(x^2/2) with u > 0; above it u changes sign.  Bisection on lam.
# Floating point; evidence only.
import sys, numpy as np
from scipy.integrate import solve_ivp
from scipy.special import gamma as Gam

def rhs(x, y, p, q, lam):
    ph, u = y
    return [np.sign(u)*abs(u)**(q-1), x*u - lam*np.sign(ph)*abs(ph)**(p-1)]

def fate(p, lam, L=9.0):
    q = p/(p-1)
    ev_neg = lambda x, y, *a: y[1]; ev_neg.terminal = True; ev_neg.direction = -1
    ev_big = lambda x, y, *a: y[1] - 1e6; ev_big.terminal = True
    s = solve_ivp(rhs, (0, L), [0.0, 1.0], args=(p, q, lam), rtol=1e-12, atol=1e-14, events=[ev_neg, ev_big], method='DOP853')
    if s.t_events[0].size: return -1, s          # u crossed 0: lam too large
    if s.t_events[1].size: return +1, s          # u blew up: lam too small
    return 0, s

def eigen(p, lo=0.3, hi=1.5, it=60):
    for _ in range(it):
        mid = (lo+hi)/2
        f, _s = fate(p, mid)
        if f > 0: lo = mid
        elif f < 0: hi = mid
        else: break
    return (lo+hi)/2

def ratio_check(p, lam, L=7.0):
    # Rayleigh quotient of the computed solution, integrated up to the point where it is still reliable
    q = p/(p-1)
    s = solve_ivp(rhs, (0, L), [0.0, 1.0], args=(p, q, lam), rtol=1e-12, atol=1e-14, dense_output=True, method='DOP853')
    x = np.linspace(0, s.t[-1], 200001); ph, u = s.sol(x)
    w = np.exp(-x**2/2)/np.sqrt(2*np.pi)
    num = np.trapezoid(np.abs(u)**q*w, x); den = np.trapezoid(np.abs(ph)**p*w, x)
    return num/den, s.t[-1]

if __name__ == '__main__':
    ps = [float(a) for a in sys.argv[1:]] or [1.05, 1.1, 1.11, 1.115, 1.1156, 1.12, 1.15, 1.3, 1.5, 1.9]
    for p in ps:
        lam = eigen(p)
        r, Lr = ratio_check(p, lam)
        print('p=%.5f  eigenvalue lam=%.10f  Rayleigh quotient of the solution on [0,%.1f]: %.8f   1/E|Z|^p=%.6f' %
              (p, lam, Lr, r, np.sqrt(np.pi)/(2**(p/2)*Gam((p+1)/2))))
