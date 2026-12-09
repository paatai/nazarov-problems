import numpy as np, json, time, sys
sys.path.insert(0, '.')
from ccore import *
rng = np.random.default_rng(1)
for N in [32, 128]:
    t0 = time.time()
    lam = np.arange(N, dtype=float)
    r, a, nm = best_fixed(lam, rng, nrand=1)
    print("integer N=%d rho=%.5f (start %s) graded=%.6f  t=%.1fs" % (N, r, nm, rho_exact(lam, a), time.time()-t0), flush=True)
d = json.load(open('../code_A/cont_N128.json'))
lam = np.array(d['lam']); a = np.array(d['a_re']) + 1j*np.array(d['a_im']) if 'a_re' in d else None
print(d.keys())
