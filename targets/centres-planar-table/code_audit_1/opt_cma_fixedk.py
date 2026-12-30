# Curated by Paata Ivanisvili
# N121, audit 1: Theorem I (a) for fixed k: maximise the integral of (y-k) ds over bd K, K = hull of n free points, scaled to circumradius 1 and
# circumcentre 0 (enumeration), by CMA-ES with restarts and refinement.  Compared with m(k).
import os; os.environ.setdefault('OMP_NUM_THREADS', '1')
import numpy as np, sys, time, math, cma, warnings
from scipy.spatial import ConvexHull
from random_test_partI_lib import m
warnings.filterwarnings('ignore')
def circ(H):
    n = len(H); I, J = np.triu_indices(n, 1); C = [(H[I]+H[J])/2]; R = [np.hypot(*(H[I]-H[J]).T)/2]
    T = np.array([(i, j, k) for i in range(n) for j in range(i+1, n) for k in range(j+1, n)])
    if len(T):
        A, B, D = H[T[:, 0]], H[T[:, 1]], H[T[:, 2]]; d = 2*((B-A)[:, 0]*(D-A)[:, 1]-(B-A)[:, 1]*(D-A)[:, 0]); ok = np.abs(d) > 1e-12; A, B, D, d = A[ok], B[ok], D[ok], d[ok]
        b2, c2 = ((B-A)**2).sum(1), ((D-A)**2).sum(1); o = A+np.stack([(D-A)[:, 1]*b2-(B-A)[:, 1]*c2, (B-A)[:, 0]*c2-(D-A)[:, 0]*b2], 1)/d[:, None]; C.append(o); R.append(np.hypot(*(o-A).T))
    C, R = np.concatenate(C), np.concatenate(R)
    for i in np.argsort(R):
        if np.max(np.hypot(*(H-C[i]).T)) <= R[i]*(1+1e-10): return C[i], R[i]
def val(x, k):
    V = np.asarray(x).reshape(-1, 2)
    try: H = V[ConvexHull(V).vertices]; o, R = circ(H)
    except Exception: return -9.
    H = (H-o)/R; W = np.roll(H, -1, 0); l = np.hypot(*(W-H).T); return float((l*((H[:, 1]+W[:, 1])/2-k)).sum())
k, T, seed = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]); rng = np.random.default_rng(seed)
def go(x0, s0, tl):
    es = cma.CMAEvolutionStrategy(x0, s0, {'verbose': -9, 'seed': int(rng.integers(1, 10**8)), 'timeout': tl, 'tolfun': 1e-9, 'tolx': 1e-9})
    while not es.stop(): X = es.ask(); es.tell(X, [-val(x, k) for x in X])
    return es.result.xbest, -es.result.fbest
t0 = time.time(); best = (-9, None); first = []
while time.time()-t0 < .5*T:
    x, v = go(rng.normal(size=2*int(rng.integers(8, 12))), .5, .1*T); first.append(v)
    if v > best[0]: best = (v, x)
while time.time()-t0 < T:
    V = best[1].reshape(-1, 2); H = V[ConvexHull(V).vertices]; W = np.roll(H, -1, 0)
    if len(H) < 24: H = np.stack([H, (H+W)/2], 1).reshape(-1, 2)[:]
    x, v = go(H.ravel(), .02, max(5, (T-(time.time()-t0))/2)); best = max(best, (v, x), key=lambda t: t[0])
V = best[1].reshape(-1, 2); print(f'k={k}: restarts '+' '.join(f'{v:.4f}' for v in sorted(first, reverse=True)[:5])+f' | best {best[0]:.6f} with {len(ConvexHull(V).vertices)} vertices, m(k)={m(k):.6f}, m-best={m(k)-best[0]:.2e}', flush=True)
