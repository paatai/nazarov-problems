# Curated by Paata Ivanisvili
# Piecewise linear table Phi, lambda = .89/1.08, and check of the closure condition (C') on every cell mu in [m_{j-1},m_j] (floating point levels, relative safety margin SAFE).
import numpy as np, sys, warnings; warnings.filterwarnings('ignore')
from multiprocessing import Pool
from lev3 import lev3
from two import V2, _I
from table import LAM, G1, start
SAFE = 1e-4; FR = [0, .2, .4, .6, .75, .87, .95, 1.]
def ufirst(A, g, B, S):          # sup over 0<t<=S of 2u at distance t from the left end of the right block of [A|g|B] (S small: u increases there or the maximum is taken on a grid)
    f = lambda j, S0: _I(lambda t: 2*(g+g*np.sinh(t)**2)**j/np.sqrt((B-g*np.sinh(t)**2)*(A+g+g*np.sinh(t)**2)), 0, np.arcsinh(np.sqrt(S0/g)))
    h = lambda j: _I(lambda r: 2*(g+B-r*r)**j/np.sqrt((B-r*r)*(g+B-r*r)*(A+g+B-r*r)), 0, np.sqrt(B/2))
    f1 = lambda j: _I(lambda t: 2*(-g*np.sinh(t)**2)**j/np.sqrt((A-g*np.sinh(t)**2)*(g+B+g*np.sinh(t)**2)), 0, np.arcsinh(np.sqrt(A/2/g)))
    h1 = lambda j: _I(lambda r: 2*(-(A-r*r))**j/np.sqrt((A-r*r)*(g+A-r*r)*(g+B+A-r*r)), 0, np.sqrt(A/2))
    I1 = [f1(j)+h1(j) for j in range(3)]; I2 = [f(j, B/2)+h(j) for j in range(3)]; al, be = np.linalg.solve([[I1[1], I1[0]], [I2[1], I2[0]]], [-I1[2], -I2[2]])
    x2 = -al/2+np.sqrt(al*al/4-be); s = min(S, x2-g); assert 0 < s <= B/2*1.2          # u increases up to the zero x2 of u'
    return 2*abs(f(2, s)+al*f(1, s)+be*f(0, s))
def build(mu0=1e-4, mubar=.36, c0=1.1, dens=12., beta=.55, extra=.9, knee=.1):
    """nodes below mu0: Phi(m_i) = start(m_{i+1}) (bound of E2-2, valid for every mu <= m_{i+1}); above mu0: c(m) G_1(m), to be verified by check()"""
    sm = mu0*1.12**np.arange(-120., 1.); st = [start(x*1.12) for x in sm]; m = [0.]+list(sm); Ph = [0.]+st; k0 = len(m); P1 = Ph[-1]; g0 = G1(mu0)
    while m[-1] < mubar:
        l = LAM*(Ph[-1]+m[-1]); mn = m[-1]+l*l/dens; c = c0+(P1/g0-c0)*(mu0/mn)**beta+max(0, extra*(mn-knee)); m.append(mn); Ph.append(max(Ph[-1]*(1+1e-6), c*G1(mn)))
    return np.array(m), np.array(Ph), k0
def check(args):
    j, m, Ph = args; P = Ph[j-1]; mj = m[j]; l = LAM*(P+m[j-1])*(1-SAFE); cells = []
    if lev3(P, mj) > l: return j, False, ('single', lev3(P, mj)/l), 0
    lo, hi = 1e-6*P, P
    for _ in range(30): c = np.sqrt(lo*hi); lo, hi = (c, hi) if lev3(c, mj) > l else (lo, c)
    rb = hi*1.0001; cells.append((rb, P, None)); 
    def tail(rb):                       # cells down to r = 1e-60 with the first part of the single block
        out = []
        while rb > 1e-60:
            i0 = max(int(np.searchsorted(Ph, Ph[j-1]-rb))-1, 0)                          # range of mu-kappa: [inv(Phi_{j-1}-r_b), m_j]
            kap = min(mj-(m[i0] if i0 > 0 else 0.), rb/min(np.diff(Ph[i0:j+1])/np.diff(m[i0:j+1])))     # bound for kappa_*(r), r <= r_b, mu in the cell
            for q in (1e-6, 1e-3, .03, .1, .25, .5):
                if ufirst(1., rb*q, mj, kap) <= l: break
            else: return None
            out.append((rb*q, rb, 'first')); rb *= q
        return out
    for it in range(80):
        t = tail(rb)
        if t is not None: return j, True, cells+t, len(cells)
        idx = np.nonzero(Ph[:j] < P-rb)[0][::-1]; sel = sorted(set(int(idx[int(k)]) for k in np.linspace(0, len(idx)-1, 40)))[::-1]; best = None
        def good(ra, i):
            h = P-rb-Ph[i]; B = mj-m[i]; return all(lev3(ra, B*FR[k+1], h, mj-B*FR[k]) <= l for k in range(len(FR)-1)[::-1])
        for i in sel:
            top = .995 if best is None else best[0]/rb*.97
            if not good(top*rb, i): continue
            lo, hi = 1e-4, top
            for _ in range(6): f = np.sqrt(lo*hi); lo, hi = (lo, f) if good(f*rb, i) else (f, hi)
            best = (hi*rb, i)
        if best is None: return j, False, ('stuck', rb/P), it
        cells.append((best[0], rb, best[1])); rb = best[0]
    return j, False, ('many', rb/P), it
if __name__ == '__main__':
    c0, mub, step, dens, extra, knee = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), float(sys.argv[6]); m, Ph, k0 = build(c0=c0, mubar=mub, dens=dens, extra=extra, knee=knee); js = list(range(k0, len(m), step))
    with Pool(8) as p: res = p.map(check, [(j, m, Ph) for j in js], chunksize=1)
    if step == 1: import pickle; pickle.dump((m, Ph, k0, [(r[0], r[2]) for r in res if r[1]]), open('cert.pkl', 'wb'))
    bad = [(r[0], round(m[r[0]], 5), r[2]) for r in res if not r[1]]; np.savez('tab2.npz', m=m, Ph=Ph, k0=k0); print('cells', len(m)-k0, 'checked', len(res), 'bad', len(bad), bad[:8], 'mean number of r-cells', np.mean([len(r[2]) for r in res if r[1]]) if len(bad) < len(res) else '')
    print('Phi at .015,.03,.045,.05,.06,.08,.1,.12,.136,.2,.35:', [round(float(np.interp(x, m, Ph)), 4) for x in [.015, .03, .045, .05, .06, .08, .1, .12, .136, .2, .35] if x < m[-1]])
