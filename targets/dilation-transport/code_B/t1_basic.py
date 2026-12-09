import numpy as np
from common import Measure, model_density, kconcave_density, phi
from vt_greedy import greedy
np.set_printoptions(precision=6)
xs = np.linspace(0, 14, 200001)
for kappa in [0.0, 0.5, -0.5]:
    if kappa > 0:
        xs = np.linspace(0, 1/kappa - 1e-9, 200001)
    else:
        xs = np.linspace(0, 14 if kappa == 0 else 60, 200001)
    mu = Measure(xs, model_density(kappa, xs))
    for delta in [0.3, 0.5, 0.8]:
        a = 0.3 if kappa > 0 else 1.0
        a = min(a, 0.9*delta*xs[-1])
        r = greedy(mu, [(xs[0], a)], delta, kappa, N=20000)
        print(f"model k={kappa} d={delta} half-line: s={r['s']:.5f} obj={r['obj']:.6f} target={r['target']:.6f} muA={r['muA']:.6f} Etau={r['Etau']:.4f} taumax={r['taumax']:.4f}")
