"""Replay sample_types.py (same seed) and re-examine the configurations with M>=2 that the classifier
flagged, using a finer grid and two separatrix offsets."""
import sys
import numpy as np
from crit import crit_algebraic, random_config
from skel import classify
N = int(sys.argv[1]); trials = int(sys.argv[2]); seed = int(sys.argv[3])
rng = np.random.default_rng(seed)
rng2 = np.random.default_rng(999)
for t in range(trials):
    a = random_config(N, rng)
    if rng.random() < 0.3:
        k = rng.integers(2, N + 1); c = a[0]
        for i in range(k):
            y = c + 0.25 * (a[i] - c); a[i] = y / np.linalg.norm(y)
    M = sum(1 for x, r in crit_algebraic(a, rng2) if r < 1)
    if M < 2:
        continue
    info = classify(a, ngrid=2500)
    if not info.get('PH') or info.get('flags') or not info.get('consistent'):
        print('FAILED', t, {k: info.get(k) for k in ('M', 'S', 'PH', 'flags', 'consistent', 'maxdeg', 'facedeg')}, flush=True)
        for ng, eps in ((6000, 1e-6), (6000, 1e-5)):
            j = classify(a, ngrid=ng, eps=eps)
            print('   retry ngrid=%d eps=%g' % (ng, eps), {k: j.get(k) for k in ('M', 'S', 'PH', 'flags', 'consistent', 'maxdeg', 'facedeg', 'loops_G', 'multi_G')}, flush=True)
        dmin = min(np.linalg.norm(a[i] - a[j]) for i in range(N) for j in range(i + 1, N))
        print('   min zero distance %.3g' % dmin, flush=True)
