# Curated by Paata Ivanisvili
# Theorems 2' and 3 on explicit solutions (evidence only).  Truncations C_eps nu at points of the support, eps -> 0.
#  (A) Positive, n=3: equilibrium measure of the star {z^3 in [0,1]}, (C nu)^2 = z/(z^3-1), density |z|^(1/2)|z^3-1|^(-1/2)/pi on the arms.
#  (B) Complex, n=2: (C nu)^2 = 1/(z^2-1), sign of the branch g changed inside |z|<2: nu = -arcsine[-1,1] + (1/(pi i)) g dz on |z|=2.
#  (C) Not a solution: dx on [0,1] (S-property holds, C(mu) = log(x/(1-x))).
#  (D) L^1 blow-ups of grad U = conj(C nu) for (A): one-sided limits +- pi g n (Theorem 2').
import numpy as np
from scipy.integrate import quad
w = np.exp(2j*np.pi/3)
def dens(t): return np.sqrt(t/(1-t**3))/np.pi
def Ceps_star(x, eps):
    f = lambda t, a, p: (dens(t)/(x-t*a)).real if p == 0 else (dens(t)/(x-t*a)).imag
    # own arm: substitution t = 1-u^2 near the end point 1
    k = lambda t: dens(t)/(x-t)
    I = quad(k, 0, x-eps, limit=400)[0]+quad(lambda u: k(1-u*u)*2*u, 0, np.sqrt(1-x-eps), limit=400)[0]
    J = sum(quad(lambda u: (dens(1-u*u)*2*u/(x-(1-u*u)*a)).real, 0, 1, limit=400)[0] for a in (w, w**2))
    return I+J
print('(A) star, total mass', 3*quad(lambda u: dens(1-u*u)*2*u, 0, 1)[0])
for x in (.2, .5, .8): print('   x=%.1f  C_eps:' % x, ' '.join('%+.2e' % Ceps_star(x, e) for e in (1e-1, 1e-2, 1e-3, 1e-4)))
g = lambda z: 1/(np.sqrt(z-1+0j)*np.sqrt(z+1+0j))
def Ceps_B(z, eps):
    n = 400000; th = np.angle(z); r = 2.
    if abs(abs(z)-2) < 1e-12:
        d = 2*np.arcsin(eps/4); t = th+d+(2*np.pi-2*d)*(np.arange(n)+.5)/n; W = 2*np.exp(1j*t)
        c = (g(W)*1j*W/(np.pi*1j)/(z-W)).sum()*(2*np.pi-2*d)/n; s = -g(z)                 # segment part: -1/sqrt(z^2-1)
    else:
        t = 2*np.pi*(np.arange(n)+.5)/n; W = 2*np.exp(1j*t); c = (g(W)*1j*W/(np.pi*1j)/(z-W)).sum()*2*np.pi/n
        x = z.real; a, b = np.arccos(min(1, x+eps)), np.arccos(max(-1, x-eps))
        u = np.concatenate([a*(np.arange(n)+.5)/n, b+(np.pi-b)*(np.arange(n)+.5)/n]); wt = np.concatenate([np.full(n, a/n), np.full(n, (np.pi-b)/n)])
        s = -(wt/(x-np.cos(u))).sum()/np.pi
    return c+s
print('(B) complex solution, n=2')
for z in (2*np.exp(.7j), 2*np.exp(2.9j), .3+0j, -.85+0j): print('   z=%s |C_eps|:' % np.round(z, 3), ' '.join('%.2e' % abs(Ceps_B(z, e)) for e in (1e-1, 1e-2, 1e-3)))
print('(C) dx on [0,1]: C_eps(x) - log(x/(1-x)) at x=.3:', (np.log(.3/1e-4)-np.log(.7/1e-4))-np.log(.3/.7), ' value', np.log(.3/.7))
F = lambda z: np.sqrt(z)/np.sqrt(z**3-1+0j)      # +- C nu ; near the arm (0,1): C nu = -i pi dens on the upper side
rng = np.random.default_rng(0)
for r in (1e-1, 1e-2, 1e-3):
    ze = rng.uniform(-1, 1, 40000)+1j*rng.uniform(-1, 1, 40000); ze = ze[np.abs(ze) < 1]; z = .5+r*ze
    s = F(z); s = np.where((s.imag > 0) == (ze.imag > 0), -s, s)      # branch with Im C nu < 0 above the arm (C nu = conj grad U, grad U points away from the arm)
    lim = -1j*np.pi*dens(.5)*np.sign(ze.imag)
    print('(D) r=%.0e  mean |C nu(x+r zeta) - limit| over the disc: %.2e  (|limit| = %.4f)' % (r, np.abs(s-lim).mean(), np.pi*dens(.5)))
