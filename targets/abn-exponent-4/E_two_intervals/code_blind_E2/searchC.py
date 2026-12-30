# Curated by Paata Ivanisvili
# Adversarial search: maximise A(S,Sigma)/(|Sigma| m(S)) over S with N components, for fixed (q,k). Random search with local refinement.
import sys, os, numpy as np, time
sys.path.insert(0, os.path.dirname(__file__))
from testC import A, mS, sig, union
q, k, N, seed, budget = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5])
rng = np.random.default_rng(seed); T0 = time.time(); best = (-1, None)
def val(p):
    l = np.exp(p[:N]); l = l/l.sum(); g = np.exp(p[N:]); S = union(l, g)
    if max(g) > 6 or min(g) < 0.004: return -1
    return A(S, sig(q, k), 4, 6)/mS(S)
while time.time()-T0 < budget:
    p = np.concatenate([rng.normal(0, 0.7, N), np.log(rng.choice([0.3, 1, 2])/(k+0.5)*rng.uniform(0.1, 1, N-1))]); v = val(p); s = 0.4
    while s > 0.02 and time.time()-T0 < budget:
        q2 = p+rng.normal(0, s, 2*N-1); v2 = val(q2)
        if v2 > v: p, v = q2, v2
        else: s *= 0.9
    if v > best[0]:
        best = (v, p); l = np.exp(p[:N]); l /= l.sum()
        print('q %.2f k %.3f N %d  ratio A/m = %.4f  lens %s gaps %s' % (q, k, N, v, np.round(l, 3), np.round(np.exp(p[N:]), 3)), flush=True)
