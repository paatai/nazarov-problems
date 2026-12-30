# Curated by Paata Ivanisvili
# N121, audit 1: third own optimiser, no structure assumed: K = convex hull of n free points, objective = exact ratio (true_value: circumcircle by
# enumeration, diameter, perimeter, Steiner point), evolution strategy (CMA-ES) with restarts; then vertices are doubled and the search is continued.
import os; os.environ.setdefault('OMP_NUM_THREADS', '1')
import numpy as np, sys, time, warnings, cma
from opt_polygons import true_value, CLAIM
warnings.filterwarnings('ignore')
case, seed, T = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]); rng = np.random.default_rng(seed)
def f(x):
    V = np.asarray(x).reshape(-1, 2)
    if np.ptp(V, 0).min() < 1e-9: return 1.
    try: v = true_value(case, V)
    except Exception: return 1.
    return -v if np.isfinite(v) else 1.
def go(x0, s0, tlim, pop=None):
    o = {'verbose': -9, 'seed': int(rng.integers(1, 10**8)), 'timeout': tlim, 'tolfun': 1e-10, 'tolx': 1e-9, 'maxfevals': 400000}
    if pop: o['popsize'] = pop
    es = cma.CMAEvolutionStrategy(x0, s0, o)
    while not es.stop(): X = es.ask(); es.tell(X, [f(x) for x in X])
    return es.result.xbest, -es.result.fbest
from scipy.spatial import ConvexHull
t0 = time.time(); best = (0, None); firsts = []
while time.time()-t0 < .5*T:
    n = int(rng.integers(8, 13)); x, v = go(rng.normal(size=2*n), .5, .08*T); firsts.append(v)
    if v > best[0]: best = (v, x)
hist = [f'{best[0]:.6f}(n={len(ConvexHull(best[1].reshape(-1,2)).vertices)})']
while time.time()-t0 < T:
    V = best[1].reshape(-1, 2); H = V[ConvexHull(V).vertices]; n = len(H)
    if n < 26:
        W = np.roll(H, -1, 0); l = np.hypot(*(W-H).T); k = np.argsort(-l)[:max(3, n//2)]; keep = [p for i in range(n) for p in ([H[i], (H[i]+W[i])/2] if i in set(k) else [H[i]])]; H = np.array(keep)
    x, v = go(H.ravel(), .02, max(5, (T-(time.time()-t0))/2))
    if v >= best[0]-1e-12: best = (v, x)
    hist.append(f'{best[0]:.6f}(n={len(H)})')
print(f'case ({case}) seed {seed}: restarts '+' '.join(f'{v:.4f}' for v in sorted(firsts, reverse=True)[:8])+f' | refinement {" ".join(hist)} | claimed supremum {CLAIM[case]:.6f}, difference {CLAIM[case]-best[0]:.2e}', flush=True)
np.save(f'/tmp/cma_{case}_{seed}.npy', best[1])
