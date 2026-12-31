# Curated by Paata Ivanisvili
# step_check.py with |Y0| fixed: smallest normalized gain as a function of |Y0|.
import numpy as np, sys
import step_check as sc
from scipy.optimize import minimize
n, G, kmax = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
m = np.inf if sys.argv[4] == 'inf' else int(sys.argv[4])
sc.A0 = float(sys.argv[5]); seeds = int(sys.argv[6]); ys = [float(z) for z in sys.argv[7].split(',')]
S = sc.setup(n, G, kmax); N = G**n; S['dir'] = len(sys.argv) > 8 and sys.argv[8] == 'dir'
def fun(x, y):
    d = x[N:] if not S['dir'] else np.eye(n)[0]; nd = np.linalg.norm(d); e = d/nd
    r, g = sc.evaluate(np.concatenate([x[:N], y*e]), S, m, 'ratio')
    gY = g[N:]; gd = y*(gY-(gY @ e)*e)/nd
    return r, np.concatenate([g[:N], gd])
for y in ys:
    out = []
    for sd in range(seeds):
        rng = np.random.default_rng(sd)
        c0 = rng.normal(size=N); al = sc.I_(sc.F_(c0.reshape((G,)*n), n)*S['mask']/(1+S['k2'])**0.5, n); al *= (0.3+rng.random())/al.std()
        r = minimize(fun, np.concatenate([al.ravel(), rng.normal(size=n)]), args=(y,), jac=True, method='L-BFGS-B', options=dict(maxiter=250, maxcor=20))
        e = r.x[N:]/np.linalg.norm(r.x[N:]) if not S['dir'] else np.eye(n)[0]
        d, size, V, P = sc.evaluate(np.concatenate([r.x[:N], y*e]), S, m, 'raw')
        out.append((r.fun, size, P.min(), P.max()))
    b = min(out)
    print('n=%d m=%s |Y0|=%.2f: min ratio %.4f (size %.3g, P %.3g..%.3g); all: %s' % (n, m, y, b[0], b[1], b[2], b[3], ' '.join('%.3f' % o[0] for o in out)), flush=True)
