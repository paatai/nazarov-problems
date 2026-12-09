import numpy as np, sys, time
sys.path.insert(0,'.')
import fam_C as F
rng = np.random.default_rng(0)
x = np.linspace(0,1,9); print(np.round(F.cantor(x),4))
t0=time.time(); F.exp_dyadic([3,4,5], rng); print("t=%.1f"%(time.time()-t0))
t0=time.time(); F.exp_boundedgap(1.25, [16], rng, nst=2); print("t=%.1f"%(time.time()-t0))
