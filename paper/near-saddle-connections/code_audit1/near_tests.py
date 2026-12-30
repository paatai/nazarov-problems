# Curated by Paata Ivanisvili
# Tests for paper audit 1 of near-saddle-connections (evidence only).
# A: the bound (2.4).  B: the comparison lemma (Lemma 5.3) for an explicit descending arc q0 -> q1 -> q2 with a right angle at the inner saddle q1.
import numpy as np
from math import factorial, sqrt
from numpy.polynomial import polynomial as P
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
worst = 0
for j in range(26):
    for k in range(26):
        d = np.linspace(0, 16, 1601)
        s = sum((-d)**(j-m)*d**(k-m)/(factorial(m)*factorial(j-m)*factorial(k-m)) for m in range(min(j, k)+1))
        worst = max(worst, np.max(np.abs(s)*sqrt(factorial(j)*factorial(k))*np.exp(-d*d/4))/5**((j+k)/2)) if (j, k) != (0, 0) else max(worst, 1.)
print("A: max over j,k <= 25 and d of |E xi_j xi_k| e^{d^2/4} / 5^{(j+k)/2} = %.4f (should be <= 1)" % worst)
A, e, h = 1.5, .3, 1.
F0 = P.polyfromroots([A, -A, e+1j*h, e-1j*h, -e+1j*h, -e-1j*h])
def X(c):
    d = P.polyder(c); return lambda z: z-np.conj(P.polyval(z, d)/P.polyval(z, c))
def b(c, z):
    f, f1, f2 = P.polyval(z, c), P.polyval(z, P.polyder(c)), P.polyval(z, P.polyder(c, 2)); return (f2*f-f1*f1)/f**2
def newton(c, z):
    for _ in range(50):
        x, q = X(c)(z), b(c, z); dz = -(x+np.conj(q)*np.conj(x))/(1-abs(q)**2); z += dz
        if abs(dz) < 1e-15: break
    return z
u1 = lambda x: X(F0)(x+0j).real; u2 = lambda y: X(F0)(1j*y).imag
xs = np.linspace(.05, A-.02, 4000); ys = np.linspace(.05, 1.6, 4000)
r1 = [brentq(u1, p, q) for p, q in zip(xs, xs[1:]) if u1(p)*u1(q) < 0]; r2 = [brentq(u2, p, q) for p, q in zip(ys, ys[1:]) if u2(p)*u2(q) < 0]
print("B: critical points on the positive real axis", [(round(x, 4), round(1-abs(b(F0, x+0j))**2, 2)) for x in r1], "on the imaginary axis", [(round(y, 4), round(1-abs(b(F0, 1j*y))**2, 2)) for y in r2], "(second number < 0: saddle); at 0:", round(1-abs(b(F0, 0j))**2, 2))
phi = P.polymul(F0, [0, (1-1j)/sqrt(2)])                 # (phi/F0)' = (1-i)/sqrt2: Im(tau (phi/F0)') = 1/sqrt2 for tau = -1 (q0 -> q1) and for tau = i (q1 -> q2)
q0, q2, x0 = r1[0], 1j*r2[0], r1[0]-.25                    # Sigma_0 is on the line Re z = x0; walking to the west, right = north = +Im
rng = np.random.default_rng(1)
def follow(c, z, sgn, e0, stop):                          # separatrix of the saddle near z that starts in the direction close to e0; sgn = +1 descending, -1 ascending (followed upwards)
    s = newton(c, z); q = b(c, s); w = np.exp(-.5j*np.angle(q)); w = 1j*w if sgn > 0 else w
    if (np.conj(w)*e0).real < 0: w = -w
    z0 = s+1e-7*w; f = X(c); ev = [lambda t, y: y[0]-x0, lambda t, y: y[0]+.5]
    for g in ev: g.terminal = True
    r = solve_ivp(lambda t, y: (lambda u: [sgn*u.real, sgn*u.imag])(f(y[0]+1j*y[1])), (0, 80), [z0.real, z0.imag], rtol=1e-11, atol=1e-13, events=ev, method='DOP853')
    return r.y_events[0][0][1] if len(r.y_events[0]) else None
def s_of(c):                                              # signed distance x(F)-a(F) on Sigma_0 (positive = to the right), or None if there is no arc
    a = follow(c, q0, 1, -1., 0); x = follow(c, q2, -1, -1j, 0); return None if a is None or x is None else x-a
nrm = lambda g: np.max(np.abs(P.polyval(3*np.exp(2j*np.pi*np.arange(400)/400), g)))
fam = [(v, s_of(P.polyadd(F0, v*phi))) for v in (-1e-3, -1e-4, 1e-5, 1e-4, 1e-3, 1e-2)]
print("   F_v = F0+v phi: (v, x-a) =", [(v, None if s is None else float("%.3g" % s)) for v, s in fam])
low, n, none = np.inf, 0, 0
while n < 400:
    G = lambda: (lambda g: g/nrm(g))(rng.normal(size=8)+1j*rng.normal(size=8))
    v1, v = 10**rng.uniform(-5, -2), 10**rng.uniform(-5, -2)
    F = P.polyadd(P.polyadd(F0, v1*phi), rng.uniform(0, .02)*v1*nrm(phi)*G()); H = P.polyadd(P.polyadd(F, v*phi), .02*v*nrm(phi)*G())
    s, t = s_of(F), s_of(H)
    if s is None or t is None: none += 1; continue
    low = min(low, (t-s)/v); n += 1
print("   400 pairs F, F' = F+v phi+g with v > 0, |g| = 0.02 v |phi| (another %d without an arc): min of ((x'-a')-(x-a))/v = %.3f (Lemma 5.3: bounded below by c_1 > 0)" % (none, low))
