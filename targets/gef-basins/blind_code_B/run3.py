import numpy as np, time, sys, pickle
from explore import *
from gef_land import GEFLand
seeds = range(int(sys.argv[1]), int(sys.argv[2]))
tag = sys.argv[3]
stats = []
for seed in seeds:
    t = time.time()
    L = GEFLand(seed)
    sk = skeleton(L, R=5.0)
    res, conf = analyse(L, sk, Rin=3.0)
    mres = analyse_max(L, sk, Rin=3.0)
    stats.append((seed, res, [(r[2], r[3], r[4]) for r in mres]))
    print(seed, 'nz', len(L.Z), 'nsad', len(sk['sad']), 'nmax', len(sk['mx']), 'SN', [(S,N) for (S,N,b) in res.values() if not b],
          'degM', [(r[2], r[3], r[4]) for r in mres], '%.0fs' % (time.time()-t), flush=True)
    for c in conf: print('   CONF-N', c, flush=True)
    for r in mres:
        if r[3] is not None and r[3] < r[2]:
            print('   CONF-M', seed, r[0], r[1], 'deg', r[2], 'M', r[3], 'cons', r[4], 'arcs', r[5], 'saddles', r[6], flush=True)
pickle.dump(stats, open('stats_%s.pkl' % tag, 'wb'))
