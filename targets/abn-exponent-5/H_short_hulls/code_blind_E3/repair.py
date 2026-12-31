# Curated by Paata Ivanisvili
# Recomputes with the exact formula (exact.py) the r-cells of every mu-cell of a certificate that fails in verify.py, and stores the final certificate as certificate.npz.
import numpy as np, sys, pickle, time
from exact import level
from verify import verify, kapbound, LAM, FR
SAFE = 1e-4
def cells_for(j, m, Ph):
    P = Ph[j-1]; mj = m[j]; l = LAM*(P+m[j-1])*(1-SAFE); one = lambda r: level([1., mj], [r], 1)[0]; assert one(P) <= l
    lo, hi = 1e-6*P, P
    for _ in range(30): c = np.sqrt(lo*hi); lo, hi = (c, hi) if one(c) > l else (lo, c)
    rb = hi*1.0001; out = [(rb, P, None)]
    def tail(rb):
        o = []; Q = np.array([1e-6, 1e-3, .03, .1, .25, .5])
        while rb > 1e-60:
            v = level([1., mj], [rb*Q], 1, kappa=kapbound(m, Ph, j, rb)) <= l
            if not v.any(): return None
            q = Q[np.argmax(v)]; o.append((rb*q, rb, 'first')); rb *= q
        return o
    for it in range(120):
        t = tail(rb)
        if t is not None: return out+t
        I = np.nonzero(Ph[:j] < P-rb)[0]; I = np.unique(I[np.linspace(0, len(I)-1, 60).astype(int)]); h = P-rb-Ph[I]; B = mj-m[I]
        def good(f, k): return (level([1., (B[k][:, None]*FR[None, 1:]).ravel(), (mj-B[k][:, None]*FR[None, :-1]).ravel()], [np.repeat(f*rb, 7), np.repeat(h[k], 7)], 1) <= l).reshape(-1, 7).all(1)
        k = np.arange(len(I)); g = good(np.full(len(k), .995), k); k = k[g]
        if not len(k): return ('stuck', rb/P)
        lo = np.full(len(k), 1e-4); hi = np.full(len(k), .995)
        for _ in range(7): c = np.sqrt(lo*hi); g = good(c, k); hi = np.where(g, c, hi); lo = np.where(g, lo, c)
        b = int(np.argmin(hi)); out.append((hi[b]*rb, rb, int(I[k[b]]))); rb = hi[b]*rb
    return ('many', rb/P)
def save(fn, m, Ph, k0, cells):
    rows = np.array([(j, ra, rb, -1 if i is None else -2 if i == 'first' else i) for j, cs in cells for ra, rb, i in cs]); np.savez_compressed(fn, header='Curated by Paata Ivanisvili', m=m, Ph=Ph, k0=k0, cells=rows)
if __name__ == '__main__':
    m, Ph, k0, cells = pickle.load(open(sys.argv[1], 'rb')); res = verify(m, Ph, k0, cells); bad = sorted(set(int(j) for v, x, jx in res for j in jx[~(v <= 1-SAFE/2)])); print('mu-cells to repair:', len(bad)); d = dict(cells); t0 = time.time()
    for j in bad:
        c = cells_for(j, m, Ph)
        if isinstance(c, tuple): print('NOT repaired', j, m[j], c)
        else: d[j] = c
    cells = sorted(d.items()); print('time %.1f' % (time.time()-t0)); verify(m, Ph, k0, cells); save('certificate.npz', m, Ph, k0, cells); pickle.dump((m, Ph, k0, cells), open('cert2.pkl', 'wb'))
