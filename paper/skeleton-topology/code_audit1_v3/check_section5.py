"""Audit 1 of version 3: checks of Section 5 (Propositions 5.4 and 5.5, Remark 5.7), floating point, evidence only."""
import numpy as np
from math import sqrt, exp, pi, log, tan
from scipy.integrate import solve_ivp

# Proposition 5.4 -----------------------------------------------------------------------------------------------
def poly54(n):
    R = sqrt(n+.5); rho = R-.5; N = n+1; j = np.arange(1, n+1); zj = -rho*np.exp(2j*pi*j/N)
    return R, rho, N, zj
def gradU(z, R, zj):                                  # conj(g'/g) - z
    L = 1/(z-R)+np.sum(1/(z-zj))-np.sum(np.conj(zj)/(R*R-np.conj(zj)*z))
    return np.conj(L)-z
print("Proposition 5.4")
for n in (3, 10, 50, 200, 1000, 1100, 3000):
    R, rho, N, zj = poly54(n); q = (rho/R)**N; kap = 2*N*N*q/(1-q)**2
    t = np.linspace(1e-6, pi-1e-6, 200001)
    up = -.5*np.tan(t/2)+2*N*q*np.sin(N*t)/(1+q*q-2*q*np.cos(N*t))-2*R*rho*np.sin(t)/(R*R+rho*rho-2*R*rho*np.cos(t))
    th = np.array([.1, 1.0, 2.5]); rad = max(abs((gradU(-R*np.exp(1j*a), R, zj)*np.conj(-np.exp(1j*a))).real) for a in th)
    tang = max(abs((gradU(-R*np.exp(1j*a), R, zj)*np.conj(-1j*np.exp(1j*a))).real*R-np.interp(a, t, up)) for a in th)
    h = 1e-5; s = -R+0j; H = np.array([[(gradU(s+h*d, R, zj)-gradU(s-h*d, R, zj))/(2*h)] for d in (1, 1j)])[:, 0]
    print(" n=%5d: kappa_n = %.2e, max u' on (0,pi) = %+.3e, radial derivative %.1e, tangential minus u' %.1e;"
          " Hess at -R: U_xx = %+.4f, U_yy = %+.4f (u''(0)/R^2 = %+.4f), U_xy = %.1e" % (
          n, kap, up.max(), rad, tang, H[0].real, H[1].imag, (-.25+kap-8*R*rho)/R**2, H[0].imag))

# Proposition 5.5 -----------------------------------------------------------------------------------------------
print("Proposition 5.5")
def lk(x, y, d):
    P = (2-x*x+y*y)**2+4*x*x*y*y
    return 2*(2-x*x-y*y)/P+1-d-.75*x*x+2.25*y*y, 2*(2+x*x+y*y)/P-1-d+.75*y*y-2.25*x*x
def G(z, d):                                          # conj(g'/g) - z for g = (2-z^2) exp(d z^2/2 + 3 z^4/16)
    return np.conj(-2*z/(2-z*z)+d*z+.75*z**3)-z
rng = np.random.default_rng(1); e = 0
for _ in range(2000):
    x, y, d = rng.uniform(-1.3, 1.3), rng.uniform(-1.3, 1.3), rng.uniform(0, .25); l, k = lk(x, y, d); v = G(x+1j*y, d)
    e = max(e, abs(v-(-x*l+1j*y*k))/(1+abs(v)))
print(" U_x = -x l, U_y = y k: max error %.1e" % e)
bad = 0
for _ in range(200000):
    x, y = rng.uniform(-2, 2), rng.uniform(-1.42, 1.42)
    if x*x+2*y*y <= 4: bad = min(bad, lk(x, y, .1)[1]-(lk(0, y, .1)[1]-2.25*x*x))
print(" (5.1): min of the difference of the two sides over random points with x^2+2y^2 <= 4: %.1e (>= 0)" % bad)
xs = np.linspace(-1.414, 1.414, 100001); print(" min l(x,0) + delta = %.4f (sqrt 6 - 1/2 = %.4f)" % (lk(xs, 0*xs, 0)[0].min(), sqrt(6)-.5))
for d in (.1, .01, .001):
    lo, hi = 1e-9, 2*sqrt(d)
    for _ in range(200):
        m = (lo+hi)/2
        if lk(0, m, d)[1] < 0: lo = m
        else: hi = m
    yd = lo; f = lambda t, u: [-G(u[0]+1j*u[1], d).real, -G(u[0]+1j*u[1], d).imag]
    ev = lambda t, u: abs(u[0]+1j*u[1]-sqrt(2))-.05
    ev.terminal = True
    sol = solve_ivp(f, [0, 400], [1e-7, yd], events=ev, rtol=1e-10, atol=1e-13)
    print(" delta = %-6s y_delta = %.6f <= 2 sqrt(delta) = %.6f; separatrix ends at %s, max y = %.5f <= e^(9/4) y_delta = %.5f, min y = %.2e" % (
        d, yd, 2*sqrt(d), np.round(sol.y[:, -1], 4), sol.y[1].max(), exp(2.25)*yd, sol.y[1].min()))
