# Curated by Paata Ivanisvili
# Follow one minimiser of sphere_lm.py to larger degree (warm start) and look at V.
import numpy as np, sys, time, pickle
from sphere_lm import Sph, LM, report
cls = sys.argv[1]; sigma = float(sys.argv[2]); seed = int(sys.argv[3]); Ls = [int(x) for x in sys.argv[4].split(',')]; out = sys.argv[5]
c = None; old = None
for L in Ls:
    t = time.time(); F = Sph(L, cls, sigma)
    if c is None:
        rng = np.random.default_rng(seed); K = 3+rng.random()*L/3
        c = rng.normal(size=F.n)*np.exp(-F.deg/K)/F.deg
    else:
        d = {b: x for b, x in zip(old.basis, c)}; rng = np.random.default_rng(5)
        c = np.array([d.get(b, 1e-3*rng.normal()/b[0]) for b in F.basis])
    c, f, v = LM(F, c, it=200, tol=3e-6)
    report(F, c, f, v, "L=%d (%.0fs)" % (L, time.time()-t))
    Vg = v.reshape(len(F.zu), len(F.beta)); i, j = np.unravel_index(Vg.argmin(), Vg.shape); i2, j2 = np.unravel_index(Vg.argmax(), Vg.shape)
    dev = np.abs(v-1); W = F.Wu
    print("   min V at z=%.3f beta=%.3f, max V at z=%.3f beta=%.3f; L2 dev %.3f, measure of |V-1|>0.1: %.3f, >0.3: %.4f" % (F.zu[i], F.beta[j], F.zu[i2], F.beta[j2], np.sqrt(W @ (v-1)**2), W @ (dev > 0.1), W @ (dev > 0.3)), flush=True)
    old = F; pickle.dump((L, cls, F.basis, c, F.zu, F.beta, Vg), open(out, 'wb'))
    basis = F.basis
    class O: pass
    old = O(); old.basis = basis
