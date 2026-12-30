# Curated by Paata Ivanisvili
# N121, audit 2, Part B: test of the whole chain on polygons (floating point; not a proof).  For every polygon (perimeter 1) the program finds the point (t,q)
# of the path (B.6(b),(c)), the arc D, and tests (B.3), (B.4), (B.5), (B.6), the admissibility of D, and W <= Gamma*diam.  Usage: python3 own_partB_bodies.py N seed [largest number of edges of the arc]
import sys, numpy as np
from scipy.optimize import brentq
N, seed = int(sys.argv[1]), int(sys.argv[2]); NE = int(sys.argv[3]) if len(sys.argv) > 3 else 60; rng = np.random.default_rng(seed); pi = np.pi
A = lambda c: np.arctanh(np.sin(c)); kf = lambda c: (pi-c-np.sin(c))/(A(c)+np.tan(c)); tf = lambda c: 1-(c+kf(c)*np.tan(c))/pi
H = lambda k, c: .5*k*k*(np.tan(c)/np.cos(c)+A(c))-np.sin(c)
G = 0.2549583471449; k2, t2 = kf(1.2), tf(1.2); f = lambda q: (pi/2-q)*np.tan(q); q2 = .746
qm = lambda k: 0. if k >= 1 else brentq(lambda q: f(q)-(1-k), 1e-9, pi/2-1e-9)
def path(s):                              # s in [0,5] -> t, q, k
    if s < 1: q = pi/2+(q2-pi/2)*s; return .372, q, (0. if s == 0 else 1-f(q))
    if s < 2: return .372+(t2-.372)*(s-1), q2, k2
    if s < 3: return t2, q2+(qm(k2)-q2)*(s-2), k2
    if s < 4: c = 1.2-.5*(s-3); return tf(c), qm(kf(c)), kf(c)
    return tf(.7)+(.5-tf(.7))*(s-4), 0., 1.
def chik(k, X): return min(max(X, -pi/2), pi/2) if k <= 0 else brentq(lambda c: (c-X)*np.cos(c)+k*np.sin(c), 0, pi/2)
def U(k, t):
    return -1/pi+pi/2*(.5-t)**2+k if k <= 1e-6 else H(k, chik(k, pi*(1-t)))/pi
def norm(l, ph):                          # close the polygon: change the lengths minimally (positive), perimeter 1, sort by angle in (-pi,pi]
    ph = (ph+pi) % (2*pi)-pi; o = np.argsort(ph); l, ph = l[o].copy(), ph[o]
    for _ in range(60):
        B = np.vstack([np.cos(ph), np.sin(ph)])*np.sqrt(l); r = (B*np.sqrt(l)).sum(1)
        if np.abs(r).max() < 1e-15: break
        l = l-np.sqrt(l)*(B.T @ np.linalg.lstsq(B @ B.T, r, rcond=None)[0]); l = np.maximum(l, 1e-300)
    return l/l.sum(), ph
def KD(n, eps):
    c = brentq(lambda c: 0*c+(c-1.02531211811676), 1, 1.1); k = kf(c); g = np.linspace(-c, c, n+1); x = (g+k*np.tan(g))/(2*pi); return np.r_[tf(c), np.diff(x)], np.r_[0, pi+(g[1:]+g[:-1])/2]
def sample():
    r = rng.integers(8)
    if r == 0: n = rng.integers(3, 9); return rng.exponential(size=n), rng.uniform(-pi, pi, n)
    if r == 1: n = rng.integers(3, 6); return rng.exponential(size=n)**3, rng.choice([0, pi], n)+rng.normal(size=n)*10**rng.uniform(-3, 0)
    l, p = KD(rng.integers(2, NE), 0); e = 10**rng.uniform(-4, -.3)
    if r == 2: return l*np.exp(e*rng.normal(size=len(l))), p+e*rng.normal(size=len(l))
    if r == 3: m = rng.integers(2, 6); w = rng.dirichlet(np.ones(m))*l[0]; return np.r_[w, l[1:]], np.r_[e*rng.normal(size=m), p[1:]]
    if r == 4: return np.r_[l, e*rng.exponential(size=3)], np.r_[p, rng.uniform(-pi, pi, 3)]
    if r == 5: l[0] *= rng.uniform(.3, 1.6); return l, p
    if r == 6: q = rng.uniform(0, 1.5); return np.r_[l[0]*rng.uniform(.2, .8), .1*rng.exponential(size=2), l[1:]], np.r_[0, q, -q, p[1:]]
    c = rng.uniform(.6, 1.45); k = kf(c); g = np.linspace(-c, c, 31); x = (g+k*np.tan(g))/(2*pi); return np.r_[tf(c), np.diff(x)], np.r_[0, pi+(g[1:]+g[:-1])/2]
cnt = np.zeros(6, int); slack = {k: 9. for k in ("B.4", "B.5", "B.6", "W-Gamma*diam")}; best = 0; closed = 0; skipped = 0
for it in range(N):
    l, ph = norm(*sample())
    if (l < 1e-13).any(): m = l > 1e-13; l, ph = l[m], ph[m]
    if len(l) < 3 or abs((l*np.exp(1j*ph)).sum()) > 1e-12 or max(np.diff(np.r_[ph, ph[0]+2*pi])) > pi+1e-12: skipped += 1; continue
    Nq = lambda q: l[np.abs(ph) <= q+1e-13].sum(); s0 = np.r_[0, np.cumsum(l)]; e = np.exp(1j*ph); z = np.r_[0, np.cumsum(l*e)][:-1]; diam = np.abs(z[:, None]-z[None]).max()
    W0 = (np.sin(ph)*(ph*l-pi*(s0[1:]**2-s0[:-1]**2))).sum()
    if Nq(pi/2) <= .372: t, q, k = Nq(pi/2), pi/2, 0.; cnt[0] += 1
    else:
        a, b = 0., 5.
        for _ in range(60):
            m = (a+b)/2; p = path(m); a, b = (m, b) if p[0] < Nq(p[1]) else (a, m)        # monotone: t(s)-N(q(s)) is nondecreasing
        t, q, k = path(a); cnt[1+min(int(a), 4)] += 1
    inner = np.abs(ph) < q-1e-9; edge = np.abs(np.abs(ph)-q) <= 1e-9; edge = edge if q > 1e-9 else np.abs(ph) < 1e-9; inner &= ~edge
    need = t-l[inner].sum(); tot = l[edge].sum(); assert -1e-9 <= need <= tot+1e-9, ("no admissible arc", t, q, need, tot)
    i = np.where(inner | edge)[0]; i0, i1 = i.min(), i.max(); L0, L1 = s0[i0], s0[i1+1]; extra = tot-need                   # shorten at the ends: phi=-q at the left, phi=q at the right (the lowest point stays in D)
    cutl = min(extra, l[i0]) if edge[i0] and ph[i0] < 1e-9 else 0.; cutr = extra-cutl
    if cutr > 1e-12: assert edge[i1] and cutr <= l[i1]+1e-9
    L0 += cutl; L1 -= cutr; mid = (L0+L1)/2; br = np.unique(np.r_[s0, L0, L1]); lo, hi = br[:-1], br[1:]; w = hi-lo; m = w > 1e-12; lo, hi, w = lo[m], hi[m], w[m]; c = (lo+hi)/2; p = ph[np.minimum(np.searchsorted(s0, c)-1, len(ph)-1)]
    D = (c > L0) & (c < L1); th = p[D]; wd = w[D]; V = ~D; pu = np.where(c < L0, p+2*pi, p)[V]; cu = np.where(c < L0, c+1, c)[V]; wu = w[V]; chi = pu-pi; x = 2*pi*(cu-mid-.5)
    assert np.abs(th).max() <= q+1e-8 and np.abs(chi).max() <= pi-q+1e-8, "not admissible"
    IU = (wu*(x-chi)*np.sin(chi)).sum(); ID = (wd*(th-2*pi*(c[D]-mid))*np.sin(th)).sum(); closed = max(closed, abs(IU+ID-W0), abs((wu*np.cos(chi)).sum()-(wd*np.cos(th)).sum()), abs(t-wd.sum()))
    S = np.sin(chik(k, pi*(1-t))); assert np.sin(q) <= S+1e-12; P = pi*t/2/S; E = lambda v: (wd*v).sum()/wd.sum(); sg = np.sin(th); a = np.abs(sg[:, None]-sg[None]); ww = wd[:, None]*wd[None]/wd.sum()**2
    B4 = U(k, t)+(1-k)*t*E(np.cos(th))-pi*t*t/2/S*E(sg)**2; el = (q/np.sin(q) if q > 0 else 1.)-(1-k)/(1+np.cos(q)); third = t*np.sin(q)**2*max(el-P, 0)
    B5 = U(k, t)+(1-k)*t+third+t*(ww*(.5*P*a*a-P*S*a)).sum(); be = 1. if q == 0 else min(1., max(0., P*(S/np.sin(q)-1)/G)); B6 = U(k, t)+(1-k)*t-G*((1-be)/pi+be*t)+third
    for n, v in (("B.4", B4-IU), ("B.5", B5-W0), ("B.6", B6-(W0-G*diam)), ("W-Gamma*diam", G*diam-W0)): slack[n] = min(slack[n], v)
    assert B6 <= 1e-9, ("right side of (B.6) positive", t, q, k, B6); best = max(best, W0/diam/2/pi)
print("polygons:", N-skipped, " cases I, II, II', II'', III, IV:", cnt, "\nsmallest slack:", {k: float("%.3g" % v) for k, v in slack.items()}, " consistency error %.1e" % closed, "\nlargest <c-s,u>/diam: %.10f   C_D = %.10f" % (best, G/2/pi))
