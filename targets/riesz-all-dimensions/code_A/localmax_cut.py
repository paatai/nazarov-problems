# Curated by Paata Ivanisvili
"""Cutting-plane version of localmax_solve.py.
usage: localmax_cut.py s d L N lo hi nc nb nl iters"""
import sys, numpy as np, time
from localmax_solve import build, solve
s, d = float(sys.argv[1]), float(sys.argv[2]); L, N = int(sys.argv[3]), int(sys.argv[4])
lo, hi = float(sys.argv[5]), float(sys.argv[6]); nc, nb, nl = (int(x) for x in sys.argv[7:10]); iters = int(sys.argv[10])
cs = np.exp(np.linspace(-2*hi, 2*lo*0.9, nc)); bs = np.exp(np.linspace(-2*hi, 2*lo, nb)); lams = np.linspace(-1.2, 1.6, nl)
t0 = time.time()
T, Q, D, lab, v, v0, v1 = build(s, d, L, N, lo, hi, cs, bs, lams)
print('built', round(time.time()-t0, 1), 'pool', len(lab), flush=True)
rng = np.random.default_rng(0)
act = set(rng.choice(len(lab), size=min(60, len(lab)), replace=False).tolist())
# scale-0 constraints F(0,r) <= F(0,1) first
for k, (c, b, lam) in enumerate(lab):
    if abs(c-1) < 0.3 and abs(lam) < 0.1: act.add(k)
for it in range(iters):
    idx = sorted(act)
    val, st, S, dual = solve(Q, D[idx], v, v0, v1)
    viol = np.einsum('klij,lij->k', D, np.array(S))
    order = np.argsort(viol); worst = viol[order[0]]
    keep = [idx[j] for j in range(len(idx)) if dual[j] > 1e-7*max(dual.max(), 1e-30)]
    new = [int(k) for k in order[:40] if viol[k] < -1e-6]
    print(it, 'min Q', val, st, 'ncons', len(idx), 'worst viol', float('%.3g' % worst), lab[order[0]], 'time', round(time.time()-t0), flush=True)
    if not new: break
    act = set(idx) | set(new)   # never drop constraints (dropping them makes the method cycle)
print('scale of Q', Q[0].sum(), 'trace S_l', [float('%.3g' % np.trace(x)) for x in S])
o = np.argsort(-dual)[:25]
print('active (c,b,lam):weight', [(tuple(round(float(z), 3) for z in lab[idx[k]]), float('%.3g' % dual[k])) for k in o])
np.savez('/tmp/lmc_%g_%g.npz' % (s, d), T=T, S=np.array(S), dual=dual, lab=np.array([lab[i] for i in idx]), Q=Q)
