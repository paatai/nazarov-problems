# Curated by Paata Ivanisvili
# Second, independent program for (C1) and (C1'): other language, breadth first, own construction of Phi,
# double precision with the margin 1e-9; all numbers are at most 400 in absolute value and every coefficient needs fewer than 200 operations,
# so the rounding errors are below 1e-10.  The polynomial is built here again from fields.json, not with make_poly.py.
import json, sys, numpy as np
from math import comb
CD = {'2': .4327, '3': .6025, '4': .6954, '5': .7540, '6': .7950}; F = json.load(open('fields.json'))
def poly(ds, C):
    d = int(ds); P = np.zeros((4, 3, 4, 6))          # exponents of tau, eta, A, r
    def put(c, i, j, mult):                           # c * y^i * (-4 A r (1-r))^j * mult,  y = tau (1-r) + eta r
        for a in range(i+1):
            for b in range(i-a+j+1):                  # tau^(i-a) eta^a r^a (1-r)^(i-a) ; r^j (1-r)^j
                co = c*comb(i, a)*comb(i-a+j, b)*(-1)**b*(-4.)**j
                for (e1, e2, e3, e4), m in mult.items(): P[i-a+e1, a+e2, j+e3, a+j+b+e4] += co*m
    one = {(0, 0, 0, 0): 1.}; put(C, 0, 0, one); put(-1., 1, 0, one)
    for k, (l1, l2) in F[ds].items(): i, j = map(int, k.split(',')); put(float(l1), i, j, {(0, 0, 0, 0): 1., (0, 0, 1, 1): -2.}); put(float(l2), i, j, {(1, 0, 0, 0): 1.})
    return P*(d/(d+np.arange(6)))
G = np.zeros((3, 3, 3)); G[0, 0, 1] = 4; G[0, 0, 2] = -4; G[2, 0, 0] = G[0, 2, 0] = -1; G[1, 1, 0] = 2; G[1, 1, 1] = -4
def sh(c, h, m): return np.array([[comb(k, i)*c**(k-i)*h**i if k >= i else 0*c for k in range(m)] for i in range(m)]).transpose(2, 0, 1)     # [box, new, old]
def low(T):                                         # lower bound on [-1,1]^n of polynomials T[box, ...]
    S = T.shape[1:]; ev = np.ones(S, bool)
    for ax, m in enumerate(S): ev &= (np.arange(m)%2 == 0).reshape([-1 if a == ax else 1 for a in range(len(S))])
    B = np.where(ev, np.minimum(T, 0), -np.abs(T)).reshape(len(T), -1); return T.reshape(len(T), -1)[:, 0]+B[:, 1:].sum(1)
def run(ds, C):
    P = poly(ds, C); t0 = 35/128; c = np.array([[(1-t0)/2, 0, .5, .5]]); h = np.array([[(1+t0)/2, 1, .5, .5]]); tot = 0; ex = np.indices(P.shape)
    for lev in range(60):
        nc, nh = [], []
        for a in range(0, len(c), 4000):
            C1, H1 = c[a:a+4000], h[a:a+4000]; M = [sh(C1[:, v], H1[:, v], m) for v, m in enumerate(P.shape)]; T = np.einsum('abcd,nia,njb,nkc,nld->nijkl', P, *M, optimize=True); g = np.einsum('abc,nia,njb,nkc->nijk', G, sh(C1[:, 0], H1[:, 0], 3), sh(C1[:, 1], H1[:, 1], 3), sh(C1[:, 2], H1[:, 2], 3), optimize=True); tot += len(C1)
            out = -low(-g) < -1e-9; ok = out | (low(T) > 1e-9); gg = np.zeros_like(T); gg[:, :3, :3, :3, 0] = g; I = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]; pn = sum(T[(slice(None),)+i+(0,)]*g[(slice(None),)+i] for i in I); gn = sum(g[(slice(None),)+i]**2 for i in I)+1e-300; best = T
            for fac in (.7, 1., 1.4): lam = np.maximum(fac*pn/gn, 0); U = T-lam[:, None, None, None, None]*gg; ok |= low(U) > 1e-9; best = U if fac == 1. else best
            k = ~ok
            if not k.any(): continue
            C2, H2, U, gk = C1[k], H1[k], np.abs(best[k]), g[k]; far = -gk[:, 0, 0, 0] > .6*(np.abs(gk).reshape(len(gk), -1).sum(1)-np.abs(gk[:, 0, 0, 0]))
            ct = np.array([(U*(ex[v] > 0)).reshape(len(U), -1).sum(1) for v in range(4)]).T; cg = np.array([(np.abs(gk)*(ex[v][:3, :3, :3, 0] > 0)).reshape(len(gk), -1).sum(1) for v in range(3)]+[np.zeros(len(gk))]).T; v = np.where(far[:, None], cg, ct).argmax(1); r = np.arange(len(v)); H3 = H2.copy(); H3[r, v] /= 2
            for sg in (-1, 1): C3 = C2.copy(); C3[r, v] += sg*H3[r, v]; nc.append(C3); nh.append(H3)
        if not nc: return 'd=%s, C=%.4f: confirmed, %d boxes, depth %d' % (ds, C, tot, lev)
        c, h = np.concatenate(nc), np.concatenate(nh)
        if len(c) > 400000: break
    return 'd=%s, C=%.4f: NOT finished, %d boxes left' % (ds, C, len(c))
if __name__ == '__main__':
    for ds in CD: print(run(ds, CD[ds]), flush=True)
    print(run('4', .71))
