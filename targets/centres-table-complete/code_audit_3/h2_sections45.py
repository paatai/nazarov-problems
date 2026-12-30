# Curated by Paata Ivanisvili
# N121, audit 3: Sections 4 and 5 of HIGHER_2.md: (4.7), (5.8) again with intervals (own formulas, mpmath iv); J_phi2 by direct quadrature, (Phi) for phi_1, phi_2 on random points,
# the table (5.9) against integration of g_+-', margins of (5.10) with my own choice of c_0, Lipschitz constants (floating point tests).
import numpy as np, math
from mpmath import iv, mp, mpf
from scipy.optimize import linprog
iv.prec = 64; mp.prec = 64; I = lambda a, b=None: iv.mpf([a, a if b is None else b]); rng = np.random.default_rng(5)
# (4.7): integral form (4.6), midpoint enclosure is avoided by the closed form; variable s, bisection
def asin_iv(x):
    x = iv.convert(x); lo, hi = max(mp.make_mpf(x._mpi_[0]), mpf(-1)), min(mp.make_mpf(x._mpi_[1]), mpf(1));   # the true value is in [-1,1]
    return I(mp.asin(lo)-mpf("1e-15"), mp.asin(hi)+mpf("1e-15"))
def E47(s): d = asin_iv(s); ca = I(4)/5-s/3; a = iv.pi/2-asin_iv(ca); S, C = iv.sin, iv.cos; return 3*(a-d)*C(d)+I(3)/2*(S(2*a+d)-S(3*d))-I(24)/5*(S(a+d)-S(2*d))-C(a+d)**2*ca
st = [(mpf(-3)/5, mpf(3)/5)]; n = 0; worst = -9
while st:
    a, b = st.pop(); n += 1; v = E47(I(max(a, mpf("-0.6")), min(b, mpf("0.6"))))
    if v.b < -0.002: worst = max(worst, v.b); continue
    assert b-a > 1e-8; m = (a+b)/2; st += [(a, m), (m, b)]
print("(4.7) proved again: %d intervals, E(s) < %.4f" % (n, float(worst)))
# (5.8), four lines, intervals
def Riem(F, a, b, N):
    h = (b-a)/N; v = I(0)
    for i in range(N): v += F(I((a+h*i).a, (a+h*(i+1)).b))
    return v*h
def A1(t, der, N):
    K = lambda m: (lambda D: (3*m/(D*D*iv.sqrt(D)) if der else 1/(D*iv.sqrt(D))))((m-t)**2+1-t*t)
    return (Riem(lambda m: (I(2)/3-m)*K(m), I(0), I(2)/3, N)+Riem(lambda s: 4*(1-s)**2/(3*(2+s))*K(-s), I(0), I(1), N))/4
f = lambda e: (lambda y: (iv.sqrt(8+y*y)-y)/2)(1-3*e/4); R = f(I("0.01"))-1; q = lambda s: I(s)
a, b = A1(-q("0.99"), 0, 4000), A1(-q("0.99"), 1, 4000); c, d = A1(-q("0.9"), 0, 1500), A1(-q("0.9"), 1, 1500); g, h = A1(-q("0.1"), 0, 1500), A1(-q("0.1"), 1, 1500)
ok = b.b < 0 and (a-100*R).a > 0 and (q("0.01")*a-R).a > 0 and (q("0.02")*(a+q("0.01")*b)-R).a > 0 and d.b < 0 and (q("0.02")*c-R).a > 0 and (q("0.1")*(g-q("1.1")*abs(h))-R).a > 0
print("(5.8), the four lines, proved again:", ok); assert ok
# phi_1, phi_2
sm, sp, s0, k = .9, 1.25, .95, 4/3
def phi1(m, b): 
    if m >= 0: return 2*m+max(b-m, 0)
    be = -m; ka = b+be/3; return 2*be+((ka-be)**2/ka if be <= 1.5*b else 0)
def phi2(m, b):
    al2 = 12*b/7; L0 = sp-1/sp
    if m == 0: return b
    if m > 0:
        if m <= s0: gp = 2+b*(1/m-1/s0)-k*sm*math.log(m/s0)
        elif m <= al2: gp = 2+b*(1/m-1/s0)-k*sp*math.log(m/s0)
        else: gp = 2+b*(1/al2-1/s0)-k*sp*math.log(al2/s0)-L0*math.log(m/al2)
        return m*gp
    be = -m; w1 = lambda s: (1/s0+1/s)*(b+k*s)-2; b1, b2, b3 = sm*s0, sp*s0, sp*al2
    if be < b1: gm = w1(b1)+b*(1/be-1/b1)+k*sm*math.log(be/b1)
    elif be <= b2: gm = w1(be)
    elif be <= b3: gm = w1(b2)+b*(1/be-1/b2)+k*sp*math.log(be/b2)
    else: gm = w1(b2)+b*(1/b3-1/b2)+k*sp*math.log(b3/b2)+L0*math.log(be/b3)
    return be*gm
w = [9., 9.]
for _ in range(300000):
    r = rng.uniform(1, 1.1205); b = 2*r/3; al, be = 10**rng.uniform(-3, 2, 2); W = max(al, b+be/3)+be
    for i, p in enumerate((phi1, phi2)): w[i] = min(w[i], ((al+be)*W-be*p(al, b)-al*p(-be, b))/(al*be))
print("(Phi)/(alpha beta), smallest slack: phi_1 %.2e, phi_2 %.2e" % tuple(w))
th = (np.arange(40000)+.5)/40000*np.pi-np.pi/2; ct = np.cos(th)
def J(tau, b, p=phi2): m = tau+math.sqrt(max(1-tau*tau, 0))*np.tan(th); return np.sum(np.array([p(x, b) for x in m])*ct)*np.pi/40000/4
print("J_phi1: check of the second formula: J_1(0;b=2/3) direct %.6f" % J(0., 2/3, phi1), " J_phi2(tau) at rho=1.1205:", [round(J(t, 2*1.1205/3), 5) for t in (-.95, -.5, 0., .5, 1.)])
e3 = lambda r: 4/3*(1-2/r+r); mar = []
for r in (1.0025, 1.02, 1.05, 1.08, 1.1, 1.12):
    ts = np.concatenate([np.linspace(-1+e3(r), 1, 60)]); Js = np.array([J(t, 2*r/3) for t in ts]); s = linprog([0, -1], A_ub=np.c_[ts, np.ones(len(ts))], b_ub=Js-r, bounds=[(None, None)]*2); mar.append((r, round(-s.fun, 5), round(s.x[0], 3)))
print("(5.10): best margin min_tau(J-rho-c0 tau) and c0 for some rho:", mar)
