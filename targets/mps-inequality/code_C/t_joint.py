import numpy as np, json, time, sys
sys.path.insert(0, '.')
from ccore import *
d = json.load(open('../code_A/cont_N128.json'))
lam = np.array(d['lam']); a = np.array(d['a_re']) + 1j*np.array(d['a_im'])
print("stored N=128: rho_graded=%.6f" % rho_exact(lam, a), flush=True)
g0 = np.diff(lam)
t0=time.time()
g, a2 = opt_joint(lam_from_gaps, gaps_T, g0, [(1.0, 4.0)]*len(g0), a, span_max=4*128, eps_seq=(1e-5,), maxiter=500)
lam2 = lam_from_gaps(g)
print("re-polished joint: rho=%.6f min gap %.4f t=%.1f" % (rho_exact(lam2, a2), g.min(), time.time()-t0), flush=True)
# timing at N=512 integer
N=512; lam = np.arange(N, dtype=float)
t0=time.time(); r, a, nm = best_fixed(lam, np.random.default_rng(0), nrand=0)
print("integer N=512 rho=%.5f start %s t=%.1f" % (r, nm, time.time()-t0), flush=True)
