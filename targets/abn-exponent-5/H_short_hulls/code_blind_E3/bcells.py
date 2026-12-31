# Curated by Paata Ivanisvili
# Covering of 0 < b <= B = m_j-m_i for every r-cell of type (ii) by cells [b2/q,b2], using only: (scaling) lev_mid[1|r|b|h|y] <= lev_mid[q|r|b2|h|q y] for b2/q <= b <= b2; (inclusion) lev_mid[1|r|b|h|m_j-b] <= lev_mid[1|r|b2|h-b2|m_j] for 0 < b <= b2 < h.
import numpy as np, time
from exact import level
d = np.load('certificate.npz'); m, Ph, C = d['m'], d['Ph'], d['cells']; C = C[C[:, 3] >= 0]; j = C[:, 0].astype(int); i = C[:, 3].astype(int); ra, rb = C[:, 1], C[:, 2]; l = .89/1.08*(Ph[j-1]+m[j-1])*(1-2e-6); h = Ph[j-1]-rb-Ph[i]; mj = m[j]; b = mj-m[i]; n = len(j); t0 = time.time()
def lev(k, A, B, Y, H): out = np.zeros(len(k)); o = np.argsort(np.minimum(ra[k], H)); [out.__setitem__(o[s:s+4000], level([A[o[s:s+4000]], B[o[s:s+4000]], Y[o[s:s+4000]]], [ra[k][o[s:s+4000]], H[o[s:s+4000]]], 1)) for s in range(0, len(k), 4000)]; return out
eps = np.full(n, 1e-4); act = np.arange(n); rec = []; it = 0
while len(act):
    it += 1; k = act[b[act] < .999*h[act]]; done = np.zeros(n, bool)
    if len(k): ok = lev(k, np.ones(len(k)), b[k], mj[k], h[k]-b[k]) <= l[k]; done[k[ok]] = True; rec.append(np.c_[k[ok], b[k[ok]], np.zeros(ok.sum())])
    act = act[~done[act]]; todo = act.copy(); e = np.minimum(eps*2.5, 5.)
    for q in range(30):
        if not len(todo): break
        ok = lev(todo, 1+e[todo], b[todo], (1+e[todo])*mj[todo]-b[todo], h[todo]) <= l[todo]; g = todo[ok]; rec.append(np.c_[g, b[g], 1+e[g]]); eps[g] = e[g]; b[g] = b[g]/(1+e[g]); todo = todo[~ok]; e[todo] /= 2
    if len(todo): print('stuck', len(todo), todo[:5], mj[todo[:5]]); break
    if it % 10 == 0: print(it, 'active', len(act), 'cells', sum(len(x) for x in rec), 'time %.0f' % (time.time()-t0), flush=True)
rec = np.concatenate(rec); np.savez_compressed('bcells.npz', header='Curated by Paata Ivanisvili', rec=rec, C=C); print('r-cells', n, 'b-cells', len(rec), 'rounds', it, 'time %.0f' % (time.time()-t0))
