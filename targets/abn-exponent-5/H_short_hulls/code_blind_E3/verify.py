# Curated by Paata Ivanisvili
# Independent verification of a certificate (m, Ph, k0, cells) for the closure condition (C1) with the exact formula of exact.py (no use of lev3.py). Output: largest level / l_j per type of cell.
import numpy as np, sys, pickle
from exact import level
LAM = .89/1.08; FR = np.array([0, .2, .4, .6, .75, .87, .95, 1.])
def kapbound(m, Ph, j, rb):          # bound for kappa_*(r), r <= rb, mu in [m_{j-1},m_j]
    i0 = max(int(np.searchsorted(Ph, Ph[j-1]-rb))-1, 0); return min(m[j]-(m[i0] if i0 > 0 else 0.), rb/min(np.diff(Ph[i0:j+1])/np.diff(m[i0:j+1])))
def batched(fun, key, n=4000):       # evaluate in groups of similar gap size
    o = np.argsort(key); out = np.zeros(len(key))
    for s in range(0, len(o), n): q = o[s:s+n]; out[q] = fun(q)
    return out
def verify(m, Ph, k0, cells, verbose=True):
    A = [], [], []; js = [c[0] for c in cells]; assert js == list(range(k0, len(m))), 'cells missing'
    for j, cs in cells:
        assert cs[0][2] is None and abs(cs[0][1]-Ph[j-1]) < 1e-15*1 and cs[-1][0] <= 1e-60 and all(abs(x[1]-y[0]) <= 1e-12*y[0] for x, y in zip(cs[1:], cs[:-1])), ('chain', j)
        for ra, rb, i in cs:
            if i is None: A[0].append((j, ra, 0, 0))
            elif i == 'first': A[1].append((j, ra, rb, kapbound(m, Ph, j, rb)))
            else: h = Ph[j-1]-rb-Ph[i]; assert h > 0 and i < j; A[2] .extend((j, ra, h, (m[j]-m[i])*FR[k+1], m[j]-(m[j]-m[i])*FR[k]) for k in range(7))
    ell = np.concatenate([[1e9], LAM*(Ph[:-1]+m[:-1])]); res = []
    a = np.array(A[0]); jj = a[:, 0].astype(int); v = batched(lambda q: level([1., m[jj[q]]], [a[q, 1]], 1), a[:, 1])/ell[jj]; res.append((v, a, jj))
    b = np.array(A[1]); jb = b[:, 0].astype(int); v = batched(lambda q: level([1., m[jb[q]]], [b[q, 1]], 1, kappa=b[q, 3]), b[:, 1])/ell[jb]; res.append((v, b, jb))
    c = np.array(A[2]); jc = c[:, 0].astype(int); v = batched(lambda q: level([1., c[q, 3], c[q, 4]], [c[q, 1], c[q, 2]], 1), np.minimum(c[:, 1], c[:, 2]))/ell[jc]; res.append((v, c, jc))
    if verbose:
        for nm, (v, x, jx) in zip(('(i) one block after the gap', '(iii) first part', '(ii) two blocks after the gap'), res): k = int(np.nanargmax(v)); print(nm, 'levels', len(v), 'largest level/l_j = %.7f' % v[k], 'at mu =', m[jx[k]], 'data', x[k][1:], 'number > 1:', int((v > 1).sum()), 'nan', int(np.isnan(v).sum()))
    return res
if __name__ == '__main__':
    m, Ph, k0, cells = pickle.load(open(sys.argv[1], 'rb')); st = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    r = verify(m, Ph, k0, cells); v, c, jc = r[2]; bad = v > 1
    if bad.any(): print('bad cells: mu range', m[jc[bad]].min(), m[jc[bad]].max(), 'h/len range', (c[bad, 2]/np.minimum(c[bad, 3], c[bad, 4])).min(), (c[bad, 2]/np.minimum(c[bad, 3], c[bad, 4])).max(), 'r/m', (c[bad, 1]/m[jc[bad]]).min(), (c[bad, 1]/m[jc[bad]]).max(), 'worst', np.sort(v[bad])[-5:])
