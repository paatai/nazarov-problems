# Curated by Paata Ivanisvili
"""Search (floating point, linear programs) for the witnesses in matrix_witnesses.txt; nothing here is part of the proof,
matrix_verify.py certifies the result.   Usage:
  python3 matrix_search.py search "range(23,58)" out.txt     witnesses for d_n <= 1-gamma <= .026, near rows for 47..52, pair rows (@)
  python3 matrix_search.py primal matrix_witnesses.txt        cross-check: worst eigenvalue distribution for fixed q (must be < 0)"""
import sys, json
import numpy as np
from math import *
from scipy.optimize import linprog, brentq
import base
TAU = 1.35; KL = .37868; US = [.09, .13, .17, .21, .25, .30]
def consts(n):
    c = dict(M=float(base.M(n)), g=float(base.g(n)), Rn=float(base.Rn(n))); c['L0'] = 8*(n+1)/((n+2)*(n+3)); c['D0'] = (4*n+2)/((n+2)*(n+3))
    rho = (n+2)**2/(n*(n+4)); c['rho'] = rho; c['C'] = 1-(rho*(1+c['D0'])-1)/(rho*c['L0']); cs = 1.16
    c['eps'] = 1e-5*(3+floor(1e5*(2*n+1+n*(cs-1))*(cs-1)**2/(cs**n-1-n*(cs-1)))); return c
def J(c, q, w, l): return w+c['eps']*(1-w)+TAU*(q-w)+l*(1+2.15*(1-w))
def H(q): return 0 if q in (0, 1) else -q*log(q)-(1-q)*log(1-q)
def Kf(q, x): return (q*np.log(q/x) if q > 0 else 0)+((1-q)*np.log((1-q)/(1-x)) if q < 1 else 0)
def Dfun(p, pp, x):
    out = np.zeros_like(x); a = x < p; out[a] = np.maximum(Kf(p, x[a])-KL, 0)
    if pp < 1: b = x > pp; out[b] = np.maximum(Kf(pp, x[b])-KL, 0)
    return out
def best_t(p, pp):
    best = None
    if pp >= 1: return None
    rhs = 1+pp*log(pp)/(1-pp)
    for t in np.linspace(-log(p)+1e-6, 6, 1200):
        f = t-1+exp(-t)
        if f < (1-pp)*t*(1-1e-9) and (t-2+(t+2)*exp(-t))/f <= rhs-1e-9:
            eta = (1-p)**2*((t*t-2*f)/f**2-1)
            if best is None or eta < best[1]: best = (t, eta)
    return best
def kinks(p, pp):
    out = []; f = lambda q, x: float(Kf(q, x))-KL
    if f(p, 1e-12) > 0: out.append(brentq(lambda x: f(p, x), 1e-12, p*(1-1e-12), xtol=1e-15))
    if pp < 1 and f(pp, 1-1e-13) > 0: out.append(brentq(lambda x: f(pp, x), pp, 1-1e-13, xtol=1e-15))
    return out
XF = np.unique(np.concatenate([np.geomspace(1e-7, .05, 1500), np.linspace(.05, .9999999, 3000)]))
XC = np.unique(np.concatenate([np.geomspace(1e-7, .05, 45), np.linspace(.05, .9999999, 70)]))
def lp(n, c, beta, w0, R, l, p, pp):
    """dual certificate for q in [p,p']; cutting planes on a fine grid with the exact kinks of the entropy term"""
    z = 1-R*R*(1-p); Y = pp-p; L0, D0 = c['L0'], c['D0']; J0 = J(c, p, w0, l); q = best_t(p, pp); us = US if q else []; nv = 5+len(us)
    def rows(x):
        r = np.zeros((len(x), nv)); r[:, 0] = -1; r[:, 1] = -(x-z); r[:, 2] = -(x-z)**2; r[:, 3] = -Dfun(p, pp, x)
        for i, u in enumerate(us): r[:, 4+i] = -np.maximum(p+c['C']*u-x, 0)**2
        return r, np.log(x+l)
    ks = kinks(p, pp); nb = np.array([k*(1+e) for k in ks for e in (-3e-5, -1e-5, -2e-6, 0, 2e-6, 1e-5, 3e-5)]); ex = [p, min(pp, .9999999)]
    RF, BF = rows(np.unique(np.concatenate([XF, nb[(nb > 0) & (nb < 1)], ex]))); RC, BC = rows(np.unique(np.concatenate([XC, ks, ex]))); A = []; b = []
    for y in (0, Y): r = np.zeros(nv); r[1] = 1; r[2] = 2*(R*R*y-(L0/D0)*(1-R*R)*(1-p-y)); A.append(r[None]); b.append([-1e-7])
    b0 = log(J0)+2/n*log(beta*w0)
    for y in (0, Y):
        qq = p+y; r = np.zeros(nv); r[0] = 1; r[1] = R*R*y; r[2] = (R*R*y)**2+L0*qq*(1-qq)-(L0/D0)*((1-R*R)*(1-qq))**2; r[3] = 2/n*(H(p)+y*log((1-p)/p))
        for i, u in enumerate(us): r[4+i] = c['rho']*L0*q[1]+c['C']*u*u
        r[-1] = -1; A.append(r[None]); b.append([-(b0+TAU*y/J0)])
    cost = np.zeros(nv); cost[-1] = 1; bd = [(None, None)]*2+[(0, None)]*(2+len(us))+[(None, None)]
    for _ in range(8):
        res = linprog(cost, A_ub=np.vstack(A+[RC]), b_ub=np.concatenate(b+[BC]), bounds=bd, method='highs')
        if res.status != 0: return None, None, q
        if res.x[-1] > .02: return res.x[-1], res.x, q
        v = RF@res.x-BF; m = v.max()
        if m < 2e-6: break
        ix = [i for i in range(len(v)) if v[i] > 5e-7 and (i == 0 or v[i] >= v[i-1]) and (i == len(v)-1 or v[i] >= v[i+1])]
        RC = np.vstack([RC, RF[ix]]); BC = np.concatenate([BC, BF[ix]])
    x = res.x.copy(); s = max(m, 0)+4e-6; x[0] += s; x[-1] += s; return x[-1], x, q
def pj(n, j, z):
    s = (1-z)**(j+1)/(j+1)
    for i in range(j+1):
        c = factorial(j)/factorial(j-i)*n**i
        for r in range(1, i+1): c /= n+r
        s = s+c*(1-z)**(j-i)*z**(i+1)
    return s
class Pair:                              # test (6.3)
    def __init__(s, n, l=1.04):
        s.n, s.l = n, l; M = float(base.M(n)); z = np.linspace(0, 1, 2001); p1, p2, p4 = (pj(n, j, z) for j in (1, 2, 4))
        s.X = (n+1)**2/(n*n*(n+2))*M*M*p1**2/p2; s.H = (n+4)*p4/(3*(n+2)*p2**2); s.cm = 1/((n+1)*(n+3)); s.cp = 3*s.cm/(n+5)
    def solve(s, k, beta, cap=None):
        r = k*np.sqrt(s.X); rl = np.linspace(0, r[-1], 800); rr = np.concatenate([r, rl]); HH = np.concatenate([s.H, 2*np.ones_like(rl)])
        P = rr**3/k-rr-rr**(s.n+2)/(4*beta*s.l)*(s.cm*(rr-s.l)**2+s.cp*(rr+s.l)**2)
        res = linprog([0, 0, -1], A_ub=np.column_stack([rr**2-1, 1-rr**4*(2-HH), np.ones_like(rr)]), b_ub=P, bounds=[(None, None), (0, cap), (None, None)], method='highs')
        return (-res.fun, res.x) if res.status == 0 else (None, None)
    def minbeta(s, k, lo=1e-4, hi=.2, tol=1e-3):
        v, x = s.solve(k, hi)
        if v is None or v <= 0: return None
        while hi/lo > 1+tol:
            m = sqrt(lo*hi); v, x = s.solve(k, m)
            if v is not None and v > 2e-6: hi = m
            else: lo = m
        return hi
def cover(n, c, beta, w0, R, l, margin=2e-4, maxint=14):
    out = []; p = w0
    while p < 1:
        def tr(pp): s, x, q = lp(n, c, beta, w0, R, l, p, pp); return s is not None and s < -margin, (s, x, q)
        ok, res = tr(1.); hi = 1.
        if not ok:
            best = None
            for w in (.2, .12, .08, .05, .03, .02, .012, .007, .004):
                if p+w < .9995:
                    ok, res = tr(round(p+w, 6))
                    if ok: best = (round(p+w, 6), res); break
            if best is None: return None
            lo = best[0]; up = min(1-1e-3, p+(best[0]-p)*1.7)
            for _ in range(4):
                m = round((lo+up)/2, 6); ok, res = tr(m)
                if ok: best = (m, res); lo = m
                else: up = m
            hi, res = best
        out.append((p, hi, res)); p = hi
        if len(out) > maxint: return None
    return out
D = lambda x, k: format(round(x, k), '.%df' % k)
def run(n, near=False):
    c = consts(n); P = Pair(n); d0, dend = (0., .004) if near else (float(base.dn(n)), .026); rows = []; di = d0
    while di < dend-1e-12:
        k = 1-di; tm = None
        if di == 0: beta = .1003 if near else .0813
        else: b = P.minbeta(k); beta = 1e-3 if b is None else ceil(b*1.01e6)/1e6; tm = P.solve(k, beta, 50.)[1]
        R = ceil(k*c['Rn']*1e8)/1e8+1e-8; found = None
        for step in (.026, .02, .016, .012, .01, .008, .006, .005, .004, .003, .0025, .002, .0015, .001, .0007, .0005, .0003, .0002, .0001):
            do = min(dend, round(di+step, 7)); w = (1-do)**(n*(1+c['g'])/5)
            if not near: w = max(w, ((1-do)/(1-d0))**n)
            w0 = floor(w*1e8)/1e8-1e-8
            if n*w0*(TAU+c['eps']-1) <= 2*J(c, 1, w0, .02): continue
            for l in (.009, .02, .004):
                cv = cover(n, c, beta, w0, R, l)
                if cv is not None: found = (l, w0, cv); break
            if found: break
        if found is None: raise RuntimeError((n, di))
        l, w0, cv = found; r = dict(n=n, near=near, di=repr(round(di, 7)), do=repr(round(do, 7)), beta=repr(round(beta, 6)), w0=D(w0, 8), R=D(R, 8), l=repr(l))
        if tm is not None: r['t'], r['mu'] = D(tm[0], 8), D(tm[1], 8)
        r['q'] = []
        for i, (p, pp, (s, x, q)) in enumerate(cv):
            e = dict(p=r['w0'] if i == 0 else repr(round(p, 6)), pp=repr(round(pp, 6)) if pp < 1 else '1', x=[D(x[0]+1e-8, 9), D(x[1], 9)]+[D(max(v, 0), 9) for v in x[2:-1]])
            if q: e['t'] = D(q[0], 8)
            r['q'].append(e)
        rows.append(r); di = do
    return rows
def primal(n, c, beta, w0, R, l, q):
    xg = np.unique(np.concatenate([np.geomspace(1e-6, .05, 60), np.linspace(.05, .9999, 160)])); b0 = log(J(c, q, w0, l))+2/n*log(beta*w0); L0, D0 = c['L0'], c['D0']
    K = np.maximum(Kf(q, xg)-KL, 0); best = -9; bt = best_t(q, q) if q < .9999 else None
    for m in np.linspace(max(1-R*R*(1-q), 0), min(1, q+sqrt(D0*q*(1-q))+1e-9), 14):
        v = L0*(q*(1-q)-(m-q)**2/D0)
        if v < 0: continue
        A = [xg**2, K]; b = [v+m*m, 2*H(q)/n]
        if bt:
            for u in US+[0, .05, .35, .4]: A.append(np.maximum(q+c['C']*u-xg, 0)**2); b.append(c['rho']*L0*bt[1]+c['C']*u*u)
        r = linprog(np.log(xg+l), A_ub=np.array(A), b_ub=np.array(b), A_eq=np.array([np.ones_like(xg), xg]), b_eq=[1, m], bounds=(0, None), method='highs')
        if r.status == 0: best = max(best, b0-r.fun)
    return best
if __name__ == "__main__":
    if sys.argv[1] == 'search':
        f = open(sys.argv[3], 'w'); f.write('# Curated by Paata Ivanisvili\n# witnesses for matrix_verify.py: one JSON row per interval of 1-gamma; lines with @ : pair test at k=.996\n')
        for n in eval(sys.argv[2]):
            for near in ([False, True] if 47 <= n <= 52 else [False]):
                rows = run(n, near); print(n, 'near' if near else '', len(rows), sum(len(r['q']) for r in rows), flush=True)
                for r in rows: f.write(json.dumps(r)+'\n')
            if 47 <= n <= 52:
                P = Pair(n); b = P.minbeta(.996, 1e-3, .2, 1e-5); beta = round((b+.034389)/2, 6); v, x = P.solve(.996, beta); f.write('@'+json.dumps(dict(n=n, beta=repr(beta), t=D(x[0], 8), mu=D(x[1], 8)))+'\n')
            f.flush()
    else:
        rows = [json.loads(s) for s in open(sys.argv[2]) if s.startswith('{')]
        for n in sorted(set(r['n'] for r in rows)):
            c = consts(n); o = [max(primal(n, c, *[float(r[k]) for k in ('beta', 'w0', 'R', 'l')], q) for q in np.linspace(float(r['w0']), 1-1e-6, 9)) for r in rows if r['n'] == n]
            print(n, 'largest primal value: %.4f' % max(o), flush=True)
