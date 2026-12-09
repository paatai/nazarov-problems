"""Continuation in p of the optimal symmetric test function on {-1,1}^n (odd F); saves F rounded to 1e-9 for certification."""
import numpy as np, sys, json, time
from ratio import Blocks, optimize
n = int(sys.argv[1]); ps = [float(a) for a in sys.argv[2].split(',')]
src = json.load(open('results_crossover_n1000.json'))
F0 = np.array(src['1.1']['F'])
k = np.arange(n+1); z = (n - 2*k)/np.sqrt(n)
z0 = (1000 - 2*np.arange(1001))/np.sqrt(1000)
F = np.interp(-z, -z0, F0)           # transplant the n=1000 shape to n (z decreasing in k)
B = Blocks((n,)); out = {}; t0 = time.time()
for p in ps:
    best = (np.inf, None)
    for f0 in [F, np.clip(z/0.25, -1, 1)]:
        f0 = (f0 - f0[::-1])/2                      # odd part
        R, f = optimize(B, p, f0, maxiter=40000)
        if R < best[0]: best = (R, f.ravel())
    F = best[1]/np.max(np.abs(best[1]))
    F = (F - F[::-1])/2
    out[str(p)] = dict(R=float(B.value_grad(F, p, False)[0]), F=[round(float(v), 9) for v in F])
    print(f'n={n} p={p}: R={out[str(p)]["R"]:.8f} ({time.time()-t0:.0f}s)', flush=True)
    json.dump(out, open(f'testfun_n{n}.json', 'w'))
