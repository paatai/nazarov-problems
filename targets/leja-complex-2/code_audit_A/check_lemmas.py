# Curated by Paata Ivanisvili
# Hostile audit of constructor_A.md (target leja-complex-2): independent checks of the elementary facts and of Lemma 7.  Evidence only.
# usage: python3 check_lemmas.py      (one process, about one minute)
import numpy as np
from scipy.optimize import brentq
rng = np.random.default_rng(20261222)
lam = brentq(lambda t: np.exp(np.exp(t))*(np.exp(t)-1)-1, .1, .5); el = np.exp(-lam)
print("lambda = %.10f, exp(-lambda) = %.6f (< 0.783)" % (lam, el))
def Phi(z, a, b):
    r = np.abs(z)
    with np.errstate(divide='ignore'): return (b*np.log(np.abs(z+a)/r)+a*np.log(np.abs(z-b)/r))/(a+b)
M = 2000000
a = 10.0**rng.uniform(-6, 6, M); b = np.ones(M); A = np.maximum(a, b); m = np.minimum(a, b)
# F1
x = np.where(rng.random(M) < .5, el*b*np.exp(np.abs(rng.normal(size=M))*rng.choice([1e-3, .1, 1, 5], M)), -el*a*np.exp(np.abs(rng.normal(size=M))*rng.choice([1e-3, .1, 1, 5], M)))
v = Phi(x+0j, a, b); print("F1  max Phi on the real line outside the gap: %.2e" % np.nanmax(v))
# F2
z = m*10.0**rng.uniform(-3, 12, M)*np.exp(1j*rng.uniform(0, np.pi, M)); print("F2  max Phi - log(1+2m/|z|) = %.2e" % np.nanmax(Phi(z, a, b)-np.log1p(2*m/np.abs(z))))
# F3: use the series to avoid cancellation
r = 8*A*np.exp(rng.exponential(size=M)*rng.choice([.01, 1, 3], M)); t = rng.uniform(0, np.pi, M); S = np.zeros(M)
for i in range(2, 40): S += ((-1)**(i+1)*b*(a/r)**i-a*(b/r)**i)/(i*(a+b))*np.cos(i*t)
q = a*b/r**2; print("F3  max Phi/(ab/|z|^2) = %.4f (<= 1);  max over t <= .73 or t >= pi-.73: %.4f (<= 0)" % ((S/q).max(), (S/q)[(t <= .73) | (t >= np.pi-.73)].max()))
# F4
a4 = 64*10.0**rng.uniform(0, 8, M); r = 8*np.exp(rng.uniform(0, 1, M)*np.log(a4/64)); z = r*np.exp(1j*rng.uniform(0, np.pi/3, M)); print("F4  max Phi for 8b <= |z| <= a/8, t <= pi/3: %.3e" % Phi(z, a4, 1.0).max())
# F5
z = 1+.2*np.sqrt(rng.random(M))*np.exp(2j*np.pi*rng.random(M)); print("F5  max Phi for |z-b| <= b/5: %.3e" % Phi(z, a, 1.0).max())
# F6
x = np.where(rng.random(M) < .5, el*np.exp(rng.exponential(size=M)*rng.choice([.05, 1, 4], M)), -el*a*np.exp(rng.exponential(size=M)*rng.choice([.05, 1, 4], M)))
s = np.minimum(np.minimum(np.abs(x), np.abs(x-1)), np.abs(x+a)); y = s*rng.uniform(0, .5, M); ok = s > 1e-9*np.abs(x)
print("F6  max Phi(x+iy)/(4 y^2/s^2): %.4f (<= 1)" % (Phi(x+1j*y, a, 1.0)[ok]/(4*y[ok]**2/s[ok]**2)).max())
# Lemma 8: the angles
t = rng.uniform(1e-6, np.pi/3, M); z = np.exp(1j*t); ang = lambda z, u, w: np.angle(z-w)-np.angle(z-u)
print("L8  min angle (R): %.3f, (S2): %.3f" % (ang(z, 1/8, 1.05).min(), ang(z, 1/8, 1.25*z.real).min()))
t = rng.uniform(np.pi/3, 2*np.pi/3, M); z = np.exp(1j*t); print("    min angle (U): %.3f, mirror %.3f" % (ang(z, 1/8, 1/2).min(), ang(z, -1/2, -1/8).min()))
t = rng.uniform(np.pi/3, np.pi-1e-6, M); z = np.exp(1j*t); print("    min angle (S3), (S4): %.3f    (all must exceed pi/100 = 0.0314)" % ang(z, -4, -1/8).min())
# Lemma 7: a maximal 1-separated-type set: hyperbolic grid with about one point per ball of radius 1, admissible points only, positive part of Phi summed; plus real points
def lemma7(a, b, off, scale=1.0):
    A = max(a, b); tot = 0.0; pos = 0.0
    for i in range(-60, 60):
        y = scale**0*np.exp(1.0*(i+off[0]))*A*1e-12**0
        if y > 1e5*A or y < 1e-7*min(a, b): continue
        w = y; X = 1e4*A
        n = int(min(2e6, 2*X/w)); 
        if n >= 2e6: X = n*w/2
        xs = (np.arange(n)-n/2+off[1])*w; z = xs+1j*y; r = np.abs(z); t = np.angle(z)
        ok = ((t <= np.pi/3) & (r > .9*b)) | ((t >= 2*np.pi/3) & (r > .9*a)) | ((t > np.pi/3) & (t < 2*np.pi/3) & (r > A))
        p = Phi(z[ok], a, b); tot += p.sum(); pos += p[p > 0].sum()
    return tot, pos
best = 0
for a in (1e-6, 1e-4, 1e-2, .1, .3, 1, 3, 10, 100, 511, 513, 1e4, 1e6):
    for _ in range(3):
        tt, pp = lemma7(a, 1.0, rng.random(2)); best = max(best, pp)
print("L7  hyperbolic grid (spacing 1), a/b from 1e-6 to 1e6: largest sum of the positive parts of Phi over admissible points: %.2f" % best)
