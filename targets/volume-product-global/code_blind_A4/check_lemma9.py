"""Curated by Paata Ivanisvili
Tests of Section 2 of blind_reconstruction_A4.md (evidence only).
(i)  (2.1) for random s: quotient left side/right side (must be >= 1; -> 1 for s -> 1).  Both sides as integrals in t (Gaussian formula); positive part: J(v1,vn) = (2/pi)(sqrt(v1 vn)-(v1-vn) arctan sqrt(vn/v1)).
(ii) Lemma 9 for star bodies with rho^(n-1) = 1+kappa*1_{|w_n| > c} or 1+kappa*1_{|w_n| < c}: the position is reached by T = diag(1,..,1,s) (up to a factor); |log s| is compared with
     the smallest x_0 allowed by the lemma, 1-e^{-2x_0} = (2(n+2)/(pi(n-1)))*kappa.
(iii) Sharpness for n = 3: rho^(n-1) = 1+kappa on {|w_3| > |w_1|}, 1 elsewhere (the extremal set in the proof); T = diag(s_1,s_2,s_3), log(s_1/s_3) against x_0."""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
rng = np.random.default_rng(5); X, W = np.polynomial.legendre.leggauss(400)
def sides(s):
    n = len(s); u = 14*X; t = np.exp(u)/s.max()**2/2; w = 14*W*t; P = np.exp(-0.5*np.log1p(2*t[:, None]*s[None]**2).sum(1)); v = s[None]**2/(1+2*t[:, None]*s[None]**2); v1, vn = v[:, 0], v[:, -1]
    L = (w*np.sqrt(t)*P*(v1-vn)).sum(); J = 2/np.pi*(np.sqrt(v1*vn)-(v1-vn)*np.arctan(np.sqrt(vn/v1))); return L, np.pi*(n-1)/(2*(n+2))*(1-(s[-1]/s[0])**2)*(w*np.sqrt(t)*P*J).sum()
# direct check of the formula for the two integrals: n = 3, sphere quadrature
s = np.array([1.7, 1.1, 0.6]); z, wz = np.polynomial.legendre.leggauss(1200); ph = (np.arange(2400)+.5)*2*np.pi/2400; a = np.sqrt(1-z**2)[:, None]; w1, w2, w3 = a*np.cos(ph), a*np.sin(ph), z[:, None]+0*ph
D = (s[0]**2*w1**2-s[2]**2*w3**2)/(s[0]**2*w1**2+s[1]**2*w2**2+s[2]**2*w3**2)**1.5; I = lambda F: (F.mean(1)*wz).sum()/2; L, Rr = sides(s); print(f"formula test n=3: quotient of the two integrals {I(D)/I(np.maximum(-D, 0)):.6f} (sphere), {L/(Rr/(np.pi*2/10*(1-(s[2]/s[0])**2))):.6f} (Gaussian formula)")
for n in (3, 4, 6, 10, 30):
    q = []
    for sc in (0.01, 0.3, 1.0, 2.0):
        r = [np.divide(*sides(np.sort(np.exp(sc*rng.normal(size=n)))[::-1])) for _ in range(200)]; q.append(f"{min(r):.4f}")
    print(f"(i) n={n:2d}: smallest quotient left/right in (2.1) for log s of size 0.01, 0.3, 1, 2: {', '.join(q)}")
for n in (3, 5, 10):
    for kap in (0.0026, 0.02, 0.1, 0.3):
        best = (0, None); sg = 2*(n+2)/(np.pi*(n-1))*kap; x0 = -0.5*np.log(1-sg) if sg < 1 else np.inf
        for c in np.linspace(0.05, 0.95, 19):
            for sig in (1, -1):
                f = lambda t: 1+kap*((abs(t) > c) == (sig > 0)); wt = lambda t: (1-t*t)**((n-3)/2)
                def g(x):
                    s2 = np.exp(2*x); h = lambda t: f(t)*wt(t)*(s2*t*t-(1-t*t)/(n-1))/(1-t*t+s2*t*t)**1.5; return quad(h, 0, c, epsabs=1e-13)[0]+quad(h, c, 1, epsabs=1e-13)[0]
                x = brentq(g, -2, 2, xtol=1e-12)
                if abs(x) > best[0]: best = (abs(x), c)
        print(f"(ii) n={n:2d}, kappa={kap}: largest |log s| = {best[0]:.5f} (c={best[1]:.2f}), bound x_0 = {x0:.5f}")
from scipy.optimize import fsolve
z, wz = np.polynomial.legendre.leggauss(300); xg, wg = np.polynomial.legendre.leggauss(200)
ph = np.r_[(xg+1)*np.pi/8, np.pi/4+(xg+1)*np.pi/8]; wp = np.r_[wg, wg]*np.pi/8; A = np.sqrt(1-z**2)[:, None]; w1, w3, w2 = A*np.cos(ph), A*np.sin(ph), z[:, None]+0*ph
for kap in (0.0026, 0.02, 0.1, 0.3):
    f = 1+kap*(ph > np.pi/4)
    def F(l): s = np.exp([l[0], l[1], -l[0]-l[1]]); d = ((s[0]*w1)**2+(s[1]*w2)**2+(s[2]*w3)**2)**1.5; m = [(((s[i]*w)**2/d*f*wp).sum(1)*wz).sum() for i, w in enumerate((w1, w2, w3))]; return [m[0]-m[2], m[1]-m[2]]
    l = fsolve(F, [kap/2, 0], xtol=1e-12); x = 2*l[0]+l[1]; x0 = -0.5*np.log(1-10/(2*np.pi)*kap); print(f"(iii) n=3, kappa={kap}: log(s_1/s_3) = {x:.6f}, bound x_0 = {x0:.6f}, quotient {x/x0:.4f}, residual {np.abs(F(l)).max():.0e}")
