# Curated by Paata Ivanisvili
# Own test for the audit of N162, constructor_B2: identity (6.6) and Lemma 6 (slack only on the ray of z) on infinite stars.
# Rays at the angles th[0..k-1] (sectors between neighbours, each a separate component); z = 1 on ray iz, d(z) = 1.
import numpy as np
from scipy.integrate import quad
import warnings; warnings.filterwarnings('ignore')
def star(th):
    k = len(th); al = [(th[(i+1) % k]-th[i]) % (2*np.pi) or 2*np.pi for i in range(k)]; ks = [np.pi/a for a in al]  # sector i: rays i, i+1
    def P(a, i, b, j):
        s = 0.0
        for q in range(k):
            r1, r2 = q, (q+1) % k; K = ks[q]; A, B = a**K, b**K; w = K*K*(a*b)**(K-1)/np.pi
            if k == 1: s += 2*w/(A-B)**2+2*w/(A+B)**2; continue
            if i == j and i in (r1, r2): s += w/(A-B)**2
            elif i != j and {i, j} == {r1, r2}: s += w/(A+B)**2
        return s
    return ks, P
def chi(r, cs):
    t = min(max((r-cs/2)/(cs/2), 0), 1); return t*t*t*(10-15*t+6*t*t)
def A0(R, P, w, i, k, CS):
    Rw = R(w, i); f = lambda h: (R(w+h, i)-Rw)*P(w, i, w+h, i)+(R(w-h, i)-Rw)*P(w, i, w-h, i)
    m = w/2; pts = sorted({x for x in (abs(w-1), abs(w-1)/2, abs(abs(w-1)-CS), abs(abs(w-1)-CS/2), m/100, m/10) if 1e-9 < x < m})
    s = quad(f, 1e-7*w, m, points=pts or None, limit=800, epsabs=1e-12)[0]
    g = lambda t, j: (R(np.exp(t), j)-Rw)*P(w, i, np.exp(t), j)*np.exp(t)
    seg = [(-60, np.log(w/2), i), (np.log(1.5*w), 60, i)]+[(-60, 60, j) for j in range(k) if j != i]
    for lo, hi, j in seg:
        q = [lo]+sorted({x for x in (np.log(w), 0, np.log(1-CS), np.log(1+CS), np.log(1-CS/2), np.log(1+CS/2)) if lo < x < hi})+[hi]
        s += sum(quad(g, a, b, args=(j,), limit=400, epsabs=1e-13)[0] for a, b in zip(q[:-1], q[1:]))
    return s
pi = np.pi
cases = {'T, z on bar': ([0, pi, 1.5*pi], 0), 'T, z on stem': ([0, pi, 1.5*pi], 2), 'cross': ([0, pi/2, pi, 1.5*pi], 0), 'Y sharp': ([0, .5, 3.5], 0),
         'star5 uneven': ([0, .6, 1.9, 3.0, 5.2], 1), 'free end': ([0], 0)}
for name, (th, iz) in cases.items():
    ks, P = star(th); k = len(th); p = 2.5+max(ks); m1 = max(3, p); mn = min([ (th[(i+1) % k]-th[i]) % (2*pi) or 2*pi for i in range(k)]+[pi/2]); CS = .04*np.sin(min(mn, pi/2))
    pos = lambda b, j: b*np.exp(1j*(th[j]-th[iz])); q = lambda b, j: (1/(pos(b, j)-1)**2).real
    Rq = lambda b, j: (chi(abs(b-1), CS)*q(b, j) if abs(b-1) > CS/2 else 0.0) if j == iz else q(b, j)
    F = lambda x: x**m1/(1+x*x)**((m1+p)/2); RS = lambda b, j: F(b)*chi(abs(b-1), CS) if j == iz else 0.0
    e1 = hi = ea = 0; lo = 0; far = 0; nrel = 0
    for i in range(k):
        for w in (1e-4, 1e-2, .1, .4, .8, 1-3*CS, 1+3*CS, 1.3, 2, 5, 30, 1e3):
            a = A0(Rq, P, w, i, k, CS); Pz = P(w, i, 1.0, iz); h = CS/2000; ts = np.arange(-CS, CS+h/2, h)
            G = np.array([(1-chi(abs(t), CS))*P(w, i, 1+t, iz) for t in ts]); G2 = np.gradient(np.gradient(G, h, edge_order=2), h, edge_order=2)
            Lq = quad(lambda t: np.log(abs(t))*np.interp(t, ts, G2), -CS, CS, points=[0, -CS/2, CS/2], limit=2000)[0]
            b = A0(RS, P, w, i, k, CS)
            if Pz == 0: far = max(far, abs(a)*w*w, abs(b)*w*w); continue
            ea = max(ea, abs(a-Lq)*max(1, w*w)/max(1, 1/abs(w-1)**2))
            if Pz > 1e-4*min(1, w**-2): e1 = max(e1, abs(a-Lq)/(Pz/CS)); nrel += 1
            hi = max(hi, b/Pz); lo = min(lo, b/Pz)
    print(f'{name:13s} kappas {np.round(ks,2)}: (6.6) relative error {e1:.1e} ({nrel} points with P not tiny), absolute error {ea:.1e}; A0[chi S]/P in [{lo:.2f},{hi:.2f}]; rays with P=0: |A0| w^2 <= {far:.1e}')
