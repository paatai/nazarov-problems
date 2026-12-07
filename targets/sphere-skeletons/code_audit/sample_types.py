"""Random sampling: classify configurations with M>=2 (M=1 forces a bouquet, whose dual is a tree).
Reports types (canonical codes) with invariants, and any non-simple zero graph G."""
import sys, json
import numpy as np
from crit import crit_newton, random_config
from skel import classify
N = int(sys.argv[1]); trials = int(sys.argv[2]); seed = int(sys.argv[3])
rng = np.random.default_rng(seed)
types = {}; nonsimple = 0; fails = 0; Mh = {}
for t in range(trials):
    a = random_config(N, rng)
    if rng.random() < 0.3:          # clustered variant: shrink a random subset towards a point
        k = rng.integers(2, N + 1); c = a[0]
        for i in range(k):
            y = c + 0.25 * (a[i] - c); a[i] = y / np.linalg.norm(y)
    C = crit_newton(a, 2500)
    M = sum(1 for x, ev in C if ev[1] < 0)
    Mh[M] = Mh.get(M, 0) + 1
    if M < 2:
        continue
    info = classify(a, ngrid=2500)
    if not info.get('PH') or info.get('flags') or not info.get('consistent'):
        fails += 1; continue
    key = str(info['code'])
    if info['loops_G'] or info['multi_G']:
        nonsimple += 1
        print('NONSIMPLE', N, t, info, a.tolist(), flush=True)
    if key not in types:
        types[key] = dict(M=info['M'], maxdeg=info['maxdeg'], facedeg=info['facedeg'], count=0,
                          loopsK=info['loops_K'], simpleG=not (info['loops_G'] or info['multi_G']))
    types[key]['count'] += 1
print('N', N, 'trials', trials, 'M hist', Mh, 'classified-fail', fails, 'nonsimple', nonsimple)
for k, v in types.items():
    print('  type', v)
