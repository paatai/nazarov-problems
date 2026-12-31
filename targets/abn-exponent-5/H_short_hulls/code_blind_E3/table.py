# Curated by Paata Ivanisvili
# Table Phi (step function) for lambda = .89/1.08 and check of the closure condition (C') cell by cell, with monotone enlargement of the blocks (floating point levels).
import numpy as np, sys, warnings; warnings.filterwarnings('ignore')
from multiprocessing import Pool
from lev3 import lev3, Mker, TAB
from two import V2
LAM = .89/1.08; SAFE = 1e-4          # relative safety margin for the floating point levels
def levend(b, h, y, n=24):            # 2 max of u over the last part of length b of the left block of [1+b | h | y]
    A = 1+b; sg, J, Uc, sq, Uq, wq, Sf = TAB[n]; hh = y/2; c = h+hh; x = c+hh*sg; Q = c+hh*sq
    M = (J+1)*Uc/hh-(Mker(A, x[:, None], Q[None, :])*(wq*hh)[None, :]) @ Uq; co = np.linalg.solve(M, (x+A/2)/np.sqrt(x*(x+A)))
    uy = np.sin(np.arccos(sq))*(Uq @ co); wy = np.pi/(len(sq)+1)*np.sin(np.arccos(sq))*hh        # int over Y of u(y) g(y) dy
    t = b*np.linspace(0, 1, 60)[1:]**2; X = -t; u = np.sqrt(-X*(X+A))+(wy[None]*uy[None]*np.sqrt(-X[:, None]*(X[:, None]+A)/(Q[None]*(Q[None]+A)))/(Q[None]-X[:, None])/np.pi).sum(1)
    return 2*u.max()
def G1(mu):
    lo, hi = 1e-9, 3.
    for _ in range(50):
        g = np.sqrt(lo*hi); lo, hi = (g, hi) if V2(mu, g) > LAM*(g+mu) else (lo, g)
    return hi
def start(mu, a=1/6):
    lo, hi = 1e-9, 3.
    for _ in range(50):
        G = np.sqrt(lo*hi); lo, hi = (G, hi) if lev3(a*G, mu) > (1-2*a)*LAM*G*(1-SAFE) else (lo, G)
    return hi
def build(mu0=1e-4, mubar=.36, c0=1.1, dens=12., beta=.55):
    P1 = start(mu0); g0 = G1(mu0); m = [0., mu0]; Ph = [0., P1]
    while m[-1] < mubar:
        l = LAM*(Ph[-1]+m[-1]); mn = m[-1]+l*l/dens; c = c0+(P1/g0-c0)*(mu0/mn)**beta+max(0, .9*(mn-.1)); m.append(mn); Ph.append(max(Ph[-1], c*G1(mn)))
    return np.array(m), np.array(Ph)
FR = [0, .3, .55, .75, .9, 1.]
def check(args):
    j, m, Ph = args; P = Ph[j]; mj = m[j]; l = LAM*(P+m[j-1])*(1-SAFE); evals = 0
    if lev3(P, mj) > l: return j, False, 'single', 0
    lo, hi = 1e-6*P, P                       # smallest r_a for which one block of mass m_j is allowed
    for _ in range(30): c = np.sqrt(lo*hi); lo, hi = (c, hi) if lev3(c, mj) > l else (lo, c)
    rb = hi*1.0001; cells = [(rb, P, None)]
    for it in range(60):
        ok = False; idx = np.nonzero(Ph[:j] < P-rb)[0]
        cand = [i for i in idx if i <= j-1]; cand = cand[::-1][:400]
        sel = sorted(set(cand[int(k)] for k in np.linspace(0, len(cand)-1, 14)**1.0))[::-1] if cand else []
        def good(ra, i):
            h = P-rb-Ph[i]; B = mj-m[i]
            if ra <= 0: return all(levend(B*FR[k+1], h, mj-B*FR[k]) <= l for k in range(len(FR)-1)[::-1])
            return all(lev3(ra, B*FR[k+1], h, mj-B*FR[k]) <= l for k in range(len(FR)-1)[::-1])
        best = None
        for i in sel:
            if good(0., i): return j, True, cells+[(0., rb, i)], it
            top = .985 if best is None else best[0]/rb*.97
            if not good(top*rb, i): continue
            lo, hi = 0., top
            for _ in range(5):
                f = (lo+hi)/2
                if good(f*rb, i): hi = f
                else: lo = f
            best = (hi*rb, i)
        if best is None: return j, False, ('stuck', rb/P), it
        cells.append((best[0], rb, best[1])); rb = best[0]
    return j, False, 'too many', it
if __name__ == '__main__':
    c0 = float(sys.argv[1]) if len(sys.argv) > 1 else 1.1; mub = float(sys.argv[2]) if len(sys.argv) > 2 else .36; m, Ph = build(c0=c0, mubar=mub); print('cells', len(m)-1, 'Phi_1', Ph[1], 'G1', G1(m[1]), flush=True)
    step = int(sys.argv[3]) if len(sys.argv) > 3 else 1; js = list(range(2, len(m), step))
    with Pool(8) as p: res = p.map(check, [(j, m, Ph) for j in js], chunksize=2)
    bad = [(r[0], round(m[r[0]], 5), r[2]) for r in res if not r[1]]; print('checked', len(res), 'bad', len(bad), bad[:12]); np.savez('table_%.2f.npz' % c0, m=m, Ph=Ph)
    print('Phi at .015,.03,.045,.05,.06,.08,.1,.12,.136,.2,.35:', [round(float(Ph[np.searchsorted(m, x)]), 4) for x in [.015, .03, .045, .05, .06, .08, .1, .12, .136, .2, .35] if x < m[-1]])
