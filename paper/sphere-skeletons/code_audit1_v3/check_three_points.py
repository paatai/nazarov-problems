"""Curated by Paata Ivanisvili.  Direct test of Theorem 1.10: random triples on S^2; critical points of U = sum log|x-a_i| from the tangential gradient on S^2, separatrices by integration of the flow on S^2."""
import numpy as np
from scipy.optimize import fsolve
rng = np.random.default_rng(7)
def F(x, A): d = x-A; g = (d/(d*d).sum(1)[:, None]).sum(0); return g-(g@x)*x                       # tangential gradient
def crit(A):
    out = []
    for _r in range(3):
        Q = np.linalg.qr(rng.standard_normal((3, 3)))[0]
        for q in crit1(A@Q.T, 60):
            q = q@Q
            if not any(np.linalg.norm(q-c) < 1e-6 for c in out): out.append(q)
    return out
def crit1(A, tries):
    N = len(A); z = (A[:, 0]+1j*A[:, 1])/(1-A[:, 2]); p = np.poly(z); dp = np.polyder(p); out = []
    f = lambda v: (lambda w: (lambda s: [s.real, s.imag])(dp@w**np.arange(len(dp)-1, -1, -1)*(1+abs(w)**2)-N*np.conj(w)*(p@w**np.arange(len(p)-1, -1, -1))))(v[0]+1j*v[1])
    for _ in range(tries):
        y = rng.standard_normal(3); y /= np.linalg.norm(y); w = (y[0]+1j*y[1])/(1-y[2]); s, info, ok, _m = fsolve(f, [w.real, w.imag], full_output=True, xtol=1e-13)
        if ok != 1 or np.hypot(*info['fvec']) > 1e-9: continue
        w = s[0]+1j*s[1]; q = np.array([2*w.real, 2*w.imag, abs(w)**2-1])/(1+abs(w)**2)
        if min(np.linalg.norm(q-A, axis=1)) < 1e-6 or any(np.linalg.norm(q-c) < 1e-6 for c in out): continue
        out.append(q)
    return out
def hess(x, A):
    e1 = np.cross(x, [1, 0, 0] if abs(x[0]) < .8 else [0, 1, 0]); e1 /= np.linalg.norm(e1); e2 = np.cross(x, e1); h = 1e-5; E = np.array([e1, e2]); n = lambda y: y/np.linalg.norm(y)
    H = np.array([[(F(n(x+h*b), A)-F(n(x-h*b), A))@c/(2*h) for b in E] for c in E]); return (H+H.T)/2, E
def down(x, A, tmax=100000):
    for _ in range(tmax):
        d = np.linalg.norm(x-A, axis=1); i = d.argmin()
        if d[i] < .02: return i
        h = .02*min(1, d[i]); g = lambda y: (lambda v: -v/(np.linalg.norm(v)+1e-300))(F(y/np.linalg.norm(y), A)); sp = min(1, 50*np.linalg.norm(F(x, A))); hh = h*max(sp, .05)
        k1 = g(x); k2 = g(x+hh/2*k1); k3 = g(x+hh/2*k2); k4 = g(x+hh*k3); x = x+hh/6*(k1+2*k2+2*k3+k4); x /= np.linalg.norm(x)
    return -1
cnt = {}; bad = 0
for trial in range(160):
    A = rng.standard_normal((3, 3)); A /= np.linalg.norm(A, axis=1)[:, None]
    if trial % 3 == 0: A = A*[1, 1, .15]; A /= np.linalg.norm(A, axis=1)[:, None]                  # near a great circle: more often two maxima
    if trial >= 120: th = 2*np.pi*np.arange(3)/3+.25*rng.standard_normal(3); A = np.stack([np.cos(th), np.sin(th), .12*rng.standard_normal(3)], 1); A /= np.linalg.norm(A, axis=1)[:, None]
    C = crit(A); M = 0; edges = []
    for c in C:
        H, E = hess(c, A); lam, V = np.linalg.eigh(H)
        if lam[1] < 0: M += 1
        elif lam[0] < 0:
            u = V[:, 0]@E; ends = sorted(down((c+s*1e-3*u)/np.linalg.norm(c+s*1e-3*u), A) for s in (1, -1)); near = sorted(np.argsort(np.linalg.norm(c-A, axis=1))[:2]); edges.append(tuple(ends))
            if ends != near: bad += 1; print("DISAGREEMENT with (a)", trial, ends, near)
    if len(edges) != 1+M: print("count", trial, M, len(edges)); continue
    side = {(i, j): np.linalg.norm(A[i]-A[j]) for i in range(3) for j in range(i+1, 3)}; short = sorted(sorted(side, key=side.get)[:2])
    ok = sorted(edges) == (short if M == 1 else sorted(side)); bad += not ok; cnt[M] = cnt.get(M, 0)+1
    if not ok: print("DISAGREEMENT with (b)", trial, M, edges, short)
print("triples by number of maxima:", cnt, " disagreements with Theorem 1.10:", bad)
