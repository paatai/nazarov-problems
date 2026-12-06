"""Replay a stored lower certificate from scratch (initial values: exact dyadic bridge lower bounds, 0 at grid nodes)
with the stored grid and moves, and check that the replayed values dominate the stored ones.  Since every sweep maps
rigorous lower bounds to rigorous lower bounds, this proves  w_k <= B(xi_k)  for the stored w, and the bound
c >= max_k w_k / Phi(xi_k).
usage: python3 check_lower.py cert.npz"""
import numpy as np, sys
import lower_rigorous as LR

d = np.load(sys.argv[1])
nb = int(d['nbridge'])
mv = {float(x): d['move_tau'][i] for i, x in enumerate(d['move_x'])}
C = LR.Certificate(d['grid'], nb, mv)
assert np.array_equal(C.xi, d['xi']), 'node set differs'
for it in range(5000):
    if C.sweep() == 0.0:
        break
ok = bool(np.all(C.w >= d['w']))
cb, xb = C.cbound()
r = np.array([LR.dn(d['w'][k] / C.Thi[k]) for k in range(C.N)])
print('replayed %d sweeps; stored w dominated by replay: %s' % (it + 1, ok))
print('certified: c >= %.15f (replay), %.15f (stored values), node x = %r' % (cb, r.max(), d['xi'][int(np.argmax(r))]))
