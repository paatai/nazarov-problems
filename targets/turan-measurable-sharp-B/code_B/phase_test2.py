# Curated by Paata Ivanisvili
# refined version of phase_test.py: hill climbing, fine theta grid
import sys, time
import numpy as np
from phase_test import dev
rng = np.random.default_rng(int(sys.argv[1]))
for n, D in ((3, 3), (3, 7), (4, 7)):
    for name in ('top', 'lowest'):
        best = (0,); t0 = time.time()
        while time.time() - t0 < 24:
            d = np.concatenate([[0], np.sort(rng.choice(np.arange(1, D + 1), n - 1, replace=False))])
            j = n - 1 if name == 'top' else 0
            c = np.exp(rng.normal(size=n) * 0.3 + 2j * np.pi * rng.random(n))
            cur = dev(d, c, j, 40)[0]; st = 0.3
            for it in range(12):
                c2 = c * np.exp(st * (rng.normal(size=n) + 1j * rng.normal(size=n)))
                v = dev(d, c2, j, 40)[0]
                if v > cur: c, cur = c2, v
                else: st *= 0.8
            fine = dev(d, c, j, 400)
            if fine[0] > best[0]: best = (round(float(fine[0]), 4), round(float(fine[1]), 4), d.tolist(), np.round(np.abs(c), 3).tolist(), np.round(np.angle(c), 3).tolist())
        print('n', n, 'D', D, name, best); sys.stdout.flush()
