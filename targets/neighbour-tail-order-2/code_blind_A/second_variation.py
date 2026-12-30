# Curated by Paata Ivanisvili
# Test of (E3): 4 int e^{-2r} Im(X conj(b)(h''+F'A)) dr  against  -4 int e^{-2r} |h'|^2 / Im(n zeta X) dr  for h' = exp(n zeta (z-z*)), z* = extreme point of a trajectory.
import numpy as np
from numpy.polynomial import polynomial as P
from scipy.integrate import solve_ivp
from math import factorial
rng = np.random.default_rng(5); N = 40; fac = np.array([1/np.sqrt(float(factorial(k))) for k in range(N)]); shown = 0
while shown < 7:
    c = (rng.normal(size=N)+1j*rng.normal(size=N))/2**.5*fac; d = [c]
    for k in range(3): d.append(P.polyder(d[-1]))
    v = lambda z, k: P.polyval(z, d[k])
    def XF(z):
        f, f1, f2, f3 = (v(z, k) for k in range(4)); l = f1/f; F = f2/f-l*l; Fp = f3/f-3*f1*f2/f**2+2*l**3; return z-np.conj(l), F, Fp
    z0 = rng.uniform(-1, 1)+1j*rng.uniform(-1, 1)
    s = solve_ivp(lambda r, y: (lambda X: [X.real, X.imag])(XF(y[0]+1j*y[1])[0]), (0, 1.2), [z0.real, z0.imag], rtol=1e-10, atol=1e-12, dense_output=True)
    if s.status != 0: continue
    r = np.linspace(0, 1.2, 1201); g = s.sol(r); g = g[0]+1j*g[1]; X, F, Fp = XF(g)
    if np.abs(X).min() < .15 or np.abs(F).max() > 8 or np.abs(X).max() > 6: continue
    ph = np.unwrap(np.angle(X))
    if abs(ph[-1]-ph[0]) < .7: continue
    m = np.argmin(abs(ph-(ph[0]+ph[-1])/2)); sg = np.sign(ph[-1]-ph[0])                  # turning left (sg = 1): the curve is extreme in the direction -i X
    out = -1j*sg*X[m]/abs(X[m]); ze = np.conj(out); zs = g[m]                               # Re(ze z) is maximal at g[m]
    if (np.real(ze*(g-zs))).max() > 1e-9 or max(np.real(ze*(g[0]-zs)), np.real(ze*(g[-1]-zs))) > -.05: continue
    res = []
    for n in (100, 200, 400, 800):
        def rhs(t, y):
            z = s.sol(t); z = z[0]+1j*z[1]; x, f, fp = XF(z); A, b = y[0]+1j*y[1], y[2]+1j*y[3]; hp = np.exp(n*ze*(z-zs)); dA = A-np.conj(f)*b; db = b-f*A-hp
            q = 4*np.exp(-2*t)*(x*np.conj(b)*(n*ze*hp+fp*A)).imag; e = -4*np.exp(-2*t)*abs(hp)**2/(n*ze*x).imag if abs(hp) > 1e-7 else 0.
            return [dA.real, dA.imag, db.real, db.imag, q, e]
        w = solve_ivp(rhs, (0, 1.2), [0]*6, rtol=1e-9, atol=1e-13, max_step=.3/n**.5, method='DOP853').y[:, -1]; res.append(w[4]/w[5])
    print("turn %+.2f  ratio (E2)/(E3) for n = 100, 200, 400, 800:" % (ph[-1]-ph[0]), " ".join("%.3f" % q for q in res)); shown += 1
