# Curated by Paata Ivanisvili
# N121, audit 2: search without assumed structure (hull of n free points, CMA-ES, restarts, refinement) for the cases 1, 5, 7.
import os; os.environ.setdefault('OMP_NUM_THREADS', '1')
import numpy as np, sys, time, warnings, cma
from scipy.spatial import ConvexHull
from ratio import ratio, CLAIM
warnings.filterwarnings('ignore'); case, seed, T = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]); rng = np.random.default_rng(seed)
def f(x):
    try: v = ratio(case, np.asarray(x).reshape(-1, 2))
    except Exception: return 1.
    return -v if np.isfinite(v) and v < 2 else 1.
def go(x0, s0, tl):
    es = cma.CMAEvolutionStrategy(x0, s0, {'verbose': -9, 'seed': int(rng.integers(1, 10**8)), 'timeout': tl, 'tolfun': 1e-10, 'tolx': 1e-9})
    while not es.stop(): X = es.ask(); es.tell(X, [f(x) for x in X])
    return es.result.xbest, -es.result.fbest
t0 = time.time(); best = (0, None); first = []
while time.time()-t0 < .5*T:
    n = int(rng.integers(6, 13)); mode = sys.argv[4] if len(sys.argv) > 4 else 'random'
    if mode == 'random': x0, s0 = rng.normal(size=2*n)*np.tile([1, rng.choice([.05, .3, 1])], n), .4
    else:                                                    # 'disc': random points near a circular arc of random position and length, not thin
        a = np.sort(rng.uniform(0, rng.uniform(np.pi, 2*np.pi), n)); r = rng.uniform(.85, 1, n); x0 = np.stack([r*np.cos(a), r*np.sin(a)], 1).ravel(); s0 = .12
    x, v = go(x0, s0, .07*T); first.append(v)
    if v > best[0]: best = (v, x)
hist = []
while time.time()-t0 < T:
    V = best[1].reshape(-1, 2); H = V[ConvexHull(V).vertices]; n = len(H)
    if n < 26: W = np.roll(H, -1, 0); l = np.hypot(*(W-H).T); k = set(np.argsort(-l)[:max(3, n//2)]); H = np.array([p for i in range(n) for p in ([H[i], (H[i]+W[i])/2] if i in k else [H[i]])])
    x, v = go(H.ravel(), .02*np.ptp(H), max(5, (T-(time.time()-t0))/2)); best = max(best, (v, x), key=lambda t: t[0]); hist.append(f'{best[0]:.6f}(n={len(H)})')
print(f'case ({case}) seed {seed}: restarts '+' '.join(f'{v:.5f}' for v in sorted(first, reverse=True)[:8])+f' | refinement {" ".join(hist)} | claimed {CLAIM[case]:.7f}, difference {CLAIM[case]-best[0]:.2e}', flush=True); np.save(f'/tmp/c2_{case}_{seed}.npy', best[1])
