"""Curated by Paata Ivanisvili
(a) the contour identity of (2c) with its signs, for two entire functions; (b) the bound of the multiplier;
(c) many small pieces in both sets: growth rate against |S||T|/2 - .005(f+f')."""
from mpmath import mp, mpf, mpc, quad, exp, pi, sin, cos, linspace
import numpy as np, time
mp.dps = 20
t, q, b, xi0 = mpf(3), mpf('.3'), mpf('.4'), mpf('.7')
A_, h1, w = q*q/b, b/q, 2*b/q
E = lambda z: exp(-2j*pi*mpf('.7')*t*z)+mpf('.3')*exp(-2j*pi*mpf('1.1')*t*z)
D = lambda z: 2*exp(2j*pi*mpf('.65')*t*z)-mpf('.2')*exp(2j*pi*mpf('.9')*t*z)
k = lambda z: exp(-pi*t*A_*(z-xi0)**2)
d = lambda z: 1/(z-xi0)
# int G/(x-xi0+i0) over [xi0-w,xi0+w] = -i pi G(xi0) + p.v.
G = lambda x: (E(x)+D(x))*k(x)
pv = quad(lambda s: (G(xi0+s)-G(xi0-s))/s, linspace(0, w, 9))
I0 = pv-1j*pi*G(xi0)
def seg(f, z0, z1):
    return quad(lambda s: f(z0+(z1-z0)*s)*(z1-z0), linspace(0, 1, 9))
f1 = lambda z: E(z)*k(z)*d(z)/(2j*pi)
f2 = lambda z: D(z)*k(z)*d(z)/(2j*pi)
# Q_-: counterclockwise: left side down, bottom to the right, right side up
Rm = seg(f1, xi0-w, xi0-w-1j*h1)+seg(f1, xi0-w-1j*h1, xi0+w-1j*h1)+seg(f1, xi0+w-1j*h1, xi0+w)
# Q_+: counterclockwise: right side up, top to the left, left side down
Rp = seg(f2, xi0+w, xi0+w+1j*h1)+seg(f2, xi0+w+1j*h1, xi0-w+1j*h1)+seg(f2, xi0-w+1j*h1, xi0-w)
print('(a) E(xi0) =', mp.nstr(E(xi0), 12), ' right side =', mp.nstr(-I0/(2j*pi)+Rm-Rp, 12))
# (b) multiplier: -i pi (Gauss mean) - i int_{|x|<=w} e^{-pi t A x^2} sin(2 pi x xi)/x
best = 0
for ta in [0, 1, 30]:
    for xi in np.linspace(0, 6, 61):
        v = np.pi+2*np.trapezoid(np.exp(-np.pi*ta*np.linspace(1e-9, 1, 20001)**2)*np.sin(2*np.pi*xi*np.linspace(1e-9, 1, 20001))/np.linspace(1e-9, 1, 20001), np.linspace(1e-9, 1, 20001))
        best = max(best, v)
print('(b) largest value of the multiplier (w = 1): %.3f; bound pi+2Si(pi) = 6.846' % best)
from step2_rates import A as mk, loginvdelta
rng = np.random.default_rng(11)
t1, t2 = 8, 16
K = (-0.5, 0.5)
r0 = (loginvdelta(mk(K), mk(K), t2, 60)-loginvdelta(mk(K), mk(K), t1, 60))/(2*np.pi*(t2-t1))
t0 = time.time(); w0 = -9
for trial in range(10):
    sets = []
    for _ in range(2):
        n = int(rng.integers(3, 7)); tot = rng.uniform(.03, .12)
        L = rng.dirichlet(np.ones(n))*tot
        pos = []
        while len(pos) < n:
            i = len(pos); side = rng.choice([-1, 1]); dist = np.exp(rng.uniform(np.log(.02), np.log(2)))
            a = .5+dist; iv = (a, a+L[i]) if side > 0 else (-a-L[i], -a)
            if all(iv[1] < p[0]-.003 or iv[0] > p[1]+.003 for p in pos): pos.append(iv)
        sets.append(sorted([K]+[(round(a, 6), round(b_, 6)) for a, b_ in pos]))
    S, T = sets
    f = sum(b_-a for a, b_ in S)-1; fp = sum(b_-a for a, b_ in T)-1
    r = (loginvdelta(mk(*S), mk(*T), t2, 60)-loginvdelta(mk(*S), mk(*T), t1, 60))/(2*np.pi*(t2-t1))
    margin = (1+f)*(1+fp)/2-.005*(f+fp)-(r-r0+.5)
    w0 = max(w0, -margin/(f+fp))
    print('(c) #S %d #T %d masses %.3f %.3f  rate %.4f  bound-rate %.4f = %.2f (f+f\')' % (len(S), len(T), f, fp, r-r0+.5, margin, margin/(f+fp)), '%.0fs' % (time.time()-t0), flush=True)
