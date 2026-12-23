# Curated by Paata Ivanisvili
# Blind reconstruction A.  Checks of the local analysis at a junction (Section 6.4 of the report) and on a straight ridge (6.1, 6.2).
# Model at a junction, analytic in |Im z^2| < pi/n:  G = J_0 + e^{z^2/2}(g_1-1) + e^{-h-z^2/2}(g_2-1),  J_0 = (e^{n z^2/2}+e^{-n h-n z^2/2})^{1/n},
# g_1 = 1 - k1 (Et(z)-1/2),  g_2 = 1 - k2 m(-iz),  Et = Gaussian cdf of variance 5,  m(u) = Et(u-2)+Et(-u-2)-2Et(-2).
# usage: python3 junction.py
import numpy as np
from scipy.special import erf, wofz
def cerf(z): return 1-np.exp(-z*z)*wofz(1j*z)                                   # erf for complex argument
Et = lambda z: .5*(1+cerf(np.asarray(z, complex)/np.sqrt(10))); et = lambda z: np.exp(-np.asarray(z, complex)**2/10)/np.sqrt(10*np.pi)
m = lambda u: Et(u-2)+Et(-u-2)-2*Et(-2.); dm = lambda u: et(u-2)-et(u+2)
def field(z, h, n, k1, k2):
    """U_x - i U_y of G, by the formula of the report"""
    ze = n*(h+z*z); Q = 1/(1+np.exp(-np.where(ze.real > 0, ze, 0)))*(ze.real > 0)+np.exp(np.where(ze.real > 0, 0, ze))/(1+np.exp(np.where(ze.real > 0, 0, ze)))*(ze.real <= 0)
    L1 = np.where(ze.real > 0, np.log1p(np.exp(-np.where(ze.real > 0, ze, 0))), -np.where(ze.real > 0, 0, ze)+np.log1p(np.exp(np.where(ze.real > 0, 0, ze))))   # log(1+e^-ze)
    r1 = np.exp(-L1/n); r2 = np.exp(-(L1+ze)/n); g1, dg1 = -k1*(Et(z)-.5), -k1*et(z); g2, dg2 = -k2*m(-1j*z), 1j*k2*dm(-1j*z)
    E = r1*g1+r2*g2; dE = r1*(2*z*(1-Q)*g1+dg1)+r2*(-2*z*Q*g2+dg2); return z*(2*Q-1)-np.conj(z)+dE/(1+E), Q, dE/(1+E)
def U(z, h, n, k1, k2):
    J0 = np.exp(z*z/2)*(1+np.exp(-n*(h+z*z)))**(1/n) if (h+z*z).real > 0 else np.exp(-h-z*z/2)*(1+np.exp(n*(h+z*z)))**(1/n)
    return np.log(abs(J0-np.exp(z*z/2)*k1*(Et(z)-.5)-np.exp(-h-z*z/2)*k2*m(-1j*z)))-abs(z)**2/2
rng = np.random.default_rng(1)
print("formula for U_x - i U_y against finite differences:")
e = 0
for _ in range(300):
    h = rng.uniform(1, 3); n = 6; t = rng.uniform(0, 2.5); s = rng.uniform(-1, 1)/(8*n*max(t, .3)); z = (t+1j*s) if rng.random() < .5 else (s+1j*t); d = 1e-5
    fd = (U(z+d, h, n, .05, .02)-U(z-d, h, n, .05, .02))/(2*d)-1j*(U(z+1j*d, h, n, .05, .02)-U(z-1j*d, h, n, .05, .02))/(2*d); e = max(e, abs(fd-field(np.array([z]), h, n, .05, .02)[0][0]))
print("   largest error %.1e" % e)
print("junction region |xy| < beta = 1/(8n), |x|,|y| <= R = 8:")
for kap in (1e-2, 1e-3, 1e-4):
    n = int(np.ceil(4*np.log(1/kap))); k2 = kap**1.5; beta = 1/(8*n)
    for h in (1., 2., 3.):
        t = np.concatenate([np.linspace(beta**.5, 8, 6000)]); bd = 0; worst = np.inf
        for sx in (1, -1):
            for z in (sx*t+1j*beta/t, sx*beta/t+1j*t):                           # boundary xy = +-beta; outward normal ~ (|y| sgn x, |x| sgn y)
                f, Q, W = field(z, h, n, kap, k2); Ux, Uy = f.real, -f.imag; worst = min(worst, np.min(-(Ux*z.imag*np.sign(z.real)+Uy*np.abs(z.real))/(2*beta)))
        # critical points: on every horizontal/vertical section the transversal component vanishes at one point; there the other component must have the right sign
        x = np.linspace(-8, 8, 4001); y = np.zeros_like(x)
        for _ in range(80): f, Q, W = field(x+1j*y, h, n, kap, k2); y = y+.45*np.clip(-f.imag, -.01, .01)       # solve U_y = 0 near the real axis
        f, Q, W = field(x+1j*y, h, n, kap, k2); a = np.max(f.real/(kap*et(x).real)); res = np.max(np.abs(f.imag))
        yy = np.linspace(np.sqrt(h)+.5/n, 8, 4001); xx = np.zeros_like(yy)
        for _ in range(1500): f, Q, W = field(xx+1j*yy, h, n, kap, k2); xx = xx+(.2/n)*f.real                     # solve U_x = 0 near the imaginary axis
        f, Q, W = field(xx+1j*yy, h, n, kap, k2); b = np.max(-f.imag/(k2*et(yy-2).real)); res2 = np.max(np.abs(f.real))
        print("  kappa %.0e n %2d h %.0f : min inward/(2 beta) on the boundary %.3f ; ridge of parent: max U_x/(kappa e~) %.3f (res %.0e) ; ridge of child: max U_y/(kappa' e~(y-2)) %.3f (res %.0e)" % (kap, n, h, worst, a, res, b, res2))
print("straight ridge: C(x) = 1 - kap*(Et(x-xi)+Et(-x-xi)) - eps*M(x), -C'/d on [1,60] and C'' on [-2,2] for the bump at 2")
x = np.linspace(1, 60, 6000); xi = 30.; kap, k2, eps = 1e-3, 1e-3**1.5, 1e-9
d = kap*et(x-xi).real+k2*et(x-2).real+eps; Cp = -kap*(et(x-xi)-et(x+xi)).real-k2*(et(x-2)-et(x+2)).real-eps*erf(x/2**.5); print("   min of -C'/d = %.3f (needed: > 0.5)" % np.min(-Cp/d))
x = np.linspace(-2, 2, 401); print("   min of [(2-x)/5 e~(x-2)+(2+x)/5 e~(x+2)] on [-2,2] = %.4f" % np.min((2-x)/5*et(x-2).real+(2+x)/5*et(x+2).real))
