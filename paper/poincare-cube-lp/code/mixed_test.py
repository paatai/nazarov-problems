"""Can a dictator coordinate combined with a Gaussian-type part beat both?  Class: f(x_1, S), S = x_2+...+x_{m+1}
(block structure (1, m)); this class contains the dictator, all symmetric functions of the m-block, all symmetric
functions of all m+1 coordinates, products x_1 a(S) and weighted thresholds clip((c x_1 + S/sqrt(m))/eta).
Tested at p just above the crossover of the symmetric class.  Evidence only."""
import numpy as np, sys, json, time
from ratio import Blocks, optimize
m = int(sys.argv[1]); ps = [float(a) for a in sys.argv[2].split(',')]
B = Blocks((1, m))
k1 = np.arange(2)[:, None]; k2 = np.arange(m + 1)[None, :]
x1 = np.broadcast_to(1.0 - 2 * k1, B.shape)
z = np.broadcast_to((m - 2 * k2) / np.sqrt(m), B.shape)
ztot = (m + 1 - 2 * (k1 + k2)) / np.sqrt(m + 1)
sym = {}
for fn in ['results_crossover_n1000.json', 'testfun_asym_n2000.json', 'testfun_asym_n4000.json']:
    try:
        for p, d in json.load(open(fn)).items():
            F = np.array(d['F']); n = len(F) - 1; zc = (n - 2 * np.arange(n + 1)) / np.sqrt(n)
            sym.setdefault(float(p), []).append((zc[::-1], F[::-1]))
    except FileNotFoundError:
        pass
rng = np.random.default_rng(0)
out = {}; t0 = time.time()
for p in ps:
    pc = min(sym, key=lambda q: abs(q - p))
    zc, F = sym[pc][-1]
    Gall = np.interp(ztot, zc, F); Gblk = np.interp(z, zc, F)
    starts = {'dictator+noise': x1 + 0.02 * rng.standard_normal(B.shape), 'sym all coords': Gall}
    for t in (0.2, 0.5, 1.0):
        starts[f'sym block + {t} x1'] = Gblk + t * x1
    starts['x1(1+0.3tanh z)+0.3G'] = x1 * (1 + 0.3 * np.tanh(z)) + 0.3 * Gblk
    starts['x1(1+0.5z^2)'] = x1 * (1 + 0.5 * z ** 2)
    for c in (0.5, 1.0, 2.0):
        for eta in (0.3, 1.0):
            starts[f'clip((%.1f x1+z)/%.1f)' % (c, eta)] = np.clip((c * x1 + z) / eta, -1, 1)
    res = {}
    for name, f0 in starts.items():
        R, f = optimize(B, p, np.asarray(f0, float), maxiter=20000)
        f = f.reshape(B.shape)
        # distance of the optimizer from the dictator class: share of the energy outside span{x1}
        fc = f - np.sum(B.w * f)
        a = np.sum(B.w * fc * x1)
        rel = np.sqrt(max(np.sum(B.w * (fc - a * x1) ** 2), 0) / np.sum(B.w * fc ** 2))
        res[name] = (float(R), float(rel))
    best = min(res.items(), key=lambda kv: kv[1][0])
    out[str(p)] = res
    print(f'm={m} p={p}: min R={best[1][0]:.8f} from start "{best[0]}" (non-dictator share {best[1][1]:.3f}); '
          f'all: ' + ', '.join(f'{v[0]:.5f}' for v in res.values()) + f' ({time.time() - t0:.0f}s)', flush=True)
    json.dump(out, open(f'results_mixed_m{m}.json', 'w'), indent=0)
