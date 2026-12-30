# Curated by Paata Ivanisvili
# Test of (H7): 4 int e^{-2r} Im(X conj(b)(h''+F'A)) dr = 4 int w (c_I|V|^2 - Im(V' conj V)) dr + 4 e^{-2r2} Im(conj(b) h' + F conj(b) A)(r2),
# for h' = exp(k1 z)+lam exp(k2 z), V(r2) = 0, start at r = 0 with A = b = V = 0 (random trajectories, random complex k1, k2).
import numpy as np
from numpy.polynomial import polynomial as P
from scipy.integrate import solve_ivp
from math import factorial
rng = np.random.default_rng(11); N = 40; fac = np.array([1/np.sqrt(float(factorial(k))) for k in range(N)]); shown = 0
while shown < 6:
    co = (rng.normal(size=N)+1j*rng.normal(size=N))/2**.5*fac; d = [co]
    for k in range(3): d.append(P.polyder(d[-1]))
    v = lambda z, k: P.polyval(z, d[k])
    def XF(z):
        f, f1, f2, f3 = (v(z, k) for k in range(4)); l = f1/f; return z-np.conj(l), f2/f-l*l, f3/f-3*f1*f2/f**2+2*l**3
    z0 = rng.uniform(-1, 1)+1j*rng.uniform(-1, 1); R = 1.3
    s = solve_ivp(lambda r, y: (lambda X: [X.real, X.imag])(XF(y[0]+1j*y[1])[0]), (0, R), [z0.real, z0.imag], rtol=1e-11, atol=1e-13)
    if s.status != 0 or abs(XF(s.y[0]+1j*s.y[1])[0]).max() > 6: continue
    k1, k2 = (3*(rng.normal()+1j*rng.normal()) for _ in range(2))
    def rhs(t, y, lam):
        z, A, b, V, V1, V2 = (y[2*i]+1j*y[2*i+1] for i in range(6)); X, F, Fp = XF(z); e1, e2 = np.exp(k1*(z-z0)), np.exp(k2*(z-z0)); hp, hpp = e1+lam*e2, k1*e1+lam*k2*e2
        dV = np.exp(-2*t)*hp*X; w = np.exp(2*t)/abs(X)**2; cI = (np.conj(F*X)/X).imag
        o = [X, A-np.conj(F)*b, b-F*A-hp, dV, np.exp(-2*t)*e1*X, np.exp(-2*t)*e2*X]
        return [u for q in o for u in (q.real, q.imag)]+[4*np.exp(-2*t)*(X*np.conj(b)*(hpp+Fp*A)).imag, 4*w*(cI*abs(V)**2-(dV*np.conj(V)).imag)]
    y0 = [z0.real, z0.imag]+[0]*12; kw = dict(rtol=1e-10, atol=1e-13, method='DOP853')
    y = solve_ivp(rhs, (0, R), y0, args=(0,), **kw).y[:, -1]; lam = -(y[8]+1j*y[9])/(y[10]+1j*y[11])
    y = solve_ivp(rhs, (0, R), y0, args=(lam,), **kw).y[:, -1]; z, A, b, V = (y[2*i]+1j*y[2*i+1] for i in range(4)); F = XF(z)[1]; hp = np.exp(k1*(z-z0))+lam*np.exp(k2*(z-z0))
    bd = 4*np.exp(-2*R)*(np.conj(b)*hp+F*np.conj(b)*A).imag
    print("|V(r2)| = %.1e   (E2) = %+.8f   (H7)+boundary = %+.8f" % (abs(V), y[12], y[13]+bd)); shown += 1
