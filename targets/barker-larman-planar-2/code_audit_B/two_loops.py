# Curated by Paata Ivanisvili
# Audit B: both separatrix loops are closed SIMULTANEOUSLY by corrections of f on the two sides of P, and everything is then
# checked with the map F_f in the original coordinates (u,S) and with chords of the body computed geometrically.
#   side c=+1: u<0 (y=-u,q=S-1): lower loop L arrives, upper loop U departs
#   side c=-1: u>0 (y=u,q=1-S):  upper loop U arrives, lower loop L departs
# usage: two_loops.py delta zeta0 nstages gap M [bits]   (M may be a list M0,M1,...: number of nodes in the window of stage j)
import sys, time, random
from flint import arb, acb, arb_poly, acb_poly, ctx
from local import Local, m
delta = sys.argv[1]; zeta0 = float(sys.argv[2]); NST = int(sys.argv[3]); GAP = int(sys.argv[4]); MS = [int(t) for t in sys.argv[5].split(',')]; M = MS[0]
BITS = int(sys.argv[6]) if len(sys.argv) > 6 else 300
L = Local(delta, N=70, bits=BITS)
kap = m(L.kap); pi = m(L.pi); d2 = m(L.d2); half = arb('0.5'); one = arb(1); zero = arb(0)
fl = lambda x: float(x.mid())
sci = lambda x: '%.3e' % abs(float(x.mid())) if abs(float(x.mid())) > 1e-290 else '0'

# ---- cut-off: partition of unity chi with support [-w,1+w]
W = arb('0.2')
def hh(t): return (-1/t).exp() if fl(t) > 0 else zero
def step(t):   # 0 for t<=0, 1 for t>=1
    if fl(t) <= 0: return zero
    if fl(t) >= 1: return one
    a = hh(t); b = hh(1 - t); return m(a/(a + b))
def chi(t): return step((t + W)/(2*W)) - step((t - 1 + W)/(2*W))

class Stage:
    pass
stages = {1: [], -1: []}       # stages[c]: corrections of f on side c

def Eval(st, s):
    w = acb(0, 2*pi*(s - st.X)).exp()
    return m(st.P(w).real)
def dbhat(c, s):
    """b-hat'(s) on side c: compactly supported change of the DEPARTING curve"""
    for st in stages[c]:
        t = s - st.shift
        tt = fl(t - st.s0)
        if -0.2 < tt < 1.2:
            return m(chi(t - st.s0)*(Eval(st, t) + st.C)/L.a1x(s - 1, c))
    return zero
def beta(c, z):
    """b'(z)=b-hat'(s)/Ytilde'(s), z=Ytilde(s), Ytilde=Y_{-c}"""
    s = m(L.X(z, -c)); d = dbhat(c, s)
    if fl(d) == 0: return zero
    return m(d/L.dYx(s, -c))
def phi1(c, y):
    """change of phi on side c, determined by the change of the departing curve"""
    s1 = fl(L.X(y, -c)); hit = False
    for st in stages[c]:
        a = st.shift + fl(st.s0)
        if a - 1.35 < s1 < a + 1.35: hit = True
    if not hit: return zero
    # N(y)=z where z - k_{-c}(w~(z)) = y;  phi = w~(z)-w~(y)
    z0 = m(L.Yx(L.X(y, -c) + 1, -c)); z = z0; lam = m(L.lam)
    wt = lambda t: L.w[-c](t) + beta(c, t)
    for it in range(60):
        r = m(z - L.k(wt(z), -c) - y)
        z = m(z - lam*r)
        if abs(fl(r)) < 1e-300 or abs(fl(r)) < 2.0**(-BITS + 25)*abs(fl(y)): break
    return m(wt(z) - wt(y) - (L.w[-c](z0) - L.w[-c](y)))
YM = 0.12
def f(u):
    """pi/2-periodic function f; u a ball number"""
    n = round(fl(u)/(float(fl(pi))/2)); v = m(u - n*pi/2); r = -d2*(4*v).sin()
    x = fl(v)
    if 0 < x < YM and stages[-1]: r = r - phi1(-1, v)
    if -YM < x < 0 and stages[1]: r = r + phi1(1, -v)
    return m(r)
def F(u, S):
    S1 = m(S + f(u)); return m(u - (2*S1.atan() - pi/2)), S1

# ---- departing branches of P, started BELOW all corrections on the unperturbed unstable curve of f0
def depart(c, s):
    """side c: point with first coordinate y=Ytilde(s) on the unstable curve, in (u,S), at the copy of P the loop starts from"""
    y = m(L.Yx(s, -c)); q = m(-L.w[-c](y) - d2*(4*y).sin())
    if c == 1: return m(pi/2 - y), m(1 + q)      # U departs from (pi/2,1) to the left
    return y, m(1 - q)                           # L departs from (0,1) to the right
def arrive(c, u, S):
    """coordinates (y,q) of the arriving branch on side c"""
    if c == -1: return u, m(1 - S)               # U arrives at (0,1) from the right
    return m(pi/2 - u), m(S - 1)                 # L arrives at (pi/2,1) from the left
SDEEP = None
def orbit_to(c, s, X):
    """loop that ARRIVES on side c: start on the departing branch of side -c at time s, iterate F_f until the position is >= X"""
    u, S = depart(-c, s); n = 0
    while True:
        y, q = arrive(c, u, S)
        if fl(y) < YM:
            x = m(L.X(y, c))
            if fl(x) >= X - 0.5: return n, x, y, q
        u, S = F(u, S); n += 1
        if n > 5000: raise RuntimeError('no arrival')
def window(c, X, Mn):
    """rho=r Y' at positions X+i/Mn of the arriving branch"""
    out = []; s = arb(SDEEP); shift = None; err = 0
    for i in range(Mn):
        xt = arb(X) + arb(i)/Mn
        for it in range(12):
            n, x, y, q = orbit_to(c, s, fl(xt)); e = m(x - xt)
            if abs(fl(e)) > 0.5: s = m(s + round(fl(e))*0 + e); continue
            if abs(fl(e)) < 2.0**(-BITS*0.6): break
            s = m(s + e)
        err = max(err, abs(fl(e)))
        out.append(m((q - L.w[c](y))*L.dYx(x, c)))
        s = m(s - arb(1)/Mn)
    return out, err
def analyse(rho):
    Mn = len(rho); C = []
    w = [acb(0, -2*pi*arb(i)/Mn).exp() for i in range(Mn)]
    for k in range(Mn//2):
        t = acb(0)
        for i in range(Mn): t += rho[i]*w[(i*k) % Mn]
        t = acb(m(t.real), m(t.imag))/Mn; C.append(t)
    return C

X0 = {c: float(int(-fl(arb(zeta0).log())/fl(kap)*4))/4 for c in (1, -1)}
SDEEP = X0[1] + NST*GAP + 25
print('delta=%s kappa=%.4f  zeta0=%.3g X0=%.2f stages=%d gap=%d nodes=%s bits=%d' % (delta, fl(kap), zeta0, X0[1], NST, GAP, MS, BITS), flush=True)
t0 = time.time()
for j in range(NST + 1):
    M = MS[min(j, len(MS) - 1)]
    for c in (1, -1):
        X = X0[c] + j*GAP
        rho, err = window(c, X, M); C = analyse(rho)
        sup = max(abs(fl(r)) for r in rho); tail = max(abs(fl(a.real)) + abs(fl(a.imag)) for a in C[-M//8:])
        z = float((-kap*arb(X)).exp().mid())
        print('side %+d stage %d X=%.2f zeta=%.2e sup|rho|=%.4e mean=%.1e tail=%.1e quad=e/(kap zeta)^4=%.1e [%.0fs]' % (c, j, X, z, sup, abs(fl(C[0].real)), tail, sup/(fl(kap)*z)**4, time.time() - t0), flush=True)
        if j < NST:
            st = Stage(); st.X = arb(X); st.s0 = arb(X + 1); st.shift = 5
            co = [acb(0)] + [C[k]*2/acb(0, 2*pi*k) for k in range(1, M//2)]      # rho=Re sum 2C_k e^{2 pi i k(x-X)}; E=primitive
            st.P = acb_poly(co); st.C = zero
            # constant c_E: integral of b-hat' vanishes (trapezoidal rule, spectrally accurate for compactly supported smooth integrand)
            nq = 1400; num = zero; den = zero
            for i in range(1, nq):
                t = st.s0 - W + (1 + 2*W)*arb(i)/nq; wgt = m(chi(t - st.s0)/L.a1x(t + 4, c)); num += wgt*Eval(st, t); den += wgt
            st.C = m(-num/den)
            pend = (c, st)
            if c == 1: hold = st
            else:
                stages[1].append(hold); stages[-1].append(st)   # switch both corrections on together
import pickle
def dump(p): return [(p[k].real.mid().str(80, radius=False), p[k].imag.mid().str(80, radius=False)) for k in range(p.length())]
pickle.dump({c: [(st.X.str(30, radius=False), st.s0.str(30, radius=False), st.shift, dump(st.P), st.C.str(80, radius=False)) for st in stages[c]] for c in (1, -1)}, open('/tmp/work/stagesB_%s.pkl' % delta, 'wb'))
print('total time %.0fs' % (time.time() - t0))
