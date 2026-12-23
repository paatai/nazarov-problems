# Curated by Paata Ivanisvili
# Own floating-point check of Section 7: phi_1 and phi_2 are built from their definitions (g_+', g_-' integrated
# in closed form), inequality (7.2) is tested on a grid, J_{phi_2} is computed by quadrature, and (7.8) is tested with
# the best slope C for rho between f_d(1/20) and (d+1)c_d/(d-1).  Also (7.7) of Case 1 with A_1 by quadrature.
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
CD = {4: .6896416, 5: .7481239, 6: .7883975, 7: .8178069, 8: .8401630, 9: .8576904}
sm, sp, s = .9, 1.25, .95
def fd(d, e): y = 1-d*e/(d+1); return (np.sqrt(d*d-1+y*y)-y)/(d-1)
class Phi:
    def __init__(S, d, rho):
        S.d, S.rho = d, rho; c = S.c = (d-1)*rho/d; k = S.k = 1+1/d; S.a2 = c/(1-sp/d); S.L = sp-1/sp
        S.w1 = lambda a, b: (1/a+1/b)*(c+k*b)
        S.gp_a2 = 2+c*(1/S.a2-1/s)-k*sp*np.log(S.a2/s)
        S.gm1 = S.w1(s, sm*s)-2; S.gm2 = S.w1(s, sp*s)-2
        S.gm3 = S.gm2+c*(1/(sp*S.a2)-1/(sp*s))+k*sp*np.log(S.a2/s)
    def gp(S, a):
        c, k = S.c, S.k
        if a < s: return 2+c*(1/a-1/s)-k*sm*np.log(a/s)
        if a < S.a2: return 2+c*(1/a-1/s)-k*sp*np.log(a/s)
        return S.gp_a2-S.L*np.log(a/S.a2)
    def gm(S, b):
        c, k = S.c, S.k
        if b < sm*s: return S.gm1+c*(1/b-1/(sm*s))+k*sm*np.log(b/(sm*s))
        if b <= sp*s: return S.w1(s, b)-2
        if b < sp*S.a2: return S.gm2+c*(1/b-1/(sp*s))+k*sp*np.log(b/(sp*s))
        return S.gm3+S.L*np.log(b/(sp*S.a2))
    def __call__(S, m): return S.c if m == 0 else (m*S.gp(m) if m > 0 else -m*S.gm(-m))
    def J(S, tau):
        br = [-sp*S.a2, -sp*s, -sm*s, 0., s, S.a2]; x = np.arccos(tau); th = sorted(np.arctan2(m-tau, np.sin(x)) for m in br)
        f = lambda t: S(tau+np.sin(x)*np.tan(t))*np.cos(t); P = [-np.pi/2]+th+[np.pi/2]
        return sum(quad(f, P[i], P[i+1], epsabs=1e-11, epsrel=1e-11)[0] for i in range(7))/4
def phi1(d, rho):
    c = (d-1)*rho/d
    def f(m):
        if m >= 0: return 2*m+max(c-m, 0)
        b = -m; k = c+b/d; return 2*b+((k-b)**2/k if b <= rho else 0)
    return f
def ineq(phi, c, d):
    g = np.r_[np.geomspace(1e-3, .3, 40), np.linspace(.3, 3, 160), np.geomspace(3, 200, 40)]; pa = np.array([phi(a) for a in g]); pb = np.array([phi(-b) for b in g])
    A, B = np.meshgrid(g, g, indexing='ij'); W = np.maximum(A, c+B/d)+B; return ((B*pa[:, None]+A*pb[None, :]-(A+B)*W)/(A+B)/W).max()
import importlib.util, sys
for d in range(4, 10):
    lo, hi = fd(d, .05), (d+1)/(d-1)*CD[d]; out = []
    for rho in np.linspace(lo, hi, 7):
        P = Phi(d, rho); e = brentq(lambda e: fd(d, e)-rho, 0, 1) if rho > 1 else 0; ts = np.cos(np.linspace(1e-4, np.arccos(-1+e), 60)); Js = np.array([P.J(t) for t in ts])
        C = max(np.linspace(-1.2, .3, 301), key=lambda C: (Js-rho-C*ts).min()); out.append((Js-rho-C*ts).min())
    b = (d-1)/d; A1 = lambda t: quad(lambda m: (b-m)/(1-2*m*t+m*m)**1.5, 0, b)[0]/4+quad(lambda y: (d-1)**2*(1-y)**2/(d*(d-1+y))/(1+2*y*t+y*y)**1.5, 0, 1)[0]/4
    c1 = min((1+t)*A1(t)-(fd(d, min(1+t, .05))-1) for t in np.linspace(-.999, 1, 400)); r1 = min(A1(t)-(fd(d, 1+t)-1)/(1+t) for t in np.linspace(-.9999, -.95, 40))
    print('d=%d rho in [%.5f,%.5f]: (7.2) phi_1 %.1e, phi_2 %.1e (<= 0); best margins of (7.8): %s; Case 1: min %.4f, min of quotient form %.4f, A_1(-.95)=%.4f > %.4f' % (
        d, lo, hi, max(ineq(phi1(d, r), (d-1)*r/d, d) for r in (1., hi)), max(ineq(Phi(d, r), (d-1)*r/d, d) for r in (lo, hi)), ' '.join('%.4f' % x for x in out), c1, r1, A1(-.95), 20*(fd(d, .05)-1)), flush=True)
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'code')); from flint import arb; import mean_width_verify as V
mx = 0
for d, rho in ((4, 1.05), (6, 1.1), (9, 1.05)):
    P = Phi(d, rho); brk, sec = V.sectors(d, arb(d-1)/d*arb(rho))
    for x in (.05, .7, 1.3, 1.571, 2.2, 2.7): mx = max(mx, abs(float(V.J(arb(x), brk, sec))-P.J(np.cos(x))))
print('J_{phi_2}: closed form of the program against quadrature, largest difference %.1e' % mx)
