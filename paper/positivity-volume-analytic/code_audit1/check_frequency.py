"""Lemma 3.1 on exact separated solutions: b_r = beta(r)^2 (round metric), beta = sin(kr)/(kr) or sinh(kr)/(kr)
(constant curvature +-k^2, normal coordinates).  w = R(r) Y_m(theta), N = r R'/R solves the Riccati equation
N_t = -N^2 - (n-2+(log rho)_t) N + m(m+n-2)/beta^2,  t = log r,  rho = beta^(n-1).
Prints inf over (0,4] of (log N)_t/(k^2 r) for degrees m = 1..10^4: it must stay bounded below uniformly in m."""
import numpy as np
from scipy.integrate import solve_ivp
for n in (3, 5):
    for sign in (1, -1):
        for k in (0.02, 0.05):
            row = []
            for m in (1, 3, 10, 100, 1000, 10000):
                lb = (lambda x: np.log(np.sinc(x/np.pi))) if sign > 0 else (lambda x: np.log(np.sinh(x)/x))
                lr = (lambda x: (n-1)*(x/np.tan(x)-1)) if sign > 0 else (lambda x: (n-1)*(x/np.tanh(x)-1))
                # N = m e^p;  p_t = m(e^{-p}/beta^2 - e^p) + (n-2)(e^{-p}/beta^2 - 1) - (log rho)_t
                f = lambda t, p: (lambda q: m*(np.expm1(-p-2*q)-np.expm1(p))+(n-2)*np.expm1(-p-2*q)-lr(k*np.exp(t)))(lb(k*np.exp(t)))
                T = np.linspace(np.log(1e-2), np.log(4), 300)
                s = solve_ivp(f, (T[0], T[-1]), [0.0], method='Radau', t_eval=T, rtol=1e-11, atol=1e-16)
                p = s.y[0]
                g = np.gradient(p, T, edge_order=2)
                sel = T > np.log(.05)
                row.append(round(float((g/(k**2*np.exp(T)))[sel].min()), 3))
            print('n=%d curvature %s k=%.2f  inf (log N)_t/(k^2 r) for m=1,3,10,1e2,1e3,1e4:' % (n, '+' if sign > 0 else '-', k), row)
