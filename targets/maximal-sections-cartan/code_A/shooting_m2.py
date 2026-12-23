# Curated by Paata Ivanisvili
# Independent numerical confirmation of Theorem 1 for m = 2 (not used in the proof): the equation V_phi = v in R^8 as an ordinary differential equation
#   t'' = 8t + (15p-6t') c/s,   5 c^2 (p'+t)^2 = N := (18-c^2)v - 30 c p (s t + c t') - 10 c s t t' + (10c^2-4) t'^2 + (20c^2-14) t^2,  c = cos 3x, s = sin 3x, 0 <= x <= pi/6.
# Solutions regular at x = 0 (p = t' = 0) form a one-parameter family, parameter t(0); v = 1, p'+t > 0 at x = 0 (the other sign: (t,p) -> -(t,p)).
# A C^{1,1} solution needs: N = 0 only to second order in the interior, t(pi/6) = 0 and t'(pi/6)^2 = 9/2.
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
W = np.pi/6
def N(x, Y):
    t, b, p = Y; s, c = np.sin(3*x), np.cos(3*x)
    return (18-c*c)-30*c*p*(s*t+c*b)-10*c*s*t*b+(10*c*c-4)*b*b+(20*c*c-14)*t*t
def rhs(x, Y):
    t, b, p = Y; s, c = np.sin(3*x), np.cos(3*x)
    return [b, 8*t+(15*p-6*b)*c/s, -t+np.sqrt(max(N(x, Y), 0)/5)/c]
def run(tc, x0=1e-3):
    pc = np.sqrt((17+6*tc*tc)/5)-tc; t2 = (8*tc+5*pc)/6
    ev = lambda x, Y: N(x, Y)-1e-10*(1+tc*tc)
    ev.terminal = True; ev.direction = -1
    return solve_ivp(rhs, [x0, W-1e-7], [tc+t2*x0**2, 2*t2*x0, pc*x0], rtol=1e-11, atol=1e-13, method='DOP853', events=ev, dense_output=True)
def slope(sol):                                   # dN/dx where the solution reaches N = 0
    x = sol.t[-1]; e = 1e-5; return (N(x, sol.sol(x))-N(x-e, sol.sol(x-e)))/e
lo = brentq(lambda a: (W-run(a).t[-1])-1e-4, -1.6, -1.3); hi = brentq(lambda a: (W-run(a).t[-1])-1e-4, 0.05, 0.2)
print('solutions reach x = pi/6 for t(0) in about [%.4f, %.4f]' % (lo, hi))
g = np.linspace(lo+1e-3, hi-1e-3, 60); T = np.array([run(a).y[0, -1] for a in g]); print('t(pi/6) increasing in t(0) on this interval:', bool(np.all(np.diff(T) > 0)), ' from %.3f to %.3f' % (T[0], T[-1]))
a0 = brentq(lambda a: run(a).y[0, -1], lo+1e-3, hi-1e-3, xtol=1e-12); Y = run(a0).y[:, -1]
print('t(pi/6) = 0 for t(0) = %.6f; there t\'(pi/6)^2 = %.6f (needed: 4.5), N(pi/6) = %.4f (needed: 0)' % (a0, Y[1]**2, N(W, Y)))
sl = [slope(run(a))/(1+a*a) for a in np.concatenate([lo-np.logspace(-2, 3, 60), hi+np.logspace(-2, 3, 60)])]
print('outside this interval N vanishes at an interior point, with N\'/(1+t(0)^2) in [%.3f, %.3f] (so p\' has a square root singularity there)' % (min(sl), max(sl)))
