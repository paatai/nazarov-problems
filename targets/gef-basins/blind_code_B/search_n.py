import numpy as np, time, sys, pickle
from explore import *
from gef_land import GEFLand
a, b = int(sys.argv[1]), int(sys.argv[2])
for seed in range(a, b):
    t = time.time()
    L = GEFLand(seed)
    sk = skeleton(L, R=5.0)
    res, conf = analyse(L, sk, Rin=3.3)
    tot = sum(1 for v in res.values() if not v[2])
    print(seed, 'zeros', tot, 'conf', len(conf), '%.0fs' % (time.time() - t), flush=True)
    if conf:
        for c in conf: print('   CONF-N', c, flush=True)
        pickle.dump((L.c, sk, conf), open('confN_%d.pkl' % seed, 'wb'))
