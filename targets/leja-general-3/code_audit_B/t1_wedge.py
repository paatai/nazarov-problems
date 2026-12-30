# Curated by Paata Ivanisvili
# Own test for the audit of N162, constructor_B: identity (4.4) and the bound of Lemma 16 on an infinite wedge.
# Gamma = two rays at the angle alpha (0 < alpha < 2 pi), kappa = pi/alpha and pi/(2 pi - alpha); z = 1 on ray 1, d(z) = 1.
import numpy as np
from scipy.integrate import quad
import warnings; warnings.filterwarnings('ignore')
def setup(al):
    ks = (np.pi/al, np.pi/(2*np.pi-al))
    def P(a, i, b, j):                       # points at distance a on ray i, b on ray j
        s = 0.0
        for k in ks:
            A, B = a**k, b**k
            s += k*k*(a*b)**(k-1)/np.pi/((A-B)**2 if i == j else (A+B)**2)
        return s
    pos = lambda b, j: b*(1.0 if j == 1 else np.exp(1j*al))
    return ks, P, pos
def chi(r, cs):                              # smooth cut-off, 0 for r <= cs/2, 1 for r >= cs
    t = np.clip((r-cs/2)/(cs/2), 0, 1); return t*t*t*(10-15*t+6*t*t)
def A0(R, P, w, i):                          # pv int (R(X)-R(w)) P(w,X) dX over both rays
    Rw = R(w, i); f = lambda h: (R(w+h, i)-Rw)*P(w, i, w+h, i)+(R(w-h, i)-Rw)*P(w, i, w-h, i)
    m = w/2; pts = sorted({x for x in (abs(w-1), abs(w-1)/2, abs(abs(w-1)-CS), abs(abs(w-1)-CS/2), m/100, m/10) if 1e-9 < x < m})
    s = quad(f, 1e-7*w, m, points=pts or None, limit=800, epsabs=1e-11)[0]
    g = lambda t, j: (R(np.exp(t), j)-Rw)*P(w, i, np.exp(t), j)*np.exp(t)
    brk = lambda lo, hi: [x for x in (np.log(w), 0, np.log(1-CS), np.log(1+CS), np.log(1-CS/2), np.log(1+CS/2)) if lo < x < hi]
    L = 60
    for lo, hi, j in ((-L, np.log(w/2), i), (np.log(1.5*w), L, i), (-L, L, 3-i)):
        q = sorted(set(brk(lo, hi)+[lo, hi]))
        q = [lo]+[x for x in q if lo < x < hi]+[hi]
        s += sum(quad(g, a, b, args=(j,), limit=400, epsabs=1e-12)[0] for a, b in zip(q[:-1], q[1:]))
    return s
for al in (0.35, 1.2, np.pi/2, 2.5, 3.8, 5.0, 5.9):
    ks, P, pos = setup(al); p = max(2, max(ks))+0.5; CS = 0.05*min(1, abs(np.sin(min(al, np.pi/2, 2*np.pi-al))))
    q = lambda b, j: (1/(pos(b, j)-1)**2).real; r = lambda b, j: abs(pos(b, j)-1)
    Rq = lambda b, j: (chi(r(b, j), CS)*q(b, j) if r(b, j) > CS/2 else 0.0) if j == 1 else q(b, j)
    S = lambda b, j: (1+r(b, j)**2)**(-p/2); RS = lambda b, j: S(b, j)*(chi(r(b, j), CS) if j == 1 else 1.0)
    e1 = 0; hi = 0; lo = 0; hq = 0
    for i in (1, 2):
        for w in (1e-6, 1e-4, 1e-2, .1, .4, .8, 1-3*CS, 1+3*CS, 1.3, 2, 5, 30, 1e3, 1e5):
            a = A0(Rq, P, w, i)
            u = lambda t: P(w, i, 1+t, 1); h = CS/2000; ts = np.arange(-CS, CS+h/2, h)
            F = np.array([(1-chi(abs(t), CS))*u(t) for t in ts]); F2 = np.gradient(np.gradient(F, h, edge_order=2), h, edge_order=2)
            Lq = quad(lambda t: np.log(abs(t))*np.interp(t, ts, F2), -CS, CS, points=[0, -CS/2, CS/2], limit=2000)[0]
            Pz = P(w, i, 1.0, 1); e1 = max(e1, abs(a-Lq)/(Pz/CS)); hq = max(hq, abs(a)/Pz*CS)
            b = A0(RS, P, w, i)/Pz; hi = max(hi, b); lo = min(lo, b)
    print(f'alpha={al:.2f} kappas=({ks[0]:.2f},{ks[1]:.2f}) p={p:.2f} c*={CS:.4f}: (4.4) error/(P/c*) = {e1:.1e};  c*|A0[chi q]|/P <= {hq:.2f};  A0[chi S]/P in [{lo:.2f},{hi:.2f}]')
