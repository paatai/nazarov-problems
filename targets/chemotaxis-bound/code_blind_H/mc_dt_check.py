"""Time-step refinement of the identity residual of mc_identity.py (Euler bias check). < 5 min, one thread."""
import numpy as np
import mc_identity as M

for kind, start in [("eaten", 0.0), ("linear_core", "uniform"), ("growing_hole", 0.5)]:
    for fac in [0.1, 0.05, 0.025, 0.0125]:
        gamma = 200.0
        res = M.run(gamma, 1.0, kind, start, N=3000, dt=fac / gamma)
        print(f"{kind:13s} start={str(start):8s} dt*gamma={fac:7.4f}  chi E A={res['chiA']:8.3f}  "
              f"resid={res['resid']:+.3f}+-{res['resid_se']:.3f}  rel={res['resid'] / res['chiA']:+.4f}", flush=True)
