# Curated by Paata Ivanisvili
"""Section 6.5: size of F''(0) and of F for |q| >= 0.16. Section 7: inequality (7.2) for phi_1 and phi_2 (phi_2 from the differential equations for g_+, g_-),
J_phi by quadrature of its definition against the program and against 1+(1-tau^2)A, and the bounds of Section 7.2. Evidence only."""
import sys, os, math, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'code'))
import circumradius_functions as cf, mean_width_verify as mv
from flint import arb, ctx
from scipy.integrate import quad
print("Section 6.5: d, F''(0), largest F on [q_-,-0.16] and on [0.16,q_+] (floating point grid)")
for d in (3, 4, 5, 6, 8, 12, 20, 50, 125, 400, 1000):
    P = cf.Fixed(d); f2 = float(P.F(arb(0), 2)[2].mid()); qm, qp, rh = float(P.qminus.mid()), float(P.qplus.mid()), float(P.rhohat.mid())
    f = lambda q: float(P.F(arb(q), 0, x0const=arb(-1) if q*rh < -1 else None)[0].mid())
    print("  %4d  %.4f  %.4f  %.4f"%(d, f2, max(f(q) for q in np.linspace(qm*(1-1e-9), -.16, 40)), max(f(q) for q in np.linspace(.16, qp*(1-1e-9), 40))))
def phi1(d, rho):
    c = (d-1)/d*rho
    def p(m):
        if m >= 0: return 2*m+max(c-m, 0)
        b = -m; k = c+b/d; return 2*b+((k-b)**2/k if b < rho else 0)
    return c, p
def phi2(d, rho):                                    # integrates g_+' and g_-' numerically on a fine grid in log scale
    c = (d-1)/d*rho; sm, sp, s = .9, 1.25, .95; k = 1+1/d; a2 = c/(1-sp/d); L = sp-1/sp
    gp = lambda a: 2+quad(lambda x: -c/x**2-k*(sm if x < s else sp)/x if x < a2 else -L/x, s, a, points=[a2] if s < a2 < a else None, limit=200)[0]
    w1 = lambda b: (1/s+1/b)*(c+k*b)-2
    def gm(b):
        if b < sm*s: return w1(sm*s)+quad(lambda x: -c/x**2+k*sm/x, sm*s, b)[0]
        if b <= sp*s: return w1(b)
        return w1(sp*s)+quad(lambda x: -c/x**2+k*sp/x if x < sp*a2 else L/x, sp*s, b, points=[sp*a2] if b > sp*a2 else None, limit=200)[0]
    return c, lambda m: c if m == 0 else (m*gp(m) if m > 0 else -m*gm(-m))
rng = np.random.default_rng(2); worst = {1: 9, 2: 9}
for t in range(1500):
    d = int(rng.integers(4, 10)); rho = rng.uniform(1, 1.15); a, b = 10**rng.uniform(-1.5, 1.5, 2)
    if t % 2: b = a*rng.uniform(.8, 1.35)
    for i, ph in ((1, phi1), (2, phi2)):
        c, p = ph(d, rho); W = max(a, c+b/d)+b; worst[i] = min(worst[i], ((a+b)*W-b*p(a)-a*p(-b))/((a+b)*W))
print("(7.2): smallest (right side - left side)/right side for phi_1: %.2e, for phi_2: %.2e (must be >= 0 up to rounding)"%(worst[1], worst[2]))
J = lambda p, t: quad(lambda x: p(t+math.sqrt(1-t*t)*math.tan(x))*math.cos(x), -math.pi/2, math.pi/2, limit=400, epsabs=1e-9)[0]/4
ctx.prec = 100; dm = 0; da = 0
for d, rho, tau in ((4, 1.05, -.8), (4, 1.14, .3), (6, 1.03, -.93), (9, 1.06, .9)):
    c, p = phi2(d, rho); brk, sec = mv.sectors(d, arb(d-1)/d*arb(rho)); v = float(mv.J(arb(math.acos(tau)), brk, sec).mid()); dm = max(dm, abs(v-J(p, tau)))
    c, p = phi1(d, rho); A = quad(lambda m: (c-m)/(1-2*m*tau+m*m)**1.5, 0, c)[0]/4+quad(lambda b: (d-1)**2*(rho-b)**2/(d*((d-1)*rho+b))/(1+2*b*tau+b*b)**1.5, 0, rho)[0]/4; da = max(da, abs(1+(1-tau*tau)*A-J(p, tau)))
print("J_phi2 by quadrature against the program: %.1e;  J_phi1 against 1+(1-tau^2)A: %.1e"%(dm, da))
def A1(d, tau, r=1.):
    c = (d-1)/d*r; return quad(lambda m: (c-m)/(1-2*m*tau+m*m)**1.5, 0, c, points=[min(c, max(0, tau))])[0]/4+quad(lambda b: (d-1)**2*(r-b)**2/(d*((d-1)*r+b))/(1+2*b*tau+b*b)**1.5, 0, r, points=[min(r, max(0, -tau))])[0]/4
print("Section 7.2: min over tau in (-1,1) of (d-1)A_1(tau):", ["d=%d: %.3f"%(d, (d-1)*min(A1(d, t) for t in np.linspace(-.97, .97, 60))) for d in (7, 8, 9, 10, 12, 50)], "(must be > 1 for d >= 10)")
fd = lambda d, e: (math.sqrt(d*d-1+(1-d*e/(d+1))**2)-(1-d*e/(d+1)))/(d-1)
print("(7.7): min over tau of (1+tau)A_1 - (f_d(min(1+tau,1/20))-1), divided by 1+tau:", ["d=%d: %.4f"%(d, min((A1(d, t)-(fd(d, min(1+t, .05))-1)/(1+t)) for t in np.concatenate([-1+np.logspace(-3, -.31, 60), np.linspace(-.5, .97, 40)]))) for d in range(4, 10)])
