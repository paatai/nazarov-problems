# Curated by Paata Ivanisvili
"""Numerical check (no proof uses it) of steps (i), (ii) in the proof of the comparison lemma (Lemma 5.3).
For samples f (60 Taylor coefficients), saddles s in |z| < 2.2 and random polynomials phi:
 (i)  a(F) = point where the descending separatrix of s crosses the line through y0 orthogonal to X_F(y0);
      X ^ d/dv a(F + v phi) = int_{-inf}^0 e^{-2t} Im(X (phi/F)') dt   along the separatrix;
 (ii) the same for an ascending separatrix and z(F):  X ^ d/dv z = - int_0^inf e^{-2t} Im(X (phi/F)') dt.
The curves start at the distance 1e-6 from s; the missing part of the integral is added with its leading term.
Left sides by central differences with v = +-h, right sides by quadrature along the trajectory.  a ^ b = Im(conj(a) b)."""
import numpy as np
from numpy.polynomial import polynomial as P
from scipy.integrate import solve_ivp
from math import factorial
rng = np.random.default_rng(3); N = 60; fac = np.array([1/np.sqrt(float(factorial(k))) for k in range(N)])
def field(c):
    d = P.polyder(c); return lambda z: z-np.conj(P.polyval(z, d)/P.polyval(z, c))
def jac(c, z):
    f, f1, f2 = (P.polyval(z, P.polyder(c, k)) if k else P.polyval(z, c) for k in (0, 1, 2)); return (f2*f-f1*f1)/f**2      # b = (f'/f)'
def newton(c, z):
    for _ in range(60):
        X = field(c)(z); b = jac(c, z); D = 1-abs(b)**2; dz = -(X+np.conj(b)*np.conj(X))/D if abs(D) > 1e-9 else 0   # solve v - conj(b v) = -X
        z = z+dz
        if abs(dz) < 1e-15: break
    return z
def crossing(c, s, sgn, up, y0, n0, t1):
    """separatrix of the saddle s (up: ascending, followed backwards); returns its crossing with the line y0 + R i n0, times and points"""
    b = jac(c, s); e = np.exp(-0.5j*np.angle(b)); e = 1j*e if not up else e                 # v - conj(b v): e with b e^2 > 0 has eigenvalue 1-|b|
    X = field(c); d = -1 if up else 1; z0 = s+1e-6*sgn*e; g = lambda t, y: (lambda w: [d*w.real, d*w.imag])(X(y[0]+1j*y[1]))
    ev = lambda t, y: (np.conj(n0)*(y[0]+1j*y[1]-y0)).real if n0 is not None else 1.
    ev.terminal = True; ev.direction = 0
    return solve_ivp(g, (0, t1), [z0.real, z0.imag], rtol=1e-12, atol=1e-14, events=ev, dense_output=True, method='DOP853')
tests = 0; worst = {'(i)': 0., '(ii)': 0.}
while tests < 24:
    c = (rng.normal(size=N)+1j*rng.normal(size=N))/np.sqrt(2)*fac
    for z in rng.uniform(-2, 2, 12)+1j*rng.uniform(-2, 2, 12):
        s = newton(c, z)
        if not np.isfinite(s) or abs(s) > 2.2 or abs(field(c)(s)) > 1e-12 or abs(jac(c, s)) < 1.05: continue
        phi = np.zeros(N, complex); phi[:7] = rng.normal(size=7)+1j*rng.normal(size=7)
        for up in (False, True):
            sg = rng.choice([-1, 1]); sol = crossing(c, s, sg, up, None, None, 60.); r = abs(sol.y[0]+1j*sol.y[1]-s); i = np.argmax(r > .25)
            if r.max() < .25: continue
            y0 = sol.y[0][i]+1j*sol.y[1][i]; X0 = field(c)(y0); n0 = X0/abs(X0)
            if abs(X0) < .05 or min(abs(P.polyval(sol.y[0][:i+1]+1j*sol.y[1][:i+1], c))) < 1e-3: continue
            h = 1e-5; pt = []
            for v in (h, -h):
                cv = c+v*phi; q = crossing(cv, newton(cv, s), sg, up, y0, n0, 60.); pt.append(q.y_events[0][0][0]+1j*q.y_events[0][0][1])
            lhs = (np.conj(X0)*(pt[0]-pt[1])/(2*h)).imag; t = np.linspace(0, sol.t[i], 40001); w = sol.sol(t); w = w[0]+1j*w[1]; X = field(c)(w)
            f = P.polyval(w, c); f1 = P.polyval(w, P.polyder(c)); dq = (P.polyval(w, P.polyder(phi))*f-P.polyval(w, phi)*f1)/f**2; tau = (sol.t[i]-t) if up else (t-sol.t[i])     # flow time, 0 at y0
            g0 = np.exp(-2*tau[0])*(X[0]*dq[0]).imag; mu = abs(jac(c, s))-1               # part of the curve closer than 1e-6 to s: the integrand is ~ e^{mu t} or e^{-(2+mu)t}
            I = np.trapezoid(np.exp(-2*tau)*(X*dq).imag, t)+g0/((2+mu) if up else mu); rhs = -I if up else I; k = '(ii)' if up else '(i)'; worst[k] = max(worst[k], abs(lhs-rhs)/(abs(lhs)+1e-3)); tests += 1
print("comparison of finite differences with the integrals in %d cases: largest relative error (i) %.1e, (ii) %.1e" % (tests, worst['(i)'], worst['(ii)']))
